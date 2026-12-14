# donedynamics/Qwen4-35B-A3B-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-VL-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token y una ventana de contexto de 1.048.576 tokens. Lo publica el usuario donedynamics en Hugging Face, y está pensado específicamente para ejecutarse en Apple Silicon mediante la librería MLX, con soporte de visión (torre visual incluida) y cabecera de predicción multi-token (MTP) para decodificación especulativa.

El modelo base pertenece a la familia Qwen4 del equipo Qwen de Alibaba y combina atención lineal y atención dispersa (sparse attention) en una arquitectura híbrida. La relevancia de esta conversión concreta es doble: por un lado, permite ejecutar un modelo de 35B con contexto de un millón de tokens en hardware Apple; por otro, documenta que una cuantización uniforme a 4 bits degrada severamente la perplejidad de esta arquitectura, por lo que la versión de 6 bits se presenta como el punto de equilibrio entre tamaño en disco (46,1 GB) y fidelidad respecto a bf16 (perplejidad 8,923 frente a 8,913).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal y atención dispersa, más torre de visión y cabecera de predicción multi-token (MTP) |
| Parametros totales | 35.000 millones (según el nombre del modelo y la model card) |
| Parametros activos | 3.000 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 6 bits (6,5 bits por peso en esta build); la familia incluye builds de 4, 6, 8 bits y bf16 |
| Idiomas soportados | No disponible (la model card menciona pruebas de sanidad en turco y ruso, pero no declara la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería mlx) |
| Tamano en disco | 46,1 GB |
| Memoria pico | 48,7 GB a 16K de contexto |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos por token, lo que reduce el coste computacional de inferencia a un nivel comparable a un modelo denso de 3B manteniendo la capacidad de representación de un modelo de 35B. La arquitectura es híbrida: combina capas de atención lineal con capas de atención dispersa, lo que permite sostener una ventana de contexto de 1.048.576 tokens sin el coste cuadrático de la atención completa. Incluye además una torre de visión que se mantiene en bf16 en esta build, y una cabecera de predicción multi-token (MTP) de una capa MoE con 31 tensores, procedente de la subida de Qwen del 7 de diciembre de 2026.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Sí describe la receta de cuantización, que es el elemento técnico más destacable de esta publicación: una cuantización uniforme a 4 bits con grupo 64 (la que aplica `mlx_lm.convert -q`) eleva la perplejidad de 8,913 (bf16) a 11,945 sobre 64 muestras fijas de 512 tokens. La causa principal está en los mezcladores de hiperconexión (hyper-connection mixers) que combinan los cuatro flujos residuales del modelo: son módulos pequeños que apenas ahorran espacio al cuantizarse pero concentran gran parte del daño. Mantenerlos en bf16 baja la perplejidad a 9,361; poner embeddings y `lm_head` a 8 bits la baja a 9,201; y usar grupo 32 en el resto la deja en 8,926 (build de 4 bits publicada, 33 GB). Las builds de 6 y 8 bits son uniformes porque ya igualan a bf16 (8,923 y 8,920 respectivamente).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento con modo "thinking" activado por defecto en la plantilla de chat; se desactiva con `enable_thinking=False`. La model card menciona etiquetas think que delimitan el bloque de razonamiento.
- Comprensión de imágenes (pipeline image-text-to-text): la build conserva la torre de visión en bf16. En la prueba de sanidad visual con una imagen sintética de 640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026", obtuvo 4/4 aciertos.
- Capacidades multilingües parcialmente verificadas: las pruebas de sanidad incluyen prompts en turco y ruso, aunque no se publica la lista oficial de idiomas.
- Decodificación especulativa mediante cabecera MTP: la cabecera propone varios tokens y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios.
- Generación de código, JSON y seguimiento de instrucciones, verificados por coincidencia de subcadenas en las pruebas de sanidad (6/6 en todas las builds).
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Análisis de documentos largos en local: con 1.048.576 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código extensas en una sola pasada sin técnicas de troceado, algo viable en un Mac Studio con 512 GB de memoria unificada.
- Asistente multimodal de escritorio: al conservar la torre de visión, permite consultas sobre capturas de pantalla, fotografías o diagramas desde una aplicación local en Apple Silicon, sin enviar datos a la nube.
- Generación y revisión de código en un flujo de desarrollo local: las pruebas de sanidad confirman generación de código y JSON correctos; con 127 tok/s de decodificación (196,8 tok/s con MTP en M3 Ultra) es utilizable de forma interactiva.
- Procesamiento por lotes de documentación técnica: el prefill de aproximadamente 2.537 tok/s a 16K de contexto permite ingerir prompts largos con rapidez, adecuado para resumir o extraer información de muchos documentos.
- Investigación sobre cuantización de MoE: la model card documenta la receta completa (mezcladores de hiperconexión en bf16, embeddings y `lm_head` a 8 bits, grupo 32) y publica el script `convert_qwen4.py`, lo que la convierte en referencia reproducible para estudiar el impacto de la cuantización en arquitecturas MoE.
- Evaluación de decodificación especulativa con MTP: la build incluye la cabecera MTP en el layout de runtime de oMLX, útil para medir la ganancia de throughput (de 127 a 196,8 tok/s en el caso medido) en hardware Apple.
- Despliegue de un asistente multilingüe en entornos sin GPU dedicada: al ejecutarse en MLX sobre Apple Silicon, cubre escenarios donde no hay acceso a GPUs NVIDIA pero sí a un Mac con memoria unificada amplia.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí publica mediciones de perplejidad, velocidad y pruebas de sanidad en un Mac Studio con Apple M3 Ultra, 512 GB de RAM, macOS 26.5.2 y `mlx` 0.32.5. La decodificación es generación greedy de 128 tokens; la perplejidad se mide sobre 64 muestras fijas de 512 tokens con la misma semilla. El bf16 de esta familia es 8,913 ± 0,151, por lo que diferencias inferiores a un error estándar son ruido.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,92 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

La model card indica además 127,0 tok/s de decodificación y 196,8 tok/s con MTP en M3 Ultra con oMLX, prompt de 4K y modo thinking desactivado. Estas cifras son mediciones únicas en una sola máquina y deben tomarse como orientativas, no como una suite de benchmarks.

## Requisitos de hardware

- Memoria: 48,7 GB de pico a 16K de contexto según la medición del autor; el tamaño en disco es de 46,1 GB. En la práctica requiere un Mac con memoria unificada de al menos 64 GB para dejar margen al sistema y al contexto.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el autor midió en un Mac Studio con M3 Ultra y 512 GB. No se proporcionan datos para GPUs NVIDIA (A100, H100, RTX 4090) porque el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: no en GPUs de consumo convencionales de 24 GB; sí en Macs de gama alta con 64 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (versión publicada 0.32.2 no reconoce la arquitectura `qwen4_moe`; se necesita la rama `qwen4-moe-vision` del PR ml-explore/mlx-lm#2141, fijada al commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030) y oMLX para aprovechar la cabecera MTP. Es necesario `trust_remote_code` porque el tokenizador es código remoto.
- Latencia y throughput: 53,3 tok/s de decodificación y 2.537 tok/s de prefill a 16K en la medición del autor; 127,0 tok/s (196,8 tok/s con MTP) en oMLX con prompt de 4K y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (64×512) | Tamano en disco | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-6bit (esta build) | 35B totales / 3B activos | 1.048.576 | 8,923 | 46,1 GB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-VL-MLX-4bit | 35B totales / 3B activos | 1.048.576 | 8,926 | 36,6 GB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-VL-MLX-8bit | 35B totales / 3B activos | 1.048.576 | 8,92 | 59,9 GB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B-VL-MLX-bf16 | 35B totales / 3B activos | 1.048.576 | 8,913 | 112,0 GB | Apache 2.0 | Apple Silicon (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | no disponible | no disponible | Apache 2.0 | Multiplataforma |

No se dispone de datos de rendimiento de modelos de otras familias en la información proporcionada, por lo que la comparativa se limita a las builds de la misma familia publicadas por el mismo autor.

## Limitaciones y advertencias

- La versión publicada de `mlx-lm` (0.32.2) no reconoce la arquitectura `qwen4_moe`; es obligatorio instalar la rama del PR ml-explore/mlx-lm#2141 fijada al commit indicado. Sin ello el modelo no carga.
- El tokenizador requiere `trust_remote_code`, lo que implica ejecutar código remoto del repositorio.
- La plantilla de chat razona por defecto y la respuesta solo comienza tras cerrar el bloque de razonamiento; con `max_tokens` pequeño se puede obtener únicamente razonamiento y ninguna respuesta. Se recomienda `enable_thinking=False` para respuestas directas.
- La cabecera MTP está almacenada en el layout de runtime de oMLX; la rama fijada de `mlx-lm` la ignora, por lo que la decodificación especulativa solo se aprovecha en oMLX.
- La cuantización uniforme a 4 bits degrada la perplejidad aproximadamente un tercio en esta arquitectura; si se necesita 4 bits, debe usarse la receta publicada (mezcladores de hiperconexión en bf16, embeddings y `lm_head` a 8 bits, grupo 32) y no `mlx_lm.convert -q`.
- En la primera build VL de 4 bits la torre de visión estaba cuantizada y confundía formas; la build de 6 bits la mantiene en bf16.
- Las mediciones de velocidad y perplejidad provienen de una única máquina (M3 Ultra, 512 GB) y de ejecuciones únicas; no constituyen una suite de benchmarks reproducible en otras configuraciones.
- No se publica la lista de idiomas soportados ni datos de sesgos o tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el código remoto del tokenizador deben verificarse por separado antes de desplegar en producción.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria; las cifras de memoria deben tomarse de las mediciones publicadas (48,7 GB de pico a 16K).

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- PR de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Script de conversión: https://github.com/devrim-1283/donelabs-mlx-builds/blob/master/scripts/convert_qwen4.py
- Scripts de evaluación: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/scripts
- Resultados sin procesar: https://github.com/devrim-1283/donelabs-mlx-builds/tree/master/results
