# CladeTeam/CENO-9B-A3B-1m

## Resumen

CENO-9B-A3B-1m es el checkpoint de contexto largo (1 millón de tokens) de CENO, un modelo fundacional de ADN desarrollado por CladeTeam. Se trata de un modelo de lenguaje causal sobre secuencia genómica construido sobre una arquitectura híbrida Nemotron-H que combina capas Mamba, atención y mezcla de expertos (MoE). El modelo opera directamente sobre bases de ADN sin necesidad de alineamientos múltiples de secuencia (MSA) como entrada.

Con 8.900 millones de parámetros totales y 2.950 millones activos, CENO-9B-A3B-1m representa la etapa 4 de un entrenamiento acumulado de 7 billones de tokens repartidos en cuatro fases con longitudes de contexto crecientes (8.192, 131.072 y 1.048.576 tokens). Su tokenizador es de nivel de carácter, mapeando cada base de ADN a su código ASCII, lo que evita dependencias de vocabularios biológicos predefinidos.

El modelo es relevante para la comunidad de genómica computacional porque ofrece una alternativa de código abierto (Apache-2.0) a modelos propietarios de ADN, con capacidad de extracción de embeddings, generación de secuencias y adaptación posterior mediante fine-tuning. Su ventana de contexto nominal de 1M tokens permite procesar regiones genómicas extensas en una sola pasada, algo crítico para tareas como predicción de efectos de variantes o análisis de elementos reguladores distales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba / Atención / Mezcla de expertos (Nemotron-H) |
| Parametros totales | 8.928.624.080 (8,9B) |
| Parametros activos | 2.951.740.880 (2,95B) |
| Longitud de contexto | 1.048.576 tokens de entrenamiento (sin ventana fija por arquitectura) |
| Tipos de cuantizacion | bfloat16 (entrenamiento); no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica (secuencias de ADN, tokenizador a nivel de carácter) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Capas ocultas | 42 |
| Tamaño oculto | 2560 |
| Cabezas de atención | 20 |
| Tamaño intermedio | 10240 |
| Expertos (MoE) | 8 (top-2 por token) |
| Vocabulario | 512 (nivel de byte / carácter) |
| Precisión | bfloat16 |
| Clase de arquitectura | CENOForCausalLM |
| Tokenizador | CENOCharLevelTokenizer |
| Tamaño del repositorio | 35,7 GB |

## Arquitectura y entrenamiento

El backbone es una arquitectura híbrida Nemotron-H que intercala capas Mamba (modelos de espacio de estados) con capas de atención y capas de mezcla de expertos. Esta combinación busca eficiencia computacional en secuencias largas: las capas Mamba reducen el coste cuadrático de la atención, mientras que el MoE con 8 expertos y enrutamiento top-2 mantiene la capacidad del modelo con solo 2,95B de parámetros activos por token. El tokenizador es de nivel de carácter, derivado del `CharLevelTokenizer` de Evo2 (Arc Institute), y mapea cada base de ADN a su byte ASCII, con un vocabulario de 512 entradas.

El entrenamiento se estructuró en cuatro etapas. Las etapas 1 y 2 usaron contexto de 8.192 tokens con batch global de 1.024 durante 417.232 y 298.023 iteraciones respectivamente (3,50T + 2,50T tokens). La etapa 3 empleó contexto de 131.072 tokens y batch global de 64 durante 59.604 iteraciones (500.000 millones de tokens). La etapa 4, que corresponde a este checkpoint, entrenó con contexto de 1.048.576 tokens y batch global de 8 durante 59.604 iteraciones, acumulando otros 500.000 millones de tokens. El total acumulado asciende a 7 billones de tokens, con un coste estimado de 1,24e23 FLOPs bajo la convención 6ND sobre parámetros activos. No se documenta el uso de RLHF o DPO; se trata de un modelo base.

Una innovación destacable es que la arquitectura Mamba/Atención/MoE no impone una ventana de contexto fija: la longitud de 1M tokens es la longitud de entrenamiento, no un límite duro, y `max_position_embeddings` en la configuración es nominal. El checkpoint incluye el código del modelo empaquetado y es cargable de forma autónoma con `trust_remote_code=True`. Las capas Mamba requieren kernels CUDA, por lo que la inferencia y la generación necesitan GPU; la carga de configuración, tokenizador y pesos es segura en CPU. Este checkpoint establece `ceno_training_precision: false`, de modo que no usa la ruta de aritmética alineada que hace bitwise reproducible a las versiones menores de CENO entre backends; HF y vLLM coinciden en el token predicho en todas las posiciones medidas, pero no bit a bit (diferencias de logit en bfloat16 con media |delta| de 0,1896 / máximo 1,5006 en una prueba y 0,1167 / 0,4688 en otra, sin diferencias de argmax ni NaNs).

## Capacidades

- Generación de secuencias genómicas: modelado de lenguaje causal sobre ADN con tokenizador a nivel de carácter.
- Extracción de embeddings de secuencias genómicas para tareas posteriores (probing, clasificación, regresión).
- Procesamiento de contexto largo: entrenado a 1.048.576 tokens, adecuado para regiones genómicas extensas.
- Adaptación posterior mediante fine-tuning para tareas genómicas específicas.
- Puntuación de efectos de variantes (VEP) mediante delta de log-verosimilitud entre secuencia wild-type y variante (la familia CENO-P-* está orientada a VEP; este checkpoint base sirve como punto de partida).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no aplica; el modelo opera sobre alfabeto de ADN, no sobre lenguaje natural.

## Casos de uso

- Predicción de efectos de variantes (VEP): puntuar la diferencia de log-verosimilitud entre una secuencia de referencia y una variante genómica para priorizar variantes potencialmente patogénicas; el contexto de 1M tokens permite incluir regiones reguladoras distales.
- Anotación funcional de regiones genómicas: extraer embeddings de ventanas de ADN y entrenar clasificadores ligeros para distinguir elementos reguladores, promotores o exones frente a regiones intergénicas.
- Generación de secuencias sintéticas de ADN: muestrear secuencias plausibles bajo el modelo para diseño de experimentos o aumento de datos en pipelines de genómica.
- Fine-tuning para tareas específicas de laboratorio: adaptar el checkpoint base a la predicción de expresión génica, accesibilidad de cromatina o estabilidad de ARN según el dataset del usuario.
- Análisis de regiones largas en una sola pasada: procesar loci completos o clústeres de genes de cientos de kilobases sin truncamiento, aprovechando la ventana de 1M tokens para capturar dependencias de largo alcance.
- Búsqueda de motivos y patrones en secuencias: usar las probabilidades del modelo para identificar posiciones inesperadas o motivos conservados en genomas completos o en ensamblajes de virus y bacterias.
- Evaluación de modelos de ADN en investigación: servir como referencia base reproducible (revisión `i19000` disponible) para comparar arquitecturas híbridas Mamba/MoE frente a transformers densos en genómica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card documenta métricas de entrenamiento (tokens, iteraciones, FLOPs) y una comparación de consistencia numérica entre backends (HF y vLLM), pero no incluye resultados de MMLU, HumanEval, GSM8K ni benchmarks genómicos específicos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos (8,9B parámetros × 2 bytes), más overhead de activaciones y kernels Mamba; en la práctica se recomienda un mínimo de 24 GB.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para contexto largo completo; RTX 4090 (24 GB) puede alojar los pesos en bfloat16 pero el contexto de 1M tokens requerirá gestión cuidadosa de memoria o reducir la longitud efectiva.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) para contextos moderados; en GPUs de 16 GB probablemente no en bfloat16 sin cuantización adicional.
- Las capas Mamba requieren kernels CUDA: la generación y el forward necesitan GPU; la carga de configuración, tokenizador y pesos es segura en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (stack probado: PyTorch 2.7.0a0, Transformers 4.48.3, mamba-ssm 2.2.4, causal-conv1d 1.2.2.post1, FlashAttention 2.7.3); vLLM soportado (entorno separado de HF); no se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CENO-9B-A3B-1m | 8,9B totales / 2,95B activos | 1.048.576 tokens (entrenamiento) | Híbrida Mamba/Atención/MoE | Apache-2.0 | Hugging Face, código en GitHub |
| Evo2 (Arc Institute) | No disponible en la información | No disponible | No disponible | No disponible | Referencia citada por el tokenizador |
| Nemotron-H (NVIDIA) | No disponible en la información | No disponible | Híbrida Mamba/Atención/MoE | Apache-2.0 (código base) | Referencia citada por la implementación |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto y rendimiento con alternativas de la misma categoría (modelos fundacionales de ADN) más allá de las referencias arquitectónicas citadas.

## Limitaciones y advertencias

- Modelo base sin alineación: no ha pasado por RLHF ni DPO; no debe usarse directamente como asistente conversacional.
- Especializado en ADN: no procesa lenguaje natural ni otros idiomas; su tokenizador de carácter no es adecuado para texto convencional.
- Requiere GPU con kernels CUDA para inferencia; no funciona en CPU para forward ni generación.
- Consistencia numérica entre backends: este checkpoint no es bitwise reproducible entre HF y vLLM (diferencias de logit en bfloat16 documentadas), aunque el token predicho coincide en las pruebas realizadas.
- Riesgo de alucinación biológica: como modelo generativo, puede producir secuencias plausibles pero no funcionales; la model card advierte que la corrección numérica no garantiza resultados biológicamente válidos ni libres de repeticiones.
- Contexto de 1M tokens: aunque la arquitectura no impone límite fijo, el rendimiento más allá de la longitud de entrenamiento no está garantizado.
- Licencia Apache-2.0 permite uso comercial, pero el código empaquetado deriva de Nemotron-H (NVIDIA) y el tokenizador de Evo2 (Arc Institute); deben respetarse las atribuciones en `LICENSE` y `NOTICE`.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tareas genómicas estándar en la información disponible.
- Revisiones: los pesos de la iteración 19.000 están disponibles en la etiqueta `i19000`; los resultados medidos sobre esa revisión no son directamente transferibles a la actual sin re-evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/CladeTeam/CENO-9B-A3B-1m
- Repositorio de código CENO (incluye pipeline VEP y demo de generación): https://github.com/CladeTeam/CENO
- Revisión de pesos i19000: https://huggingface.co/CladeTeam/CENO-9B-A3B-1m/tree/i19000
- Implementación Nemotron-H de NVIDIA (base del código del modelo): no disponible como enlace directo en la información proporcionada
- Tokenizador CharLevelTokenizer de Evo2 (Arc Institute): no disponible como enlace directo en la información proporcionada
