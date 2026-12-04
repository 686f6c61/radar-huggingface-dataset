# moonbox-dev/PaddleOCR-VL-1.6-TensorRT

## Resumen

PaddleOCR-VL-1.6-TensorRT es una compilación a motores TensorRT del modelo PaddleOCR-VL-1.6, un VLM de 0,9 mil millones de parámetros especializado en parsing de documentos. Lo publica moonbox-dev, que genera los motores a partir de los grafos ONNX en fp16 del modelo original de PaddlePaddle. El objetivo es ejecutar OCR y análisis de documentos en GPUs NVIDIA consumer (RTX 30, 40 y 50) sin necesidad de PyTorch ni ONNX Runtime, reduciendo el tiempo de inferencia por página.

El modelo base combina un codificador visual SigLIP de estilo NaViT con resolución dinámica y el modelo de lenguaje ERNIE-4.5-0.3B, y está orientado a extraer texto, tablas, fórmulas y gráficos en más de 100 idiomas. Esta compilación mantiene esa funcionalidad pero la empaqueta como motores TensorRT version-compatible (TensorRT 10.x desde 10.13) y hardware-compatible (Ampere y posteriores), de modo que no hay que reconstruir los motores para cada GPU.

La relevancia actual está en el despliegue: el paquete completo ocupa 2,0 GB y el proceso de benchmark alcanzó un pico de 4,3 GB de memoria (incluida la GPU), lo que lo hace viable en tarjetas de gama media. El autor reporta 0,58 s por página en fp16, frente a 0,72 s de la build ONNX fp16, con texto idéntico en 12 de 12 páginas y CER del 0,0 %.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM de parsing de documentos: codificador visual SigLIP estilo NaViT con resolución dinámica + LLM ERNIE-4.5-0.3B |
| Parámetros totales | 0,9 mil millones (modelo base PaddleOCR-VL-1.6) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (única precisión publicada en este repositorio) |
| Idiomas soportados | más de 100 idiomas (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | motores TensorRT (`.engine`) generados desde grafos ONNX fp16; incluye tokenizer, chat template y scripts de pipeline |

## Arquitectura y entrenamiento

El modelo base es un VLM de 0,9B parámetros compuesto por un codificador visual SigLIP con resolución dinámica al estilo NaViT y el modelo de lenguaje ERNIE-4.5-0.3B. El codificador recibe la imagen como parches de 14×14 píxeles y produce embeddings de 1024 dimensiones; las posiciones 2D de RoPE se pasan como entrada al motor (`arange(max(h, w))`) porque el grafo original las calcula con un `Range` en fp32 convertido a fp16 que TensorRT 10.13 no puede compilar.

Esta publicación no entrena el modelo: recompila los grafos ONNX fp16 en motores TensorRT. Los motores se construyen con compatibilidad de hardware (Ampere y posteriores: RTX 30, 40 y 50) y de versión (cualquier TensorRT 10.x desde 10.13 mediante su runtime ligero), lo que sacrifica algo de velocidad frente a un motor compilado para una GPU concreta pero evita reconstrucciones. El pipeline replica el `pipeline.py` de la build ONNX (processor y `generate` greedy) ejecutando cada grafo como motor. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- OCR de texto en imágenes de documentos, con tarea por defecto `OCR:`.
- Reconocimiento de tablas mediante la tarea `Table Recognition:`.
- Reconocimiento de fórmulas mediante la tarea `Formula Recognition:`.
- Parsing de gráficos y estructura de documentos.
- Procesamiento multilingüe en más de 100 idiomas.
- Entrada imagen-texto con generación de texto (pipeline `image-text-to-text`).
- Ejecución sin PyTorch ni ONNX Runtime: solo TensorRT, Polygraphy, numpy, tokenizers y Pillow.
- Interfaz programática (`PaddleOCRVLTrt`) y CLI (`pipeline_trt.py page.png out.md`).
- No se documenta soporte de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Digitalización masiva de archivos: el modelo procesa páginas una a una a 0,58 s por página en fp16, lo que permite lotes grandes en una sola RTX 30/40/50 sin recompilar motores.
- Extracción de tablas de informes financieros: la tarea `Table Recognition:` convierte tablas en imágenes a formato estructurado para su carga en bases de datos.
- Conversión de artículos científicos a Markdown: la tarea `Formula Recognition:` y el OCR general permiten reconstruir texto y fórmulas LaTeX de PDFs escaneados.
- Facturación y gestión documental: extracción de campos de facturas y albaranes en pipelines de back office, con despliegue en GPUs consumer de bajo coste.
- Atención al cliente con documentos adjuntos: integración en un servicio que recibe imágenes de documentos y devuelve texto estructurado, aprovechando que el runtime no requiere PyTorch y reduce dependencias.
- Procesamiento en el borde o en estaciones de trabajo: el pico de 4,3 GB de memoria permite ejecutar el pipeline en equipos con una única GPU de gama media.
- Archivística multilingüe: digitalización de fondos en más de 100 idiomas sin cambiar de modelo.

## Benchmarks y rendimiento

| Métrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| CER | 0,0 % / 0,0 % | 0,0 % / 0,0 % |
| Páginas con texto idéntico | 12 / 12 | referencia |
| Tiempo por página | 0,58 s | 0,72 s |
| Pico de memoria del proceso (incluida GPU) | 4,3 GB | 4,4 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el benchmark reporta un pico de 4,3 GB de memoria del proceso, incluida la memoria de GPU; los motores ocupan 2,0 GB en disco.
- GPU recomendadas: cualquier NVIDIA Ampere o posterior (RTX 30, 40 y 50 series); los motores son hardware-compatible y version-compatible con TensorRT 10.x desde 10.13.
- Cabe en GPU consumer: sí, en RTX 30-series y superiores; no se documenta soporte para GPUs anteriores a Ampere.
- Opciones de despliegue: TensorRT 10.13 (`tensorrt-cu12` o `tensorrt-lean-cu12`) más Polygraphy, numpy, tokenizers y Pillow; no requiere PyTorch ni ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,58 s por página en fp16 según el benchmark del autor; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.6-TensorRT (esta ficha) | 0,9B | no disponible | Apache 2.0 | Motores TensorRT, sin PyTorch | 0,58 s/página en fp16; Ampere o superior |
| PaddleOCR-VL-1.6 (base, PaddlePaddle) | 0,9B | no disponible | Apache 2.0 | Pesos originales del modelo base | Referencia de funcionalidad; esta build es su cuantización a TensorRT |
| Build ONNX fp16 del mismo modelo | 0,9B | no disponible | Apache 2.0 | ONNX Runtime | 0,72 s/página; 4,4 GB de pico de memoria |

No se dispone de datos de benchmarks comparativos con otros modelos de OCR/VLM en la información proporcionada.

## Limitaciones y advertencias

- Solo se publica la precisión fp16; no hay builds int8 ni fp32 en este repositorio, lo que limita el ajuste fino de rendimiento.
- Los motores requieren GPU NVIDIA Ampere o posterior y TensorRT 10.x desde 10.13; no funcionan en GPUs anteriores ni con versiones más antiguas del runtime.
- La compatibilidad de hardware y versión implica una ligera pérdida de velocidad frente a motores compilados para una GPU concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de OCR, los errores se manifestarían como transcripciones incorrectas, especialmente en imágenes de baja calidad.
- No se especifican la longitud de contexto ni los idiomas exactos soportados más allá de "más de 100 idiomas".
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base PaddleOCR-VL-1.6.
- No se documenta soporte de tool calling, agentes ni modo thinking; el uso previsto es parsing de documentos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/PaddleOCR-VL-1.6-TensorRT
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Referencia arXiv citada en los tags: arxiv:2606.03264 (no verificada en la información disponible)
