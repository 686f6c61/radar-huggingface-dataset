# cyttic/exp42-crnn-p3ft-f0k12p-seed43

## Resumen

`cyttic/exp42-crnn-p3ft-f0k12p-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de línea completa basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC. Lo desarrolla el usuario cyttic en el contexto del "Pinkas pilot (exp42)", una línea de experimentos centrada en la transcripción automática de manuscritos hebreos históricos del corpus Pinkas. El modelo no es un LLM generativo: es un lector de líneas de texto que convierte una imagen de línea manuscrita en una secuencia de caracteres.

Se trata de un ajuste fino (fine-tuning) del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k`, entrenado con 428 líneas reales del corpus Pinkas distribuidas en 12 páginas de adaptación, con semilla 43 y sin aumento de datos en tiempo de entrenamiento. Con 5.329.926 parámetros totales, es un modelo muy compacto, orientado a una tarea vertical y especializada, no a propósito general.

Su relevancia es acotada pero concreta: demuestra un flujo de adaptación de bajo coste (fine-tuning sobre pocas líneas reales) para digitalización de patrimonio documental manuscrito. Los resultados publicados en la model card reportan un CER de 0,1365 y un WER de 0,4560 sobre un conjunto de desarrollo de 3 páginas (108 líneas) con preprocesado de estiramiento de contraste y decodificación greedy.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR de línea, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscrito hebreo del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico CRNN: un extractor de características convolucional que procesa la imagen de la línea de texto, seguido de una capa recurrente que modela la secuencia y una cabeza de salida con pérdida CTC para alinear imagen y transcripción sin segmentación explícita a nivel de carácter. El checkpoint es un fine-tuning del modelo `cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k`, con semilla 43.

El ajuste se realizó sobre 428 líneas reales del corpus Pinkas, repartidas en 12 páginas de adaptación, sin aumento de datos en tiempo de entrenamiento. La partición de evaluación retiene páginas concretas como held-out (pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1). El conjunto de desarrollo consta de 3 páginas y 108 líneas, evaluadas con estiramiento de contraste y decodificación greedy. No se documentan en la información disponible detalles sobre número de tokens, composición completa del dataset ni uso de RLHF/DPO (no aplicable a un modelo CTC de OCR).

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (OCR de línea completa).
- Transcripción de manuscritos hebreos del corpus Pinkas (dominio específico de entrenamiento).
- Decodificación CTC greedy sobre imágenes preprocesadas con estiramiento de contraste.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni generación de texto libre.
- Capacidad multilingüe: no disponible; el modelo está especializado en el dominio del corpus de entrenamiento.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: el modelo transcribe líneas del corpus Pinkas, adecuado para proyectos de patrimonio documental que necesiten texto plano a partir de imágenes de línea.
- Pipeline de transcripción por líneas: integrado tras un segmentador de líneas, convierte cada recorte en una cadena de caracteres, encajando en flujos de procesado por lotes de documentos escaneados.
- Investigación en HTR (handwritten text recognition): sirve como punto de partida para experimentos de fine-tuning con pocas líneas reales, dado su bajo coste computacional (5,3 M de parámetros).
- Prototipado académico de bajo presupuesto: al ser un modelo diminuto con licencia MIT, puede ejecutarse en CPU o GPU modesta para validar ideas antes de escalar a modelos mayores.
- Generación de transcripciones auxiliares para indexación y búsqueda: las salidas del modelo pueden alimentar índices de texto para localizar pasajes en colecciones manuscritas, aceptando la tasa de error documentada.
- Reproducción de experimentos: con semilla fija (43) y artefactos publicados (results.json, dev_predictions.tsv, log de entrenamiento), permite replicar y comparar variantes del piloto exp42.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, estiramiento de contraste, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1365 |
| WER (Word Error Rate) | 0,4560 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB, dado el tamaño de 5,3 M de parámetros; no se dispone de cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobradamente suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, requiere un runtime compatible con la arquitectura CRNN/CTC del autor (no es un modelo de la familia transformers estándar); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de HTR/OCR de línea en la información disponible.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado sobre el corpus Pinkas (manuscrito hebreo); su rendimiento fuera de ese dominio no está documentado y probablemente sea deficiente.
- Tasa de error elevada: WER de 0,4560 sobre el conjunto de desarrollo implica que casi la mitad de las palabras presentan algún error; no es apto para transcripción sin revisión humana.
- Dependencia del preprocesado: los resultados reportados asumen estiramiento de contraste y decodificación greedy; otros preprocesados pueden degradar el rendimiento.
- Riesgo de alucinación de caracteres: como todo modelo CTC, puede producir secuencias plausibles incorrectas en imágenes ruidosas o fuera de distribución.
- Sesgos: no documentados; cabe esperar sesgo hacia las grafías y estilos presentes en las páginas de entrenamiento.
- Licencia MIT: permite uso comercial, pero el corpus de entrenamiento (Pinkas Dataset, CC-BY-4.0) impone obligaciones de atribución sobre los datos de origen.
- Sin información sobre cuantización ni sobre compatibilidad con runtimes estándar; requiere código específico para cargar la arquitectura CRNN.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-f0k12p-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-f0k12p-llmgen-50k
- Corpus Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): referencia citada en la model card; enlace directo a Zenodo no disponible en la información proporcionada.
