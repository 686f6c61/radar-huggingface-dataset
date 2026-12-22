# kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF es una cuantización en formato GGUF del modelo denso de 27.000 millones de parámetros Qwen3.8-27B, en su variante fusionada y sin censura de DavidAU (Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU). La publica el usuario kingjones777 y está calibrada con una matriz de importancia (imatrix) para el formato ROCmFP4, pensado específicamente para GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI Max+ 395).

El modelo conserva la torre de visión completa de Qwen3.5-VL (encoder deepstack de 27 capas, en un archivo `mmproj` BF16 aparte) y una cabeza de borrador MTP (multi-token prediction) para decodificación especulativa, lo que eleva la generación de aproximadamente 13 tok/s en decodificación simple a 27-33 tok/s en código, razonamiento y JSON. Es relevante porque demuestra que un modelo denso de 27B con visión y decodificación especulativa puede ejecutarse íntegramente en una APU AMD con memoria unificada, aunque requiere un fork específico de `llama.cpp` (ROCmFPX) para cargar los tipos de tensor ROCmFP4.

Advertencia importante: se trata de un artefacto de investigación sin censura, derivado de un merge que elimina los comportamientos de rechazo, y su licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso `qwen3_5` con capas de atención y capas de atención lineal (linear-attention), más torre de visión Qwen3.5-VL (encoder deepstack de 27 capas) y cabeza MTP para decodificación especulativa |
| Parametros totales | 27B (según el nombre del modelo; el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (valor usado en la configuración de ejecución del autor); también probado con 32.768 |
| Tipos de cuantizacion | ROCmFP4 (Q4_0-ROCmFP4-FAST-imatrix); archivo `mmproj` en BF16; cabezas de borrador MTP en Q4 de 1,68 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere soporte de tipos de tensor ROCmFP4 en el runtime) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B de la familia `qwen3_5`, que combina capas de atención estándar con capas de atención lineal, una arquitectura híbrida orientada a reducir el coste de contexto largo. Sobre ese base, DavidAU aplicó un merge ("TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU") que, según la model card, elimina el comportamiento de rechazo del modelo original. Esta ficha es una cuantización posterior con matriz de importancia (imatrix) del merge, no un modelo entrenado desde cero.

La innovación técnica destacable de esta distribución es doble. Por un lado, el formato ROCmFP4 está optimizado para el ancho de banda de memoria de Strix Halo (gfx1151) y requiere el fork ROCmFPX de `llama.cpp`, que ya soporta de serie la arquitectura `qwen3_5`, su torre de visión y su cabeza MTP sin parches adicionales. Por otro, la decodificación especulativa con MTP permite que la cabeza de borrador proponga hasta 4 tokens que el modelo principal verifica en una sola pasada; en la medición más reciente se aceptaron 898 de 1.183 tokens propuestos, lo que explica la mejora de rendimiento en generación.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto, razonamiento y código, con modo de pensamiento opcional mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): la torre de visión Qwen3.5-VL está incluida y verificada (una imagen roja de prueba devolvió "Red", con unos 1.024 tokens de imagen sobre 1.094 de prompt).
- Soporte de tool calling / function calling: la model card reporta 7/8 en llamadas requeridas y 7/8 en automáticas.
- Decodificación especulativa mediante cabeza MTP, con dos borradores Q4 de 1,68 GB incluidos.
- Caché de prompt funcional: en el segundo turno se reutilizaron 6.961 de 6.985 tokens.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modelo sin censura: no aplica rechazo por defecto, lo que amplía el rango de respuestas pero traslada la responsabilidad al operador.

## Casos de uso

- Asistente de código local en una APU AMD: con 39,5-43,0 tok/s en generación de código y decodificación especulativa MTP, el modelo es viable para autocompletado y generación de funciones en un equipo de escritorio con Ryzen AI Max+ 395, sin GPU dedicada.
- Análisis de imágenes con preguntas en lenguaje natural: la torre de visión permite describir capturas, diagramas o documentos escaneados; el contexto de 131.072 tokens admite varias imágenes o documentos largos en una misma conversación.
- Agentes con tool calling: los resultados de 7/8 en llamadas requeridas y automáticas lo hacen apto para flujos de agente con herramientas externas, aunque conviene validar el esquema de llamadas en producción.
- Generación estructurada (JSON): el rendimiento medido en la carga de trabajo JSON con MTP (27-33 tok/s) lo hace adecuado para extracción de datos y respuestas con esquema fijo.
- Razonamiento multi-paso con modo thinking: activable por petición, útil para depuración de código o análisis de problemas matemáticos donde se quiere ver la cadena de razonamiento.
- Procesamiento por lotes en local con caché de prompt: la reutilización de 6.961 de 6.985 tokens en el segundo turno reduce coste en conversaciones multi-turno o en pipelines que comparten un prefijo largo (por ejemplo, un system prompt extenso).
- Investigación sobre cuantización FP4 en ROCm: el repositorio sirve como referencia reproducible de calibración imatrix y de rendimiento de ROCmFP4 en gfx1151.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay mediciones de rendimiento de inferencia del autor:

| Metrica | Valor |
|---|---|
| Carga del modelo | 3 s |
| Prompt processing (p1k) | 588,5 tok/s |
| Prompt processing (p8k) | 596,9 tok/s |
| Generacion (p1k) | 28,99 tok/s |
| Generacion (p8k) | 48,31 tok/s |
| Generacion de codigo | 39,5 tok/s (media de 1 prompt); 43,0 tok/s en release 0.22.8 (6 prompts, rango 39,7-46,2) |
| Decodificacion simple (sin MTP) | ~13 tok/s |
| Tool calls (requeridas / automaticas) | 7/8 / 7/8 |
| Cache de prompt, turno 2 | 6.961 / 6.985 tokens |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Tokens borrador aceptados | 898 de 1.183 |
| Prompt processing, release 0.22.8 | 657,2 tok/s (1.566 tokens), 639,4 (13.384), 588,1 (26.821) |
| Generacion tras esos prompts | 28,7 / 23,0 / 25,7 tok/s |

Todas las mediciones son en Ryzen AI Max+ 395 con 128 GB, ROCm 7.2.4, descarga completa en GPU, una petición a la vez, greedy, `cache_prompt:false`, 256 tokens, primera ejecución descartada y mediana de 3.

## Requisitos de hardware

- VRAM/memoria: el modelo denso de 27B ocupa aproximadamente 15 GB de pesos en ROCmFP4; el repositorio completo pesa 19,2 GB (incluye `mmproj` BF16 y dos cabezas de borrador Q4 de 1,68 GB cada una). Con contexto de 131.072 tokens hay que sumar la caché KV.
- GPU objetivo: Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada, donde se han medido los datos anteriores.
- Otras AMD: hay una compilación de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para esos chips. Si la GPU tiene menos memoria que el modelo, algunas capas pueden quedar en memoria del sistema a menor velocidad.
- GPU NVIDIA: no disponible; el formato ROCmFP4 y el fork ROCmFPX están orientados a AMD.
- Despliegue: Super Roc (`superroc serve`), Lemonade (`lemonade pull` / `lemonade chat` con `llamacpp.rocm_bin` apuntando a la build de Super Roc) y el fork ROCmFPX de `llama.cpp` compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`. El `llama.cpp` estándar no carga estos archivos.
- Latencia y throughput: ver la tabla de benchmarks; la decodificación simple está limitada por el ancho de banda de memoria (~13 tok/s) y MTP es la palanca que lleva la generación a 27-33 tok/s en código, razonamiento y JSON.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen3.8-27B TURBO-Fable-Heretic ROCmFP4) | 27B denso | 131.072 | Si (Qwen3.5-VL) | Apache 2.0 | Solo AMD ROCmFP4, runtime ROCmFPX/Super Roc |
| Qwen3.8-27B (base) | 27B denso | No disponible | No disponible | No disponible | Mismo rendimiento en decodificación simple (~13,0-13,2 tok/s en el mismo harness) |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU | 27B | No disponible | No disponible | No disponible | Modelo base del merge sin cuantizar; sin calibración imatrix ni formato ROCmFP4 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: el merge de DavidAU elimina el comportamiento de rechazo. Puede producir contenido sensible o inapropiado; el operador asume la responsabilidad del uso y de la salida.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como en cualquier modelo de 27B sin datos de benchmarks, conviene verificar respuestas factuales.
- Compatibilidad restringida: el `llama.cpp` estándar no carga los archivos; se necesita ROCmFPX o Super Roc. No hay soporte declarado para NVIDIA ni para CUDA.
- Rendimiento dependiente del hardware: las cifras de tok/s son exclusivas de Strix Halo con 128 GB; en GPUs con menos memoria el rendimiento cae al volcar capas a memoria del sistema.
- Idiomas: no se declaran idiomas soportados, por lo que el rendimiento multilingüe no está garantizado.
- Cuantización FP4: la pérdida de calidad frente al modelo base sin cuantizar no está medida en la información disponible.
- Estado de investigación: la propia model card lo califica como artefacto de investigación, no como modelo listo para producción sin validación previa.
- Licencia: Apache 2.0 en esta distribución, pero el modelo base y el merge tienen licencias no disponibles en la información proporcionada; conviene verificar antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-Heretic-ROCmFP4-FAST-imatrix-GGUF
- Modelo base (merge): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork ROCmFPX (kingjones30): https://github.com/kingjones30/ROCmFPX
- ROCmFPX original (charlie12345): https://github.com/charlie12345/ROCmFPX
- Super Roc (motor de inferencia): https://github.com/kingjones30/superroc
- Ficha del modelo en Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/models/qwen3.8-27b-fable-heretic/README.md
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
