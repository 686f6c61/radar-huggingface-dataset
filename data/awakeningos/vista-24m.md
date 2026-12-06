# AwakeningOS/VISTA-24M

## Resumen

VISTA-24M es un modelo de lenguaje causal de tipo base, desarrollado de forma independiente por Yusuke Maeda bajo el sello AwakeningOS. Con 24.281.104 parametros, 7 capas y un vocabulario de 16.384 tokens, se enmarca en la categoria de small language models orientados a investigacion reproductible, concretamente en el ecosistema BabyLM (edicion 2026, pista English Strict-Small). No es un asistente conversacional ni un modelo de proposito general: es un experimento controlado sobre arquitectura y representaciones.

Su propuesta tecnica es la VISTA (Variance-Informed SwiGLU Transformer Architecture), que inyecta en el bloque feed-forward tres fuentes de informacion en lugar de una: la representacion actual, los cambios producidos en la capa inmediatamente anterior (atención y FFN) y la varianza coordenada de los valores agregados por la atencion. La idea subyacente es que una media ponderada pierde informacion sobre la dispersion de las contribuciones, y esa dispersion puede ser util para el calculo posterior.

La relevancia del modelo es acotada pero clara para quien investiga en eficiencia y arquitecturas alternativas: publica 19 checkpoints intermedios (de 1M a 100M palabras de exposicion) sobre un corpus de 10M palabras, lo que permite trazar curvas de aprendizaje y analizar representaciones a lo largo del entrenamiento. La licencia MIT y el codigo PyTorch incluido facilitan la reproduccion, aunque exige `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con VISTA (SwiGLU + router de diferencias entre capas + proyeccion de varianza de atencion) |
| Parametros totales | 24.281.104 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 posiciones de token (entrenado); ventana de entrenamiento hasta 512 |
| Tipos de cuantizacion | No disponible (el autor recomienda mantener los pesos guardados en FP32; en CUDA se usa autocast BF16) |
| Idiomas soportados | Ingles unicamente |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,9 GB, incluye 19 revisiones) |

Otros datos tecnicos: dimension del modelo 256, atencion con 8 cabezas de query y 8 de key-value de 32 dimensiones cada una, RoPE, puerta sigmoide elementwise en la salida de atencion, FFN SwiGLU con anchura intermedia 896, RMSNorm tras cada actualizacion residual, embeddings de entrada y salida no atados (untied), vocabulario de 16.384 tokens.

## Arquitectura y entrenamiento

Cada capa lee primero los tokens previos con atencion causal; la actualizacion resultante se suma a la representacion actual y se normaliza con RMSNorm. El FFN transforma esa representacion con dos aportaciones adicionales. La primera son dos vectores de anchura completa (256 dimensiones) que describen la actualizacion de atencion y la del FFN de la capa inmediatamente anterior; un router de 16 dimensiones proyecta la representacion actual como espacio de puntuacion y aplica softmax sobre ambas entradas para ponderar sus contribuciones proyectadas de forma independiente. La segunda es la varianza coordenada calculada con los mismos pesos de atencion que la media ponderada habitual, entregada al FFN mediante una proyeccion dedicada de 257 a 1.792 dimensiones. Ambas ramas se combinan dentro de las ramas gate y up de SwiGLU, y las dos actualizaciones residuales preservan aproximadamente RMS unitaria.

El entrenamiento usa el corpus BabyLM 2026 English Strict-Small de 10M palabras, con 10 pasadas completas (100M palabras de exposicion). El checkpoint por defecto (`main`) corresponde a 80M palabras, es decir, ocho pasadas, y su contador de entrenamiento registra 129.927.852 objetivos validos de siguiente token. La model card aclara explicitamente que "80M" se refiere a palabras de entrenamiento, no a parametros ni a tokens subword. Se publican 19 revisiones: de 1M a 9M y despues de 10M a 100M en pasos de 10M. No se documenta en la informacion disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base de siguiente token.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin plantilla de chat ni modo conversacional).
- Puntuacion de verosimilitud: admite `labels` junto con `attention_mask` para calcular likelihoods, con desplazamiento interno de etiquetas y exclusion de transiciones de padding.
- Extraccion de representaciones para analisis: `AutoModel` esta registrado para clasificadores downstream, aunque `output_hidden_states` solo expone la representacion final.
- Razonamiento gramatical y distinciones sintacticas: segun la model card, el rendimiento es mas fuerte en distinciones gramaticales.
- Capacidad multilingue: limitada al ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible.
- Cache KV: no soportada en la implementacion actual; la generacion recalcula el prefijo.

## Casos de uso

- Investigacion en arquitecturas de attention y FFN: el modelo permite ablacionar el efecto de inyectar varianza de atencion y diferencias entre capas en el FFN, comparando contra un transformer denso equivalente de 24M parametros sobre el mismo corpus BabyLM.
- Analisis de curvas de aprendizaje: las 19 revisiones publicadas (1M a 100M palabras) permiten estudiar como evolucionan las representaciones y las metricas zero-shot a lo largo del entrenamiento sin reentrenar.
- Puntuacion de probabilidad de texto: util para detectar texto anomalo, puntuar fluidez o construir clasificadores ligeros que usen la verosimilitud por token como caracteristica, gracias al soporte de `labels` y `attention_mask`.
- Docencia y experimentacion de bajo coste: con 24M parametros y contexto de 512, se puede entrenar y evaluar en una unica GPU consumer, lo que lo hace adecuado para cursos de NLP que quieran reproducir el pipeline BabyLM de principio a fin.
- Clasificacion downstream de textos cortos en ingles: mediante `AutoModel` y la representacion final, para tareas como analisis de sentimiento o clasificacion de topicos en frases de hasta 512 tokens.
- Estudio de tokenizacion: el repositorio conserva el tokenizador original de entrenamiento en `training/original_tokenizer/` y anade un decoder ByteLevel, lo que permite analizar discrepancias entre IDs de entrada y texto legible.
- Prototipado de pipelines de evaluacion zero-shot: util como sujeto de pruebas barato para validar harnesses de evaluacion tipo BabyLM antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son agregados, no por tarea:

| Metrica | Resultado (checkpoint 80M palabras) |
|---|---|
| Media zero-shot en seis tareas | 48,07 |
| Media en siete categorias NLP de BabyLM | 50,12 |

La model card indica que el modelo es mas fuerte en distinciones gramaticales y mas debil en el seguimiento de entidades a lo largo de un texto cambiante, pero no se proporcionan puntuaciones por tarea ni comparaciones numericas con modelos de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 24,28M de parametros (unos 97 MB de pesos) mas activaciones y cache del tokenizador; el tamano del repo (1,9 GB) se debe a las 19 revisiones, no al checkpoint individual.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en GTX 1660, RTX 3060, RTX 4090 o superiores. En CPU tambien es viable para inferencia interactiva.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y backend PyTorch SDPA (no requiere FlashAttention). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, y la ausencia de cache KV limita el throughput en generacion larga.
- Latencia y throughput: no disponibles. La generacion recalcula el prefijo en cada paso, por lo que el coste crece de forma cuadratica con la longitud generada dentro de la ventana de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| VISTA-24M | 24,28M | 512 | MIT | VISTA: varianza de atencion + diferencias entre capas en el FFN | Hugging Face, 19 checkpoints |
| GPT-2 small | 124M | 1.024 | MIT | Transformer denso clasico | Ampliamente disponible |
| Modelos BabyLM Strict-Small tipicos | 10M-50M | 512-1.024 | Variable | Transformers densos entrenados en 10M-100M palabras | Variable segun participante |

La comparacion cuantitativa con alternativas BabyLM no esta disponible en la informacion proporcionada. Frente a GPT-2 small, VISTA-24M ofrece aproximadamente una quinta parte de los parametros y la mitad de contexto, a cambio de una arquitectura experimental y de un corpus de entrenamiento mucho menor (10M palabras frente a decenas de miles de millones de tokens en GPT-2), por lo que no es un sustituto funcional sino un objeto de estudio.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones ni mantiene conversaciones; requiere prompts de continuacion de texto.
- Contexto maximo de 512 tokens; prompts y continuacion deben caber en esa ventana.
- Sin cache KV: la generacion recalcula el prefijo, con coste creciente y throughput bajo en secuencias largas.
- Solo ingles; no hay capacidades multilingues.
- Entrenado con solo 10M palabras (100M de exposicion), muy por debajo de los corpus habituales, lo que limita el conocimiento factual y aumenta el riesgo de alucinacion y de texto incoherente fuera de distribuciones gramaticales simples.
- Debilidad documentada en el seguimiento de entidades a lo largo de textos cambiantes.
- Requiere `trust_remote_code=True`: el repositorio incluye codigo PyTorch personalizado que debe revisarse antes de ejecutarlo.
- `output_hidden_states` solo expone la representacion final, lo que limita el analisis por capas sin modificar el codigo.
- Licencia MIT: permite uso comercial, pero al ser un modelo de investigacion sin garantias, no es adecuado como componente de produccion orientado a usuarios finales.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AwakeningOS/VISTA-24M
- Documentacion de arquitectura (referenciada en la model card): `ARCHITECTURE.md` dentro del repositorio
- Codigo del nucleo del modelo (referenciado): `dense.py` dentro del repositorio
- Tokenizador original de entrenamiento: `training/original_tokenizer/` dentro del repositorio
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
