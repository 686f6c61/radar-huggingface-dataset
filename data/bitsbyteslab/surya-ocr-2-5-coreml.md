# bitsbyteslab/Surya-OCR-2.5-CoreML

## Resumen

Surya-OCR 2.5 CoreML es una conversión a CoreML (formato `mlprogram`) del modelo `datalab-to/surya-ocr-2.5`, realizada por bitsbyteslab, pensada para ejecutarse en Apple Neural Engine y GPU Metal en iOS 18+ y Apple Silicon. El modelo original es un `Qwen3_5ForConditionalGeneration` de 689,36 M de parámetros con arquitectura híbrida: 18 capas Gated DeltaNet, 6 capas GQA FullAttention, un ViT de 12 capas y MRoPE 3D interleaved, con un vocabulario de 88.526 tokens.

El repositorio no distribuye pesos en formato estándar (safetensors o GGUF), sino bundles `.mlmodelc` ya compilados y `.mlpackage` fuente, junto con embeddings de tokens INT8 mapeados en memoria desde el host y los assets de tokenizer y runtime. El objetivo es el parseo de documentos en dispositivo: OCR, análisis de layout, reconocimiento de tablas y OCR matemático, con un footprint desplegable de 779 MB.

Su relevancia actual radica en que demuestra que un modelo de visión-lenguaje de casi 700 M de parámetros puede cuantizarse a LUT8 (group_size=32) y ejecutarse íntegramente en el Neural Engine con una fidelidad muy alta frente a PyTorch FP32 (100% de coincidencia exacta de caracteres en páginas completas de prosa y matemáticas), lo que lo hace viable para aplicaciones iOS de procesamiento documental sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 18 capas Gated DeltaNet + 6 capas GQA FullAttention (Qwen3_5ForConditionalGeneration), ViT de 12 capas con MRoPE 3D interleaved |
| Parametros totales | 689,36 M |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | `MAX_SEQ=4096` (prefill por bloques de 32 tokens) |
| Tipos de cuantizacion | LUT8 (group_size=32) en visión, LM y LM head; INT8 por fila en embeddings de tokens; FP16 en `V11.fc2` y `merger_norm` |
| Idiomas soportados | No disponible |
| Licencia | Modified AI Pubs OpenRAIL-M (`modified-ai-pubs-open-rail-m`) |
| Formato de pesos | CoreML `.mlmodelc` compilado y `.mlpackage` fuente; `embed_tokens_q8.safetensors` (INT8) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina un codificador visual ViT de 12 capas con un backbone de lenguaje híbrido de 24 capas: 18 capas Gated DeltaNet (atención lineal con estado recurrente) y 6 capas GQA FullAttention, intercaladas en un patrón `[L,L,L,F]` repetido seis veces. El vocabulario es de 88.526 tokens y el modelo emplea MRoPE 3D interleaved para la codificación posicional multimodal. La conversión a CoreML reorganiza el backbone en seis chunks (`surya_lm_chunk0..5`) más una cabeza de salida dividida en seis partes (`surya_lm_head`), con un único `MLState` para la caché KV y actualizaciones recurrentes elementwise para DeltaNet en decodificación.

No se dispone de información sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación técnica destacable está en la conversión: `conv1d(groups=6144)` reescrito como multiplicación-suma elementwise 4D de 4 taps para evitar el fallback a CPU en el ANE; inversión de complemento de Schur en 4 niveles puramente 4D para el prefill; `SplitQ` sin expansión de KV para GQA 4:1; y protección del pico de activación de `V11.fc2` (2.664,81) manteniendo esa capa en FP16 con pre-escalado dinámico antes de `merger.norm`.

## Capacidades

- OCR de texto impreso y manuscrito sobre páginas completas en orientación vertical y horizontal.
- Análisis de layout documental: detección y etiquetado de bloques (36/36 de acuerdo de etiquetas frente a PyTorch FP32).
- Reconocimiento de tablas y parseo de estructuras tabulares, con modo de recorte de alta densidad (`crop_512x1024`) para tablas y ecuaciones.
- OCR matemático: coincidencia exacta de caracteres del 100% en páginas completas de matemáticas frente a FP32.
- Generación autorregresiva de texto estructurado a partir de imagen (pipeline `image-text-to-text`).
- Procesamiento multimodal con tres buckets de visión: `portrait_1152x832` (936 tokens visuales), `landscape_832x1152` (936 tokens) y `crop_512x1024` (512 tokens).
- Ejecución en dispositivo con reparto de cómputo: visión en `.cpuAndGPU` (Metal FlashAttention) y LM en `.cpuAndNeuralEngine`.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de documentos en iOS sin conexión: la app captura una página A4, la codifica con el bucket `portrait_1152x832` en unos 350-490 ms y genera el texto y el layout en el Neural Engine, sin enviar datos a la nube.
- Extracción de tablas de facturas y extractos: el bucket `crop_512x1024` procesa recortes de alta densidad de tablas, y el modelo reconstruye filas y celdas para volcarlas a CSV o JSON.
- Reconocimiento de ecuaciones en apuntes y libros técnicos: el modo de recorte y la fidelidad de 100% de caracteres en matemáticas permiten transcribir fórmulas a LaTeX en aplicaciones de estudio.
- Análisis de layout para reflow de PDF: el modelo etiqueta bloques (títulos, párrafos, tablas, figuras) con MAE de BBox de 0,06-0,25 por 1000, suficiente para reordenar contenido en lectores accesibles.
- Escaneo de formularios y recibos en apps de gestión: el contexto de 4096 tokens y la convergencia correcta con etiqueta de fin permiten procesar documentos de varias páginas en una sola sesión de decodificación.
- Archivado documental en dispositivos Apple Silicon: el footprint de 779 MB y la ausencia de heap Metal sostenido durante la decodificación hacen viable el despliegue en Mac y iPad para lotes de digitalización local.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| SNR de logits (4 páginas) | 26,9-32,0 dB (+4,1 a +5,5 dB frente a LUT6) |
| Divergencia KL frente a FP32 | 0,0012-0,0068 |
| Acuerdo de etiquetas de layout | 36/36 (100%) |
| MAE de BBox | 0,06-0,25 / 1000 |
| Coincidencia exacta de caracteres (prosa y matemáticas) | 100,00% |
| Similitud coseno en regiones Top/Mid/Bottom del grid visual | 0,9956-0,9994 |
| Top-5 en segmentos autorregresivos hasta 428 tokens | 99,69%-100,0% |
| SNR de embeddings INT8 | 40,94 dB |
| Tiempo de codificación de página (visión) | ~350-490 ms |
| Tiempo de carga de visión en `.cpuAndGPU` | ~0,6-6,5 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad de la conversión frente al modelo original en FP32.

## Requisitos de hardware

- Footprint desplegable total de 779 MB (bundle compilado de 689 MB más embeddings de 87 MB y runtime), un 59,2% del checkpoint BF16 original de 1.315 MB.
- Visión: requiere `.cpuAndGPU` con Metal FlashAttention; ejecutar el SDPA global de 12 capas sobre 3.744 parches en el ANE bloquea `ANECompilerService` más de 6 minutos.
- LM y LM head: `.cpuAndNeuralEngine`, con cero heap Metal sostenido durante la decodificación autorregresiva.
- Diseñado para Apple Neural Engine de iOS 18+ y Apple Silicon (iPhone, iPad, Mac con chip de la serie M); no se indican modelos concretos de GPU ni VRAM porque no usa CUDA.
- Despliegue mediante CoreML (`mlprogram`) y el runtime incluido en `runtime/`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia de codificación de página de ~350-490 ms; no se documenta throughput de decodificación en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Surya-OCR 2.5 CoreML | 689,36 M | 4096 | CoreML (ANE/Metal) | Modified AI Pubs OpenRAIL-M | Conversión LUT8/INT8, 779 MB |
| datalab-to/surya-ocr-2.5 | 689,36 M | No disponible | PyTorch (BF16, 1.315 MB) | Modified AI Pubs OpenRAIL-M | Modelo base; referencia FP32 |
| Otros OCR de documento | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia Modified AI Pubs OpenRAIL-M impone restricciones de uso (cláusulas de uso responsable de OpenRAIL); revisar `LICENSE` antes de uso comercial.
- Los idiomas soportados no están documentados; no se puede asumir cobertura multilingüe.
- El modelo está acoplado a CoreML y a iOS 18+; no es portable a CUDA, ROCm ni CPU genérica sin reconversión.
- La visión debe ejecutarse en `.cpuAndGPU`; forzarla al ANE provoca bloqueos prolongados del compilador.
- Los buckets de visión tienen resoluciones fijas (1152×832, 832×1152, 512×1024); imágenes fuera de esas proporciones requieren redimensionado o recorte previo.
- La cuantización LUT8 introduce divergencia KL de hasta 0,0068 frente a FP32; en documentos muy densos o con tipografías inusuales puede degradar la exactitud.
- No hay información sobre sesgos del modelo base ni sobre tasas de alucinación en generación libre; el uso previsto es OCR y parseo, no generación abierta.
- El repositorio tiene 47 descargas y 0 likes, sin validación comunitaria extensa; el script de conversión se incluye para reproducibilidad, pero no hay garantía de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/bitsbyteslab/Surya-OCR-2.5-CoreML
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2.5
- Licencia (referenciada en el repo): `LICENSE` dentro del repositorio de Hugging Face
