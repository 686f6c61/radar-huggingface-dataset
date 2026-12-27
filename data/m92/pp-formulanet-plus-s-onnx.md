# m92/pp-formulanet-plus-s-onnx

## Resumen

m92/pp-formulanet-plus-s-onnx es una exportación no oficial a ONNX Runtime del reconocedor de fórmulas matemáticas PP-FormulaNet_plus-S de PaddleOCR. El modelo original pertenece a PaddlePaddle y realiza OCR especializado en fórmulas: recibe una imagen recortada de una fórmula y devuelve su representación en LaTeX. Esta versión ONNX permite ejecutarlo sin PaddlePaddle, PaddleOCR ni PyTorch, únicamente con ONNX Runtime, en CPU.

La conversión es relevante porque PaddleX empaqueta el bucle de decodificación dentro de un grafo PIR monolítico con operadores `while`/`if` anidados, lo que hace que la exportación directa con paddle2onnx sea frágil. Este repositorio lo divide en dos grafos (`encoder.onnx` de 56,89 MB y `decoder.onnx` de 163,81 MB, 220,70 MB en total) con fusión Conv+BN y sin cuantizar (FP32, opset 17). Preserva la decodificación paralela de 3 tokens (MTP-3) del modelo original y mantiene paridad exacta con PaddleOCR en las 21 muestras medidas.

La relevancia práctica es la reducción de dependencias y la mejora de rendimiento: 2,92× más rápido en CPU que PaddleOCR (hasta 7,87× en la muestra más favorable), además de poder integrarse en entornos Python, Rust, C#, Go o Node.js mediante bindings de ONNX Runtime. El modelo base, con backbone PPHGNetV2_B4 y un decodificador Transformer de 2 capas, está pensado para pipelines de parseo de documentos científicos con fórmulas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder CNN PPHGNetV2_B4 (grayscale 384×384 → 144×2048, proyectado a 384) + decodificador Transformer MBart-style de 2 capas (embed_dim 384, 16 cabezas, head_dim 24, ff_dim 1536, GELU, vocab 50.000, pos_offset 2) |
| Parámetros totales | no disponible de forma explícita; el `inference.pdiparams` original ocupa 256.845.006 bytes y el ONNX total 220,70 MB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; máxima longitud generada de 1.023 tokens con `max_steps=341` × 3 tokens por paso |
| Tipos de cuantización | Solo FP32 (sin cuantización ni calibración); ONNX Opset 17 / IR v9 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx` y `decoder.onnx`), librería `onnxruntime` |

## Arquitectura y entrenamiento

El modelo combina un backbone visual CNN PPHGNetV2_B4 que procesa la imagen de la fórmula en escala de grises a 384×384, produciendo representaciones espaciales de 144×2048 que se proyectan a dimensión 384, y un decodificador Transformer de 2 capas tipo MBart con atención cruzada. La exportación precalcula las claves y valores de la atención cruzada (`cross_k`/`cross_v`) y separa el decodificador en un único grafo con caché KV, aceptando `past_len=0` en el primer paso para evitar duplicar los ~153,6 MB de pesos de embedding y LM-head.

La innovación destacable es la decodificación paralela bidireccional de 3 tokens (MTP-3): el prompt inicial es `[BOS, BOS, BOS]`, cada pasada del decodificador genera 3 tokens y no se usa máscara causal dentro del bloque, con un máximo de 341 pasos (hasta 1.023 tokens). Los tokens especiales son `bos=0 (<s>)`, `pad=1 (<pad>)`, `eos=2 (</s>)` y `unk=3 (<unk>)`. Los pesos son los originales de PaddlePaddle/PP-FormulaNet_plus-S sin modificar, con fusión Conv+BN en el encoder, convertidos directamente desde Paddle 3.x PIR a ONNX opset 17. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición del corpus ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento óptico de fórmulas matemáticas a texto en LaTeX.
- Procesamiento de imagen a texto (`pipeline_tag: image-to-text`) con entrada de imagen 384×384 en escala de grises.
- Generación de hasta 1.023 tokens de salida mediante decodificación paralela MTP-3.
- Soporte multilingüe limitado a inglés y chino según la model card.
- Ejecución en CPU con ONNX Runtime, sin dependencias de PaddlePaddle, PaddleOCR o PyTorch.
- Compatible con bindings de ONNX Runtime en Python, Rust, C#, Go y Node.js.
- No incluye soporte de tool calling, agentes, multimodalidad (audio/visión general), razonamiento multi-paso ni modo think.

## Casos de uso

- Digitalización de artículos científicos en PDF: extraer fórmulas con PP-DocLayout-M y convertirlas a LaTeX para reconstruir ecuaciones editables en repositorios tipo arXiv. La ventana de hasta 1.023 tokens cubre fórmulas complejas vistas en las pruebas (la muestra más larga generó ~5,2 s en Paddle y 2,6 s en ONNX).
- Generación de datasets de entrenamiento de OCR matemático: procesar bibliotecas de PDFs en CPU sin GPUs, aprovechando la velocidad de ONNX Runtime para etiquetar imágenes de fórmulas con su LaTeX correspondiente.
- Integración en editores colaborativos de documentos: incrustar un microservicio ONNX en Rust o Go que convierta capturas de fórmulas capturadas a LaTeX en tiempo de ejecución, con una latencia media de ~650 ms en CPU de 4 hilos.
- Conversión de libros de texto en chino e inglés a formatos digitales: el modelo soporta ambos idiomas y puede combinarse con un pipeline de OCR de texto para producir documentos completos con fórmulas.
- Accesibilidad: transcripción de fórmulas en imágenes en relieve o capturas para lectores de pantalla que emiten LaTeX hacia sintetizadores matemáticos, usando el desplegable ONNX en dispositivos sin GPU.
- Búsqueda semántica de ecuaciones: indexar bibliografías técnicas extrayendo el LaTeX de cada fórmula para permitir búsquedas por estructura matemática.
- Verificación de calidad en pipelines de digitalización: comparar el LaTeX generado por diferentes motores usando el modelo ONNX como referencia determinista en CPU (paridad exacta 21/21 frente a PaddleOCR).

## Benchmarks y rendimiento

Los únicos datos disponibles son la paridad y la velocidad frente a PaddleOCR nativo en 21 recortes reales de fórmulas de la página 4 de arXiv 2308.11272v1 (200 DPI, detectados con PP-DocLayout-M, padding de 2 px), medidos en Windows x86_64 con `enable_mkldnn=False, cpu_threads=4`:

| Dataset | Recortes | Acierto exacto | Similitud media | Paddle medio (ms) | ONNX medio (ms) | Aceleración |
|---|---:|---:|---:|---:|---:|---:|
| 2308.11272v1 p.4 (crops PP-DocLayout-M, 200 DPI) | 21 | 100,0% (21/21) | 1,000000 | 1.896,7 | 649,8 | 2,92× |

Diferencias numéricas verificadas frente a Paddle eager: `encoder_hidden` max abs diff 1,50e-5 (mean 2,27e-7), logits del paso 0 del decodificador max abs diff 1,14e-5, autoconsistencia del caché KV 6,68e-6.

Muestras representativas individuales:

| Recorte | Coincidencia | Paddle (ms) | ONNX (ms) | Aceleración |
|---|---:|---:|---:|---:|
| f01_formula | EXACT | 3.403,4 | 1.588,5 | 2,14× |
| f03_formula (la más larga) | EXACT | 5.230,7 | 2.606,8 | 2,01× |
| f07_formula | EXACT | 1.656,8 | 431,1 | 3,84× |
| f12_formula | EXACT | 1.579,1 | 391,1 | 4,04× |
| f15_formula | EXACT | 1.495,8 | 322,9 | 4,63× |
| f20_formula | EXACT | 1.646,3 | 209,1 | 7,87× |

No se han publicado resultados de benchmarks académicos (por ejemplo, MMLU o métricas estándar de recognition) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser una exportación FP32 de 220,70 MB, cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM); está diseñado para inferencia en CPU.
- GPU recomendadas: no se listan GPU específicas en la información; al ser un modelo pequeño de visión y Transformer de 2 capas, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100 o H100) sería sobradamente capaz, aunque no hay datos medidos publicados.
- Cabe en GPU consumer y también en CPU: la model card destaca expresamente `cpu-inference`; las mediciones se hicieron en CPU de 4 hilos con latencia media de ~650 ms por fórmula.
- Opciones de despliegue: ONNX Runtime en Python, Rust, C#, Go y Node.js; no requiere vLLM, llama.cpp, Ollama ni TGI (el formato es ONNX, no GGUF ni safetensors).
- Latencia y throughput estimados: media de 649,8 ms por fórmula en las pruebas (mínimo 209,1 ms para `f20_formula`, máximo 2.606,8 ms para `f03_formula`); no se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto/Salida | Licencia | Disponibilidad | Rendimiento medido |
|---|---|---|---|---|---|---|
| m92/pp-formulanet-plus-s-onnx | ONNX FP32 encoder-decoder | 220,70 MB ONNX (256.845.006 B en pesos Paddle) | hasta 1.023 tokens generados | Apache 2.0 | Hugging Face, ONNX Runtime | 100% exacto en 21/21, 649,8 ms medios CPU |
| PaddlePaddle/PP-FormulaNet_plus-S | Modelo original Paddle | `inference.pdiparams` 256.845.006 B | hasta 1.023 tokens | Apache 2.0 | Hugging Face, PaddleOCR/PaddleX | 100% exacto en 21/21, 1.896,7 ms medios CPU |
| Otros modelos de reconocimiento de fórmulas (p. ej. LaTeX-OCR) | no disponible en esta búsqueda | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa solo es posible con el modelo original de PaddlePaddle: la versión ONNX es un 13,6% menor en bytes (220,70 MB frente a 244,95 MiB / 256,85 MB decimales) y 2,92× más rápida en CPU, con paridad exacta. No hay datos de otros reconocedores de fórmulas en la información proporcionada.

## Limitaciones y advertencias

- Conversión de terceros: no es una publicación oficial de PaddlePaddle; los pesos subyacentes son de PaddlePaddle/PP-FormulaNet_plus-S bajo Apache 2.0, pero la conversión y los scripts de verificación también son de terceros (licencia Apache 2.0).
- Idiomas: solo en y zh según la model card; no hay garantía de reconocimiento de notación específica de otros idiomas o alfabetos.
- Riesgo de alucinación: como todo modelo generativo de OCR, puede producir LaTeX sintácticamente plausible pero incorrecto en fórmulas ambiguas o de baja resolución; la validación de paridad se hizo sobre 21 muestras de un único artículo.
- Limitaciones de entrada: entrenado/medido con imágenes en escala de grises a 384×384 y recortes de fórmulas; no está pensado para páginas completas ni para detección de layout.
- La ventana de salida está limitada a 1.023 tokens (341 pasos × 3), lo que puede truncar fórmulas extremadamente largas.
- Dependencia de la detección previa: para pipelines completos hace falta un detector de layout (el autor usó PP-DocLayout-M), no incluido en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación del aviso de licencia; conviene verificar la licencia del modelo base y de los scripts de conversión por separado.
- Caveat de rendimiento: las cifras de velocidad se midieron en Windows x86_64 con 4 hilos y `enable_mkldnn=False`; no se han publicado mediciones en Linux, ARM ni GPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/pp-formulanet-plus-s-onnx
- Modelo base: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-S
- Licencia referenciada: https://huggingface.co/PaddlePaddle/PP-FormulaNet_plus-S
- Artículo/PDF usado para las pruebas de paridad: https://arxiv.org/pdf/2308.11272v1
- Paper relacionado (arXiv ID 2308.11272): https://arxiv.org/abs/2308.11272
- Archivos del repo relevantes citados en la model card: `encoder.onnx`, `decoder.onnx`, `export_pp_formulanet_onnx.py`, `verify_parity.py`, `parity_report.json`, `LICENSE`
