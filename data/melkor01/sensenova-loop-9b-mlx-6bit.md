# Melkor01/SenseNova-Loop-9B-MLX-6bit

## Resumen
SenseNova-Loop-9B-MLX-6bit es una conversión comunitaria a 6 bits en formato MLX del modelo multimodal SenseNova-Loop-9B, publicado originalmente por SenseTime (bajo el identificador `sensenova/SenseNova-Loop-9B`). El trabajo lo firma el usuario Melkor01 y su objetivo es permitir la ejecución nativa del modelo en Macs con Apple Silicon mediante la librería `mlx-lm`, sin depender de CUDA ni de infraestructura en la nube. El modelo original combina un backbone de lenguaje de aproximadamente 9B parámetros con una torre de visión y una cabeza de predicción multi-token (MTP), lo que lo sitúa en la categoría de modelos multimodales image-text-to-text.

La arquitectura es un transformer "looped" multimodal: almacena 32 capas pero las recircula hasta 56 pasadas efectivas, lo que incrementa el cómputo de inferencia hasta un equivalente de ~14,6B parámetros manteniendo el peso en disco de un modelo de 9B. Incorpora atención híbrida en proporción 3:1 (atención lineal combinada con atención completa) y enrutamiento mHC de dos flujos. La ventana de contexto anunciada llega hasta 512K tokens.

La relevancia de esta ficha radica en que es una de las pocas conversiones MLX que preservan todos los componentes del modelo original: backbone de lenguaje cuantizado a 6 bits (6,510 bpw), torre de visión en bfloat16 y cabeza MTP en bfloat16 para decodificación especulativa. El repositorio ocupa 8,7 GB y está pensado para equipos con 16 GB de memoria unificada como mínimo, y 24 GB o más para visión y contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal "looped" (32 capas almacenadas, 56 pasadas efectivas), atención híbrida 3:1, enrutamiento mHC de dos flujos |
| Parametros totales | 8.956.947.840 (~9B); cómputo de inferencia equivalente a ~14,6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512K tokens |
| Tipos de cuantizacion | MLX affine de 6 bits (6,510 bpw) en el backbone; routers mHC en float32; visión y MTP en bfloat16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX): backbone cuantizado, `vision.safetensors`, `mtp.safetensors`; requiere `custom_code` (`sensenova_loop.py`) |

## Arquitectura y entrenamiento
El modelo base SenseNova-Loop-9B emplea una arquitectura de transformer con recirculación de capas ("looped transformer"): el bloque de 32 capas se reutiliza en varias pasadas hasta completar 56 pasos efectivos, de modo que el coste computacional en inferencia es mayor que el número de parámetros almacenados sugeriría. La atención es híbrida en proporción 3:1, combinando capas de atención lineal con capas de atención completa para reducir el coste del contexto largo. El enrutamiento mHC de dos flujos gestiona la información entre pasadas del bucle, y en esta conversión MLX sus 96 tensores se mantienen en float32 para preservar la estabilidad del proceso iterativo.

La conversión cuantiza únicamente el backbone de lenguaje a 6 bits (6,510 bpw) y deja intactos los pesos de normalización, la torre de visión (333 tensores, 869,8 MB en bfloat16) y la cabeza MTP (15 tensores, 464,0 MB en bfloat16). No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original. La innovación destacable es la inclusión de la cabeza MTP para decodificación especulativa y la preservación de la torre de visión en un único repositorio MLX.

## Capacidades
- Generación de texto conversacional en inglés y chino.
- Razonamiento paso a paso mediante modo thinking (activado con `enable_thinking=True` en la plantilla de chat).
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión en bfloat16.
- Decodificación especulativa mediante la cabeza MTP incluida en `mtp.safetensors`.
- Procesamiento de contexto largo: ventana de hasta 512K tokens.
- Ejecución nativa en Apple Silicon a través de `mlx-lm` y servidor local compatible con la API de OpenAI.
- No se documenta en la información disponible soporte explícito de tool calling ni de razonamiento multi-paso con agentes.

## Casos de uso
- Análisis de capturas de pantalla y documentos: con `vision.safetensors` y el script `generate_vision.py`, el modelo puede describir el contenido y la disposición de una imagen, útil para tareas de accesibilidad o extracción de información visual.
- Asistente local en Mac: mediante `mlx_lm.server` se levanta un endpoint compatible con la API de OpenAI en el puerto 8080, lo que permite integrar el modelo en aplicaciones de escritorio sin enviar datos a la nube.
- Resumen de documentos extensos: la ventana de 512K tokens permite procesar informes o transcripciones largas en una sola pasada, con la opción `--kv-bits 8` para mantener plana la memoria de la caché KV en equipos de 16-24 GB.
- Generación de texto bilingüe inglés-chino: adecuado para traducción o redacción asistida en entornos donde solo se manejan esos dos idiomas.
- Prototipado e investigación en transformers con recirculación de capas: el repositorio incluye `sensenova_loop.py` auditable, lo que facilita experimentar con la arquitectura looped sin infraestructura CUDA.
- Decodificación acelerada en local: el uso de la cabeza MTP permite decodificación especulativa en Apple Silicon, reduciendo la latencia en generaciones largas frente a la decodificación autoregresiva estándar.
- Razonamiento con modo thinking: para tareas que requieren cadenas de razonamiento explícitas, activando `enable_thinking=True` en la plantilla de chat.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Memoria unificada recomendada: 16 GB para texto y contexto corto; 24 GB o más para visión, contexto largo o aplicaciones en paralelo.
- Tamaño total en disco: 8,11 GB (6,79 GB de lenguaje + 869,8 MB de visión + 464,0 MB de MTP); el repositorio completo ocupa 8,7 GB.
- GPU: exclusivamente Apple Silicon (M1 a M5); no hay soporte CUDA documentado para esta conversión MLX.
- No cabe en GPUs de consumo tipo RTX 4090 mediante esta conversión, ya que el formato es MLX y está orientado a memoria unificada de Apple.
- Despliegue: `mlx-lm >= 0.32` (CLI, Python y servidor OpenAI-compatible); visión y MTP requieren el runtime complementario `internet-projects/sensenova-loop-mlx`.
- Requisitos de software: Python 3.11+, `pillow`, `huggingface_hub[hf_xet]` y `--trust-remote-code` por el código personalizado `sensenova_loop`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones que lo cuantifiquen.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Requiere `--trust-remote-code`: el modelo carga código personalizado (`sensenova_loop.py`) que debe auditarse antes de ejecutarlo en producción.
- La versión estándar de `mlx-lm` ignora los archivos sidecar; para visión y MTP es imprescindible el runtime externo `sensenova-loop-mlx`.
- El backbone está cuantizado a 6 bits, lo que puede degradar la calidad frente al modelo original en bfloat16; no se documentan métricas de esa pérdida.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `sensenova/SenseNova-Loop-9B`.
- El contexto de 512K tokens en equipos de 16 GB exige gestión cuidadosa de la caché KV (por ejemplo, `--kv-bits 8`).
- Conversión comunitaria (Melkor01), no oficial de SenseTime; el soporte y las actualizaciones dependen del autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Melkor01/SenseNova-Loop-9B-MLX-6bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Runtime complementario para visión y MTP: https://github.com/internet-projects/sensenova-loop-mlx
- README en chino: https://huggingface.co/Melkor01/SenseNova-Loop-9B-MLX-6bit/blob/main/README_CN.md
- Código de arquitectura personalizada: https://huggingface.co/Melkor01/SenseNova-Loop-9B-MLX-6bit/blob/main/sensenova_loop.py
