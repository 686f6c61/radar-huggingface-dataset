# BitesBytesLab/Surya-OCR-2.5-CoreML

## Resumen

Surya-OCR 2.5 CoreML es una conversión a CoreML del modelo `datalab-to/surya-ocr-2.5`, orientada a ejecución local en Apple Silicon y dispositivos con iOS 18 o superior. El modelo original es un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` con 689,36 millones de parámetros, pensado para OCR de documentos, análisis de layout, reconocimiento de tablas y OCR matemático. Esta versión empaqueta el modelo en bundles `.mlmodelc` y `.mlpackage` listos para desplegar, junto con embeddings INT8 para el host y el script de conversión reproducible.

La conversión reduce el peso desplegable a 779 MB (un 59,2 % del checkpoint BF16 original de 1.315 MB) mediante cuantización LUT8 con `group_size=32` en el backbone de lenguaje y el cabezal de salida, manteniendo `V11.fc2` de la torre de visión en FP16 puro para evitar saturación. El autor reporta una coincidencia exacta del 100 % a nivel de carácter frente a PyTorch FP32 en páginas completas de matemáticas y prosa, con una SNR de logits de 26,9 a 32,0 dB y una divergencia KL de 0,0012 a 0,0068.

Su relevancia radica en que permite ejecutar un OCR multimodal de calidad de producción íntegramente en el dispositivo, sin nube, con reparto de cómputo entre Neural Engine y GPU Metal, algo poco habitual en modelos de esta categoría.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal: 18 capas Gated DeltaNet + 6 capas GQA FullAttention, ViT de 12 capas, MRoPE 3D intercalado |
| Parámetros totales | 689,36 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (`MAX_SEQ=4096`) |
| Tipos de cuantización | LUT8 (`group_size=32`) en LM y LMHead; `V11.fc2` en FP16; embeddings INT8 por fila en host |
| Idiomas soportados | No disponible |
| Licencia | Modified AI Pubs OpenRAIL-M (`modified-ai-pubs-open-rail-m`) |
| Formato de pesos | `.mlmodelc`, `.mlpackage`, `embed_tokens_q8.safetensors` |
| Vocabulario | 88.526 tokens (padding a 88.704 en el cabezal) |
| Tamaño del repositorio | 0,8 GB (779 MB desplegables) |
| Librería | coreml |

## Arquitectura y entrenamiento

El modelo base combina una torre de visión ViT de 12 capas con un backbone de lenguaje híbrido de 24 capas: 18 capas Gated DeltaNet (atención lineal recurrente) y 6 capas GQA FullAttention, organizadas en seis bloques `[L,L,L,F]`. El modelo emplea MRoPE 3D intercalado para codificar posición espacial y temporal, y un vocabulario de 88.526 tokens. La torre de visión admite tres buckets de resolución: retrato 1152×832, apaisado 832×1152 y recorte 512×1024, que producen 936, 936 y 512 tokens visuales respectivamente tras el merger.

La conversión a CoreML introduce varias decisiones técnicas destacables. Cada bloque de lenguaje se compila en un chunk independiente con funciones separadas de prefill (`T=32`) y decode (`T=1`), usando un único `MLState` para la caché KV. Las convoluciones `conv1d(groups=6144)` de las capas DeltaNet se reescriben como multiplicación-suma elemento a elemento en 4D para evitar el fallback a CPU en ANE. La inversión del complemento de Schur se implementa en 4D puro para prefill y como actualización recurrente para decode. La atención GQA 4:1 usa `SplitQ` sin expansión de KV. La torre de visión se ejecuta en `.cpuAndGPU` con Metal FlashAttention, mientras que los chunks de lenguaje y el cabezal se ejecutan en `.cpuAndNeuralEngine`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- OCR de documentos completos con salida de texto estructurado.
- Análisis de layout: detección y etiquetado de bloques (36/36 etiquetas correctas reportadas frente a FP32).
- Reconocimiento de tablas y extracción de estructura tabular.
- OCR matemático, con coincidencia exacta de caracteres en páginas de ecuaciones.
- Generación autoregresiva de hasta 428 tokens verificados sin deriva de horizonte largo.
- Procesamiento multimodal imagen-texto en una sola pasada.
- Ejecución local en dispositivo con reparto Neural Engine / GPU Metal.
- Modo bloque (Block Mode) mediante el bucket de recorte 512×1024 para tablas y ecuaciones de alta densidad.
- No se documenta soporte de tool calling, agentes ni capacidades multilingües explícitas.

## Casos de uso

- Digitalización de documentos en iOS: una app de escaneo puede procesar páginas A4 completas en retrato (1152×832) con la torre de visión en GPU y el decodificador en Neural Engine, manteniendo los datos en el dispositivo sin enviar imágenes a la nube.
- Extracción de tablas financieras: el bucket de recorte 512×1024 permite procesar tablas de alta densidad en modo bloque, con 512 tokens visuales, adecuado para hojas de cálculo y estados contables.
- OCR matemático en apps educativas: el modelo reproduce ecuaciones con coincidencia exacta de caracteres frente a FP32, lo que permite digitalizar apuntes y libros de texto con fórmulas.
- Análisis de layout para pipelines de RAG: el etiquetado de bloques (títulos, párrafos, tablas) sirve para segmentar documentos antes de indexarlos en un sistema de recuperación, ejecutándose localmente en un Mac o iPad.
- Procesamiento por lotes en Mac con Apple Silicon: los bundles `.mlmodelc` pueden integrarse en un servicio local que procese colas de PDFs, con codificación de página en 350–490 ms una vez por página.
- Aplicaciones de accesibilidad: lectura en voz alta de documentos impresos capturados con la cámara, aprovechando la inferencia en dispositivo y la ausencia de dependencia de red.
- Archivado conforme a privacidad: sectores con requisitos de soberanía de datos (sanidad, legal) pueden extraer texto de documentos sensibles sin salida a servidores externos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la conversión frente a PyTorch FP32, no benchmarks estándar de tareas (MMLU, HumanEval, etc.):

| Métrica | Resultado |
|---|---|
| SNR de logits (4 páginas) | 26,9–32,0 dB (+4,1 a +5,5 dB frente a LUT6) |
| Divergencia KL | 0,0012–0,0068 |
| Coincidencia de etiquetas de layout | 36/36 (100 %) |
| MAE de bounding boxes | 0,06–0,25 / 1000 |
| Coincidencia exacta de caracteres (matemáticas y prosa) | 100,00 % |
| Similitud coseno en regiones de visión (Top/Mid/Bottom) | 0,9956–0,9994 |
| Top-5 en segmentos autoregresivos hasta 428 tokens | 99,69 %–100,0 % |
| SNR de embeddings INT8 | 40,94 dB |
| Tiempo de carga de visión (`.cpuAndGPU`) | 0,6–6,5 s |
| Codificación de página (visión) | 350–490 ms |

No se han publicado resultados de benchmarks estándar de OCR (por ejemplo, comparativas con modelos de la misma categoría) en la información disponible.

## Requisitos de hardware

- Huella desplegable total: 779 MB (689 MB de `.mlmodelc` + 87 MB de embeddings INT8 + runtime).
- Ejecución pensada para Apple Silicon (Mac con chip M-series) y dispositivos iOS 18+ con Neural Engine.
- Torre de visión: requiere GPU Metal (`.cpuAndGPU`); en ANE puro el compilador se bloquea más de 6 minutos para el bucket 1152×832.
- Backbone de lenguaje y cabezal: `.cpuAndNeuralEngine`, sin heap Metal sostenido durante la decodificación autoregresiva.
- No se especifican requisitos de VRAM ni modelos de GPU concretos (A100, H100, RTX) porque el formato CoreML no aplica a esas plataformas.
- Opciones de despliegue: CoreML nativo en macOS/iOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia de codificación de página: 350–490 ms; latencia de decodificación no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. El modelo base `datalab-to/surya-ocr-2.5` es la referencia directa, pero no se incluyen métricas de terceros para comparar parámetros, contexto o rendimiento frente a alternativas como otros OCR multimodales.

## Limitaciones y advertencias

- Licencia Modified AI Pubs OpenRAIL-M: incluye restricciones de uso (uso responsable) que deben revisarse antes de un despliegue comercial; no es una licencia permisiva estándar.
- La cuantización LUT8 introduce una divergencia KL no nula (hasta 0,0068) frente a FP32; en documentos muy sensibles conviene validar la salida.
- El modelo está limitado a 4.096 tokens de contexto; documentos muy largos deben dividirse en páginas o bloques.
- La torre de visión no es viable en Neural Engine puro para el bucket de página completa; requiere GPU Metal, lo que excluye dispositivos sin GPU Metal adecuada.
- No se documentan idiomas soportados ni evaluación multilingüe; el rendimiento fuera del inglés o de alfabetos latinos no está verificado.
- Riesgo de alucinación en texto manuscrito o de baja calidad no cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión reciente sin validación comunitaria extensa.
- La fecha de creación (2026-12-16) y la ausencia de benchmarks estándar impiden contrastar el rendimiento con modelos de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BitesBytesLab/Surya-OCR-2.5-CoreML
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2.5
- Script de conversión: `scripts/convert_surya_ocr_2_5_coreml.py` (incluido en el repositorio)
- Licencia: `LICENSE` (Modified AI Pubs OpenRAIL-M, incluida en el repositorio)
