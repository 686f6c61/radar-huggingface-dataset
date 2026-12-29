# loay/pg-ocr-devanagari-v1

## Resumen

PG-OCR Devanagari v1 es un modelo de OCR (reconocimiento óptico de caracteres) para documentos en escritura devanagari, desarrollado por el usuario loay dentro de la familia Pretty Good OCR (PG-OCR). Cubre de forma unificada hindi, maratí, nepalí y sánscrito, e incluye un reconocedor CTC (Connectionist Temporal Classification) suministrado en formato ONNX, pensado para ejecutarse íntegramente en CPU con `onnxruntime`, sin PyTorch ni GPU. El repositorio ocupa aproximadamente 0,1 GB y ofrece dos variantes de pesos: INT8 (`21,55 MB`) y FP16 (`34,28 MB`), junto con un vocabulario de 379 clases y un modelo de lenguaje de caracteres opcional de 6-gramas para sánscrito.

El modelo resuelve un problema concreto de digitalización y archivo documental: procesar páginas impresas y ediciones históricas en lenguas devanagari, con ligaduras complejas (halant), puntuación védica y orden de lectura, en entornos sin acelerador gráfico. Se integra con el runtime compartido `loay/pg-ocr-shared-v1`, que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas matemáticas en LaTeX. Además emite indicadores de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en unos 7 ms por página, lo que permite descartar páginas en blanco o derivar manuscritos y páginas muy complejas a un VLM.

Es relevante ahora por su eficiencia: con 18 millones de parámetros y ejecución en CPU, declara mejor CER que Tesseract 5.5.0, PaddleOCR PP-OCRv5 y OCRia-nano en sus pruebas de devanagari y sánscrito, lo que lo hace atractivo para archivos y proyectos de digitalización con presupuesto de hardware limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Reconocedor OCR con decodificación CTC, entrada de altura fija H=80 y ancho dinámico hasta 2048 px; 379 clases de salida |
| Parámetros totales | ~18M |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de imagen a texto, sin ventana de contexto textual) |
| Tipos de cuantización | INT8 (`model_int8.onnx`, 21,55 MB) y FP16 (`model_fp16.onnx`, 34,28 MB) |
| Idiomas soportados | Hindi (hi), maratí (mr), sánscrito (sa), nepalí (ne) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecución con `onnxruntime`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de un solo paso con decodificación CTC, orientado a líneas y páginas de documentos devanagari. Según la model card, procesa entradas con altura fija de 80 píxeles y ancho dinámico de hasta 2048 píxeles, con un vocabulario de 379 clases (`vocab.json`) y una configuración de arquitectura y decodificación en `config.json`. Se distribuye únicamente como grafo ONNX para inferencia en CPU, con dos precisiones: INT8 como opción recomendada por velocidad y FP16 para flujos sensibles a la precisión.

El repositorio no detalla la arquitectura interna de la red (tipo de backbone ni número de capas), la composición del conjunto de entrenamiento, el número de tokens o caracteres vistos ni si se aplicaron fases de ajuste fino conRLHF/DPO o refuerzo. Lo que sí se documenta es el componente de postprocesado opcional: `sa_charlm6.npz`, un modelo de lenguaje de caracteres de 6-gramas de 2,49 MB que se usa para rescoring con haz de búsqueda sobre las salidas CTC, destinado a mejorar los textos en sánscrito. La card también describe una exploración automática de la variable de entorno `PG_OCR_SHARED_DIR` para localizar el runtime compartido `loay/pg-ocr-shared-v1`, que resuelve layout, tablas y matemáticas.

## Capacidades

- Reconocimiento de texto impreso en escritura devanagari para hindi, maratí, nepalí y sánscrito, incluido conjunto de ligaduras complejas (halant) y puntuación védica.
- Salida estructurada de página completa cuando se combina con `loay/pg-ocr-shared-v1`: detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas matemáticas en LaTeX.
- Indicadores de calidad de página (`page_flags`: `no_text`, `is_handwritten`, `hard_page_recommend_vlm`) generados en aproximadamente 7 ms por página, para enrutar páginas en blanco, manuscritas o complejas a un VLM.
- Rescoring opcional con modelo de lenguaje de caracteres de 6-gramas para sánscrito mediante haz de búsqueda CTC.
- Ejecución exclusiva en CPU con `onnxruntime`, sin dependencias de PyTorch, CUDA ni GPU.
- Generación de texto en formato de imagen a texto (pipeline `image-to-text`).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Digitalización de archivos históricos en hindi y sánscrito: el modelo reconoce ediciones impresas antiguas con ligaduras complejas y soporta ancho de página hasta 2048 px, por lo que puede procesar lotes completos por CPU en servidores sin GPU.
- Extracción de tablas y estructura de documentos administrativos: junto con `pg-ocr-shared-v1` produce HTML de tablas (con métrica TEDS documentada) y reconstruye el orden de lectura, útil para informes, formularios y libros de contabilidad.
- Enrutado inteligente en pipelines de digitalización a gran escala: los indicadores de calidad emitidos en unos 7 ms por página permiten descartar páginas en blanco sin pasar por OCR completo y enviar manuscritos o páginas muy complejas a un VLM, reduciendo el coste de cómputo global.
- Reconocimiento de texto sánscrito para proyectos filológicos: el rescoring con el modelo de caracteres de 6-gramas reduce el CER micro documentado a 5,11 % en el conjunto de prueba de sánscrito, frente al 15,10 % de OCRia-nano.
- OCR embebido en aplicaciones de escritorio o servidores modestos: con 21,55 MB en INT8 y solo `onnxruntime`, puede integrarse en entornos de CPU sin GPU ni frameworks pesados, por ejemplo en digitalización de archivos municipales o universitarios.
- Procesamiento de documentos multilingües del sur de Asia (hindi, nepalí, maratí): al cubrir cuatro idiomas con un único modelo se evita mantener pipelines separados por lengua.

## Benchmarks y rendimiento

Los datos siguientes provienen de las métricas declaradas por el autor del modelo; la model card indica que la evaluación de DocAtlas-Bench se realizó con el script oficial `run_eval.py` sin modificar.

Benchmarks en el dataset público `ahmedheakl/DocAtlas-Bench` (split `test_devanagari`, tres lenguas devanagari):

| Métrica | Valor |
|---|---:|
| Overall (Devanagari) | 48,52 |
| Text Edit Distance | 0,254 |
| Reading Order Edit | 0,016 |
| Table TEDS | 22,44 |

Comparativa interna de CER relativo en CPU (datos declarados por el autor):

| Benchmark | Modelo / motor | CER rel. mediana ↓ | CER micro/media rel. ↓ | CER estricto ↓ | Notas |
|---|---|---:|---:|---:|---|
| Devanagari (n=120p) | PG-OCR Devanagari v1 (INT8, CPU) | 1,91 % | 8,07 % | 8,87 % | 1,98 s/página |
| Devanagari (n=120p) | OCRia-nano-1.5.2 (CPU) | 2,96 % | 12,68 % | 14,00 % | 1,68 s/página |
| Devanagari (n=120p) | PaddleOCR PP-OCRv5 (ONNX CPU) | 14,12 % | 25,96 % | 27,26 % | 3,63 s/página |
| Devanagari (n=120p) | Tesseract 5.5.0 (CPU) | 3,52 % | 32,56 % | 32,88 % | 0,25 s/página |
| Sánscrito (n=90p) | PG-OCR Devanagari v1 + `sa_charlm6.npz` | 2,63 % | 5,11 % | 6,44 % | WER 25,2 % |
| Sánscrito (n=90p) | OCRia-nano-1.5.2 (CPU) | 13,29 % | 15,10 % | 16,60 % | WER 57,7 % |
| Sánscrito (n=90p) | Tesseract 5.5.0 (san) (CPU) | 17,94 % | 20,88 % | 22,46 % | WER 63,3 % |

Comparativa en `Delores-Lin/MDPBench`, split Hindi (160 páginas: 40 digitales y 120 fotografiadas), con `loay/pg-ocr-shared-v1` v2.0.0:

| Sistema | Todos | Digital | Foto |
|---|---:|---:|---:|
| PG-OCR Devanagari v1 (CPU) | 68,8 | 84,0 | 63,7 |
| PaddleOCR-VL 1.6 | 70,7 | no disponible | no disponible |
| olmOCR-2-7B-1025 | 60,8 | no disponible | no disponible |
| LightOnOCR-2-1B | 59,0 | no disponible | no disponible |
| DeepSeek-OCR | 52,2 | no disponible | no disponible |
| GLM-OCR | 39,6 | no disponible | no disponible |
| PP-StructureV3 | 7,7 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica en su configuración recomendada, ya que el modelo está diseñado para ejecutarse en CPU con `onnxruntime`. En caso de ejecutarse sobre GPU mediante el proveedor ONNX Runtime correspondiente, la huella sería reducida por el tamaño de los pesos (21,55 MB en INT8 y 34,28 MB en FP16), aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles; el modelo se posiciona explícitamente como solución pura de CPU. Cualquier GPU con soporte de ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, por tamaño de pesos (más de 18M parámetros), aunque no es el escenario objetivo declarado.
- Opciones de despliegue: `onnxruntime` (biblioteca principal del repositorio), con integración del runtime compartido `loay/pg-ocr-shared-v1` para layout, tablas y matemáticas. La dependencia recomendada en la instancia rápida es `uv pip install -r requirements.txt` y el script `infer.py`, que localiza el runtime compartido vía `--shared-dir` o la variable de entorno `PG_OCR_SHARED_DIR`.
- Latencia y throughput estimados: 1,98 s por página en devanagari (INT8, CPU) según los benchmarks del autor; los indicadores de calidad de página (`page_flags`) se generan en aproximadamente 7 ms por página. No hay cifras de throughput agregado publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas devanagari | Ejecución | CER micro en devanagari (n=120p) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| PG-OCR Devanagari v1 | ~18M | hi, mr, sa, ne | ONNX, solo CPU | 8,07 % | Apache 2.0 | Hugging Face (`loay/pg-ocr-devanagari-v1`) |
| OCRia-nano-1.5.2 | No disponible | No disponible | CPU | 12,68 % | No disponible en la información proporcionada | Referenciado como baseline en la model card |
| PaddleOCR PP-OCRv5 (ONNX CPU) | No disponible | No disponible | ONNX, CPU | 25,96 % | No disponible en la información proporcionada | Referenciado como baseline en la model card |
| Tesseract 5.5.0 | No disponible | Soporte parcial (incluye `san`) | CPU | 32,56 % | No disponible en la información proporcionada | Referenciado como baseline en la model card |

En el benchmark de documentos públicos (MDPBench, hindi), PG-OCR Devanagari v1 con el runtime compartido obtiene 68,8 de puntuación global, ligeramente por debajo de PaddleOCR-VL 1.6 (70,7) pero por encima de olmOCR-2-7B (60,8), LightOnOCR-2-1B (59,0), DeepSeek-OCR (52,2) y GLM-OCR (39,6), y muy por encima de PP-StructureV3 (7,7). Hay que señalar que los modelos VLM comparados no ejecutan en CPU pura.

## Limitaciones y advertencias

- El repositorio está orientado a texto impreso y ediciones históricas; la detección de manuscritos se limita a marcarlos con el indicador `is_handwritten` para derivarlos a un VLM, sin reconocerlos.
- La combinación con `pg-ocr-shared-v1` es necesaria para obtener layout, orden de lectura, tablas HTML y LaTeX; el reconocedor por sí solo no produce estas estructuras.
- El CER de la comparativa interna se obtiene con el pipeline completo y el runtime compartido v2.0.0; resultados con otras versiones del runtime no están documentados.
- En páginas fotografiadas la calidad baja de forma apreciable: en MDPBench, 84,0 en digital frente a 63,7 en foto.
- La marca `verified: false` en el `model-index` indica que las métricas de DocAtlas-Bench no están verificadas de forma independiente.
- No hay información sobre sesgos por variante dialectal, errores sistemáticos en ciertas ligaduras o comportamiento con tipografías degradadas más allá de los conjuntos evaluados.
- El repositorio tiene muy poca tracción (53 descargas y 0 me gusta en el momento de la consulta), por lo que la validación de la comunidad es escasa.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las licencias de los datasets de evaluación referenciados (`ahmedheakl/DocAtlas-Bench`, `Delores-Lin/MDPBench`) si se reutilizan datos.
- El autor no documenta la arquitectura interna ni el conjunto de entrenamiento, lo que limita la reproducibilidad y la auditoría del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-devanagari-v1
- Runtime compartido PG-OCR: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe PG-OCR: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset DocAtlas-Bench: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
- Dataset MDPBench: https://huggingface.co/datasets/Delores-Lin/MDPBench
- PaddleOCR-VL (baseline citado): https://huggingface.co/PaddlePaddle/PaddleOCR-VL
- olmOCR-2-7B-1025 (baseline citado): https://huggingface.co/allenai/olmOCR-2-7B-1025
- LightOnOCR-2-1B (baseline citado): https://huggingface.co/lightonai/LightOnOCR-2-1B
- DeepSeek-OCR (baseline citado): https://huggingface.co/deepseek-ai/DeepSeek-OCR
- GLM-OCR (baseline citado): https://huggingface.co/zai-org/GLM-OCR
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
