# cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed44

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte de una serie experimental denominada "Pinkas pilot (exp42)". El modelo está especializado en la lectura de líneas de texto manuscrito del dataset Pinkas (documentos históricos hebreos), no en generación de texto general.

Se trata de un fine-tuning del modelo `cyttic/optionb-crnn-hhdonly-aug-s42` (seed 44) entrenado sobre 428 líneas reales del dataset Pinkas procedentes de 12 páginas de adaptación, con aumento de datos activado durante el entrenamiento. Cuenta con 5.329.926 parámetros totales en formato safetensors y una licencia MIT.

Su relevancia es acotada: es un artefacto de investigación reproducible (incluye `results.json`, predicciones de dev y log de entrenamiento) orientado a la transcripción automática de manuscritos históricos, un nicho donde los modelos OCR genéricos rinden peor por la variabilidad caligráfica y el deterioro documental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolutional recurrent neural network) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR de líneas, no secuencia lingüística) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan versiones GGUF/INT8) |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN: un extractor convolucional que procesa la imagen de la línea de texto, seguido de capas recurrentes y una cabeza CTC que produce la secuencia de caracteres sin necesidad de segmentación previa. No es un transformer ni un modelo de lenguaje; no genera texto libre, sino transcripciones de imágenes.

El entrenamiento parte del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` y se fine-tunea con 428 líneas reales del dataset Pinkas repartidas en 12 páginas de adaptación, semilla 44, con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`, fold de rotación A1). Las páginas de validación retenidas son `pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`. El conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy) alcanza CER 0,1064 y WER 0,3524. No se documenta el número de tokens ni si hubo técnicas de optimización adicionales.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (OCR offline) sobre imágenes preprocesadas.
- Decodificación CTC greedy (la reportada en la model card); no se documenta beam search ni corrección léxica.
- Especialización en manuscrito hebreo histórico del dataset Pinkas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni capacidades multimodales.
- No soporta tool calling, function calling ni uso como agente.
- Capacidad multilingüe: no disponible; el entrenamiento se limita al corpus Pinkas.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas manuscritas del corpus Pinkas con un CER de ~10,6 % en su conjunto de desarrollo, adecuado como primer paso de un pipeline de preservación documental con revisión humana posterior.
- Indexación y búsqueda en fondos manuscritos: generar transcripciones preliminares que alimenten índices de texto completo para bibliotecas y archivos, aceptando la tasa de error como coste de indexación.
- Investigación en OCR histórico: el checkpoint sirve como punto de partida reproducible (semilla, páginas de validación y log incluidos) para experimentos de fine-tuning con aumento de datos en otros corpus manuscritos.
- Evaluación comparativa de aumentos de datos: al incluir `results.json` y `dev_predictions.tsv`, permite medir el efecto de la rotación A1 y del aumento sobre el CER/WER frente a checkpoints base.
- Extracción de entidades en documentos genealógicos o notariales: transcripción línea a línea para localizar nombres, fechas y lugares en manuscritos hebreos, con verificación manual en los casos de baja confianza.
- Módulo OCR dentro de un sistema de lectura de documentos: integrar el modelo como componente de un pipeline mayor (detección de líneas + reconocimiento + postproceso lingüístico) en aplicaciones de archivo digital.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1064 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,3524 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 5,33 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer (estimación orientativa inferior a 1 GB en FP32, sin dato oficial).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte CUDA (incluidas GTX/RTX de gama baja) es suficiente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: no se documentan (no hay versión GGUF, ONNX ni integración con vLLM, llama.cpp, Ollama o TGI); el uso previsto es cargar `model.safetensors` con el código de entrenamiento del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed44 | 5,33 M | no aplica (OCR de líneas) | CER 0,1064 / WER 0,3524 en dev | MIT | Hugging Face |
| cyttic/optionb-crnn-hhdonly-aug-s42 (checkpoint base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| OCR genéricos (p. ej. Tesseract, TrOCR) | no disponible | no aplica | no disponible en esta ficha | variable | variable |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente sobre manuscrito hebreo del dataset Pinkas; su rendimiento fuera de ese dominio (otras caligrafías, idiomas o tipos de documento) no está evaluado.
- Riesgo de error de transcripción: el CER de 0,1064 y el WER de 0,3524 en dev implican que aproximadamente una de cada diez letras y una de cada tres palabras se transcriben incorrectamente; no es apto para transcripción sin revisión humana.
- Limitaciones de contexto e idioma: no es un modelo de lenguaje; no procesa prompts ni mantiene contexto conversacional. El idioma soportado no está documentado explícitamente más allá del corpus Pinkas.
- Restricciones de licencia: el modelo es MIT, pero el dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019) se distribuye bajo CC-BY-4.0, por lo que su uso debe respetar la atribución correspondiente.
- Caveats para producción: no hay pipeline declarado en el Hub, no se documentan formatos de despliegue estándar ni pruebas fuera del conjunto de desarrollo; el tamaño del repo es de 0,0 GB según los metadatos, lo que puede indicar que los artefactos no están completamente subidos o que el peso es mínimo.
- El modelo es un artefacto experimental de una serie ("exp42") con semilla fija; la reproducibilidad depende del código de aumento de datos del autor, que no está incluido en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-f0k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se proporciona URL directa en la información disponible.
