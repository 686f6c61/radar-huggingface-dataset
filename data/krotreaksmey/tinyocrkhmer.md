# krotreaksmey/TinyOCRkhmer

## Resumen

TinyOCRkhmer es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto que combinan escritura jemer (khmer) con fórmulas matemáticas en LaTeX, desarrollado por el usuario krotreaksmey. Está pensado para digitalizar contenido de libros de texto del currículo nacional de Camboya (MoEYS), donde el jemer y las expresiones matemáticas aparecen mezclados en la misma línea, un escenario que los OCR genéricos no resuelven bien. La versión 4.0 es la más reciente y logra un CER del 11,11 % y un WER del 24,94 % sobre su conjunto de test.

Arquitectónicamente es un PARSeq: un codificador Vision Transformer de 12 bloques con parches de 4x8 sobre imágenes de 64x256 píxeles (512 parches) y un decodificador autorregresivo con atención de 6 cabezas. El modelo total es muy compacto, con 24,3 millones de parámetros (21,57 M en el codificador y 2,76 M en el decodificador), y los pesos ocupan unos 93 MB en formato PyTorch (`.pt`).

Su relevancia actual radica en que cubre un nicho poco atendido —OCR jemer con matemáticas— con un modelo ligero que puede ejecutarse en CPU, y en que publica checkpoints intermedios con métricas comparables, además de un tokenizador híbrido de 478 tokens que soporta tanto ortografía Chuon Nath y numerales jemer como comandos LaTeX y símbolos matemáticos Unicode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PARSeq (Vision Transformer encoder + decodificador autorregresivo) |
| Parametros totales | 24.335.326 (~24,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (secuencia de salida de 193 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PARSeq: un codificador ViT de 12 bloques que procesa la imagen de entrada (64x256 px, RGB, parches de 4x8, 512 parches) con dimensión de embedding 384 y 6 cabezas de atención, seguido de un decodificador autorregresivo de 6 cabezas y 2,76 M de parámetros que genera la secuencia de texto. El vocabulario es de 478 tokens e incluye grupos LaTeX entre corchetes (`\left(`, `\right)`), entornos (`\pmatrix`, `\cases`), funciones (`\dfrac`, `\lim`, `\int`), letras griegas (`\alpha`, `\beta`, `\theta`), ortografía Chuon Nath, numerales jemer y símbolos matemáticos Unicode (`∈`, `∉`, `⊂`, `∪`, `∩`, `∫`, `√`, `∞`). La secuencia de salida tiene un tamaño de bloque de 193 tokens.

El entrenamiento se realizó sobre 52.549 recortes de línea "limpios" (filtrados de ruido) procedentes del dataset `krotreaksmey/khmer-math-textbook`, con distribución equilibrada entre álgebra, cálculo, trigonometría y geometría, durante 50 épocas. La model card no detalla el uso de RLHF/DPO ni innovaciones de decodificación especulativa; la mejora de la v4.0 frente a versiones anteriores proviene de la resolución de entrada ampliada (de 48x192 a 64x256), mayor dimensión de embedding y un conjunto de datos curado.

## Capacidades

- Reconocimiento de texto en imágenes de una sola línea (image-to-text) con salida de texto jemer y LaTeX.
- Transcripción de fórmulas matemáticas complejas: fracciones, matrices, casos, límites, integrales y símbolos griegos.
- Soporte nativo de ortografía jemer Chuon Nath, numerales jemer y símbolos matemáticos Unicode.
- Manejo de líneas mixtas jemer + matemáticas en la misma imagen.
- Inferencia en CPU (según el ejemplo de la model card con `device="cpu"`).
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de libros de texto matemáticos camboyanos: el modelo transcribe recortes de línea del currículo MoEYS y devuelve jemer con fórmulas LaTeX, adecuado por su entrenamiento específico en ese dominio.
- Construcción de corpus matemáticos bilingües: permite convertir escaneos en texto estructurado para investigación lingüística o educativa, gracias a su tokenizador híbrido jemer/LaTeX.
- Accesibilidad educativa: generación de versiones en texto de material impreso para lectores de pantalla o plataformas de aprendizaje, con un modelo ligero (93 MB) que se puede desplegar en infraestructura modesta.
- Pipelines de document AI para editoriales: integración como etapa de reconocimiento de línea dentro de un flujo que primero detecte líneas (por ejemplo, con el detector YOLO v3.1 del mismo autor) y después transcriba con TinyOCRkhmer.
- Archivado de exámenes y apuntes: procesamiento por lotes en CPU de recortes de línea para preservar contenido matemático en formato editable.
- Prototipado rápido en entornos con recursos limitados: al caber en memoria de CPU y pesar menos de 100 MB, sirve para demos y pruebas de concepto sin GPU.

## Benchmarks y rendimiento

| Checkpoint | Datos de entrenamiento | Entrada | Parametros | CER | WER |
|---|---|---|---|---|---|
| `best_khmer_parseq_model_clean_data_V4.pt` (SOTA) | 52.549 líneas limpias | 64x256 | 24,3 M | 11,11 % | 24,94 % |
| `best_khmer_parseq_model_101K_cer21.35%.pt` (v3.0) | 101.463 líneas | 48x192 | 6,1 M | 21,35 % | 37,67 % |
| `best_khmer_parseq_model_60K_50epoch_cer_23.31%.pt` (v2.0) | 66.259 líneas | 48x192 | 6,1 M | 23,31 % | ~42,0 % |
| `best_khmer_parseq_model _50epoch.pt` | ~45.000 líneas | 48x192 | 6,1 M | ~26,0 % | ~46,5 % |
| `best_khmer_parseq_model_30epoch.pt` (v1.0) | ~41.900 líneas | 48x192 | 6,1 M | ~34,8 % | ~54,0 % |

No se han publicado comparaciones con modelos externos (MMLU, HumanEval u otros benchmarks estándar) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 24,3 M de parámetros y pesos de ~93 MB, la inferencia cabe en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente (RTX 3060, RTX 4090, A100, H100), aunque el modelo está pensado para ejecutarse incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier modelo actual, incluidas integradas.
- Opciones de despliegue: PyTorch nativo mediante `model.py` y `load_model`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo OCR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyOCRkhmer v4.0 | PARSeq OCR línea | 24,3 M | 64x256 px, 193 tokens | Apache 2.0 | Hugging Face |
| Tesseract (khmer) | OCR clásico | no disponible | imagen completa | Apache 2.0 | open source |
| TrOCR (variantes) | Transformer OCR | ~334 M (base) | imagen de línea | MIT | Hugging Face |

No se dispone de datos de benchmark comparativos con estos modelos en la información proporcionada; la comparación se limita a características generales.

## Limitaciones y advertencias

- Está diseñado exclusivamente para recortes de una sola línea; no procesa páginas completas ni maquetación compleja.
- El CER del 11,11 % y el WER del 24,94 % implican un margen de error apreciable en producción, especialmente en fórmulas densas.
- El vocabulario está limitado a 478 tokens; comandos LaTeX fuera de ese conjunto no se reconocerán correctamente.
- Entrenado principalmente con material del currículo camboyano; puede degradarse con otras fuentes tipográficas, ruido de escaneo o dominios distintos.
- Riesgo de alucinación en secuencias largas o imágenes de baja calidad, propio de los decodificadores autorregresivos.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera del conjunto de test del autor.
- Licencia Apache 2.0, que permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del dataset subyacente.
- La model card no detalla cuantizaciones ni formatos alternativos a PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krotreaksmey/TinyOCRkhmer
- Dataset: https://huggingface.co/datasets/krotreaksmey/khmer-math-textbook
- Detector de líneas YOLO v3.1: https://huggingface.co/krotreaksmey/Yolo_Detect_khmer_math
- Demo interactiva (Space): https://huggingface.co/spaces/krotreaksmey/khmer-math-detector
- Pesos SOTA: https://huggingface.co/krotreaksmey/TinyOCRkhmer/blob/main/best_khmer_parseq_model_clean_data_V4.pt
