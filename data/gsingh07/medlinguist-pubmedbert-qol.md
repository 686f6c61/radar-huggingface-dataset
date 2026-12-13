# gsingh07/medlinguist-pubmedbert-qol

## Resumen

Medlinguist-pubmedbert-qol es un clasificador de texto multi-etiqueta especializado en identificar cinco temas de calidad de vida (QoL) en narrativas en primera persona de pacientes con hernia. Lo desarrolla el usuario gsingh07 y se construye mediante fine-tuning del modelo biomedico microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract, un BERT base adaptado al dominio biomedico con 109,5 millones de parametros. El modelo resuelve la tarea de etiquetar automaticamente fragmentos de texto clinico segun temas como sintomas y funcionalidad, imagen corporal, salud mental, relaciones personales y situacion laboral o financiera.

La relevancia del modelo es limitada y muy acotada: se trata de un experimento de investigacion entrenado exclusivamente con datos sinteticos generados por un LLM a partir de especificaciones de personas, sin ninguna narrativa real de pacientes. Su interes principal es metodologico, como ejemplo de pipeline de clasificacion multi-etiqueta sobre dominio biomedico con datos sinteticos, y no como herramienta lista para produccion clinica.

Arquitectura transformer encoder (BERT base), contexto de 512 tokens y licencia MIT. El repositorio ocupa 0,4 GB y acumula 22 descargas en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, PubMedBERT) |
| Parametros totales | 109.486.085 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (maximo de BERT); entrenamiento con max length 256 |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16; admite cuantizacion estandar via transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atencion) inicializado desde PubMedBERT, la variante de BiomedBERT entrenada desde cero sobre abstracts de PubMed. Sobre esa base se anade una cabeza de clasificacion multi-etiqueta con cinco salidas y se entrena con perdida BCE (Binary Cross Entropy), lo que permite que varias etiquetas esten activas simultaneamente. La prediccion se realiza aplicando sigmoide al logit y umbralizando a 0,5.

El entrenamiento usa el Trainer de Hugging Face con 8 epocas, learning rate 3e-5, tamano de lote 8 y longitud maxima de 256 tokens, seleccionando el mejor checkpoint por macro-F1 en validacion. Los datos son 459 narrativas sinteticas de entrenamiento y 51 de validacion, generadas por un LLM a partir de especificaciones de personas sembradas. No se emplearon datos reales de pacientes ni anotacion humana; las etiquetas corresponden a los temas objetivo del generador, no a juicio clinico. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto multi-etiqueta en cinco temas de calidad de vida: symptoms_function, body_image, mental_health, relationships y employment_financial.
- Deteccion simultanea de varias etiquetas por fragmento gracias a la formulacion con perdida BCE y umbral sigmoide.
- Procesamiento de narrativas en primera persona en ingles, con contexto de hasta 512 tokens.
- Comprension de vocabulario biomedico y clinico heredada del preentrenamiento de PubMedBERT.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- No tiene capacidades de vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion sobre clasificacion de temas de calidad de vida: el modelo sirve como punto de partida para experimentos academicos sobre etiquetado multi-etiqueta en narrativas de salud, dado que su pipeline y datos sinteticos son reproducibles.
- Prototipado de sistemas de triaje de testimonios: en una demo se podria usar para separar narrativas de pacientes por tema (por ejemplo, detectar menciones de salud mental frente a funcionalidad fisica) antes de una revision humana.
- Generacion de datos y evaluacion de pipelines: util como componente de referencia para comparar tecnicas de clasificacion multi-etiqueta frente a baselines como TF-IDF mas regresion logistica.
- Analisis exploratorio de foros o encuestas en ingles: permite agrupar texto libre de pacientes con hernia por dimensiones de calidad de vida para estudios preliminares, siempre con validacion humana.
- Docencia y formacion en NLP biomedico: ejemplo practico de fine-tuning de PubMedBERT con perdida BCE y seleccion de checkpoint por macro-F1.
- Benchmark interno de modelos: sirve como modelo pequeno y rapido (109 M de parametros) para validar infraestructura de inferencia de clasificacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion sobre 149 narrativas sinteticas reservadas, segun la model card:

| Modelo | Macro-F1 | Micro-F1 |
|---|---|---|
| TF-IDF + regresion logistica (baseline) | 0,911 | 0,914 |
| Medlinguist-pubmedbert-qol | 0,963 | 0,963 |

No se han publicado resultados sobre datos reales de pacientes ni sobre benchmarks estandar (MMLU, HumanEval, GSM8K u otros), que no aplican a esta tarea de clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 y 0,2-0,3 GB en fp16, dado el tamano de 109 M de parametros.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para inferencia por lotes.
- Cabe holgadamente en GPU consumer e incluso en entornos sin GPU para cargas moderadas.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), vLLM no aplica de forma nativa a clasificacion BERT, pero si ONNX Runtime, TorchScript y pipelines de clasificacion de Hugging Face; llama.cpp y Ollama no estan orientados a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera inferencia en milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medlinguist-pubmedbert-qol | 109,5 M | 512 | Clasificacion multi-etiqueta QoL (5 temas) | MIT | Hugging Face |
| microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract | 109,5 M | 512 | Modelo base biomedico (MLM) | MIT | Hugging Face |
| TF-IDF + regresion logistica (baseline del autor) | No aplica | No aplica | Clasificacion multi-etiqueta QoL | No disponible | Repo del autor |

No se dispone de datos de rendimiento de PubMedBERT base en esta tarea concreta, ya que es un modelo de representacion y no un clasificador entrenado. La comparativa con otros clasificadores QoL especificos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el texto generado por LLM es mas regular que el habla real de pacientes, por lo que se espera una caida de rendimiento en narrativas reales.
- Las etiquetas son los temas objetivo del generador, no anotaciones humanas; no hay garantia de que reflejen criterios clinicos.
- Riesgo de alucinacion y falsos positivos en textos fuera de dominio, dado el entrenamiento con un conjunto pequeno (459 ejemplos).
- Solo soporta ingles; no se ha evaluado en otros idiomas.
- Uso previsto exclusivamente para investigacion y demostracion: no es un dispositivo medico ni debe emplearse para decisiones clinicas.
- Licencia MIT permite uso comercial, pero el autor restringe explicitamente el uso a investigacion y demo; conviene revisar la implicacion legal antes de cualquier despliegue en produccion.
- No se documentan sesgos especificos, pero al derivar de datos sinteticos generados por LLM puede heredar sesgos del generador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gsingh07/medlinguist-pubmedbert-qol
- Dataset sintetico: https://huggingface.co/datasets/gsingh07/qol-hernia-synthetic
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract
- Repositorio de evaluacion (QoL-Hernia v2, referencia en la model card): no disponible como URL directa en la informacion proporcionada
