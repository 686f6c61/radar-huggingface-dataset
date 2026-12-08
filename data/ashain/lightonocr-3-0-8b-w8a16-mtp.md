# Ashain/LightOnOCR-3-0.8B-W8A16-MTP

## Resumen

LightOnOCR-3-0.8B-W8A16-MTP es una compilación cuantizada de 8 bits del modelo OCR LightOnOCR-3-0.8B de LightOn, publicada por el usuario independiente Ashain. Sobre la base cuantizada W8A16 (producida con AutoRound y exportada a GPTQ) se ha añadido una capa de predicción multi-token (MTP) entrenada específicamente para predecir la salida del modelo base, lo que habilita decodificación especulativa en vLLM. El resultado es un OCR de documentos de aproximadamente 853 millones de parámetros que, según el autor, procesa páginas alrededor de dos veces más rápido que la versión de 8 bits sin MTP, con texto de salida idéntico en todas las pruebas realizadas.

El modelo resuelve la transcripción de imágenes de página a texto (document understanding): artículos científicos, tablas densas, gráficos de líneas, transcripciones y matemáticas manuscritas. Está construido sobre Qwen3.5-0.8B y hereda su arquitectura multimodal image-text-to-text, con una ventana de contexto configurada en 8192 tokens en los ejemplos de despliegue. Es relevante porque demuestra que la decodificación especulativa con una capa MTP de solo 20 millones de parámetros puede duplicar el throughput de un OCR pequeño en GPUs de consumo, sin degradar la fidelidad del texto.

La licencia es Apache 2.0, aunque el autor declara explícitamente no estar afiliado ni respaldado por LightOn. El repositorio ocupa 1,3 GB y está pensado para servirse con vLLM mediante una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text basada en Qwen3.5-0.8B, con capa MTP añadida para decodificacion especulativa |
| Parametros totales | 852.985.920 (modelo principal); capa MTP adicional de 20,45 M en bf16 (41 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion recomendada en vLLM); no se documenta el maximo nativo |
| Tipos de cuantizacion | W8A16 int8 (AutoRound + GPTQ); capa MTP en bf16; draft lm_head opcional en nvfp4 (o Marlin weight-only en GPUs sin FP4) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo principal es LightOnOCR-3-0.8B, un transformer multimodal construido sobre Qwen3.5-0.8B que recibe una imagen de página y genera texto sin prompt de sistema. La modificación de este repositorio consiste en una única capa MTP con el diseño de Qwen3.5 (una capa decoder con atención completa, sus normalizaciones y una proyección de entrada), de 20,45 M de parámetros mantenidos en bf16. Se inicializó desde los pesos `mtp.*` de Qwen/Qwen3.5-0.8B y se entrenó para predecir la propia salida de LightOnOCR-3-0.8B; los pesos del modelo principal no se modifican.

La cuantización W8A16 se generó con AutoRound y se exportó a GPTQ, dando lugar a la build intermedia Ashain/LightOnOCR-3-0.8B-W8A16-AutoRound-GPTQ. La innovación clave es la decodificación especulativa: vLLM propone varios tokens con la capa MTP y el modelo principal los verifica en un solo paso, de modo que un fallo de predicción solo cuesta tiempo y nunca altera el texto final. El autor no documenta el volumen de tokens ni la composición del dataset de entrenamiento de la capa MTP, ni si hubo RLHF o DPO.

## Capacidades

- Transcripción OCR de páginas completas a partir únicamente de la imagen, sin prompt de texto.
- Comprensión de documentos: artículos científicos a dos columnas, informes técnicos, tablas densas, gráficos de líneas, transcripciones de audiencias y matemáticas manuscritas.
- Procesamiento página a página con contexto de 8192 tokens, suficiente para la salida de una página densa.
- Decodificación especulativa mediante capa MTP, con 2 a 6 tokens especulados por paso de verificación.
- Servicio mediante API compatible con OpenAI (endpoint `/v1/chat/completions`), con entrada de imagen en base64.
- Procesamiento concurrente de varias páginas en vuelo (probado con 1, 2, 4 y 8 páginas simultáneas).
- No se documentan tool calling, function calling, capacidades de agente, audio ni modo thinking; la configuración recomendada desactiva el modo thinking.
- Capacidad multilingüe: no disponible; la model card declara únicamente inglés.

## Casos de uso

- Digitalización masiva de artículos científicos: el modelo transcribe páginas a dos columnas con tablas y fórmulas; en la prueba con el paper arXiv 2612.11687 alcanzó un 99,6% de palabras encontradas en las páginas sin figuras, procesando 10 páginas en 50 segundos con 4 tokens especulados.
- Extracción de tablas financieras o técnicas: al manejar tablas densas en las pruebas del autor, puede integrarse en pipelines de ingesta documental que convierten PDFs escaneados en texto estructurado.
- Procesamiento de informes técnicos extensos: con 32,5 páginas por minuto y 8 páginas en vuelo en una RTX 3050 Laptop, es adecuado para lotes de documentos en servidores modestos.
- Archivo y búsqueda documental: la transcripción fiel permite indexar el texto de PDFs escaneados en motores de búsqueda o sistemas RAG, enviando cada página como imagen sin prompt.
- Transcripción de material académico manuscrito: las pruebas incluyen matemáticas manuscritas, lo que lo hace útil para digitalizar apuntes o exámenes.
- Despliegue en estaciones de trabajo con GPU de consumo: al caber en 6 GB de VRAM con cuantización de 8 bits, permite OCR local en portátiles sin depender de servicios en la nube.
- Digitalización de transcripciones y actas: la prueba con una transcripción de audiencia sugiere uso en flujos administrativos o legales que requieren convertir documentos escaneados en texto editable.

## Benchmarks y rendimiento

Datos publicados por el autor, ejecutados en una RTX 3050 Laptop (6 GB) con vLLM 0.34.0 y decodificación greedy, sobre 13 páginas públicas:

| Configuracion | tokens/s | vs 8-bit simple | tokens por verificacion | texto identico al 8-bit |
|---|---:|---:|---:|---:|
| BF16 original, sin MTP | 86,1 | 0,76x | – | – |
| 8-bit simple, sin MTP | 113,9 | 1,00x | – | referencia |
| 8-bit + MTP, 2 conjeturas | 186,9 | 1,64x | 2,86 | 13 / 13 |
| 8-bit + MTP, 3 conjeturas | 210,1 | 1,84x | 3,70 | 13 / 13 |
| 8-bit + MTP, 4 conjeturas | 223,2 | 1,96x | 4,41 | 13 / 13 |
| 8-bit + MTP, 5 conjeturas | 232,0 | 2,04x | 5,06 | 13 / 13 |
| 8-bit + MTP, 6 conjeturas | 236,5 | 2,08x | 5,63 | 13 / 13 |
| 8-bit + MTP, 3 conjeturas, sin draft lm_head de 4 bits | 151,7 | 1,33x | 3,70 | 13 / 13 |

Tasa de aceptación con 4 conjeturas: primera conjetura 96%, dos primeras 88%, tres primeras 81%, las cuatro 75%.

Paper arXiv 2612.11687 (10 páginas, publicado un día antes de la subida del modelo, fuera de los datos de entrenamiento):

| Configuracion | paginas/min | tiempo 10 paginas | palabras encontradas (paginas sin figura) | texto identico a BF16 |
|---|---:|---:|---:|---:|
| BF16 original | 4,7 | 127 s | 99,6% | referencia |
| 8-bit simple | 6,2 | 96 s | 99,6% | 10 / 10 |
| 8-bit + MTP, 4 conjeturas | 12,0 | 50 s | 99,6% | 10 / 10 |

Concurrencia sobre 23 páginas públicas:

| Paginas en vuelo | 1 | 2 | 4 | 8 |
|---|---:|---:|---:|---:|
| 8-bit simple, paginas/min | 7,6 | 12,4 | 17,4 | 22,7 |
| 8-bit + MTP (4 conjeturas), paginas/min | 14,7 | 21,9 | 27,9 | 32,5 |
| Ganancia de MTP | 1,93x | 1,77x | 1,60x | 1,43x |

## Requisitos de hardware

- VRAM estimada: el autor ejecutó el modelo en una RTX 3050 Laptop con 6 GB usando `--gpu-memory-utilization 0.80 --max-num-seqs 8`; el repo ocupa 1,3 GB en disco, por lo que la inferencia en 8 bits cabe holgadamente en GPUs de 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB para la configuración probada; GPUs con hardware FP4 (por ejemplo, generaciones recientes de NVIDIA) se benefician del draft lm_head en nvfp4 nativo; en GPUs sin FP4, vLLM usa el kernel Marlin weight-only, como en la RTX 3050.
- Cabe en GPU de consumo: sí, la RTX 3050 Laptop de 6 GB es la referencia de las pruebas.
- Despliegue: vLLM 0.34.0 con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 4, "draft_lm_head_quantization": "nvfp4"}'`; sin esa opción el modelo funciona como 8-bit simple. También es cargable con transformers (librería declarada). No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 223,2 tokens/s con una página en vuelo y 4 conjeturas en la RTX 3050; 32,5 páginas/min con 8 páginas concurrentes; 50 segundos para un paper de 10 páginas.
- Recomendaciones de preprocesado: renderizar PDFs a 400 DPI y redimensionar el lado más largo a 2048 px.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LightOnOCR-3-0.8B-W8A16-MTP (este) | 853 M + 20,45 M MTP | 8192 (config. vLLM) | Apache 2.0 | Hugging Face; autor independiente | 8-bit GPTQ + MTP, 1,96x frente al 8-bit simple en RTX 3050 |
| lightonai/LightOnOCR-3-0.8B | no disponible | no disponible | no disponible | Hugging Face (oficial) | Modelo base sin cuantizar; 86,1 tokens/s en la prueba del autor |
| Ashain/LightOnOCR-3-0.8B-W8A16-AutoRound-GPTQ | 853 M | no disponible | Apache 2.0 | Hugging Face | Build 8-bit sin MTP; 113,9 tokens/s en la misma prueba |

No se dispone de datos de benchmarks comparativos con otros modelos OCR en la información proporcionada.

## Limitaciones y advertencias

- El texto dibujado dentro de figuras (etiquetas de diagramas, números de gráficos) no se transcribe: se escribe un marcador de imagen, lo que reduce la puntuación al 93,1% sobre las 10 páginas del paper de prueba.
- Los únicos fallos detectados en las pruebas fueron números de página, pequeños números de referencia circulados y una fórmula almacenada de forma inusual en el PDF; el 0,1% de las palabras de salida no estaban en el texto del PDF.
- Solo se declara soporte de inglés; no hay datos sobre otros idiomas.
- El modo thinking está desactivado en la configuración recomendada; no se documentan capacidades de razonamiento explícito, tool calling ni agentes.
- El autor no está afiliado ni respaldado por LightOn; la calidad del mantenimiento y las actualizaciones depende de un publicador independiente.
- La capa MTP se entrenó para predecir la salida del modelo base; la ganancia de velocidad se reduce con alta concurrencia (1,43x con 8 páginas en vuelo) y desaparece si no se activa `--speculative-config`.
- El uso del draft lm_head en nvfp4 depende de hardware FP4; sin él, la ganancia baja a 1,33x con 3 conjeturas.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad más allá de las comparaciones palabra a palabra con el texto embebido en los PDFs de prueba.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base lightonai/LightOnOCR-3-0.8B antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashain/LightOnOCR-3-0.8B-W8A16-MTP
- Build 8-bit sin MTP: https://huggingface.co/Ashain/LightOnOCR-3-0.8B-W8A16-AutoRound-GPTQ
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Pesos MTP de origen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper citado (arXiv 2612.11687): https://arxiv.org/abs/2612.11687
- Paper citado (arXiv 2601.14251): https://arxiv.org/abs/2601.14251
