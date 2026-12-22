# local-inference-lab/PaddleOCR-VL-1.8-FLARE

## Resumen

PaddleOCR-VL-1.8-FLARE es una compilación optimizada del checkpoint `PaddlePaddle/PaddleOCR-VL-1.8`, un modelo vision-language de tipo OCR y parsing de documentos de aproximadamente 0.9B de parámetros desarrollado por PaddlePaddle y empaquetado por local-inference-lab como un núcleo HyperFlare para GPUs Blackwell SM120/SM121. El modelo resuelve el problema de extracción de texto, tablas y fórmulas en imágenes de documentos reales (escaneos coloreados, capturas de pantalla, recortes rotados, sellos sobre texto) con una huella de solo 1.8 GB en BF16 sin pérdida.

Su relevancia radica en la combinación de precisión de estado del arte en modelos pequeños (97.44 en OmniDocBench v1.6) con un rendimiento de 920-974 tok/s en un único stream y ~2,670 tok/s agregados con cuatro peticiones concurrentes, lo que lo hace adecuado para pipelines de digitalización a gran escala en hardware consumer y de estación de trabajo Blackwell. La arquitectura combina un codificador visual NaViT/SigLIP-SO400M de 27 capas, un merger 2×2 `mlp_AR` y un decodificador causal Ernie4.5-0.9B de 18 capas con mRoPE 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 27 capas NaViT / SigLIP-SO400M + merger 2×2 mlp_AR + decodificador causal Ernie4.5-0.9B de 18 capas con mRoPE 3D |
| Parametros totales | ~0.9B (según nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8,192 tokens de serving; prefill_chunk 6,144; hasta 10,240 patches |
| Tipos de cuantizacion | BF16 sin pérdida; receta de compilación soporta `--online-mxfp8` + SM120 FP8 |
| Idiomas soportados | no disponible (el upstream reporta 17 idiomas en MDPBench) |
| Licencia | Apache 2.0 |
| Formato de pesos | Núcleo HyperFlare SM120 con 25 payloads firmados y 981 kernels; checkpoint base en safetensors |

## Arquitectura y entrenamiento

El modelo es un vision-language encoder-decoder: el codificador visual sigue el diseño NaViT / SigLIP-SO400M con 27 capas y procesa parches de imagen, que se fusionan mediante un merger 2×2 `mlp_AR` antes de entrar en un decodificador causal Ernie4.5-0.9B de 18 capas con mRoPE 3D. El empaquetado FLARE añade optimizaciones específicas para SM120: preprocesado visual batcheado en GPU (bicubic + patchify con `MAX_VISION_BATCH=32`), prefill multimodal empaquetado con `vision_feature_slots`, megakernel cooperativo de decodificación de 18 capas con `B in {1,2,4}` y `paged_tma` con `head_dim=128` y PDL.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada. El modelo base es `PaddlePaddle/PaddleOCR-VL-1.8` (commit `7ce6ff8e4aac449e61f6086641912161b09216ae`), y esta versión FLARE no modifica los pesos: los exporta como núcleo firmado y verificado con `qualify.disposable_replay` (45/45 grafos de prefill empaquetado pasan verificación bit-exacta).

## Capacidades

- OCR de texto impreso y manuscrito en escaneos coloreados, capturas de pantalla, banners de baja resolución y recortes rotados o deformados.
- Reconocimiento de tablas complejas en HTML y fórmulas en LaTeX.
- Parsing de documentos con sellos superpuestos al texto y caracteres poco frecuentes sin colapsar ni alucinar.
- Prompts directos: `OCR:`, `Table Recognition:`, `Formula Recognition:`, `Chart Recognition:` sobre regiones recortadas o páginas de una columna.
- Soporte multilingüe (17 idiomas reportados en MDPBench upstream).
- Capacidades de visión-lenguaje de propósito general (pipeline `image-text-to-text`).
- Prefill multimodal empaquetado para procesar múltiples imágenes concurrentes en un solo paso.
- Decodificación cooperativa con grafos CUDA empaquetados (39 grafos residentes).

## Casos de uso

- Digitalización masiva de archivos escaneados: el modelo procesa páginas coloreadas, rotadas y con sellos a 920-974 tok/s por stream y ~2,670 tok/s con cuatro peticiones concurrentes, lo que permite ingerir lotes de documentos históricos en una sola GPU Blackwell.
- Extracción de tablas financieras a HTML: con el prompt `Table Recognition:` sobre recortes de tabla, el modelo genera HTML estructurado que puede postprocesarse a CSV o bases de datos; su puntuación de 97.44 en OmniDocBench v1.6 respalda la fidelidad en tablas complejas.
- Conversión de fórmulas científicas a LaTeX: el prompt `Formula Recognition:` sobre recortes de ecuaciones permite alimentar pipelines de edición matemática o bases de conocimiento técnico con salida LaTeX directamente utilizable.
- Procesamiento de capturas de pantalla y UI: el modelo está entrenado para capturas de interfaz y banners de baja resolución, por lo que sirve para extraer texto de screenshots en flujos de automatización de QA o accesibilidad.
- OCR multilingüe en documentos administrativos: con 17 idiomas evaluados en MDPBench (91.02), puede integrarse en sistemas de gestión documental que reciben formularios y contratos en varios idiomas sin cambiar de modelo.
- Pipeline de parsing de documentos en dos etapas: combinado con un detector de layout ligero como PP-DocLayoutV4, el modelo se usa para la fase de reconocimiento sobre regiones ya segmentadas, cubriendo páginas multi-columna con orden de lectura y rectificación de perspectiva.
- Servicio de OCR con alta concurrencia: los límites de serving (`max_concurrency = 64`, `image_concurrency = 32`) permiten desplegar el modelo como microservicio que atiende decenas de imágenes simultáneas en una RTX PRO 6000 Blackwell de 96 GB.

## Benchmarks y rendimiento

| Benchmark | PaddleOCR-VL-1.8-FLARE | Nemotron-3.5-Parse-FLARE | OvisOCR3-FLARE |
|---|---|---|---|
| OmniDocBench v1.6 | 97.44 | no disponible | 96.74 |
| Real5-OmniDocBench | 94.67 | no disponible | 93.63 |
| MDPBench (17 idiomas) | 91.02 | no disponible | 88.80 |
| Wild-OmniDocBench | 91.18 | no disponible | no disponible |
| ParseBench | no disponible | 75.20 | no disponible |
| Throughput C=1 BF16 | 920-974 tok/s | 2,078.9 tok/s | 605.1 tok/s |
| Throughput C=4 | ~2,670 tok/s | no disponible | no disponible |

Nota: los datos de throughput corresponden a ejecución en una NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB). Con `--online-mxfp8` el modelo alcanza 1,179.6 tok/s en C=1.

## Requisitos de hardware

- VRAM estimada: el núcleo ocupa 1.8 GB en BF16, más KV cache y buffers de visión; con contexto de 8,192 tokens y hasta 10,240 patches, el consumo total depende de la concurrencia (hasta 32 imágenes simultáneas).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (SM120, 96 GB) es el hardware de referencia validado; también soporta DGX Spark (GB10, SM121) y GB202.
- Cabe en GPU consumer Blackwell (RTX 50xx, SM120) por el tamaño reducido del núcleo, aunque el rendimiento máximo se ha medido en la RTX PRO 6000.
- Opciones de despliegue: runtime `flare run` de HyperFlare; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 920-974 tok/s en C=1 BF16, ~2,670 tok/s agregados en C=4, 1,179.6 tok/s en C=1 con MXFP8; escalado hasta C=32+ con upload RGB zero-copy y patchify bicúbico en GPU.

## Comparativa con modelos similares

| Modelo | Base y licencia | Arquitectura y tamaño | Velocidad C=1 BF16 | Contexto / patches | Punto fuerte |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-FLARE | PaddlePaddle/PaddleOCR-VL-1.8 (Apache 2.0) | 27L NaViT + 18L Ernie4.5-0.9B (1.8 GB) | 920-974 tok/s | 8,192 tok / 10,240 patches | Mejor precisión universal 0.9B y mayor throughput concurrente |
| Nemotron-3.5-Parse-FLARE | nvidia/Nemotron-3.5-Parse (openmdw-1.1) | C-RADIOv4-SO400M + 10L NoPE GQA + 1-step MTP (1.3 GB) | 2,078.9 tok/s | 16,384 tok / 13,312 patches | Parsing estructurado más rápido con bboxes y orden de lectura |
| OvisOCR3-FLARE | ATH-MaaS/OvisOCR3 (Apache 2.0) | 12L NaViT + 24L Qwen3.5-0.8B híbrido (1.7 GB) | 605.1 tok/s | 32,768 tok / 32,768 patches | Contexto más largo y 5-en-1 documental |

## Limitaciones y advertencias

- Para páginas multi-columna con bounding boxes, orden de lectura y rectificación de perspectiva, es necesario emparejarlo con un detector de layout ligero (por ejemplo, PP-DocLayoutV4); los prompts directos funcionan sobre regiones recortadas o páginas de una columna.
- No se ha publicado información sobre sesgos del modelo en la documentación disponible.
- Riesgo de alucinación en documentos degradados no cuantificado en la información proporcionada; la model card afirma que no colapsa ni alucina en entradas difíciles, pero no aporta métricas de tasa de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el núcleo HyperFlare está compilado específicamente para SM120/SM121 (Blackwell); no hay información sobre compatibilidad con GPUs anteriores (Ampere, Hopper).
- El despliegue está atado al runtime `flare run`; no se documentan exportaciones a GGUF, ONNX ni otros formatos.
- El repositorio tiene 46 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy limitada y poca validación comunitaria.
- La lista de idiomas soportados no está detallada en la información proporcionada; solo se menciona la evaluación en 17 idiomas de MDPBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/local-inference-lab/PaddleOCR-VL-1.8-FLARE
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Nemotron-3.5-Parse-FLARE: https://huggingface.co/local-inference-lab/Nemotron-3.5-Parse-FLARE
- OvisOCR3-FLARE: https://huggingface.co/local-inference-lab/OvisOCR3-FLARE
