# cyttic/exp42-crnn-p3augft-aug-unlab-f1k3p-seed43

## Resumen

`cyttic/exp42-crnn-p3augft-aug-unlab-f1k3p-seed43` es un checkpoint experimental de reconocimiento óptico de caracteres manuscritos (OCR/HWR) entrenado sobre líneas del corpus Pinkas. Emplea una arquitectura CRNN (red neuronal convolucional recurrente) con decodificación CTC para transcribir imágenes de líneas de texto manuscrito a secuencias de caracteres. Forma parte de una serie de experimentos del autor `cyttic` (prefijo exp42) centrados en adaptar modelos con datos no etiquetados y aumentación de datos al dominio histórico de los registros Pinkas.

El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43`, con semilla 43, entrenado sobre 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación y con aumentación activada en tiempo de entrenamiento (rotación A1, pliegue 1). Sobre un conjunto de desarrollo de 3 páginas (108 líneas, con estirado de contraste y decodificación greedy) reporta un CER de 0,1543 y un WER de 0,5031.

Su relevancia es acotada pero técnica: se trata de un artefacto de investigación con licencia MIT, pesos tiny (5,33 millones de parámetros) y sin descargas ni interacciones en el Hub en la fecha de creación. Resulta de interés para quienes trabajan en transcripción de manuscritos históricos con recursos de GPU limitados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision secuencial, no LLM) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN estándar de reconocimiento de texto manuscrito por líneas: un extractor convolucional de características apilado con una capa recurrente y una cabeza de salida entrenada con la función de pérdida CTC. El conjunto de pesos tiene 5,33 millones de parámetros, lo que sitúa al modelo en la categoría de lectores de líneas ligeros .

El entrenamiento corresponde a un ajuste fino desde el checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43` con semilla 43, sobre 83 líneas reales de Pinkas de 3 páginas de adaptación. Se activó aumentación en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, con rotación A1 y pliegue 1. Las páginas retenidas para evaluación fueron pinkas:Page 130_2, pinkas:Page 115_1, pinkas:Page 121_2, pinkas:Page 130_1, pinkas:Page 107_1 y pinkas:Page 122_1. No se detallan en la model card el número total de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO (no aplicables a un modelo CTC).

## Capacidades

- Transcripción de líneas de texto manuscrito en imágenes a secuencia de caracteres mediante decodificación CTC greedy.
- Reconocimiento dentro del dominio del corpus Pinkas (registros manuscritos de la colección histórica indicada).
- Adaptación al dominio mediante ajuste fino con datos etiquetados de líneas reales más aumentación de datos (rotación).
- Soporte de decodificación greedy en inferencia; no se documenta decodificación con modelo de lenguaje o búsqueda de haz.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- Capacidades multilingües no documentadas.

## Casos de uso

- Digitalización de archivos manuscritos históricos del corpus Pinkas: el modelo transcribe líneas sueltas que pueden segmentarse previamente y reconstruirse en páginas, reduciendo el esfuerzo manual de transcripción en fondos documentales con tipografía textual similar.
- Pipeline de transcripción asistida en proyectos de humanidades digitales: como componente de un flujo en el que un segmentador de líneas alimenta la CRNN y las salidas se revisan manualmente, gracias a su tamaño reducido y licencia permisiva.
- Evaluación comparativa de técnicas de adaptación al dominio (aumentación y datos no etiquetados): sirve como línea base reproducible de experimentos exp42 para medir el efecto de la aumentación rotacional sobre CER y WER.
- Despliegue en entornos con recursos muy limitados: con 5,33 millones de parámetros puede ejecutarse en CPU o GPU consumer de forma interactiva para probar líneas sueltas.
- Prototipado de sistemas de lectura de documentos en formatos de archivo histórico: su licencia MIT permite integrarlo en software propio sin restricciones de atribución comercial más allá de la conservación del aviso de copyright.
- Investigación en decodificación CTC: el checkpoint puede emplearse para probar decodificadores alternativos (haz, LM externo) frente al greedy reportado.

## Benchmarks y rendimiento

Los únicos resultados publicados en la model card son sobre el conjunto de desarrollo (3 páginas, 108 líneas, estirado de contraste, greedy):

| Conjunto | CER | WER |
|---|---|---|
| Dev Pinkas (3 páginas, 108 líneas) | 0,1543 | 0,5031 |

No se han publicado resultados de benchmarks comparables (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en precisión completa dada la cifra de 5,33 millones de parámetros en formato safetensors.
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) o incluso CPU para inferencia interactiva de líneas individuales.
- Cabe en cualquier GPU consumer y en sistemas embebidos con recursos básicos.
- Opciones de despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama o TGI por tratarse de un modelo CRNN/CTC, no de un LLM; el despliegue requiere el código de entrenamiento e inferencia del autor (no publicado en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | CER/WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-unlab-f1k3p-seed43 | 5,33 M | HTR líneas CTC | 0,1543 / 0,5031 (dev) | MIT | Hub, 0 descargas |
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43 | no disponible | HTR líneas CTC | no disponible | no disponible | Hub (citado como base del finetune) |
| Kraken HTR (u otros CRNN abiertos) | no disponible | HTR líneas CTC | no disponible en la información | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa numérica con alternativas de la literatura.

## Limitaciones y advertencias

- Modelo experimental de investigación con 0 descargas y 0 interacciones en el Hub; no hay evidencia externa de robustez.
- El WER de 0,5031 sobre el conjunto de desarrollo indica una tasa de error elevada en el nivel de palabra, pese al CER de 0,1543, lo que sugiere inconsistencias de segmentación de palabras que pueden propagarse a la transcripción.
- Restringido al dominio del corpus Pinkas; el rendimiento fuera de esa tipografía o colección no está documentado.
- No se documentan los idiomas soportados ni el vocabulario de salida.
- No se aporta cuantización ni variantes GGUF; el despliegue requiere infraestructura de ejecución de redes PyTorch/ONNX no presente en el repositorio.
- La licencia MIT permite uso comercial, pero la model card no indica restricciones derivadas del corpus Pinkas, que se cita bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019), por lo que debe respetarse la atribución del dataset.
- No se publica información sobre sesgos, alucinación (no aplicable en el sentido de un LLM, pero sí errores de sustitución en la transcripción) ni límites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlab-f1k3p-seed43
- Checkpoint base citado: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f1k3p-llmgen-50k-seed43
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — no se dispone de URI completo en la información proporcionada.
