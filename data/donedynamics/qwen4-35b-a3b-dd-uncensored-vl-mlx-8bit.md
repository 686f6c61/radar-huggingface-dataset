# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit es una compilación cuantizada a 8 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, editada por donedynamics para eliminar los mecanismos de rechazo (refusal abliteration) y optimizada para Apple Silicon. Se trata de un modelo MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token y una ventana de contexto de 1.048.576 tokens, que conserva la torre de visión del modelo original.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE con atención de contexto extremadamente largo, capacidades de visión (pipeline image-text-to-text) y una edición de abliteration que, según el autor, reduce las negativas del modelo base de aproximadamente 90/100 a 0/100 en un conjunto de 100 prompts dañinos. Además, incluye una cabeza de predicción multi-token (MTP) para decodificación especulativa, lo que eleva el rendimiento de decodificación de 113,4 a 199,8 tok/s en un M3 Ultra.

El modelo está pensado específicamente para ejecutarse en hardware Apple Silicon mediante la librería MLX, con un tamaño en disco de 60,9 GB y un pico de memoria de 62,5 GB a 16K de contexto. Su licencia Apache 2.0 permite uso comercial, aunque la naturaleza "uncensored" del edit introduce consideraciones importantes de seguridad y cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de visión y cabeza MTP |
| Parametros totales | 35B (según model card; recuento no verificado) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 8-bit uniforme (8,5 bits por peso); el autor publica también builds de 4-bit, 6-bit y bf16 |
| Idiomas soportados | no disponible (la model card no lista idiomas; las pruebas de sanity incluyen turco y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, que emplea cuatro flujos residuales combinados mediante módulos "hyper-connection mixers". La compilación MLX conserva la torre de visión del modelo original y añade la cabeza de predicción multi-token (MTP) de Qwen (una capa MoE, 31 tensores, subida el 2026-12-07), almacenada en el layout de runtime de oMLX. La rama fijada de ml-lm lee ese layout pero ignora la cabeza MTP.

La receta de cuantización es destacable: el autor documenta que una cuantización uniforme a 4 bits degrada la perplejidad en aproximadamente un tercio, y que el daño se concentra en módulos pequeños, sobre todo los hyper-connection mixers. La receta de 4 bits mantiene esos mixers en bf16, embeddings y lm_head a 8 bits, y group size 32 para el resto; las builds de 6 y 8 bits son uniformes porque ya igualan a bf16. La edición de abliteration se realizó leyendo las direcciones de rechazo del modelo original, buscando la intensidad del edit contra un presupuesto de deriva medido, y verificando el resultado en cada precisión con thinking activado y desactivado. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking (la plantilla de chat razona por defecto y la respuesta comienza tras cerrar la etiqueta think; puede desactivarse con `enable_thinking=False`).
- Comprensión de imágenes (pipeline image-text-to-text) mediante la torre de visión conservada; el autor reporta 4/4 en una prueba sintética con formas geométricas y texto.
- Generación de código, matemáticas, JSON e instrucciones (verificado en las pruebas de sanity con 6/6).
- Capacidades multilingües parciales: las pruebas de sanity incluyen turco y ruso, aunque no hay lista oficial de idiomas.
- Decodificación especulativa mediante cabeza MTP (hasta 199,8 tok/s en M3 Ultra con MTP, frente a 113,4 tok/s sin ella).
- Edición "abliterated/uncensored": el autor reporta 0/100 rechazos en un test de 100 prompts dañinos, frente a ~90/100 del modelo original.
- Soporte de conversación multi-turno con contexto de hasta 1M de tokens.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar el comportamiento de un modelo abliterated frente al original en condiciones controladas, comparando tasas de rechazo y deriva de calidad con la misma arquitectura y cuantización.
- Procesamiento de documentos largos en local: con 1M de tokens de contexto, puede analizar contratos, informes o bases de código extensas sin fragmentación, ejecutándose íntegramente en un Mac Studio con 512 GB de RAM.
- Análisis de imágenes en flujos de trabajo de Apple Silicon: la torre de visión permite describir, clasificar o extraer texto de imágenes dentro de aplicaciones nativas de macOS que usen MLX.
- Generación de código asistida en entornos de desarrollo local: el modelo produce código y JSON verificados en pruebas de sanity, y puede integrarse en herramientas de desarrollo que corran sobre MLX sin depender de la nube.
- Prototipado de agentes conversacionales sin restricciones de contenido: para casos donde las negativas del modelo base interfieren con el flujo (por ejemplo, generación creativa de ficción con temas sensibles), el edit elimina los rechazos, siempre bajo responsabilidad del operador.
- Evaluación de cuantizaciones y recetas MLX: el autor publica scripts de conversión y resultados de perplejidad por precisión, lo que convierte esta build en una referencia práctica para medir el impacto de la cuantización en arquitecturas MoE con hyper-connection mixers.
- Despliegue de bajo coste energético en hardware de escritorio: el rendimiento de 52,2 tok/s en decodificación y 2.596,5 tok/s en prefill a 16K con 62,5 GB de pico de memoria lo hace viable en un único equipo de escritorio de gama alta.

## Benchmarks y rendimiento

El autor publica mediciones propias en Mac Studio (Apple M3 Ultra, 512 GB, macOS 26.5.2, mlx 0.32.5), no benchmarks estándar como MMLU o HumanEval. La perplejidad se midió sobre 64 muestras fijas × 512 tokens; la decodificación es generación greedy de 128 tokens.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Pico mem. | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

El autor advierte de que son ejecuciones únicas en una sola máquina y deben tomarse como guía, no como suite de benchmark. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 62,5 GB de pico a 16K de contexto para la build de 8 bits; 60,9 GB en disco. La build de 4 bits reduce el pico a 39,2 GB.
- GPU recomendadas: Apple Silicon de gama alta; el autor midió en un M3 Ultra con 512 GB. No hay datos para GPUs NVIDIA (A100, H100, RTX 4090), ya que el formato es MLX y no se menciona conversión a otros runtimes.
- En consumer GPU: no aplica directamente; el modelo está empaquetado para Apple Silicon. En Mac con memoria unificada, la build de 4 bits (39,2 GB de pico) es la más viable para equipos de 64 GB, mientras que la de 8 bits requiere al menos 64 GB y margen para el contexto.
- Opciones de despliegue: mlx-lm (requiere la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141 hasta que se fusione; instalación con `pip install "git+https://github.com/jundot/mlx-lm@9e1accb772d078c8702a5173b0ba4dfc3d50d030" tiktoken xgrammar`), oMLX (layout de runtime usado por la cabeza MTP), y `mlx_lm.generate` como CLI. El tokenizer es remote code, por lo que hay que pasar `trust_remote_code`.
- Latencia y throughput: decodificación de 52,2 tok/s (47,6 tok/s a 16K) y prefill de 2.596,5 tok/s a 16K en M3 Ultra para la build de 8 bits; con MTP la decodificación sube a 199,8 tok/s según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | Hugging Face (MLX, 36,6 GB) |
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16 | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | Hugging Face (MLX, 112,0 GB) |

La comparativa más directa es con el modelo base y con las otras precisiones del mismo edit. Frente al base, la diferencia principal es la eliminación de rechazos (0/100 frente a ~90/100) y la disponibilidad de builds MLX optimizadas. Frente a las otras precisiones del edit, la de 8 bits iguala la perplejidad de 6 bits (9,042) y supera ligeramente a bf16 (9,069), a costa de más memoria (62,5 GB frente a 48,7 GB de la de 6 bits). No se dispone de comparación con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La edición "uncensored/abliterated" elimina los mecanismos de rechazo: el modelo puede generar contenido dañino o inapropiado, lo que exige controles adicionales en producción y responsabilidad plena del operador.
- Riesgo de alucinación no cuantificado en la información disponible; el modo thinking por defecto puede consumir el presupuesto de tokens en razonamiento y devolver solo la cadena de pensamiento si `max_tokens` es pequeño.
- El soporte de `qwen4_moe` no está en la versión publicada de mlx-lm (0.32.2): requiere una rama de un PR abierto, lo que implica riesgo de cambios de API y mantenimiento.
- El tokenizer es remote code (`trust_remote_code`), con el riesgo de seguridad que ello conlleva.
- La cabeza MTP está almacenada en el layout de oMLX; la rama fijada de mlx-lm la ignora, por lo que la decodificación especulativa solo está disponible en oMLX.
- Modelo restringido a Apple Silicon (formato MLX); no hay pesos GGUF ni safetensors estándar para vLLM, TGI o llama.cpp en la información disponible.
- El recuento de parámetros no está verificado por la plataforma y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se dispone de lista oficial de idiomas soportados ni de evaluaciones de sesgo.
- Las mediciones de rendimiento son ejecuciones únicas en una máquina concreta (M3 Ultra, 512 GB) y no constituyen una suite de benchmark reproducible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Build de 6 bits: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- PR de soporte `qwen4_moe` en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio de scripts y resultados: https://github.com/devrim-1283/donelabs-mlx-builds
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
