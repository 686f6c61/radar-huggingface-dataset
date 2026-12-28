# Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft

## Resumen

EchoDraft para Qwen3-ASR-1.7B-zh-TW es un modelo borrador (draft model) de 71,3 millones de parámetros diseñado por Maxkuo para acelerar la decodificación del modelo de reconocimiento de voz Qwen3-ASR-1.7B-zh-TW, un ajuste fino de Qwen3-ASR orientado a mandarín de Taiwán. No es un modelo de ASR autónomo: su única función es proponer tokens candidatos que el modelo principal verifica en una sola pasada mediante decodificación especulativa, de modo que Qwen sigue decidiendo cada token final.

El modelo es relevante porque reduce el coste de inferencia de un ASR de 1,7B sin sacrificar la calidad de transcripción: según el autor, logra 2,9 veces más velocidad de decodificación en mandarín de Taiwán y 2,7 veces en otros seis conjuntos en inglés y mandarín, con 4,16 tokens por ronda frente a 1 sin borrador (con 5 conjeturas). Su arquitectura prescinde de self-attention y de caché creciente durante la decodificación, lo que permite ejecutar los mismos pesos en PyTorch (CUDA) y en MLX (Apple Silicon).

Su publicación es reciente (18 de diciembre de 2026) y está pensada para desarrolladores que despliegan ASR en producción con latencia ajustada, especialmente en contextos de mandarín de Taiwán y entornos con GPU de gama media como la RTX 3060 Ti.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bloque único sin self-attention, con atención a los estados de audio de la capa 21 del decodificador de Qwen3-ASR y capa feed-forward; estado recurrente transportado entre conjeturas |
| Parámetros totales | 71.344.384 (71,3 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos en precisión completa para PyTorch; el modelo principal dispone de versión MLX 8-bit (Qwen3-ASR-1.7B-zh-TW-mlx-q8) |
| Idiomas soportados | zh (mandarín de Taiwán y mandarín continental), en |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (PyTorch), compatible con MLX |

## Arquitectura y entrenamiento

El borrador se basa en una arquitectura compacta de un solo bloque sin self-attention ni caché que crezca durante la decodificación. En Qwen3-ASR el audio forma parte de la entrada del decodificador y atraviesa todas sus capas; EchoDraft atiende a los estados que la capa 21 de 28 deja en las posiciones de audio, que Qwen ya calcula de todos modos. Para cada conjetura, un bloque combina el token anterior con un estado arrastrado de la conjetura previa, atiende a esos estados de audio y aplica una capa feed-forward. El estado transportado se inicializa a partir del estado oculto final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de propagarse. Las conjeturas se puntúan con la matriz de embeddings propia de Qwen sobre los 32.768 tokens más frecuentes en las transcripciones de entrenamiento de la versión anterior.

El entrenamiento mantuvo Qwen congelado y el borrador aprendió a predecir lo que Qwen escribe, por lo que no se usaron transcripciones humanas. El conjunto de datos comprende 223 horas de mandarín de Taiwán, mandarín continental e inglés procedentes de nueve fuentes públicas (el listado completo aparece truncado en la model card). El método y los experimentos se describen en el informe técnico "EchoDraft: Where Should the Draft Listen?".

## Capacidades

- Predicción especulativa de tokens para el modelo Qwen3-ASR-1.7B-zh-TW (no realiza transcripción por sí solo).
- Aceleración de la decodificación en mandarín de Taiwán, mandarín continental e inglés.
- Ejecución en PyTorch con CUDA Graphs en bfloat16 y en MLX en Apple Silicon con los mismos pesos.
- Soporte de decodificación con distinto número de conjeturas por ronda (1, 2, 3, 5 u 8).
- Integración con el paquete `qwen3-asr-draft` (versión 0.2.0 o superior) y con el script `examples/mlx_try.py` para MLX.
- Verificación de candidatos en una sola pasada por parte del modelo principal, que conserva la decisión final sobre cada token.

## Casos de uso

- Transcripción de audio en tiempo real en producción: el sistema usa Qwen3-ASR-1.7B-zh-TW junto con este borrador para reducir la latencia de decodificación en torno a un factor de 2,9 en mandarín de Taiwán, lo que permite servir transcripciones en directo con menor coste de GPU.
- Procesamiento por lotes de corpus de audio: al decodificar segmentos uno a uno, el borrador mantiene ganancias de aproximadamente 2,4-3,1 veces en la fase de decodificación, acelerando el alineado o etiquetado de grandes volúmenes de grabaciones.
- Subtitulado de clases y conferencias en mandarín de Taiwán con términos en inglés: el borrador está evaluado específicamente en NTUML2021 (4,35 tokens por ronda y 3,06 veces más velocidad), lo que encaja con contenido académico bilingüe.
- Despliegue en GPU de gama media: el modelo principal y el borrador caben en una RTX 3060 Ti, lo que permite transcripción local de precisión de modelo grande en equipos asequibles.
- Aplicaciones privadas de dictado en macOS: gracias a la versión MLX 8-bit del modelo principal y a la ejecución del borrador en MLX, se puede construir un dictado local en Apple Silicon sin depender de la nube.
- Evaluación comparativa de latencia: el comando `qwen3-asr-draft try` decodifica el audio dos veces (con y sin borrador) e imprime tiempo, tokens por ronda, número de fragmentos idénticos y texto, lo que sirve para validar ganancias antes de desplegar.

## Benchmarks y rendimiento

El autor no publica resultados de exactitud de transcripción (WER/CER) ni benchmarks estándar como MMLU, HumanEval o GSM8K; en su lugar publica métricas de decodificación especulativa. No se han publicado resultados de benchmarks de exactitud en la información disponible.

Tokens por ronda con distintos números de conjeturas (medición offline):

| Conjunto de prueba | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas | 8 conjeturas |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test (mandarín de Taiwán, lectura) | 1,83 | 2,52 | 3,13 | 3,96 | 5,09 |
| NTUML2021 test (clases en mandarín de Taiwán con términos en inglés) | 1,86 | 2,61 | 3,27 | 4,35 | 5,48 |
| LibriSpeech test-clean (inglés, lectura) | 1,84 | 2,55 | 3,16 | 4,09 | 5,05 |
| LibriSpeech test-other (inglés, lectura) | 1,82 | 2,49 | 3,05 | 3,88 | 4,66 |
| AISHELL-1 test (mandarín, lectura) | 1,76 | 2,37 | 2,85 | 3,50 | 3,98 |
| AliMeeting (reuniones en mandarín) | 1,77 | 2,40 | 2,88 | 3,56 | 4,16 |
| AISHELL-4 test (reunión en mandarín) | 1,76 | 2,38 | 2,85 | 3,46 | 4,03 |
| AMI (reuniones en inglés) | 1,78 | 2,45 | 2,94 | 3,65 | 4,27 |

Velocidad en RTX 3060 Ti (PyTorch, CUDA Graphs, bfloat16, 5 conjeturas, un segmento a la vez):

| Conjunto de prueba | Decodificación | Incluyendo codificador de audio y prompt |
|---|---|---|
| Common Voice 19 zh-TW test | 2,82x | 1,85x |
| NTUML2021 test | 3,06x | 1,96x |
| LibriSpeech test-clean | 3,13x | 2,44x |
| LibriSpeech test-other | 2,69x | 2,16x |
| AISHELL-1 test | 2,44x | 1,79x |
| AliMeeting | 2,47x | 1,93x |
| AISHELL-4 test | 2,59x | 2,16x |
| AMI | 2,58x | 1,95x |
| Media, mandarín de Taiwán | 2,94x | 1,90x |
| Media, otros seis conjuntos | 2,65x | 2,07x |

## Requisitos de hardware

- VRAM del borrador: 71,3 M de parámetros en bfloat16 (unos 0,14 GB en pesos) más los estados auxiliares; el tamaño del repositorio es de 0,5 GB. El modelo completo con el principal de 1,7B domina el consumo de VRAM.
- GPU recomendadas: el autor valida el rendimiento en NVIDIA RTX 3060 Ti con PyTorch y CUDA Graphs; el borrador es lo bastante pequeño para cualquier GPU consumer con suficiente VRAM para el modelo principal.
- Apple Silicon: ejecución en MLX con la versión 8-bit del modelo principal.
- Opciones de despliegue: paquete `qwen3-asr-draft` (Python 3.12, instalación con `uv`), `examples/mlx_try.py` para MLX y el bucle propio mediante `decode_chunk`. No es un `assistant_model` directo para transformers o vLLM.
- Latencia y throughput: en RTX 3060 Ti, decodificación 2,94x más rápida en media en mandarín de Taiwán y 2,65x en los otros seis conjuntos con 5 conjeturas; con varias secuencias decodificadas simultáneamente la ganancia disminuye.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Licencia | Contexto | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft | 71,3 M | Borrador de decodificación especulativa para el ajuste zh-TW | CC-BY-SA-4.0 | No disponible | 2,9x en decodificación (RTX 3060 Ti) | Hugging Face |
| Maxkuo/Qwen3-ASR-1.7B-EchoDraft | No disponible | Borrador de decodificación especulativa para el modelo oficial | No disponible | No disponible | No disponible | Hugging Face |
| Qwen3-ASR-1.7B-zh-TW | 1,7B | Modelo ASR principal, ajuste para mandarín de Taiwán | No disponible | No disponible | No disponible | Hugging Face (también en MLX 8-bit) |

Los datos disponibles no permiten comparar con borradores genéricos de terceros; las alternativas identificadas en la información proporcionada son los proyectos hermanos del mismo autor.

## Limitaciones y advertencias

- No es un modelo de reconocimiento de voz: no puede transcribir por sí solo y solo funciona con Qwen3-ASR-1.7B-zh-TW en precisión completa o su versión MLX 8-bit.
- No es un `assistant_model` intercambiable para transformers o vLLM; requiere el bucle de decodificación del paquete `qwen3-asr-draft` (versión 0.2.0 o superior).
- El texto puede diferir ligeramente del que produce el modelo principal sin borrador: al verificar varios tokens a la vez, números casi empatados pueden intercambiarse; el autor reporta que 2 de los 200 segmentos temporizados de mandarín de Taiwán difirieron.
- Parte del entrenamiento procede de grabaciones de Common Voice zh-TW y NTUML2021 que no estan en los conjuntos de prueba, aunque los conjuntos de evaluación completos no estan en los datos, por lo que las cifras de esos conjuntos pueden estar optimistas.
- La licencia CC-BY-SA-4.0 exige atribución y compartir igual (share-alike): si se distribuyen productos derivados, incluidos los pesos o trabajos adaptados, deben mantener la misma licencia; conviene revisar la compatibilidad antes de uso comercial cerrado.
- La ganancia de velocidad se reduce cuando se decodifican varios segmentos en paralelo.
- La model card en los metadatos del Hub indica 71,3 M de parámetros, pero el campo de parámetros totales del Hub informa de 71.344.384; los datos disponibles no aclaran la causa de la discrepancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft
- Modelo base (fine-tune zh-TW): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Versión 8-bit MLX del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Borrador para el modelo oficial: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-EchoDraft
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
- Repositorio del paquete y ejemplos: https://github.com/maxkuo-gc/qwen3-asr-draft
- Informe técnico (PDF): https://github.com/maxkuo-gc/qwen3-asr-draft/blob/main/docs/EchoDraft-report.pdf
