# Grimlabs/MajoranaOCR-00-FP8

## Resumen

MajoranaOCR-00-FP8 es la version cuantizada en FP8 (formato E4M3) de MajoranaOCR-00, un modelo vision-language especializado en OCR y parseo de documentos desarrollado por Grimlabs LLC. Se deriva a su vez de ATH-MaaS/OvisOCR3 (licencia Apache-2.0) y mantiene la misma arquitectura, prompts y superficie de capacidades que la version bf16 de referencia, con 852.985.920 parametros totales segun los metadatos del Hub.

El modelo resuelve la conversion de imagenes de paginas y documentos a Markdown estructurado, con soporte de vLLM y cuantizacion FP8 autodetectada por el motor de inferencia. La cuantizacion afecta a las 236 capas Linear con pesos E4M3 por tensor y escalas de activacion dinamicas, mientras que el `lm_head`/embedding atado permanece en bf16. El resultado son unos 1,0-1,1 GB de pesos (-36% frente a bf16) y una mejora de throughput de 1,84x paginas/s en el benchmark registrado.

Es relevante ahora porque demuestra que un modelo OCR de menos de 1.000 millones de parametros puede alcanzar 96,33 puntos globales en el protocolo OmniDocBench v1.6 (331 paginas) corriendo en una GPU consumer de 12 GB como la RTX 4070, con 2,00 s/pagina en modo greedy y batch 8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (tag `qwen3_5` en el Hub); 236 capas Linear cuantizadas |
| Parametros totales | 852.985.920 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuracion de inferencia de ejemplo usa `max_num_batched_tokens=8192` y `max_tokens=16384`, pero no se declara la ventana de contexto) |
| Tipos de cuantizacion | FP8 E4M3 por tensor con escalas de activacion dinamicas (W8A8); `lm_head`/embedding en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (© Grimlabs LLC) |
| Formato de pesos | safetensors (libreria `transformers`, repo de 1,1 GB) |

## Arquitectura y entrenamiento

MajoranaOCR-00-FP8 es un modelo image-text-to-text derivado de ATH-MaaS/OvisOCR3, con arquitectura de vision-language transformer identificada en el Hub con el tag `qwen3_5`. La cuantizacion FP8 E4M3 se aplica a las 236 capas Linear con pesos por tensor y escalas de activacion dinamicas, dejando el `lm_head` y el embedding atado en bf16. El motor vLLM detecta automaticamente la configuracion `fp8` desde el config del modelo, sin flags adicionales.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card indica que los corpus de benchmark (OmniDocBench) se usan solo para evaluacion y nunca para entrenamiento. El modelo se distribuye con ficheros de prompt congelados en el directorio `prompts/` (por ejemplo, `prompts/document_markdown.txt`), lo que fija el protocolo de inferencia de referencia: decodificacion greedy (temperatura 0) de extremo a extremo.

## Capacidades

- Generacion de texto a partir de imagenes de documentos (pipeline `image-text-to-text`).
- OCR y parseo de documentos a Markdown estructurado, con prompts congelados incluidos en el repositorio.
- Procesamiento de paginas de alta resolucion: el ejemplo oficial limita los pixeles por pagina a un maximo de 8.294.400 y un minimo de 448.
- Soporte de multiples imagenes por prompt (`limit_mm_per_prompt={"image": 2}` en el ejemplo).
- Compatible con endpoints y con vLLM; cuantizacion FP8 autodetectada.
- Integracion con Grimlabs Harness, que mejora el resultado global de 96,33 a 97,87 en el subconjunto de 331 paginas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo thinking.

## Casos de uso

- Digitalizacion masiva de archivo documental: el modelo convierte paginas escaneadas a Markdown en 2,00 s/pagina con batch 8 en una RTX 4070, lo que permite procesar lotes de cientos de paginas en una sola GPU consumer.
- Extraccion de tablas y estructura de documentos financieros o administrativos: el protocolo OmniDocBench v1.6 evalua precisamente parseo de documentos, y el modelo alcanza 96,33 puntos globales, adecuado para pipelines de ingestion de facturas y formularios.
- Pipeline de RAG sobre documentos corporativos: al emitir Markdown limpio, la salida se puede trocear y indexar directamente sin post-procesado pesado, y el throughput de 714 tokens/s en FP8 acelera la ingestion.
- Procesamiento en el borde o en estaciones de trabajo con GPU de 12 GB: con 1,17 GiB de pesos y 7,12 GiB de cache KV a utilizacion 0.85, cabe en tarjetas como la RTX 4070 sin depender de servidores A100/H100.
- Servicio de OCR como API compatible con endpoints: el tag `endpoints_compatible` y la carga directa en vLLM permiten desplegarlo detras de un servidor de inferencia estandar.
- Evaluacion comparativa de calidad OCR en entornos de investigacion: los prompts congelados y la decodificacion greedy hacen que los resultados sean reproducibles con el scorer oficial de OmniDocBench.
- Automatizacion documental con el Grimlabs Harness: el harness se ejecuta de forma identica alrededor del build FP8 y eleva el resultado global a 97,87 en el subconjunto evaluado.

## Benchmarks y rendimiento

Mediciones registradas en una RTX 4070 (12 GB), vLLM 0.22.1, decodificacion greedy, batch 8 y paginas limitadas a 8.294.400 pixeles:

| Medicion | FP8 (este repo) | bf16 (referencia) |
|---|---|---|
| Throughput Markdown en batch | 0,56 paginas/s (714 tokens/s de salida) | 0,30 paginas/s (469 tokens/s de salida) |
| Pasada Markdown, protocolo de 331 paginas | 2,00 s/pagina | 2,07 s/pagina |
| OmniDocBench v1.6, subconjunto de 331 paginas | 96,33 global | 96,75 global |
| Con Grimlabs Harness | 97,87 global | no disponible |
| Peso de los pesos | 1,1 GB (E4M3 por tensor) | 1,7 GB (bf16) |
| VRAM del motor (utilizacion 0.85) | 1,17 GiB pesos, 7,12 GiB cache KV | 1,72 GiB pesos, 6,68 GiB cache KV |

La cuantizacion FP8 supone una perdida de 0,42 puntos en el protocolo OmniDocBench v1.6 a cambio de 1,84x paginas/s en el benchmark registrado.

## Requisitos de hardware

- VRAM estimada: 1,17 GiB para pesos y 7,12 GiB para cache KV con utilizacion 0.85 en el motor vLLM; el repo pesa 1,1 GB en disco.
- GPU recomendadas: RTX 4070 (12 GB) es la plataforma de referencia medida; el calculo W8A8 se beneficia de hardware SM89 (Ada) o superior.
- Cabe en GPU consumer: si, en tarjetas de 12 GB como la RTX 4070. En GPUs Ada, si los workspaces de activacion agotan memoria a utilizacion 0.85, la model card recomienda `gpu_memory_utilization=0.80` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.
- Opciones de despliegue: vLLM 0.22.1 (soporte nativo, cuantizacion FP8 autodetectada); tambien es compatible con `transformers` y con endpoints.
- Latencia y throughput: 2,00 s/pagina en el protocolo de 331 paginas; 0,56 paginas/s y 714 tokens/s de salida en batch 8 con greedy decoding.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MajoranaOCR-00-FP8 | 852.985.920 | no disponible | 96,33 OmniDocBench v1.6 (331 paginas); 97,87 con Harness | Apache-2.0 | Hugging Face, vLLM |
| MajoranaOCR-00 (bf16) | no disponible (mismo modelo base) | no disponible | 96,75 OmniDocBench v1.6; 0,30 paginas/s | Apache-2.0 | Hugging Face |
| ATH-MaaS/OvisOCR3 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de contexto de ATH-MaaS/OvisOCR3 en la informacion proporcionada, por lo que no se puede comparar su rendimiento numerico con el de MajoranaOCR-00-FP8.

## Limitaciones y advertencias

- La cuantizacion FP8 introduce una perdida medible de calidad: 96,33 frente a 96,75 en OmniDocBench v1.6 (-0,42 puntos).
- El modelo esta especializado en OCR y parseo de documentos; no se documentan capacidades generales de razonamiento, codigo, matematicas ni tool calling.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- La longitud de contexto no esta declarada en la informacion disponible; los parametros de inferencia del ejemplo (`max_num_batched_tokens=8192`, `max_tokens=16384`) no equivalen a una especificacion oficial de ventana.
- En GPUs Ada (SM89) puede ser necesario reducir `gpu_memory_utilization` a 0.80 y activar `expandable_segments` para evitar OOM en los workspaces de activacion.
- El modelo es un derivado de ATH-MaaS/OvisOCR3 bajo Apache-2.0; el aviso upstream se incluye en el repositorio y debe conservarse en redistribuciones.
- Los corpus de benchmark (OmniDocBench) se usan solo para evaluacion; no hay indicacion de que se hayan usado en entrenamiento, pero tampoco se detalla la composicion del dataset de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grimlabs/MajoranaOCR-00-FP8
- Modelo de referencia bf16: https://huggingface.co/Grimlabs/MajoranaOCR-00
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- Technical Report (PDF en el repo): https://huggingface.co/Grimlabs/MajoranaOCR-00/blob/main/MajoranaOCR-00_Technical_Report.pdf
- Grimlabs Harness (repositorio): https://github.com/grimlabs-llc/ocr-harness
