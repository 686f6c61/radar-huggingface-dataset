# cyttic/exp42-crnn-real-f0k12p-seed43

## Resumen

exp42-crnn-real-f0k12p-seed43 es un modelo de reconocimiento óptico de caracteres manuscritos (OCR/HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado por el usuario cyttic como parte de un piloto experimental («exp42») sobre el conjunto de datos Pinkas. El modelo se ha afinado desde cero con 428 líneas reales de 12 páginas del corpus adapt, usando la semilla 43 y sin aumento de datos en tiempo de entrenamiento. Los pesos ocupan únicamente 5.329.926 parámetros, lo que lo sitúa en la categoría de modelos ligeros para transcripción de texto manuscrito histórico.

La relevancia de este modelo es acotada y experimental: no es un modelo de propósito general, sino una ejecución reproducible de un patrón CRNN+CTC orientado a la lectura de manuscritos hebreos del corpus Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019). Los resultados de validación (CER 0,1735 y WER 0,5402 sobre 108 líneas de tres páginas de desarrollo con greedy decoding) indican un rendimiento todavía modesto, adecuado como línea base de investigación y no como sistema de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional recurrente) con cabecera y decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de transcripción línea a línea, sin ventana de contexto textual) |
| Tipos de cuantización | no disponibles (solo pesos safetensors en fp estándar del repo) |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del corpus Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para OCR de líneas: un extractor convolucional seguido de una capa recurrente y una cabeza CTC que evita la alineación carácter a carácter. Es un ajuste fino «desde cero» (*finetune from scratch*) de la ejecución `crnn_f0k12p_real_s43` dentro del piloto exp42, con semilla 43 y sin aumento de datos en entrenamiento.

El conjunto de entrenamiento consta de 428 líneas reales extraídas de 12 páginas adapt del corpus Pinkas. La validación cruzada usa un pliegue de rotación A1 (fold 0) con las páginas retenidas pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. El conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy) reporta CER 0,1735 y WER 0,5402. No se documenta el número total de tokens de entrenamiento (no aplica en OCR) ni el uso de RLHF/DPO.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea sobre imágenes procedentes del corpus Pinkas.
- Decodificación CTC greedy (sin modelo de lenguaje externo en la inferencia reportada).
- Entrenamiento reproducible con semilla fija (seed 43) y partición de validación documentada.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües generales documentadas ni visión abierta más allá de la transcripción OCR.
- No dispone de modo «thinking» ni de etiquetas think.

## Casos de uso

- Línea base de investigación en HTR: sirve para comparar variantes (con/sin aumento de datos, distintos pliegues A1) dentro del piloto exp42, gracias a la semilla fija y a la partición de validación explícita.
- Transcripción asistida de manuscritos del corpus Pinkas: el modelo puede generar transcripciones preliminares de líneas para su posterior corrección humana, con CER 0,1735 en dev como referencia de calidad.
- Evaluación de estrategias de preprocesado: el ajuste con contraste estirado en dev permite medir el impacto del preprocesado de imagen en el CER sin reentrenar.
- Experimentación en despliegue ligero: con 5,3 M de parámetros puede ejecutarse en CPU o GPU de entrada de gama para pruebas rápidas en entornos de laboratorio.
- Reproducción de experimentos académicos: útil para validar resultados publicados sobre el dataset Pinkas (Rabaev et al., Zenodo 2019) bajo condiciones controladas.
- Docencia en OCR con CTC: ejemplo compacto y entrenable desde cero para ilustrar el flujo CRNN+CTC, la partición de datos y las métricas CER/WER.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, greedy):

| Conjunto | Líneas | CER | WER | Decodificación |
|---|---|---|---|---|
| Dev (páginas pinkas) | 108 | 0,1735 | 0,5402 | Greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que no aplican a este tipo de modelo OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja dado el tamaño (5,3 M de parámetros); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo GTX/RTX de gamas bajas o medias) es sobrada.
- Cabe en GPU consumer y en CPU (inferencia por lotes de líneas de imagen).
- Opciones de despliegue: no se documentan (no hay conversión a GGUF ni instrucciones para vLLM, llama.cpp, Ollama o TGI). El repo solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos CRNN/CTC ni resultados frente a alternativas sobre el corpus Pinkas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-real-f0k12p-seed43 | 5.329.926 | no aplica | CC-BY-NC-SA-4.0 | repo HF cyttic |
| Alternativas CRNN/CTC sobre Pinkas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,1735 y WER de 0,5402 en dev indican que la transcripción aún requiere corrección humana o un modelo de lenguaje posterior.
- Entrenado con solo 428 líneas reales y sin aumento de datos: probable sobreajuste y poca generalización fuera de las páginas observadas.
- Restricción de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir-alike; además obliga a citar que el dataset Pinkas es CC-BY-4.0.
- Idiomas y alcance no documentados fuera del corpus Pinkas; no debe asumirse soporte multilingüe ni otros dominios visuales.
- No hay pipeline declarado en el Hub ni script de inferencia expuesto, lo que complica su reutilización directa.
- Riesgo de sesgo ligado al dominio (manuscritos históricos del corpus Pinkas) y a la muestra reducida de páginas.
- Modelo publicado recientemente (diciembre de 2026) con 0 descargas y 0 likes: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-f0k12p-seed43
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se han proporcionado URLs adicionales (paper, blog, repo) en la información disponible.
