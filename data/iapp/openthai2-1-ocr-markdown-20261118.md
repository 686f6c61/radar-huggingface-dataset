# iapp/OpenThai2.1-OCR-Markdown-20261118

## Resumen

OpenThai2.1-OCR-Markdown-20261118 es un modelo de visión-lenguaje especializado en el parseo de documentos tailandeses e ingleses a Markdown, desarrollado por iapp (iApp Technology) bajo el paraguas del proyecto OpenThai (anteriormente OpenThaiGPT). Se trata de un fine-tune del modelo NVIDIA Nemotron-3.5-Parse, un transformer de tipo image-text-to-text de aproximadamente 630 millones de parámetros, que conserva la arquitectura, las cajas de layout, las clases de bloque, el orden de lectura y el stack de servicio del modelo base.

El modelo resuelve un problema concreto: convertir páginas de documentos (escaneos, PDF, fotografías de móvil y capturas de pantalla) en Markdown estructurado, con las tablas exportadas como HTML con `rowspan` y `colspan`, y las fórmulas como bloques `$$...$$`. Su especialización en tailandés lo diferencia de alternativas genéricas, y su tamaño reducido (0,6B) permite desplegarlo con latencia baja en una sola GPU.

Es relevante ahora porque la model card reporta mejoras frente a Typhoon OCR V2 0.8B en documentos tailandeses con tablas (95,0 frente a 89,0) y en texto impreso tailandés (90,55 frente a 85,06), además de un rendimiento superior en velocidad gracias a la decodificación especulativa con DFlash2. La licencia es openmdw-1.1, con restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer image-text-to-text (Nemotron Parse), con cabeza de draft integrada y soporte de decodificación especulativa DFlash2 |
| Parametros totales | 630.800.504 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la configuración de servicio de referencia usa `--max-model-len 16384` |
| Tipos de cuantizacion | No disponible (el repo incluye pesos safetensors y ONNX; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | openmdw-1.1 (etiquetada como `license: other` en Hugging Face) |
| Formato de pesos | safetensors y ONNX; incluye drafter DFlash2 en el subdirectorio `dflash2/` |
| Modelo base | nvidia/Nemotron-3.5-Parse |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 7,8 GB |
| Descargas | 159.391 |
| Likes | 71 |
| Fecha de creacion | 2026-11-09 |
| Fecha de actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo es un fine-tune de NVIDIA Nemotron-3.5-Parse, un transformer multimodal de tipo image-text-to-text que procesa una imagen de página y genera una secuencia de Markdown junto con metadatos estructurados (cajas delimitadoras, clases de bloque y orden de lectura). La arquitectura conserva el stack de inferencia del modelo base, lo que permite ejecutarlo con la clase `DocumentParser` del paquete `nemotron_parse` servida mediante vLLM.

El entrenamiento se realizó por ajuste fino sobre el modelo base con datos de documentos tailandeses e ingleses. La model card indica que la versión 2.2 (sucesora de esta 2.1) se entrenó adicionalmente con 9.000 fotografías de móvil simuladas con inclinación pronunciada y capturas de pantalla fotografiadas. No se especifica el número total de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la integración de DFlash2, un drafter de bloques de NVIDIA que acelera la decodificación especulativa (32 tokens especulativos), reduciendo el tiempo por página de unos 2,6 s sin drafting a 0,51 s en una H100, sin pérdida apreciable de precisión según los datos reportados.

## Capacidades

- Conversión de páginas de documentos a Markdown estructurado, con tablas exportadas como HTML (`rowspan`/`colspan`) y fórmulas como `$$...$$`.
- Extracción de layout: devuelve cajas delimitadoras y una clase por bloque, en orden de lectura.
- OCR de texto impreso en tailandés e inglés.
- Procesamiento de tablas complejas en documentos tailandeses.
- Manejo de fotografías de móvil, con dos pasos opcionales desactivados por defecto: orientación automática de páginas giradas o invertidas y aplanado (dewarp) de fotos curvadas o inclinadas.
- Procesamiento de escaneos, PDF y capturas de pantalla sin pasos adicionales.
- Inferencia por lotes: la model card reporta tiempos para 16 páginas simultáneas.
- Decodificación especulativa opcional con DFlash2 para reducir latencia.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes; el modelo está orientado exclusivamente al parseo de documentos.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo convierte escaneos de documentos con tablas en Markdown con HTML embebido, preservando la estructura de filas y columnas, lo que facilita su indexación y búsqueda posterior.
- Extracción de datos de facturas y formularios: gracias a la salida de bloques con cajas y clases, se pueden aislar regiones concretas (importes, fechas, direcciones) y mapearlas a campos estructurados en un pipeline ETL.
- Construcción de bases de conocimiento RAG sobre corpus documentales en tailandés: el Markdown generado, con orden de lectura correcto, sirve directamente como texto de entrada para chunking y embeddings.
- Procesamiento de fotografías de documentos tomadas con móvil en campo: con los pasos opcionales de orientación y dewarp activados, el modelo corrige páginas giradas o curvadas antes del parseo, un escenario habitual en inspecciones o trámites sobre el terreno.
- Automatización de ingesta documental en producción: el despliegue con vLLM y DFlash2 permite procesar páginas en aproximadamente 0,51 s en una H100, adecuado para lotes de miles de páginas; la model card reporta 0 páginas fallidas de 2.270.
- Extracción de tablas de informes financieros o técnicos en tailandés: el modelo obtiene 95,0 en documentos tailandeses con tablas, lo que lo hace apto para digitalizar estados financieros o tablas de especificaciones.
- Procesamiento de documentación bilingüe tailandés-inglés: al soportar ambos idiomas, puede emplearse en organizaciones que operan con documentación mixta sin necesidad de dos pipelines separados.

## Benchmarks y rendimiento

Los datos provienen de la model card, que compara OpenThai2.2 0.6B (versión sucesora de la 2.1) con Typhoon OCR V2 0.8B. No se han publicado en la información disponible resultados desagregados específicos para la versión 2.1.

| Benchmark | OpenThai2.2 0.6B | Typhoon OCR V2 0.8B | Resultado |
|---|---|---|---|
| Documentos tailandeses con tablas | 95,0 | 89,0 | Victoria (+6,0) |
| Texto impreso tailandés (12 conjuntos) | 90,55 | 85,06 | Victoria (+5,5) |
| ThaiOCRBench tables | 67,9 | 67,9 | Empate |
| Fotos de móvil (MDPBench) | 86,1 | 84,7 | Empate |
| Fotos solo en tailandés | 84,4 | 81,0 | Empate |
| Páginas fallidas | 0 de 2.270 | No disponible | — |
| Velocidad, una página a la vez | 0,51 s | 1,71 s | 3,4× más rápido |
| Velocidad, 16 páginas a la vez | 2,35 s | 4,70 s | 2,0× más rápido |
| olmOCR-bench | 72,4 | 81,7 | Derrota |
| OmniDocBench v1.6 | 77,9 | 89,4 | Derrota |
| SEA-DocBench (page error) | 0,124 | 0,108 | Derrota |

Los intervalos de confianza al 95% reportados: documentos con tablas +2,8 a +9,8; texto tailandés +4,0 a +7,1; ThaiOCRBench tables −3,9 a +4,1; MDPBench −0,9 a +3,6; fotos tailandesas −0,1 a +6,8. Las mediciones de velocidad se realizaron en una H100, con servidores alternados y modelos draft propios (DFlash2 de 32 tokens para OpenThai; cabeza EAGLE-3 de 3 tokens para Typhoon).

## Requisitos de hardware

- VRAM estimada: con 630,8 millones de parámetros en precisión completa (fp16), los pesos ocupan aproximadamente 1,3 GB; el repositorio completo es de 7,8 GB, incluyendo pesos ONNX y el drafter. La VRAM real de inferencia con vLLM depende de la longitud de contexto y del número de imágenes concurrentes; no se detalla en la información disponible.
- GPU recomendadas: la model card reporta mediciones en NVIDIA H100. No se especifican requisitos mínimos ni resultados en otras GPU.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la información disponible, aunque el tamaño del modelo (0,6B) sugiere que podría caber en tarjetas con 8 GB o más; este dato no está verificado.
- Despliegue: vLLM es el método documentado (`vllm serve ./OpenThai2.2-OCR-Markdown --served-model-name nemotron-parse --trust-remote-code`), con Linux o WSL2 en Windows. Para DFlash2 se requiere vLLM 0.34.0 o una build con soporte nativo de Nemotron Parse y DFlash2. El cliente se instala con el extra `[client]` y se usa mediante `DocumentParser`. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,51 s por página en una H100 con DFlash2 (una página a la vez), 2,35 s para 16 páginas simultáneas. Sin drafting, aproximadamente 2,6 s por página. Los pasos opcionales de orientación y dewarp añaden 0,7 s y 0,45 s de CPU respectivamente para una foto de 12 megapíxeles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1/2.2-OCR-Markdown | 0,6B | No disponible (servicio a 16384) | 95,0 en docs tailandeses con tablas; 90,55 en texto tailandés | openmdw-1.1 | Hugging Face (iapp) |
| Typhoon OCR V2 | 0,8B | No disponible | 89,0 en docs tailandeses con tablas; 81,7 en olmOCR-bench; 89,4 en OmniDocBench v1.6 | No disponible | Hugging Face (SCB 10X) |
| NVIDIA Nemotron-3.5-Parse | No disponible | No disponible | Modelo base; sin cifras desagregadas en la información | No disponible | Hugging Face (nvidia) |

OpenThai se impone en documentos tailandeses con tablas y texto impreso tailandés, mientras que Typhoon OCR V2 es superior en inglés, fórmulas y benchmarks generales de parseo (olmOCR-bench, OmniDocBench). La elección depende del idioma y del tipo de documento predominante.

## Limitaciones y advertencias

- Idiomas limitados a tailandés e inglés; no se documenta soporte para otras lenguas.
- Las fórmulas matemáticas son el punto más débil: 77,9 en OmniDocBench v1.6 frente a 89,4 de Typhoon OCR V2.
- Rendimiento inferior en documentos en inglés y en benchmarks de parseo general (olmOCR-bench 72,4 frente a 81,7).
- La licencia openmdw-1.1 está etiquetada como `license: other`; es necesario revisar sus términos en el enlace oficial antes de un uso comercial.
- Las mejoras de fotografía de móvil (orientación y dewarp) están desactivadas por defecto y requieren dependencias adicionales (onnxruntime, opencv-python-headless, pyclipper) y modelos auxiliares (UVDoc de 32 MB y OpenThai2.2-OCR-Text de 8 MB).
- Con DFlash2, algunas builds de vLLM devuelven el carácter tailandés ำ como dos caracteres; `DocumentParser` lo recompone con `standard_output=True` (por defecto), pero conviene verificar la salida si se usa otro cliente.
- El nombre del directorio del modelo no debe contener la palabra "dflash", ya que vLLM infiere el método de drafting a partir de la ruta.
- Los datos de benchmarks corresponden a la versión 2.2; para la 2.1 solo se reportan cifras parciales (94,0 en docs con tablas, 90,24 en texto tailandés, 69,5 en ThaiOCRBench tables).
- No se documentan sesgos específicos ni tasas de alucinación; como modelo OCR, el riesgo principal es la transcripción incorrecta de caracteres o la omisión de bloques, no la generación libre de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.1-OCR-Markdown-20261118
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Guía de ejecución (inglés): https://iapp.co.th/en/blog/openthai2p0-ocr-how-to-run
- Guía de ejecución (tailandés): https://iapp.co.th/blog/openthai2p0-ocr-how-to-run
- Guía de ejecución (chino): https://iapp.co.th/zh-CN/blog/openthai2p0-ocr-how-to-run
- Modelo de orientación auxiliar: https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Modelo de dewarp auxiliar (UVDoc): https://huggingface.co/PaddlePaddle/UVDoc_onnx
- Paper de referencia: arxiv:2611.27494
