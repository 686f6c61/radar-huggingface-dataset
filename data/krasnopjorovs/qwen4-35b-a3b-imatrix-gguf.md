# Krasnopjorovs/Qwen4-35B-A3B-Imatrix-GGUF

## Resumen

Qwen4-35B-A3B-Imatrix-GGUF es un conjunto de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicadas por el usuario Krasnopjorovs. No se trata de un modelo entrenado desde cero, sino de una redistribucion optimizada para inferencia local con llama.cpp: el autor aplica calibracion con matriz de importancia (imatrix) sobre un corpus publico multilingue, de codigo y matematicas para reducir la perdida de calidad en cada nivel de cuantizacion. El resultado son ficheros que van desde Q8_0 (practicamente sin perdida, 55,87 GiB) hasta IQ4_XS, pensados para distintos presupuestos de memoria.

El modelo base es un transformer multimodal de tipo image-text-to-text con 56.376.690.560 parametros totales (segun safetensors), de los cuales alrededor de 35B corresponden a la denominacion comercial. La nomenclatura A3B sugiere una arquitectura con mezcla de expertos (MoE) de aproximadamente 3B parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion disponible. El contexto nativo es de 1.048.576 tokens, una cifra que lo situa en la liga de los modelos de contexto ultralargo.

La relevancia de esta publicacion es practica: hace accesible un modelo de gran tamano en hardware de consumo y en servidores sin GPU de gama alta, con soporte verificado de razonamiento con etiquetas think, tool calling, vision mediante fichero mmproj y decodificacion especulativa MTP. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); arquitectura llama.cpp `qwen4exp`; presumiblemente MoE segun nomenclatura A3B (no confirmado explicitamente) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q6_K_L, Q5_K_M, Q5_K_L, Q5_K_S, Q4_K_M, Q4_K_L, Q4_K_S, Q4_K_M_MTP8, IQ4_NL, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base como un transformer multimodal de tipo image-text-to-text con arquitectura identificada en llama.cpp como `qwen4exp`. El dato mas relevante desde el punto de vista arquitectonico es la existencia de una tabla de embeddings n-gram de aproximadamente 20B parametros, adicional a los embeddings de tokens convencionales. Esta tabla, con filas de 128 dimensiones, no admite cuantizacion K-quant y en las cuantizaciones base se almacena en IQ4_NL, Q5_0, Q5_1 o Q8_0; las variantes con sufijo `_L` la mantienen en Q8_0, lo que anade unos 7,5 GiB al fichero (Q4_K_L ocupa 41,1 GiB frente a 33,6 GiB de Q4_K_M).

El modelo incorpora una cabeza MTP (multi-token prediction) incluida en todas las cuantizaciones, que habilita decodificacion especulativa mediante `--spec-type draft-mtp`. Tambien dispone de un modo de razonamiento configurable mediante `reasoning_effort` con valores `xhigh`, `high` (por defecto), `low` y `off`, equivalente este ultimo a `enable_thinking: false`. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

La cuantizacion se realizo con llama.cpp version 1.1.1-dev (build 13001, commit fb8774a79) aplicando calibracion imatrix sobre un corpus multilingue, de codigo y matematicas.

## Capacidades

- Generacion de texto conversacional multi-turno con formato de plantilla ChatML (`<|im_start|>` / `<|im_end|>`).
- Razonamiento explicito con etiquetas think, aislado en el campo `reasoning_content` y nunca mezclado con `content`.
- Control de esfuerzo de razonamiento mediante `reasoning_effort` (xhigh, high, low, off).
- Tool calling / function calling: devuelve `finish_reason: tool_calls` con argumentos JSON validos y resuelve correctamente el turno siguiente con el resultado de la herramienta.
- Vision: procesamiento de imagenes mediante el fichero `mmproj-Qwen4-35B-A3B-BF16.gguf`, compatible con cualquier cuantizacion del repositorio.
- Decodificacion especulativa MTP integrada en todos los ficheros.
- Capacidades multilingues: la calibracion imatrix se realizo sobre corpus multilingue, pero no se detallan los idiomas soportados.
- Capacidades de codigo y matematicas: inferidas de la composicion del corpus de calibracion, sin benchmarks publicados en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: con Q4_K_M (33,6 GiB) o IQ4_XS se puede desplegar un modelo de 56B en una estacion de trabajo con 48 GB de RAM o una GPU de 48 GB, integrandolo en editores o pipelines de CI/CD mediante el servidor de llama.cpp con `--jinja` para tool calling.
- Analisis de documentos largos: el contexto de 1.048.576 tokens permite procesar libros completos, expedientes o bases de codigo enteras en una sola pasada, algo inviable en modelos con ventanas de 32K o 128K.
- Atencion al cliente automatizada: la conversacion multi-turno con contexto extendido permite mantener historiales largos sin truncado, y el modo `reasoning_effort: low` reduce latencia en respuestas simples.
- Agentes con herramientas: el soporte verificado de tool calling con JSON valido y continuacion tras el resultado permite construir agentes que consulten APIs, bases de datos o sistemas de ficheros en varios pasos.
- Procesamiento de imagenes con texto: con el fichero mmproj se pueden digitalizar facturas, extraer datos de capturas o describir diagramas tecnicos en un flujo unico de image-text-to-text.
- Inferencia en CPU sin GPU: las pruebas del autor con Q4_K_M en CPU pura alcanzan 10,6 tok/s sin MTP y 11,8 tok/s con MTP, suficiente para tareas asincronas o por lotes en servidores sin acelerador.
- Despliegue en ARM: la cuantizacion IQ4_NL incluye repacking en linea para CPU ARM, util en servidores Ampere o Apple Silicon.
- Investigacion sobre cuantizacion: las variantes `_L` y `MTP8` permiten estudiar el impacto de mantener embeddings y cabeza MTP en precision alta frente a las cuantizaciones base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento medido es el de decodificacion especulativa MTP sobre Q4_K_M en CPU, con modo thinking desactivado, 256 tokens generados y media de 3 ejecuciones:

| Configuracion | Aceptacion del draft | tok/s |
|---|---|---|
| Sin MTP | — | 10,6 |
| MTP | 0,44 | 11,8 |
| MTP con cabeza Q8_0 (Q4_K_M_MTP8) | 0,42 | 11,3 |

La ganancia de MTP es de aproximadamente un 12 %; la cabeza MTP en Q8_0 no aporta mejora significativa (diferencia dentro del ruido entre ejecuciones).

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q8_0 55,87 GiB; Q6_K 47,79 GiB; Q6_K_L 48,01 GiB; Q5_K_M 38,20 GiB; Q5_K_L 44,45 GiB; Q5_K_S 37,45 GiB; Q4_K_M 33,60 GiB; Q4_K_L 41,10 GiB; Q4_K_S 32,31 GiB; Q4_K_M_MTP8 33,93 GiB; IQ4_NL 29,85 GiB; IQ4_XS ligeramente inferior a IQ4_NL.
- GPU recomendadas: para Q8_0 y Q6_K, GPU de 80 GB (A100, H100) o reparto en varias GPU; para Q4_K_M e IQ4_XS, GPU de 48 GB (A6000, L40S, RTX 6000 Ada) o configuraciones multi-GPU.
- GPU de consumo: Q4_K_M (33,6 GiB) no cabe en una RTX 4090 de 24 GB; requiere offload parcial a RAM o configuraciones con dos GPU. Las cuantizaciones IQ4 requieren al menos 30 GiB, por lo que tampoco entran en 24 GB sin offload.
- Despliegue: llama.cpp con build reciente (la arquitectura `qwen4exp` se incorporo en el PR #33626); el servidor debe lanzarse con `--jinja` y, para vision, con `--mmproj`. Para decodificacion especulativa, `--spec-type draft-mtp --spec-draft-n-max 3`.
- Latencia y throughput: 10,6 tok/s sin MTP y 11,8 tok/s con MTP en CPU pura con Q4_K_M. No hay datos de throughput en GPU en la informacion disponible.
- Muestreo recomendado por el autor: temperatura 1.0, top_p 0.95, top_k 20.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el propio modelo base Qwen/Qwen4-35B-A3B en formato safetensors seria la alternativa de maxima fidelidad, a costa de un tamano mayor y de requerir frameworks distintos de llama.cpp.

## Limitaciones y advertencias

- Requiere una build reciente de llama.cpp: las versiones anteriores al PR #33626 rechazan cargar estos ficheros.
- La plantilla de chat en texto plano no impide que los tokens de control dentro del texto de los mensajes se interpreten como tokens especiales; el propio autor advierte de este riesgo con entradas no confiables (riesgo de inyeccion de prompt).
- El modo de razonamiento anade latencia; para cargas sensibles a la latencia conviene usar `reasoning_effort: low` o `off`.
- Las cuantizaciones IQ4 y Q4_K_S introducen perdida de calidad respecto a Q4_K_M y superiores; no se han publicado evaluaciones cuantitativas de esa perdida.
- La tabla de embeddings n-gram de ~20B parametros no admite K-quants y se almacena en precisiones mixtas, lo que complica estimar el impacto real de cada cuantizacion.
- No se detallan los idiomas soportados ni los sesgos conocidos del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de fiabilidad publicadas en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B, que no se detallan mas alla de la misma licencia.
- El repositorio ocupa 507,1 GB en total; la descarga de una sola cuantizacion requiere entre 30 y 56 GiB, y los ficheros Q8_0 y Q6_K estan divididos en dos partes que deben descargarse completas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Krasnopjorovs/Qwen4-35B-A3B-Imatrix-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
- PR de soporte de la arquitectura qwen4exp: https://github.com/ggml-org/llama.cpp/pull/33626
