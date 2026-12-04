# cursedhelm/PaddleOCR-VL-1.8-ONNX

## Resumen

PaddleOCR-VL-1.8-ONNX es una conversion no oficial a formato ONNX del modelo PaddleOCR-VL-1.8 de PaddlePaddle, un modelo de reconocimiento de elementos a nivel de documento de aproximadamente 0,9 mil millones de parametros. El repositorio lo publica el usuario cursedhelm con el objetivo de permitir la inferencia mediante ONNX Runtime sin necesidad de PyTorch ni de un servidor de modelos, algo especialmente util en aplicaciones de escritorio que usan `onnxruntime-node` u otros bindings ligeros. PaddlePaddle publica ya el modelo de layout en ONNX (PP-DocLayoutV4_onnx), pero no el modelo de reconocimiento, y este repositorio cubre ese hueco.

Los pesos son copias en fp32 sin modificar del modelo original; unicamente cambia el formato del grafo. La arquitectura combina un codificador visual de estilo SigLIP de 27 capas con un proyector de fusion 2x2 y un decodificador de texto de 18 capas con cache KV y cabeza LM, todo ello orientado a tareas de OCR, tablas y formulas sobre imagenes de documentos. El modelo base soporta ingles, chino y otros idiomas, y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque permite desplegar OCR de calidad en entornos sin GPU dedicada ni frameworks pesados, integrar el reconocimiento en pipelines nativos (Node.js, C++, Rust) mediante ONNX Runtime, y reutilizar el mismo modelo en multiples plataformas con un coste de infraestructura bajo. El repositorio ocupa 3,6 GB en total y su primera version mantiene fp32 en todo el grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: codificador visual SigLIP (27 capas) + proyector de fusion 2x2 + decodificador de texto (18 capas) con cache KV y cabeza LM |
| Parametros totales | Aproximadamente 0,9 mil millones (modelo base PaddleOCR-VL-1.8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp32 en esta version; el autor menciona posible fp16 en revisiones futuras |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), con ficheros `.onnx` y `.onnx_data`; tokenizer en JSON y plantilla de chat Jinja |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal compuesto por tres grafos ONNX independientes. El primero, `vision.onnx`, implementa un codificador visual de estilo SigLIP de 27 capas que procesa parches de 14x14 pixeles y aplica un proyector de fusion 2x2 que reduce la rejilla espacial, generando embeddings de 1024 dimensiones por token de imagen. El segundo, `embed_tokens.onnx`, contiene la tabla de embeddings de tokens (1024 dimensiones). El tercero, `decoder.onnx`, es un decodificador de texto de 18 capas con cache KV de 18 capas, atencion causal y cabeza LM que produce logits sobre un vocabulario de 103424 tokens. La posicion se codifica mediante RoPE 3D (temporal, altura, anchura), lo que permite alinear tokens de texto e imagen en un mismo espacio posicional.

El entrenamiento corresponde al modelo original PaddleOCR-VL-1.8 de PaddlePaddle; esta conversion no aporta informacion nueva sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La innovacion tecnica de esta version es el propio proceso de exportacion: el autor documenta con detalle las interfaces de cada grafo, las operaciones que debe realizar el host (redimensionado y normalizacion de imagen, interpolacion bilineal de posiciones, construccion de RoPE 2D axial, plantilla de prompt y gestion de posiciones de texto) y un arnes de paridad (`scripts/parity.py`) que compara la salida de ONNX Runtime en CPU con `transformers.generate()`. La decodificacion es greedy argmax y se detiene en el token EOS (id 2).

## Capacidades

- Reconocimiento optico de caracteres (OCR) a nivel de elemento sobre imagenes de documentos.
- Extraccion de tablas, formulas y texto estructurado mediante prompts de tarea especificos (por ejemplo, `OCR:`).
- Procesamiento de imagenes de una en una por llamada al codificador visual, con soporte de lotes de recortes mediante padding izquierdo y mascara de atencion por fila.
- Generacion de texto condicionada por imagen (pipeline image-text-to-text).
- Soporte multilingue limitado a ingles, chino y otros idiomas declarados por el modelo base.
- Capacidad de ejecucion sin PyTorch ni servidor de modelos, integrable en aplicaciones nativas mediante ONNX Runtime.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes en aplicaciones de escritorio: el modelo puede procesar imagenes de documentos y extraer texto estructurado directamente desde `onnxruntime-node`, sin depender de un servidor Python ni de PyTorch, lo que simplifica el empaquetado y reduce el tamano de la distribucion.
- Extraccion de tablas en herramientas de contabilidad: gracias a la tarea especifica de tabla y al presupuesto de pixeles del modelo base (hasta 1003520 pixeles), puede procesar tablas densas manteniendo la estructura de filas y columnas.
- Reconocimiento de formulas en entornos de investigacion: la tarea de formula del modelo base permite convertir imagenes de ecuaciones en notacion textual, util para digitalizar articulos cientificos en pipelines sin GPU.
- Procesamiento por lotes de recortes de documentos: la interfaz del decodificador admite lotes con padding izquierdo y mascara de atencion por fila, lo que permite procesar multiples regiones de un mismo documento en una sola pasada.
- Integracion en pipelines de CI/CD para validacion de documentos: al ejecutarse con ONNX Runtime en CPU, puede incorporarse a tareas automatizadas de verificacion de PDFs e imagenes sin aprovisionar GPU.
- Aplicaciones moviles o de borde con ONNX Runtime: el peso total de 3,6 GB en fp32 y la ausencia de dependencias de PyTorch facilitan el despliegue en dispositivos con recursos limitados, aunque el tamano sigue siendo considerable para movil.
- Preprocesado de corpus documentales para entrenamiento de otros modelos: el OCR puede alimentar pipelines de extraccion de texto que luego se usan para fine-tuning o indexacion semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona la existencia de un arnes de paridad y comprobaciones de velocidad (`scripts/parity.py` y `scripts/`), pero no se incluyen cifras numericas de MMLU, HumanEval, GSM8K ni de precision de OCR en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,6 GB en fp32, por lo que se requiere al menos esa cantidad de memoria (RAM o VRAM) para cargar los pesos, mas el espacio para activaciones y cache KV.
- GPU recomendadas: no especificadas en la informacion disponible; al ejecutarse con ONNX Runtime, puede usar CPU o GPU compatibles con los execution providers de ONNX Runtime (CUDA, DirectML, CoreML, etc.).
- Cabe en GPU de consumo: probablemente si, dado el tamano de 0,9B parametros en fp32 (aproximadamente 3,6 GB), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), `onnxruntime-node` para aplicaciones de escritorio, y cualquier runtime compatible con ONNX opset 17. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona comprobaciones de velocidad pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-ONNX (este) | ~0,9B | No disponible | Apache 2.0 | ONNX (opset 17) | Hugging Face, conversion no oficial |
| PaddleOCR-VL-1.8 (original) | ~0,9B | No disponible | Apache 2.0 | PyTorch / PaddlePaddle | Hugging Face, oficial |
| PP-DocLayoutV4_onnx | No disponible | No disponible | No disponible | ONNX | Hugging Face, oficial (solo layout) |
| Otros modelos OCR-VL de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al ecosistema PaddleOCR porque la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria. El modelo original y esta conversion comparten pesos y licencia; la diferencia principal es el formato y la dependencia de runtime.

## Limitaciones y advertencias

- Conversion no oficial: no es una release de PaddlePaddle y el autor advierte que las interfaces pueden cambiar en revisiones futuras (por ejemplo, fp16 dentro de los grafos).
- Version inicial en fp32: no hay versiones cuantizadas ni fp16 publicadas, lo que aumenta el uso de memoria y el tamano de distribucion.
- Idiomas limitados: solo se declaran ingles, chino y multilingue generico; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion: como modelo generativo, puede producir texto que no aparece en la imagen, especialmente en documentos con baja calidad o ruido.
- Sin datos de benchmarks publicados: no se puede verificar la precision del OCR ni comparar con alternativas de forma objetiva a partir de la informacion disponible.
- Dependencia de preprocesado en el host: el redimensionado, la normalizacion, la interpolacion de posiciones y la construccion de RoPE deben implementarse correctamente en el host; errores en estos pasos degradan la salida.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que limita la planificacion de documentos muy largos.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversion no oficial conviene verificar la licencia del modelo base y citar adecuadamente.
- Sin soporte documentado de tool calling ni agentes: no es adecuado para flujos que requieran function calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cursedhelm/PaddleOCR-VL-1.8-ONNX
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Modelo de layout ONNX oficial: https://huggingface.co/PaddlePaddle/PP-DocLayoutV4_onnx
