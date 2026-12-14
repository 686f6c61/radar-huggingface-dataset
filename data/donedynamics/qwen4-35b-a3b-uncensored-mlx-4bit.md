# donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edición con el mecanismo de rechazo ablacionado (abliterated) del Qwen/Qwen4-35B-A3B original. El modelo lo publica el usuario donedynamics y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería mlx-lm. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.000 millones de parámetros totales y 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens.

La relevancia de esta ficha radica en dos aspectos. Por un lado, es una conversión cuantizada que documenta de forma medida la receta de cuantización mixta empleada (4,5 bits por peso de media), preservando ciertos módulos críticos en bf16 y 8 bits para minimizar la degradación de perplejidad. Por otro lado, incluye una cabeza de predicción multi-token (MTP) que permite decodificación especulativa, con un incremento medido de velocidad de 120,0 a 208,9 tok/s en un M3 Ultra.

El modelo es text-only, no soporta visión, y está liberado bajo licencia Apache 2.0. Su orientación "uncensored" implica que se ha reducido la tasa de rechazo, lo que conlleva implicaciones éticas y de seguridad que se detallan en la sección de limitaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia qwen4_moe, transformer con cuatro flujos residuales y mezcladores de hiperconexión |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | 4 bits mixto (4,5 bits/peso de media): mezcladores de hiperconexión en bf16, embeddings y lm_head en 8 bits, resto en grupo de tamaño 32; existen también builds de 6 bits, 8 bits y bf16 |
| Idiomas soportados | no disponible (la model card no detalla la lista; las pruebas de sanidad incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |
| Tamaño en disco | 36,3 GB (repo de 72,0 GB) |
| Visión | no (existe un modelo hermano VL para imágenes) |
| Cabeza MTP | sí, cabeza de predicción multi-token de Qwen4-35B-A3B (una capa MoE, 31 tensores) |
| Memoria pico | 38,3 GB a contexto de 16K |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con 35B parámetros totales y 3B activos por token, organizado en torno a cuatro flujos residuales combinados mediante mezcladores de hiperconexión. Esta particularidad arquitectónica es relevante para la cuantización: según la model card, una cuantización uniforme de 4 bits degrada la perplejidad en aproximadamente un tercio, y el daño se concentra en esos mezcladores de hiperconexión, que ocupan poco espacio pero son sensibles a la precisión. La receta de cuantización mixta mantiene esos módulos en bf16, los embeddings y lm_head en 8 bits, y aplica grupo de tamaño 32 al resto, logrando una perplejidad de 8,926 frente a 8,913 del modelo original en bf16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La edición "uncensored" consiste en una ablación del mecanismo de rechazo (refusal-ablated) sobre el modelo Qwen original; la model card indica que se midió la tasa de rechazo en cada precisión para verificar que la cuantización no debilita la edición. La innovación técnica destacable es la inclusión de la cabeza MTP, que permite decodificación especulativa: la cabeza propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios.

## Capacidades

- Generación de texto conversacional y de instrucciones, con plantilla de chat que incluye modo de razonamiento (thinking) activado por defecto y desactivable mediante `enable_thinking=False`.
- Razonamiento multi-paso en modo thinking, con la respuesta generada tras el cierre de las etiquetas think.
- Generación de código, verificado en las pruebas de sanidad con prompts de código y JSON.
- Aritmética básica y tareas de instrucciones, verificadas en las pruebas de sanidad.
- Capacidades multilingües parciales: las pruebas de sanidad incluyen prompts en turco y ruso, aunque no se detalla la lista completa de idiomas.
- Decodificación especulativa mediante cabeza MTP, que acelera la generación manteniendo la fidelidad del modelo completo.
- Salida estructurada JSON (verificada en las pruebas de sanidad).
- No soporta visión; para imágenes debe usarse el modelo hermano VL.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana de contexto, ejecutándose íntegramente en Apple Silicon con mlx-lm y sin depender de la nube.
- Generación de código en entornos de desarrollo sobre macOS: las pruebas de sanidad confirman la generación de código y JSON; puede integrarse en flujos de trabajo locales para autocompletado o generación de scripts, con la ventaja de que los datos no salen del equipo.
- Procesamiento de documentos extensos: con 1M tokens de contexto, es adecuado para resumir, extraer información o responder preguntas sobre libros, expedientes o bases de código completas en una sola pasada.
- Investigación sobre alineación y seguridad: al ser una edición con el rechazo ablacionado y con tasas de rechazo medidas por precisión, sirve para estudiar el comportamiento de modelos sin filtros de rechazo y comparar la retención de la edición según la cuantización.
- Prototipado rápido en investigación: la velocidad de decodificación (61,6 tok/s en 4 bits, hasta 208,9 tok/s con MTP en M3 Ultra) permite iterar sobre prompts y evaluaciones sin esperas largas.
- Despliegue de agentes locales con razonamiento multi-paso: el modo thinking y la ventana de contexto larga permiten cadenas de razonamiento extensas, aunque el soporte de tool calling no está documentado.
- Evaluación comparativa de cuantizaciones: los builds de 4, 6, 8 bits y bf16 con perplejidad y velocidad medidas permiten estudiar el compromiso entre precisión, memoria y rendimiento en hardware Apple.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de perplejidad, velocidad y memoria en un Mac Studio con Apple M3 Ultra de 512 GB, macOS 26.5.2 y mlx 0.32.5:

| Build | Tamaño | Decodificación | Decodificación @16K | Prefill @16K | Memoria pico | Perplejidad | Sanidad |
|---|---|---|---|---|---|---|---|
| 4bit (este) | 35,7 GB | 61,6 tok/s | 55,4 tok/s | 2606,6 tok/s | 38,3 GB | 9,098 (+0,063) | 6/6 |
| 6bit | 45,2 GB | 53,6 tok/s | 48,5 tok/s | 2538,2 tok/s | 47,8 GB | 9,033 (-0,002) | 6/6 |
| 8bit | 59,0 GB | 52,1 tok/s | 47,1 tok/s | 2595,7 tok/s | 61,6 GB | 8,993 (-0,042) | 6/6 |
| bf16 | 111,1 GB | 47,0 tok/s | 43,0 tok/s | 2549,6 tok/s | 113,6 GB | 9,035 (+0,000) | 6/6 |

La perplejidad se midió sobre 64 muestras fijas de 512 tokens con la misma semilla; el bf16 de esta familia es 9,035 ± 0,153, por lo que diferencias inferiores a un error estándar son ruido. La decodificación es generación greedy de 128 tokens. Con MTP activado, la velocidad de decodificación asciende a 208,9 tok/s en las mismas condiciones (M3 Ultra, oMLX, prompt de 4K, thinking desactivado). La receta de cuantización muestra la evolución de la perplejidad: 4 bits uniforme con grupo 64 da 11,945; con mezcladores en bf16, 9,361; añadiendo embeddings y lm_head en 8 bits, 9,201; y con grupo 32, 8,926.

## Requisitos de hardware

- Memoria pico medida: 38,3 GB a contexto de 16K para el build de 4 bits; el tamaño en disco es de 36,3 GB.
- Hardware de referencia: Apple M3 Ultra con 512 GB de memoria unificada; el modelo está diseñado para Apple Silicon y la librería mlx.
- No cabe en GPUs de consumo convencionales con poca VRAM; requiere memoria unificada amplia en equipos Apple o GPUs con al menos ~40 GB para el build de 4 bits.
- Opciones de despliegue: mlx-lm (con la rama qwen4-moe del PR ml-explore/mlx-lm#2140, ya que la versión publicada 0.32.2 no reconoce la arquitectura qwen4_moe) y oMLX para aprovechar la cabeza MTP.
- Es necesario instalar la rama `qwen4-moe` desde el repositorio de jundot y pasar `trust_remote_code` por el tokenizer de código remoto.
- Velocidad medida: 61,6 tok/s de decodificación en 4 bits (55,4 tok/s a contexto 16K), 2606,6 tok/s de prefill a 16K, y hasta 208,9 tok/s con MTP en M3 Ultra.
- No se dispone de datos de latencia o throughput para otras GPUs (A100, H100, RTX 4090) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit (este) | 35B totales / 3B activos | 1M | 4 bits mixto MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B totales / 3B activos | 1M | 6 bits MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales / 3B activos | 1M | 8 bits MLX | Apache 2.0 | Hugging Face, Apple Silicon |
| Qwen4-35B-A3B-Uncensored-MLX-bf16 | 35B totales / 3B activos | 1M | bf16 | Apache 2.0 | Hugging Face, Apple Silicon |

Las alternativas comparables más directas son los otros builds de la misma familia publicados por el mismo autor, que comparten arquitectura y contexto pero difieren en precisión, tamaño y velocidad. No se dispone de información sobre modelos de otros desarrolladores con los que comparar parámetros, contexto y rendimiento en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una edición "uncensored" con el rechazo ablacionado: puede generar contenido que el modelo original rechazaría, con implicaciones éticas y de seguridad que deben evaluarse antes de cualquier uso en producción.
- La cuantización a 4 bits introduce una degradación de perplejidad de +0,063 respecto al bf16 (9,098 frente a 9,035), dentro del margen de ruido de la familia pero no nula.
- La versión publicada de mlx-lm (0.32.2) no soporta la arquitectura qwen4_moe; es necesario usar la rama del PR abierto, lo que supone una dependencia de código no fusionado y un riesgo de mantenimiento.
- El tokenizer es código remoto y requiere `trust_remote_code`, lo que implica ejecutar código del repositorio.
- El modo thinking está activado por defecto en la plantilla de chat; con un `max_tokens` pequeño puede devolver solo razonamiento y ninguna respuesta, por lo que conviene pasar `enable_thinking=False` para respuestas directas.
- No soporta visión; para imágenes hay que recurrir al modelo hermano VL.
- No se detalla la lista completa de idiomas soportados ni la calidad por idioma.
- No se documenta soporte de tool calling ni de function calling, lo que limita su uso en pipelines de agentes que dependan de estas capacidades.
- Las mediciones de rendimiento proceden de una única máquina (M3 Ultra) y de ejecuciones únicas; deben tomarse como guía, no como suite de benchmarks.
- La cabeza MTP fue entrenada sobre el modelo original y la edición la deja como se publicó; la tasa de aceptación medida corresponde a este build, pero no se detalla en la información disponible.
- Riesgo de alucinación no cuantificado en la información proporcionada.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 6 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Build de 8 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-Uncensored-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts y resultados de medición: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts y https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
