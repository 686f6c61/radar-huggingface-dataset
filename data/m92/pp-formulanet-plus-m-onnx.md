# m92/pp-formulanet-plus-m-onnx

## Resumen
`m92/pp-formulanet-plus-m-onnx` es una conversión no oficial a ONNX Runtime del modelo de reconocimiento de fórmulas matemáticas `PaddlePaddle/PP-FormulaNet_plus-M`, desarrollado originalmente por el equipo de PaddleOCR (PaddlePaddle). Resuelve el problema de transcribir recortes de imágenes de fórmulas matemáticas a LaTeX, una tarea clave en el análisis de documentos científicos y técnicos.

La aportación principal de esta conversión es la eliminación total de las dependencias de PaddlePaddle, PaddleOCR y PyTorch, permitiendo ejecutar el modelo en CPU con ONNX Runtime en Python, Rust, C#, Go o Node.js. Según la model card, el export consigue una velocidad 2,59 veces superior en CPU (hasta 4,03 veces en el mejor caso) con una coincidencia exacta del 100 % (23/23) frente al modelo original en recortes reales de fórmulas extraídos de un PDF de arXiv.

El modelo combina un backbone de visión `PPHGNetV2_B6_Formula` con un decoder Transformer de 6 capas de estilo MBart y un vocabulario de 50 000 tokens, con una ventana de decodificación autorregresiva de hasta 2 560 tokens, lo que permite transcribir expresiones matemáticas multilínea y en chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder `PPHGNetV2_B6_Formula` (grayscale 384x384 a 144x2048, proyectado a 512) + decoder Transformer MBart-style de 6 capas (`embed_dim=512`, `num_heads=16`, `head_dim=32`, `ff_dim=2048`, GELU, `vocab_size=50000`) |
| Parametros totales | no disponible (peso upstream `inference.pdiparams` de 617 064 962 bytes; ONNX total de 563,56 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2 560 tokens de decodificación autorregresiva (`max_new_tokens=2560`) |
| Tipos de cuantizacion | FP32 únicamente (sin cuantización ni calibración); ONNX Opset 17 (IR v9) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx` 279,01 MB y `decoder.onnx` 284,55 MB) con librería `onnxruntime` |

## Arquitectura y entrenamiento
El modelo original `PP-FormulaNet_plus-M` es un sistema de reconocimiento de fórmulas de dos componentes: un encoder de visión basado en `PPHGNetV2_B6_Formula` que procesa recortes en escala de grises de 384x384 píxeles y genera una secuencia de 144 tokens de 2048 dimensiones, proyectada a 512 dimensiones, y un decoder Transformer de 6 capas de tipo MBart con atención cruzada precomputada (`cross_k` y `cross_v` para las 6 capas). La decodificación es autorregresiva con búsqueda greedy (`parallel_tokens=1`), con tokens especiales `bos=0 (<s>)`, `pad=1 (<pad>)`, `eos=2 (</s>)` y `unk=3 (<unk>)`, y `pos_offset=2`.

La conversión a ONNX se realiza directamente desde Paddle 3.x PIR a ONNX Opset 17 con fusión Conv+BN, sin cuantización ni calibración, en un entorno Python 3.13.14, PaddlePaddle 3.3.1, ONNX 1.24.0, ONNX Runtime 1.32.0 y NumPy 2.3.5. La innovación técnica del export es la división en dos grafos limpios sin duplicación de pesos: `encoder.onnx` y un único `decoder.onnx` con caché KV que acepta `past_len=0` en el paso 0, evitando duplicar los pesos de embedding y LM-head. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si se aplicó RLHF o DPO en la información proporcionada.

## Capacidades
- Reconocimiento de fórmulas matemáticas de imagen a LaTeX (pipeline `image-to-text`).
- Transcripción de expresiones multilínea y de matemáticas en chino, gracias a la ventana de 2 560 tokens.
- Inferencia en CPU con ONNX Runtime, sin PaddlePaddle, PaddleOCR ni PyTorch.
- Compatibilidad con múltiples lenguajes de programación mediante ONNX Runtime: Python, Rust, C#, Go y Node.js.
- Integración con pipelines de PaddleOCR y PaddleX (el modelo upstream).
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso
- Digitalización de artículos científicos: extraer fórmulas de PDFs de arXiv o revistas y convertirlas a LaTeX para su reutilización en manuscritos o bases de datos, aprovechando la ventana de 2 560 tokens para fórmulas multilínea.
- Construcción de bases de datos de fórmulas: procesar corpus de patentes o libros técnicos y almacenar las fórmulas como LaTeX indexable, usando ONNX Runtime en CPU para reducir costes de infraestructura.
- Integración en editores de documentos: añadir un botón de "reconocer fórmula" en un editor web que llame al modelo vía un servicio ONNX Runtime en Python o Node.js, sin necesidad de instalar PaddlePaddle.
- Pipelines de OCR documental: combinar el modelo con detectores de layout (como `PP-DocLayout-M`) para segmentar y reconocer fórmulas en documentos escaneados, tal como se usó en la verificación de paridad.
- Traducción y normalización de apuntes matemáticos: convertir capturas de apuntes manuscritos o impresos en LaTeX para su publicación en plataformas como Moodle o LaTeX.
- Sistemas de accesibilidad: transcribir fórmulas de libros de texto a texto estructurado para lectores de pantalla o plataformas educativas inclusivas.
- Despliegue en entornos sin GPU: servir el modelo en servidores CPU o dispositivos embebidos con ONNX Runtime, aprovechando la aceleración de 2,59 veces frente a PaddleOCR nativo.

## Benchmarks y rendimiento
La model card proporciona una comparativa de paridad y velocidad frente a PaddleOCR nativo (`FormulaRecognition(model_name="PP-FormulaNet_plus-M", enable_mkldnn=False, cpu_threads=4)`) en Windows x86_64 con 23 recortes reales de fórmulas de la página 4 de arXiv 2308.11272v1:

| Dataset | Recortes | Coincidencia exacta | Similitud media | Paddle (ms) | ONNX (ms) | Aceleración |
|---|---:|---:|---:|---:|---:|---:|
| arXiv 2308.11272v1 p.4 (recortes `PP-DocLayout-M`, 200 DPI) | 23 | 100,0 % (23/23) | 1,000000 | 6 536,0 | 2 522,3 | 2,59x |

Aceleraciones por recorte entre 2,18x y 4,03x. La fórmula multilínea más larga (`f13_formula`) tardó 24 612,2 ms en Paddle y 11 270,8 ms en ONNX (2,18x). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en modo CPU; en GPU no se documenta, pero con pesos FP32 de 563,56 MB el modelo cabe en cualquier GPU consumer con más de 1 GB de memoria dedicada.
- GPU recomendadas: no se documentan; el modelo está optimizado para CPU con ONNX Runtime. Cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, ROCm) podría ejecutarlo, pero no hay datos de rendimiento.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM (por ejemplo, GTX 1050, RTX 3060, RTX 4090).
- Opciones de despliegue: ONNX Runtime (Python, Rust, C#, Go, Node.js). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU con 4 hilos y `enable_mkldnn=False`, la media por recorte es de 2 522,3 ms en ONNX frente a 6 536,0 ms en Paddle. El recorte más rápido tardó 1 005,9 ms y el más lento (multilínea) 11 270,8 ms. No hay datos de throughput con GPU ni con `enable_mkldnn=True`.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `m92/pp-formulanet-plus-m-onnx` | no disponible (ONNX 563,56 MB) | 2 560 tokens | Paridad exacta 100 % vs original; 2,59x más rápido en CPU | Apache 2.0 | ONNX Runtime en Hugging Face |
| `PaddlePaddle/PP-FormulaNet_plus-M` | no disponible (`inference.pdiparams` 617 MB) | 2 560 tokens | Referencia original | Apache 2.0 | PaddleOCR / PaddleX |
| `PaddlePaddle/PP-FormulaNet_plus-L` | no disponible | no disponible | no disponible | Apache 2.0 | PaddleOCR / PaddleX |
| `PaddlePaddle/PP-FormulaNet-S` | no disponible | no disponible | no disponible | Apache 2.0 | PaddleOCR / PaddleX |

## Limitaciones y advertencias
- Es una conversión de terceros: no son los pesos oficiales de PaddlePaddle; el autor lo advierte explícitamente.
- Solo soporta FP32; no hay versiones cuantizadas (INT8, FP16) en el repositorio.
- Idiomas limitados a inglés y chino; no se documenta soporte para otros idiomas.
- Los benchmarks de paridad se midieron en un único conjunto de 23 recortes de un solo PDF concreto (arXiv 2308.11272v1, página 4, 200 DPI); no hay evaluación a gran escala ni en otras fuentes.
- La ventana de 2 560 tokens limita la longitud de las fórmulas transcribibles; las expresiones más largas podrían truncarse.
- El modelo está diseñado específicamente para fórmulas matemáticas; no es un OCR de texto general.
- Riesgo de alucinación en fórmulas ambiguas o con símbolos poco comunes, como en cualquier modelo generativo de secuencia a secuencia.
- La latencia en CPU es alta para uso interactivo (varios segundos por recorte; hasta 11 segundos en fórmulas multilínea).
- No se proporcionan scripts de evaluación ni datos de entrenamiento en el repositorio.
- Licencia Apache 2.0 permisiva, pero se recomienda revisar las condiciones de la licencia upstream por si hubiera restricciones adicionales.

## Enlaces
- Hugging Face: https://huggingface.co/m92/pp-formulanet-plus-m-onnx
- Modelo base: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-M
- Paper de referencia: https://arxiv.org/abs/2308.11272
- PDF usado en la verificación de paridad: https://arxiv.org/pdf/2308.11272v1
- Licencia: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-M (licencia Apache 2.0)
