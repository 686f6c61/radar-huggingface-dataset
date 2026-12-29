# loay/pg-ocr-thai-v1

## Resumen
PG-OCR Thai v1 es un modelo de OCR de documentos tailandeses desarrollado por el usuario loay, publicado en Planeta Formacion con licencia Apache 2.0. Se distribuye como modelo ONNX (int8 y fp16) para ejecucion pura en CPU con onnxruntime, sin requerir PyTorch, CUDA ni GPUs. Su tamaÃ±o es de aproximadamente 18 millones de parametros y un fichero intrÃ­nseco de 21,48 MB en int8 (34,14 MB en fp16).

El modelo resuelve la digitalizacion de pÃ¡ginas impresas y archivisticas en tailandes, un idioma especialmente complejo por las vocales y tonos apilados, la prosa continua sin espacios y la necesidad de reconstruir orden de lectura y tablas HTML. Se acompaÃ±a de un runtime compartido (loay/pg-ocr-shared-v1) que aÃ±ade deteccion de lineas, segmentacion de layout, reconstruccion de orden de lectura y extraccion de tablas HTML y formulas LaTeX.

Es relevante porque demuestra que un modelo de OCR compacto en ONNX puede ejecutarse localmente en cualquier CPU y alcanzar resultados competitivos frente a soluciones orientadas a VLM frÃ¡giles en arquitectura, gracias al uso de CTC con vocabulario de 197 clases y un language model de caracteres 6-grama opcional para rescoring. SegÃºn la model card, el modelo rinde por encima de su categorÃ­a en pÃ¡ginas reales archivisticas y ofrece un enrutador ligero CPU-to-VLM mediante flags de pÃ¡gina (~7 ms/pÃ¡gina).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ONNX con decodificacion CTC (vocabulario de 197 clases, altura fija H=80, ancho dinamico hasta 2048 px) |
| Parametros totales | ~18 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa imagenes de ancho variable hasta 2048 px; salida de texto libre) |
| Tipos de cuantizacion | int8 (model_int8.onnx, 21,48 MB) y fp16 (model_fp16.onnx, 34,14 MB) |
| Idiomas soportados | tailandes (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 y fp16), con archivos auxiliares vocab.json, config.json y charlm6.npz |

## Arquitectura y entrenamiento
Arquitectura basada en extraccion de caracteristicas y decodificacion CTC, empaquetada en ONNX Runtime para inferencia pura en CPU. El modelo procesa imagenes normalizadas a altura H=80 con ancho dinamico hasta 2048 px y genera secuencias de caracteres sobre un vocabulario de 197 clases que cubre las combinaciones de consonantes, vocales y marcas de tono tailandesas. Se apoya en el runtime compartido loay/pg-ocr-shared-v1 v2.0.0 para deteccion de lineas, segmentacion de layout y reconstruccion de orden de lectura.

El entrenamiento y la composiciÃ³n exacta de datos no se detallan en la model card; solo consta el uso de un language model de caracteres 6-grama (charlm6.npz, 2,5 MB) para rescoring beam search de CTC. Cuando se combina con el runtime compartido, el pipeline emite tambien tablas HTML y formulas LaTeX. La model card menciona un mecanismo de flags de pÃ¡gina (no_text, is_handwritten, hard_page_recommend_vlm) que tarda ~7 ms/pÃ¡gina y permite enrutar pÃ¡ginas complejas a un VLM.

## Capacidades
- OCR de texto impreso en tailandes con soporte de vocales y marcas de tono apiladas y prosa continua sin espacios.
- Reconocimiento a nivel de linea (modo line) y a nivel de pagina completa con salida Markdown, tablas HTML y formulas LaTeX al combinarse con el runtime compartido.
- Deteccion de layout, segmentacion de regiones y reconstruccion de orden de lectura.
- Extraccion de tablas HTML con mediana TEDS reportada de 68,5% en el benchmark interno en tailandes.
- Flags de calidad de pÃ¡gina (no_text, is_handwritten, hard_page_recommend_vlm) para enrutar a un VLM modelos de pÃ¡ginas complejas.
- Rescoring opcional con language model de caracteres 6-grama sobre beam search CTC.
- EjecuciÃ³n 100% en CPU con onnxruntime; sin necesidad de PyTorch, CUDA ni GPU.
- Soporte de cuantizacion int8 y fp16 para elegir entre velocidad y precisiÃ³n.

## Casos de uso
- Digitalizacion masiva de archivos histÃ³ricos en tailandes: el modelo puede procesar paginas completas en CPU con ~3 s/pagina y reconstruir orden de lectura, adecuado para fondos con miles de paginas y sin GPUs disponibles.
- Extraccion de tablas de documentos financieros y administrativos tailandeses: al combinarse con el runtime compartido genera tablas HTML con TEDS mediana de 68,5%, util para pipelines RAG o migracion a bases de datos.
- Extraccion de formulas y expresiones matematicas en documentos acadÃ©micos tailandeses: la salida LaTeX del pipeline permite indexar contenido tÃ©cnico y matemÃ¡tico en buscadores y sistemas de preguntas y respuestas.
- Enrutado previo CPU-to-VLM: los flags de pÃ¡gina permiten clasificar en ~7 ms/pagina documentos en blanco, manuscritos o complejos y derivar solo esos a un modelo VLM, reduciendo el coste de GPU en un pipeline hÃ­brido.
- OCR integrado en aplicaciones de escritorio o servidores modestos: al no requerir CUDA ni PyTorch, puede desplegarse en contenedores ligeros o equipos de oficina para digitalizar facturas y documentos recepcionados en tailandes.
- Procesos KYC y verificaciÃ³n documental en Tailandia: el modelo reconoce documentos de identidad y formularios impresos para extraer campos y alimentar validaciones automÃ¡ticas en servidores con CPU.
- Digitalizacion de periÃ³dicos y libros con tipografÃ­as tailandesas: el manejo de tonos apilados y prosa continua lo hace adecuado para proyectos de preservaciÃ³n documental a bajo coste.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados en el model-index).

| Benchmark | Metrica | Valor |
|---|---|---|
| ahmedheakl/DocAtlas-Bench (Thai, test_thai) | Overall (Thai) | 68,13 |
| ahmedheakl/DocAtlas-Bench (Thai, test_thai) | Text Edit Distance | 0,117 |
| ahmedheakl/DocAtlas-Bench (Thai, test_thai) | Reading Order Edit | 0,036 |
| ahmedheakl/DocAtlas-Bench (Thai, test_thai) | Table TEDS | 47,95 |

### Benchmarks internos publicados en la model card (n=110 paginas en tailandes)

| Motor | Mediana Rel CER | Micro/Mean Rel CER | Strict CER | TEDS med / rapidez |
|---|---:|---:|---:|---|
| PG-OCR Thai v1 (INT8 + CharLM6, CPU) | 10,02% | 12,31% | 13,77% | 59,3% mean / 68,5% med TEDS; 3,13 s/pagina |
| PG-OCR Multilingual v1 (INT8, CPU) | 6,28% | 11,86% | 13,18% | OpciÃ³n universal |
| OCRia-nano-1.5.2 (CPU) | 8,38% | 17,11% | 17,91% | 46,4% TEDS; 5,47 s/pagina |
| PaddleOCR PP-OCRv5 (ONNX CPU) | 7,86% | 19,73% | 20,49% | 0,0% TEDS; 6,78 s/pagina |
| Tesseract-5.5.0 (CPU) | 19,38% | 25,13% | 28,04% | 0,0% TEDS; 4,47 s/pagina |

### Benchmarks pÃºblicos de parsing documental (con pg-ocr-shared-v1 v2.0.0)

| Benchmark | Metrica | PG-OCR Thai v1 (CPU) | Baseline seleccionado |
|---|---|---|---|
| Delores-Lin/MDPBench (Thai, 160p) | All / Digital / Photo | 56,3 / 82,1 / 47,7 | PaddleOCR-VL 1.6: 67,3; olmOCR-2: 59,2; LightOnOCR-2-1B: 51,4; DeepSeek-OCR: 49,4; GLM-OCR: 27,4; PP-StructureV3: 11,9 |
| ahmedheakl/DocAtlas-Bench (Thai) | Text 0,117 / RO 0,036 / TEDS 47,95 / Overall 68,13 | same | Eval oficial sin modificar run_eval.py |

## Requisitos de hardware
- Inferencia 100% en CPU: no requiere GPU, CUDA ni PyTorch; solo onnxruntime.
- VRAM estimada: 0 GB (ejecuciÃ³n en memoria RAM); el modelo int8 ocupa 21,48 MB y el fp16 34,14 MB en disco.
- GPU recomendadas: no aplica; el autor no reporta requisitos de GPU ni versiones aceleradas.
- Cabe en cualquier CPU de consumo: el autor reporta ~3,13 s/pagina en pipelines CPU con el runtime compartido.
- Opciones de despliegue: onnxruntime con Python (infer.py); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque el modelo no es un LLM de texto.
- Latencia aproximada: lectura de flags de pÃ¡gina ~7 ms/pagina; OCR completo ~3,13 s/pagina con el pipeline compartido v2.0.0.
- Throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / formato | Contexto / salida | Rendimiento tailandes (n=110p) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Thai v1 | ~18M, ONNX int8/fp16 | Imagenes ancho variable hasta 2048 px; texto, Markdown, HTML y LaTeX | Strict CER 13,77%; TEDS med 68,5%; 3,13 s/pagina | Apache 2.0 | Hugging Face |
| PG-OCR Multilingual v1 | no disponible en la informacion; ONNX int8 CPU | Igual pipeline compartido | Strict CER 13,18%; TEDS no reportado en tabla | no disponible | Hugging Face |
| OCRia-nano-1.5.2 | no disponible; CPU | no disponible | Strict CER 17,91%; TEDS 46,4%; 5,47 s/pagina | no disponible | no disponible |
| PaddleOCR PP-OCRv5 (ONNX CPU) | no disponible; ONNX CPU | Deteccion y reconocimiento de texto; sin tablas | Strict CER 20,49%; TEDS 0,0%; 6,78 s/pagina | Apache 2.0 | no disponible |
| Tesseract-5.5.0 | motor clasico; CPU | Texto plano, sin tablas | Strict CER 28,04%; TEDS 0,0%; 4,47 s/pagina | Apache 2.0 | no disponible |

## Limitaciones y advertencias
- Solo cubre tailandes: no es multilingÃ¼e y no estÃ¡ pensado para documentos en otros idiomas.
- Los resultados de benchmark provienen del autor y no estÃ¡n verificados (verified: false en el model-index).
- El mecanismo de flags recomienda explÃ­citamente enrutar documentos manuscritos o pÃ¡ginas muy complejas a un VLM; el modelo no estÃ¡ diseÃ±ado para handwriting complejo.
- El OCR de tablas y formulas requiere el runtime compartido pg-ocr-shared-v1 v2.0.0; sin Ã©l, la salida se limita a texto por linea.
- Los benchmarks publicados de MDPBench en la model card indican 56,3 de media frente a 67,3 de PaddleOCR-VL 1.6; en documentos fotogrÃ¡ficos el rendimiento baja a 47,7, por debajo de soluciones basadas en VLM.
- La confianza en la cuantizaciÃ³n int8 puede variar segÃºn tipografÃ­a y calidad de escaneo; se recomienda fp16 en flujos sensibles a precisiÃ³n.
- No se publican detalles sobre sesgos, composiciÃ³n del dataset de entrenamiento ni posibles alucinaciones; al ser un modelo CTC no genera texto libre, pero puede omitir o confundir caracteres en pÃ¡ginas de baja calidad.
- No hay soporte documentado de GPU ni kernels optimizados (TensorRT, CUDA EP); la velocidad depende del rendimiento del CPU.
- El modelo tiene pocas descargas e interacciones (54 descargas, 0 likes en la fecha de consulta), lo que implica poca validaciÃ³n comunitaria.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-thai-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingÃ¼e: https://huggingface.co/loay/pg-ocr-multilingual-v1
- ColecciÃ³n PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset DocAtlas-Bench: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
- Dataset MDPBench: https://huggingface.co/datasets/Delores-Lin/MDPBench
- Baselines citados: https://huggingface.co/PaddlePaddle/PaddleOCR-VL | https://huggingface.co/allenai/olmOCR-2-7B-1025 | https://huggingface.co/lightonai/LightOnOCR-2-1B | https://huggingface.co/deepseek-ai/DeepSeek-OCR | https://huggingface.co/zai-org/GLM-OCR | https://github.com/PaddlePaddle/PaddleOCR
