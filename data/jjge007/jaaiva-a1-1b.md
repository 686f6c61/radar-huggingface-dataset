# jjge007/jaaiva-a1-1b

## Resumen

Jaaiva A1 (alpha 1) es un modelo de lenguaje de tipo GPT-2 entrenado desde cero por el desarrollador independiente jjge007. Con 997,9 millones de parametros totales (983,1 millones sin contar los embeddings), se trata de un transformer decoder-only de 32 capas, 25 cabezas de atencion y una anchura oculta de 1600, con una ventana de contexto de tan solo 1024 tokens. El modelo se ha entrenado integramente en una GPU de consumo con 16 GB de VRAM, lo que constituye su principal seña de identidad tecnica.

El modelo parte de un preentrenamiento de 5.000 millones de tokens sobre una mezcla de FineWeb-Edu y datos de dialogo y prosa, seguido de un ajuste supervisado (SFT) sobre datos de instrucciones curados. Alcanza una perdida de validacion de 3,007 (perplejidad 20,2) y una perdida de test de 3,034 (perplejidad 20,8). El autor reconoce explicitamente que el modelo esta infraentrenado: 5 tokens por parametro frente a los aproximadamente 20 que recomendaria la ley de escalado de Chinchilla para este tamaño.

La relevancia de este modelo es fundamentalmente experimental y educativa: documenta con inusual honestidad el proceso de entrenamiento de un LLM desde cero en hardware asequible, incluyendo los fallos encontrados (escalado de pasos con Adafactor, olvido catastrofico por falta de replay de preentrenamiento, sensibilidad al orden de las etapas de SFT). No es un modelo apto para produccion, pero si un caso de estudio util para quienes quieran entender las tripas del entrenamiento de modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (pre-LN, `gelu_new`, QKV fusionado, embeddings atados) |
| Parametros totales | 997.900.000 (983,1 M sin embeddings) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | f16 (GGUF y safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la model card no especifica idiomas) |
| Licencia | other (sin detalle de terminos en la informacion disponible) |
| Formato de pesos | safetensors (f16, layout GPT-2) y GGUF (f16, ~1,9 GiB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico de estilo GPT-2: 32 capas, 25 cabezas de atencion, dimension de modelo 1600, normalizacion pre-LN, activacion `gelu_new`, proyeccion QKV fusionada y embeddings de entrada y salida atados. El tokenizador es un BPE byte-level de 8.000 tokens. El export a Hugging Face transpone los pesos `Conv1D` de GPT-2 (`c_attn`, `c_fc`, `c_proj`) y mantiene `lm_head` como `Linear`, con sesgos ausentes inicializados a cero (`bias=False`); el autor indica que se verifico contra la referencia de PyTorch con continuaciones greedy identicas.

El preentrenamiento consumio 5.000 millones de tokens de FineWeb-Edu mezclados con datos de dialogo y prosa, seguido de un pase de SFT sobre datos de instrucciones curados. No se menciona RLHF ni DPO. El autor documenta varias decisiones e incidencias tecnicas relevantes: el uso de Adafactor con un escalado de pasos que en la primera version del SFT movia los pesos apenas ~5e-7 por paso (lr 1e-5 a 2,5e-5), lo que ensenaba formatos e identidad pero no asociaciones; la receta actual emplea lr de 4e-4 a 6e-4. Tambien advierte de que las mezclas de SFT deben conservar al menos un 20 % de replay de preentrenamiento, ya que una mezcla que sumaba 1,0 elimino el replay y elevo la perdida de validacion general de 3,02 a 3,45. El orden de las etapas importa: una etapa final centrada en matematicas hace que el modelo responda a cualquier prompt con una expresion aritmetica, por lo que el pipeline termina en una etapa general.

## Capacidades

- Generacion de texto conversacional en formato de chat con plantilla `<|user|>…<|assistant|>…` y token de parada `<|eos|>`.
- Razonamiento aritmetico basico y respuestas de conocimiento general, con rendimiento limitado (ver benchmarks).
- Generacion de codigo muy basica: 2 de 5 items superados en la bateria de evaluacion del autor.
- Seguimiento de instrucciones simples: 3 de 8 items superados.
- Modo de respuesta honesta: 6 de 7 items superados, la categoria con mejor tasa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue explicita; la model card no lista idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Estudio del entrenamiento de LLM desde cero: el modelo y su documentacion permiten reproducir el pipeline completo (preentrenamiento, SFT, exportacion a GGUF) en una GPU de consumo de 16 GB, lo que lo convierte en material didactico para cursos y talleres.
- Experimentacion con tokenizadores pequenos: su BPE de 8.000 tokens permite analizar el impacto de un vocabulario reducido en la calidad y el coste de entrenamiento en modelos de menos de 1.000 millones de parametros.
- Pruebas de infraestructura de inferencia: al caber en formato f16 en aproximadamente 1,9 GiB de GGUF, sirve para validar pipelines de llama.cpp u Ollama, plantillas de chat y tokens de parada antes de pasar a modelos mayores.
- Evaluacion de tecnicas de SFT: sus fallos documentados (escalado de Adafactor, olvido catastrofico, orden de etapas) sirven como caso de referencia para disenar mezclas de datos y recetas de ajuste en modelos pequenos.
- Demostraciones educativas de generacion de texto: en entornos controlados con temperatura 0 y contexto corto, puede ilustrar el comportamiento de un modelo infraentrenado y sus modos de fallo (repeticiones, derivas a prosa).
- Investigacion sobre honestidad y calibracion: la categoria de honestidad es la de mejor rendimiento de la bateria, lo que permite estudiar como un modelo pequeno puede reconocer sus limites cuando se le entrena con ese objetivo.
- Analisis de olvido catastrofico: la comparacion entre mezclas de SFT con y sin replay de preentrenamiento ofrece un escenario reproducible para medir la degradacion de la perdida de validacion.

## Benchmarks y rendimiento

Bateria de 52 items del autor, decodificacion greedy (temperatura 0):

| Categoria | Aciertos | Tasa |
|---|---|---|
| Matematicas | 5/10 | 50 % |
| Conocimiento | 5/16 | 31 % |
| Razonamiento | 0/6 | 0 % |
| Instrucciones | 3/8 | 38 % |
| Codigo | 2/5 | 40 % |
| Honestidad | 6/7 | 86 % |
| **Total** | **21/52** | **40 %** |

Respuestas repetitivas: 1,9 %. El propio autor advierte de que la bateria es pequena y de que los items de matematicas y conocimiento tambien estan presentes en los datos de SFT, por lo que la puntuacion mide en parte memorizacion y no capacidad general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en f16 (pesos de ~1,9 GiB mas overhead de contexto y activaciones); no se documentan cuantizaciones de 8 o 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno el modelo en una GPU de consumo de 16 GB, por lo que la inferencia cabe holgadamente en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de escritorio o portatil con 4 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp y Ollama mediante el GGUF f16; transformers con `AutoModelForCausalLM` para los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jaaiva A1 | 997,9 M | 1024 | other | Hugging Face (repo privado, requiere auth) | Entrenado desde cero en GPU de consumo; bateria propia 40 % |
| GPT-2 large | 774 M | 1024 | MIT | Abierto | Referencia historica de la misma familia arquitectonica; sin datos comparables en la informacion disponible |
| TinyLlama 1.1B | 1,1 B | 2048 | Apache 2.0 | Abierto | Entrenado con ~3 billones de tokens; no se dispone de comparacion directa en la informacion proporcionada |

No se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa fiable con estas alternativas.

## Limitaciones y advertencias

- Modelo infraentrenado: 5 tokens por parametro frente a los ~20 recomendados por Chinchilla para este tamaño; el razonamiento largo y la aritmetica son las primeras capacidades afectadas.
- Razonamiento practicamente nulo en la evaluacion del autor: 0 de 6 items superados.
- Riesgo elevado de alucinacion y de respuestas repetitivas: el autor reporta un 1,9 % de respuestas repetitivas con decodificacion greedy y advierte de que el modelo puede entrar en bucles sin penalizacion de repeticion.
- Sensibilidad a mayusculas: los prompts de identidad se entrenaron en minusculas o formato de frase, por lo que variantes con mayusculas iniciales quedan fuera de distribucion.
- Dependencia estricta de la plantilla de chat `<|user|>…<|assistant|>…` con `<|eos|>` como token de parada; fuera de ella el modelo degrada a prosa.
- Riesgo de olvido catastrofico si se ajusta con mezclas de SFT sin al menos un 20 % de replay de preentrenamiento.
- El orden de las etapas de entrenamiento altera el comportamiento: una etapa final centrada en matematicas contamina todas las respuestas.
- Contexto muy limitado (1024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Licencia "other" sin terminos detallados en la informacion disponible: es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Repositorio privado: el acceso a los pesos requiere autenticacion en Hugging Face.
- El propio autor califica la receta de Ollama como demostracion, no como producto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjge007/jaaiva-a1-1b
- Repositorio de codigo de entrenamiento (privado, mencionado en la model card): `jjgd008/jaaiva-a1` en GitHub
- No se han encontrado papers, blogs, demos ni otros enlaces en la informacion disponible.
