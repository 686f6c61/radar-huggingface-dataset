# mjsxi/Qwen4-35B-A3B-MLX-Serve-8bit-Abliterated

## Resumen

Qwen4-35B-A3B-MLX-Serve-8bit-Abliterated es una conversión comunitaria del modelo Qwen4-35B-A3B (arquitectura `qwen4_moe`) realizada por el usuario mjsxi, empaquetada específicamente para el runtime MLX-Serve sobre Apple Silicon. El checkpoint deriva de la variante "abliterated" de orcarouter, que a su vez parte del modelo original de Qwen, y se distribuye con pesos cuantizados en 8 bits (afín, grupo 64) más una cabeza nativa de predicción multi-token (MTP) separada y pesos de visión en BF16.

El paquete pesa 60,82 GB repartidos en 13 ficheros safetensors (12 shards principales más `model-mtp.safetensors`) e incluye 2.674 tensores indexados, de los cuales 70 son de la cabeza MTP y 333 de visión. La arquitectura MoE tiene 40 capas de decodificador, 256 expertos enrutados por capa y 8 expertos activos por token. El autor reporta una ventana de contexto máxima probada de 262.144 tokens.

Su relevancia radica en que permite ejecutar localmente un modelo MoE de gran tamaño con visión y tool calling en equipos Apple Silicon de memoria unificada alta (probado en un M5 Max con 128 GB), usando decodificación especulativa nativa vía MTP. La modificación "abliterated" del checkpoint fuente reduce el comportamiento de rechazo, lo que implica riesgos adicionales de seguridad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_moe` (transformer Mixture-of-Experts), 40 capas de decodificador |
| Parametros totales | No disponible de forma verificada (el nombre indica 35B; el recuento de parámetros del repo está sin verificar) |
| Parametros activos | No disponible de forma verificada (el nombre indica A3B, ~3B activos) |
| Longitud de contexto | 262.144 tokens (ventana máxima probada por el autor) |
| Tipos de cuantizacion | Afín estándar 8 bits en pesos elegibles, grupo de proyección 64; embeddings N-gram en 8 bits grupo 64; pesos de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (13 ficheros: 12 shards principales + `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `qwen4_moe`: un transformer con 40 capas de decodificador y capas MoE con 256 expertos enrutados por capa, de los que se seleccionan 8 por token. Incluye embeddings N-gram (almacenados en 8 bits dentro de los shards principales), una torre de visión con 333 tensores en BF16 y una cabeza nativa de predicción multi-token (MTP) con 70 tensores, empaquetada en un fichero safetensors independiente para habilitar decodificación especulativa.

La conversión se realizó desde el checkpoint BF16 de orcarouter con la herramienta `jundot/mlx-lm` (revisión `9e1accb77`), aplicando cuantización afín de 8 bits con grupo 64 a los pesos elegibles y convirtiendo la cabeza MTP por separado con el layout de tensores de MLX-Serve. El tokenizador de compatibilidad se empaquetó en la raíz del modelo. No se aplicó entrenamiento adicional ni edición de rechazos durante la conversión: se preserva el comportamiento del checkpoint "abliterated" fuente en la medida en que la cuantización lo permite. No hay información disponible sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de pensamiento opcional (etiquetas think; parámetro `enable_thinking` en la API).
- Generación de código y depuración (validado en tareas de código, debug, matemáticas y flujos de herramientas).
- Entrada de imágenes (pipeline `image-text-to-text`): soporta prompts con texto e imagen; la validación del autor cubre una imagen de color sólido, sin medir calidad de razonamiento visual.
- Tool calling estructurado: salidas de llamadas a herramientas en formato estructurado.
- Flujos agénticos multi-paso: el autor valida un flujo de herramienta con búsqueda de registro y lectura de estado simulado.
- Decodificación especulativa nativa mediante cabeza MTP (modos adaptativo 1–8 y fijo 1).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de programación local en Apple Silicon: el modelo puede generar y depurar código con tool calling, integrándose en un flujo de edición asistida sobre un Mac con memoria unificada alta; la ventana de 262.144 tokens permite incluir repositorios o ficheros extensos en el contexto.
- Automatización de flujos agénticos con herramientas: la cabeza MTP y el soporte de tool calling estructurado permiten cadenas de varios pasos (buscar registro, consultar estado, actuar) con menor latencia de decodificación gracias a la decodificación especulativa.
- Análisis de capturas y documentos con imagen: el pipeline image-text-to-text admite prompts que combinan texto e imagen, útil para extraer información de capturas de pantalla o diagramas en un entorno local sin enviar datos a la nube.
- Experimentación en investigación sobre modelos "abliterated": permite estudiar el efecto de la reducción de rechazos y comparar comportamiento frente al checkpoint BF16 fuente en tareas de razonamiento y código.
- Evaluación de decodificación especulativa MTP: el paquete incluye la cabeza MTP separada y el autor publica comparativas MTP activado/desactivado, lo que lo hace adecuado para medir throughput y tasa de aceptación de borradores en MLX-Serve.
- Prototipado de asistentes conversacionales con contexto largo: con 262.144 tokens de ventana probada y caché de prefijo, se pueden mantener conversaciones o sesiones de análisis sobre corpus extensos en local.
- Generación de código en pipelines internos con revisión humana: el autor recomienda revisar el código y los argumentos de herramientas antes de ejecutarlos y restringir permisos, por lo que encaja en flujos con aprobación obligatoria.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un M5 Max con 128 GB de memoria unificada y MLX-Serve 26.12.3 (cuatro tareas, tres repeticiones tras calentamiento, thinking activado, temperatura 0, contexto de 8.192 tokens, KV sin cuantizar, sin caché de prefijo ni prompt lookup decoding):

| MTP | Prefill tok/s | Decode tok/s | TTFT ms | Peak RSS GiB | Aceptados / borradores |
|---|---|---|---|---|---|
| Desactivado | 835,1 | 117,7 | 76 | 54,01 | — |
| Adaptativo 1–8 | 835,0 | 180,4 | 72 | 54,85 | 1.193 / 1.715 (69,6 %) |
| Fijo 1 | 828,6 | 152,9 | 73 | 54,84 | 833 / 958 (87,0 %) |

Comprobaciones funcionales (3 repeticiones por tarea; código, debug, matemáticas y flujo de herramienta):

| MTP | Código | Debug | Matemáticas | Flujo de herramienta | Coincidencias visibles | Coincidencias completas |
|---|---|---|---|---|---|---|
| Desactivado | 3/3 | 3/3 | 3/3 | 3/3 | 12/12 | 12/12 |
| Adaptativo 1–8 | 3/3 | 3/3 | 3/3 | 3/3 | 11/12 | 6/12 |
| Fijo 1 | 3/3 | 3/3 | 3/3 | 3/3 | 12/12 | 6/12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones de rendimiento y acuerdo greedy en una sola máquina, no benchmarks de calidad del modelo.

## Requisitos de hardware

- Memoria: el payload de pesos es de 60,82 GB; el pico de RSS medido en inferencia con contexto de 8.192 tokens fue de ~54–55 GiB (excluye parte de la memoria unificada). Con contextos mayores, caché de prefijo o KV cuantizado, el consumo aumenta.
- Plataforma: exclusivamente Apple Silicon con memoria unificada; probado en M5 Max de 128 GB.
- GPU recomendadas: no aplica a CUDA; requiere equipos Apple Silicon con memoria unificada suficiente (el autor probó 128 GB). No se confirma compatibilidad con otras configuraciones de memoria.
- Cabe en GPU de consumo: no en el sentido CUDA habitual; en Apple Silicon, solo en configuraciones de memoria unificada alta.
- Despliegue: MLX-Serve (servidor HTTP compatible con la API de `/v1/chat/completions`), con opciones `--mtp` y `--no-mtp`, `--ctx-size` y puerto configurable. La compatibilidad con otros runtimes MLX y con Transformers no está verificada.
- Latencia y throughput: prefill ~835 tok/s, decode 117,7 tok/s sin MTP y hasta 180,4 tok/s con MTP adaptativo 1–8; TTFT ~72–76 ms en el entorno medido.

## Comparativa con modelos similares

No se dispone de datos verificados de otros modelos comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Serve-8bit-Abliterated | no verificado (nombre: 35B totales / 3B activos) | 262.144 tokens probados | Apache 2.0 | Hugging Face, MLX-Serve |
| orcarouter/Qwen4-35B-A3B-abliterated (fuente BF16) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El checkpoint fuente está "abliterated": las modificaciones pueden reducir el comportamiento de rechazo, por lo que las salidas pueden ser inexactas, sesgadas o inseguras.
- Riesgo de alucinación y de argumentos de herramienta erróneos: el autor recomienda revisar el código y los argumentos antes de ejecutarlos, restringir permisos de herramientas y exigir aprobación en acciones con consecuencias.
- El comportamiento "abliterated" se preserva solo en la medida en que la cuantización 8 bits lo permite; no se aplicó entrenamiento ni edición adicional.
- La validación de visión se limita a una imagen de color sólido: no mide calidad de razonamiento visual.
- Compatibilidad no verificada con otros runtimes MLX ni con Transformers; los ficheros están orientados al loader específico de MLX-Serve y la cabeza MTP debe mantenerse junto a los 12 shards principales.
- El recuento de parámetros del repositorio está sin verificar; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- Las mediciones de rendimiento son de una sola máquina y dependen de la longitud del prompt y de la carga del sistema; con MTP activado, las coincidencias completas con la decodificación serial caen a 6/12.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias de seguridad del checkpoint "abliterated" siguen aplicando.
- Conversión independiente no afiliada a los desarrolladores originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mjsxi/Qwen4-35B-A3B-MLX-Serve-8bit-Abliterated
- Checkpoint fuente: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Herramienta de conversión: https://github.com/jundot/mlx-lm
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
