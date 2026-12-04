# cyttic/exp42-ctc-b2-p3ft-k12p

## Resumen

exp42-ctc-b2-p3ft-k12p es un modelo de visión por computador desarrollado por cyttic, orientado al reconocimiento óptico de escritura manuscrita histórica en hebreo. Se trata de un lector CTC basado en arquitectura Vision Transformer (ViT) especializado en la transcripción de líneas de texto procedentes del dataset Pinkas, un corpus de registros manuscritos históricos. El modelo es un fine-tuning del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k` sobre 326 líneas reales de 12 páginas del dataset Pinkas.

Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto pensado para una tarea muy concreta: la lectura de líneas manuscritas de 12 caracteres mediante decodificación CTC (Connectionist Temporal Classification). No es un modelo generativo de propósito general, sino un componente especializado dentro de un pipeline de digitalización de documentos históricos.

Su relevancia radica en el nicho: la transcripción automática de manuscritos hebreos históricos es una tarea con pocos recursos y alta dificultad, y este modelo publica métricas de evaluación concretas (CER 0,2768 y WER 0,7456 en el conjunto de desarrollo) junto con las predicciones y el log de entrenamiento, lo que facilita la reproducibilidad y la evaluación por parte de terceros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión por línea, no de texto) |
| Tipos de cuantización | no disponible (solo safetensors en el repo) |
| Idiomas soportados | hebreo (manuscrito histórico del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de Vision Transformer adaptada a reconocimiento de texto en línea mediante una cabeza de decodificación CTC. El checkpoint parte de un fine-tuning previo (`exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k`) y se ha ajustado adicionalmente sobre 326 líneas reales de 12 páginas del dataset Pinkas, con semilla 42 y la configuración `b2_k12_s42`. El prefijo `k12p` sugiere una ventana de 12 caracteres por línea, coherente con la descripción del run.

Los datos de entrenamiento proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0), un corpus de registros manuscritos históricos en hebreo. El repositorio incluye el log de entrenamiento, el fichero `results.json` y las predicciones de desarrollo (`dev_predictions.tsv`), lo que permite auditar el proceso. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de aumento de datos más allá del contraste estirado mencionado en la evaluación.

## Capacidades

- Reconocimiento óptico de líneas de escritura manuscrita hebrea histórica mediante decodificación CTC.
- Transcripción de líneas de hasta 12 caracteres (según la configuración `k12p`).
- Evaluación con métricas CER y WER sobre conjuntos de desarrollo.
- Generación de predicciones por línea exportables a TSV (`dev_predictions.tsv`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general, audio ni capacidades multimodales más allá del reconocimiento de texto en imagen.
- Capacidad multilingüe: limitada al hebreo manuscrito del dominio Pinkas; no se documentan otros idiomas.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo transcribe líneas manuscritas de registros Pinkas, lo que permite convertir colecciones documentales en texto indexable y buscable. Su especialización en este dominio concreto lo hace adecuado frente a OCR genéricos que fallan en caligrafía histórica.
- Investigación en humanidades digitales: los investigadores pueden procesar lotes de páginas y obtener transcripciones con métricas de error conocidas (CER 0,2768), lo que facilita estimar la carga de corrección manual posterior.
- Construcción de pipelines de transcripción asistida: el modelo puede integrarse como primer paso de un flujo en el que un revisor humano corrige las predicciones, reduciendo el coste frente a la transcripción manual completa.
- Evaluación comparativa de modelos OCR históricos: al publicar `results.json` y `dev_predictions.tsv`, sirve como baseline reproducible para comparar nuevos enfoques de reconocimiento de manuscritos hebreos.
- Extracción de entidades en documentos históricos: una vez transcritas las líneas, el texto puede alimentar etapas posteriores de NER o análisis prosopográfico sobre los registros.
- Docencia y experimentación: con 87 M de parámetros y 0,3 GB, el modelo es ligero y puede ejecutarse en entornos de laboratorio o portátiles para prácticas de OCR histórico sin infraestructura pesada.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (dev) | 0,2768 |
| WER (dev) | 0,7456 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (87 M de parámetros en fp32 ocupan aproximadamente 350 MB; en fp16, unos 175 MB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (el modelo no es un LLM y no dispone de pesos GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k12p | 87,3 M | no aplica | OCR CTC hebreo histórico | MIT | Hugging Face |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | OCR manuscrito e impreso genérico | MIT | Hugging Face |
| Kraken / modelos HTR | variable | no aplica | HTR multiidioma | según modelo | GitHub / Zenodo |

No se dispone de comparativas publicadas con métricas equivalentes sobre el mismo conjunto de evaluación en la información proporcionada. Los modelos genéricos de OCR no están especializados en hebreo histórico Pinkas, por lo que la comparación directa de CER/WER no es posible sin ejecutar la evaluación sobre el mismo dev set.

## Limitaciones y advertencias

- El CER de 0,2768 y el WER de 0,7456 en desarrollo indican un error de transcripción considerable; el modelo no es apto para producción sin revisión humana.
- El conjunto de evaluación es muy reducido (3 páginas, 108 líneas), por lo que las métricas tienen alta varianza y no garantizan generalización a otros manuscritos.
- El modelo está especializado en el dominio Pinkas y en líneas de 12 caracteres; su rendimiento fuera de ese dominio o con líneas más largas no está documentado.
- Riesgo de alucinación de caracteres: la decodificación CTC puede producir secuencias plausibles pero incorrectas en zonas de baja legibilidad.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus histórico limitado puede heredar sesgos de estilo y vocabulario de ese corpus.
- Licencia MIT: permite uso comercial, pero el dataset subyacente (Pinkas, CC-BY-4.0) exige atribución.
- No hay información sobre cuantizaciones ni formatos alternativos de pesos, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k12p
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k12p-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no disponible el enlace directo en la información proporcionada
