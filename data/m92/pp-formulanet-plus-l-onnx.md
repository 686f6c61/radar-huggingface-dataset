# m92/pp-formulanet-plus-l-onnx

## Resumen

m92/pp-formulanet-plus-l-onnx es una conversión no oficial a ONNX Runtime del reconocedor de fórmulas matemáticas PP-FormulaNet_plus-L de PaddleOCR (PaddlePaddle). El modelo realiza una tarea de imagen-a-texto: dada una imagen recortada de una fórmula, devuelve su representación en LaTeX. El objetivo de esta conversión es eliminar por completo la dependencia de PaddlePaddle, PaddleOCR y PyTorch, permitiendo ejecutar la inferencia únicamente con ONNX Runtime en Python, Rust, C#, Go o Node.js, incluso sobre CPU.

La arquitectura combina un backbone visual Vary_VIT_B (entrada en escala de grises de 768x768, proyección a dimensión 512) con un decoder Transformer de 8 capas de estilo MBart (embed_dim 512, 16 cabezas, ff_dim 2048, vocabulario de 50.000 tokens) que decodifica de forma autorregresiva y voraz hasta 2.560 tokens nuevos. La conversión se separa en dos grafos (encoder.onnx y decoder.onnx) para evitar la duplicación de pesos del bucle de decodificación que PaddleX encapsula en un único op mientras, y emplea tablas estáticas de posición relativa 2D para hacer el grafo portable.

Según el autor, la conversión mantiene una paridad del 100 % (23/23 coincidencias exactas de LaTeX) frente a PaddleOCR nativo sobre 23 recortes reales de fórmulas, con una mejora de velocidad en CPU de 1,91x de media (hasta 2,25x). Es relevante para pipelines de análisis de documentos científicos o técnicos que necesitan extraer fórmulas LaTeX sin arrastrar el stack de Paddle y con despliegue sencillo en entornos de producción heterogéneos. El repositorio pesa 0,7 GB y el modelo es de tamaño medio-grande (aproximadamente 728 MB de pesos en fp32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder Vary_VIT_B + decoder Transformer tipo MBart de 8 capas (imagen-a-texto) |
| Parametros totales | Aproximadamente 728 M (pesos upstream inference.pdiparams: 727.598.255 bytes); no disponible el desglose exacto por componente |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Decodificacion autorregresiva con max_new_tokens=2560 |
| Tipos de cuantizacion | Solo fp32 (sin cuantizacion ni calibracion) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (Opset 17, IR v9): encoder.onnx (386,31 MB) y decoder.onnx (312,62 MB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder para reconocimiento de fórmulas. El encoder visual es Vary_VIT_B, que recibe imágenes de 768x768 en escala de grises y produce una secuencia de 144 tokens de dimensión 1024, proyectada a 512; además precomputa las claves y valores (cross_k, cross_v) de atención cruzada para las 8 capas del decoder. El decoder es un Transformer estilo MBart de 8 capas, con embed_dim 512, 16 cabezas (head_dim 32), ff_dim 2048, activación GELU, vocab_size 50000 y pos_offset 2. La decodificación es autorregresiva voraz con una única pista (parallel_tokens=1). Los tokens especiales son bos=0 (<s>), pad=1, eos=2 (</s>), unk=3 (<unk>).

La conversión a ONNX, realizada por m92 (no oficial), separa el modelo en dos grafos para evitar la duplicación de pesos que provoca el bucle de decodificación de PaddleX. También sustituye los ops dinámicos (einsum, gather_nd, arange) del backbone por tablas estáticas de posición relativa 2D para ventanas de 14x14 y globales de 48x48. Se exportó desde PaddlePaddle 3.3.1 a ONNX con opset 17, sin cuantización. No se detalla en la información disponible el corpus de entrenamiento upstream ni si hubo etapas de ajuste (RLHF, DPO, etc.); se remite al paper asociado (arXiv:2308.11272).

## Capacidades

- Reconocimiento de fórmulas matemáticas: convierte recortes de imágenes de fórmulas en cadenas LaTeX.
- Soporte de fórmulas multilínea y de fórmulas académicas en chino además de las estándar.
- Decodificación extendida: mantiene el límite de max_new_tokens=2560 para fórmulas largas y densas.
- Inferencia solo con ONNX Runtime: sin PaddlePaddle, PaddleOCR, PyTorch ni GPU obligatoria.
- Multiplataforma: ejecutable desde Python, Rust, C#, Go y Node.js gracias al formato ONNX.
- Ejecución en CPU con fp32, con mejor rendimiento que PaddleOCR nativo según el autor (1,91x media, hasta 2,25x).
- No es un modelo conversacional: no realiza tool calling, razonamiento en lenguaje natural general ni agentes de múltiples pasos.
- No soporta visión genérica (clasificación, descripción, OCR genérico de texto libre) fuera de la tarea específica de reconocimiento de fórmulas.

## Casos de uso

- Digitalización de artículos científicos: procesar el PDF de un paper, detectar las cajas de fórmula con un detector de layout y pasar cada recorte a este modelo para obtener su LaTeX listo para recompilar o para un editor matemático.
- Reconstrucción de libros de texto técnicos o manuales de ingeniería: conversión masiva de fórmulas en papel o PDF a LaTeX editable, manteniendo la fidelidad de notación (sub/sobrescritos, integrales, sumatorios).
- Enriquecimiento de bases de datos de conocimiento científico: poblar un índice con las fórmulas de un corpus en LaTeX para búsqueda semántica o para construir un dataset de entrenamiento.
- Extracción de fórmulas en entorno de escritorio sin GPU: ejecutar la inferencia solo con ONNX Runtime en portátiles u ordenadores modestos de investigación, sin instalar el stack de Paddle.
- Servicios de conversión en producción multi-lenguaje: exponer el reconocimiento dentro de un microservicio escrito en Rust, Go o Node.js, donde la ausencia de dependencias Paddle simplifica el empaquetado y el mantenimiento.
- Pipeline de accesibilidad: transformar fórmulas de apuntes o exámenes escaneados a LaTeX y después a MathML o a voz sintética para personas con discapacidad visual.
- Migración incremental de un pipeline existente de PaddleOCR: sustituir el módulo de reconocimiento de fórmulas por esta versión ONNX manteniendo la salida LaTeX y reduciendo el tiempo medio por fórmula en CPU (según el autor, de 13,2 s a 6,9 s de media en los 23 recortes medidos).

## Benchmarks y rendimiento

El autor publica una comparativa de paridad y velocidad sobre 23 recortes reales de fórmulas extraídos de la página 4 de arXiv:2308.11272 (200 DPI, cajas detectadas con PP-DocLayout-M, 2 px de padding), ejecutada en Windows x86_64 con 4 hilos de CPU:

| Dataset | Recortes | Coincidencia exacta | Similitud media | Media Paddle (ms) | Media ONNX (ms) | Aceleración |
|---|---:|---:|---:|---:|---:|---:|
| arXiv:2308.11272 p.4 | 23 | 100,0 % (23/23) | 1,000000 | 13.216,6 | 6.937,8 | 1,91x |

Rangos por recorte: la velocidad por fórmula varía entre 1,39x y 2,25x. El recorte más largo (f13, multilínea) tarda 16.857,8 ms en ONNX frente a 28.549,8 ms en Paddle (1,69x). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: al estar en fp32 y ejecutarse en CPU, el requisito principal es memoria del sistema; con unos 729 M de parámetros en fp32, se necesita del orden de 3 GB de RAM libre para cargar los pesos y los buffers intermedios (no disponible un valor exacto medido).
- GPU recomendadas: no se indica una GPU específica; el formato ONNX permite ejecución en GPU con las versiones de ONNX Runtime compatibles con CUDA o DirectML, aunque el autor enfatiza la ejecución en CPU.
- ¿Cabe en GPU de consumo? Sí, por tamaño (fp32 de ~3 GB), cabría en GPUs de consumo con al menos 4-6 GB de VRAM, aunque la información disponible no incluye pruebas de rendimiento en GPU.
- Opciones de despliegue: ONNX Runtime (probado en la versión 1.32.0) con bindings de Python, Rust, C#, Go o Node.js. No se recomienda usar PaddleX o PaddleOCR nativos para esta conversión, ya que su objetivo es eliminar esas dependencias.
- Latencia y throughput estimados: en CPU x86_64 con 4 hilos, aproximadamente 6,9 s de media por recorte de fórmula (rango 5,4 s a 16,9 s según la longitud); esto supone un throughput aproximado de 0,14 recortes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / max tokens | Paridad frente a upstream | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| m92/pp-formulanet-plus-l-onnx (este) | ~728 M (fp32) | 2560 tokens de salida | 100 % (23/23) según autor | Apache 2.0 | Hugging Face, ONNX Runtime |
| PaddlePaddle/PP-FormulaNet_plus-L (upstream) | ~728 M | 2560 tokens | Referencia | Apache 2.0 | Hugging Face, PaddleOCR/PaddleX |
| Otros exportadores ONNX de PP-FormulaNet | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la información proporcionada sobre modelos competidores alternativos (p. ej. Nougat, Texify, Pix2Tex/LaTeX-OCR) que permitan una comparativa numérica fiable. Únicamente se conoce la relación con el modelo upstream de PaddlePaddle, sobre el que esta conversión reproduce la salida y mejora la velocidad en CPU.

## Limitaciones y advertencias

- Conversión no oficial: los pesos originales pertenecen a PaddlePaddle/PaddleOCR; este repo es una exportación de terceros (m92) no respaldada por el equipo original. La licencia Apache 2.0 se hereda del upstream y los scripts de conversión también son Apache 2.0.
- Solo fp32: no se ofrece versión cuantizada; la memoria y el tiempo de cómputo son mayores que en alternativas int8 (no disponibles en este repo).
- Tarea acotada: el modelo solo reconoce fórmulas matemáticas; no sirve como OCR general ni para descripción de imágenes.
- Idiomas limitados: en y zh; no disponible evidencia de funcionamiento en otras lenguas o convenciones de notación.
- Riesgo de alucinación en fórmulas: como todo modelo generativo, puede producir LaTeX sintácticamente válido pero incorrecto en fórmulas degradadas, borrosas o con notación ambigua; conviene validar en producción con un compilador LaTeX o un parser matemático.
- Sensibilidad al recorte: los resultados dependen de que la entrada sea un recorte limpio (el autor usa PP-DocLayout-M y 2 px de padding); recortes mal ajustados o con ruido pueden degradar la precisión.
- Sin garantías de rendimiento fuera del entorno medido: la comparativa de velocidad y la paridad se han medido en Windows x86_64 con 4 hilos de CPU sobre 23 muestras; en otras plataformas o arquitecturas los resultados pueden variar.
- Sin datos de benchmarks estándar: no hay evaluación publicada en MMLU, HumanEval ni similares, por lo que no puede compararse con otros modelos en métricas generales.
- Sin soporte de tool calling ni agentes: no está diseñado para flujos conversacionales ni integraciones de function calling.

## Enlaces

- Repositorio en Hugging Face (este): https://huggingface.co/m92/pp-formulanet-plus-l-onnx
- Modelo upstream PaddlePaddle/PP-FormulaNet_plus-L: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-L
- Paper asociado (arXiv:2308.11272): https://arxiv.org/abs/2308.11272
- PDF usado en las pruebas de paridad: https://arxiv.org/pdf/2308.11272v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
