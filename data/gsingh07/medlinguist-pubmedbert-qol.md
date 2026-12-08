# gsingh07/medlinguist-pubmedbert-qol

## Resumen

MedLinguist PubMedBERT QoL es un clasificador de texto multi-etiqueta especializado en identificar cinco temáticas de calidad de vida (QoL) en narrativas de pacientes con hernia escritas en primera persona. Lo desarrolla el usuario gsingh07 como parte del proyecto MedLinguist v2 y se obtiene mediante fine-tuning de `microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract`, un encoder BERT base preentrenado sobre literatura biomédica.

El modelo resuelve una tarea acotada: dado un texto narrativo de un paciente, asigna una o varias de las etiquetas `symptoms_function`, `body_image`, `mental_health`, `relationships` y `employment_financial`. Se trata de un clasificador de 109 millones de parámetros con ventana de 256 tokens, pensado para investigación y demostración, no para uso clínico.

Su relevancia es metodológica más que de rendimiento: ilustra un pipeline completo de fine-tuning sobre datos sintéticos generados por un LLM, con una evaluación comparada frente a una línea base clásica (TF-IDF + regresión logística). La licencia MIT y el reducido tamaño del checkpoint (0,4 GB) facilitan su reproducción y despliegue en entornos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (PubMedBERT), cabeza de clasificación multi-etiqueta |
| Parametros totales | 109.486.085 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización estándar de PyTorch/ONNX no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de PubMedBERT base uncased (arquitectura BERT de 12 capas, 768 dimensiones ocultas, 12 cabezas de atención), preentrenado por Microsoft sobre resúmenes y textos completos de PubMed. Sobre ese encoder se añade una cabeza de clasificación con cinco salidas y se entrena con pérdida BCE (Binary Cross-Entropy) para permitir multi-etiqueta, usando el `Trainer` de Hugging Face durante 8 épocas, con learning rate 3e-5, batch size 8 y longitud máxima de 256 tokens. El checkpoint final se selecciona según el macro-F1 de validación.

Los datos de entrenamiento son exclusivamente sintéticos: 459 narrativas de entrenamiento y 51 de validación, generadas por un LLM a partir de especificaciones de persona sembradas. No se emplearon datos reales de pacientes. Las etiquetas corresponden a los temas objetivo del generador, no a anotaciones humanas, lo que constituye una diferencia importante respecto a un corpus clínico anotado. La umbralización de predicción es sigmoide ≥ 0,5.

## Capacidades

- Clasificación multi-etiqueta de texto en inglés sobre cinco temáticas de calidad de vida en narrativas de pacientes con hernia.
- Asignación simultánea de varias etiquetas por documento (no exclusiva).
- Procesamiento de textos de hasta 256 tokens, suficiente para narrativas breves en primera persona.
- Dominio biomédico gracias al preentrenamiento de PubMedBERT sobre literatura científica.
- Salida de probabilidades por etiqueta mediante sigmoide, apta para umbralización ajustable.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un encoder de clasificación, no un modelo generativo.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre extracción de temáticas de calidad de vida: el modelo permite etiquetar rápidamente narrativas sintéticas o de dominio similar para estudiar la distribución de temas (síntomas, imagen corporal, salud mental, relaciones, empleo) en un corpus piloto.
- Prototipado de pipelines de análisis cualitativo asistido: sirve como componente de clasificación en un sistema que agrupe testimonios de pacientes por dimensión de QoL antes de una revisión humana.
- Evaluación comparativa de enfoques: al incluir una línea base TF-IDF + regresión logística en su model card, es útil como referencia para experimentos que comparen encoders biomédicos frente a métodos clásicos en tareas de clasificación temática.
- Docencia y demostración de fine-tuning: su tamaño (109 M parámetros, 0,4 GB) y licencia MIT lo hacen idóneo para talleres sobre clasificación multi-etiqueta con Hugging Face `Trainer`.
- Filtrado previo en estudios observacionales: puede usarse para preetiquetar grandes volúmenes de texto narrativo y priorizar qué documentos revisar manualmente, reduciendo el coste de anotación.
- Generación de datos de prueba en desarrollo de software sanitario: permite simular etiquetas de QoL en entornos de prueba sin exponer datos reales de pacientes, dado que se entrenó solo con datos sintéticos.

## Benchmarks y rendimiento

Evaluación sobre 149 narrativas sintéticas retenidas (según la model card del autor):

| Modelo | Macro-F1 | Micro-F1 |
|---|---|---|
| TF-IDF + regresión logística (línea base) | 0,911 | 0,914 |
| MedLinguist PubMedBERT QoL | 0,963 | 0,963 |

No se han publicado resultados sobre datos reales de pacientes ni sobre benchmarks estándar (MMLU, HumanEval, GSM8K u otros), que además no aplican a un modelo de clasificación de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los pesos (109 M parámetros); con overhead de activaciones y tokenizador, menos de 1 GB para batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con PyTorch, exportación a ONNX Runtime, TorchScript, o servicios de inferencia ligeros; no requiere vLLM ni TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada; por su tamaño, se espera latencia de milisegundos por documento en GPU moderna y de decenas de milisegundos en CPU, si bien no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedLinguist PubMedBERT QoL (este) | 109 M | 256 tokens | Clasificación multi-etiqueta de QoL | MIT | Hugging Face |
| PubMedBERT base (modelo base) | 109 M | 512 tokens | Encoder general biomédico (sin cabeza de tarea) | MIT | Hugging Face |
| BioBERT base | 109 M | 512 tokens | Encoder general biomédico | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (línea base del autor) | no aplica | no aplica | Clasificación multi-etiqueta | no aplica | Código propio |

La comparación con PubMedBERT y BioBERT es estructural (mismo tamaño y dominio), no de rendimiento en esta tarea concreta, ya que no existen resultados publicados de esos modelos sobre el conjunto sintético del autor. No se dispone de comparativas frente a otros clasificadores específicos de temáticas de QoL en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el texto generado por LLM es más regular que el habla real de pacientes, por lo que se espera una caída de rendimiento en narrativas reales.
- Las etiquetas reflejan los temas objetivo del generador, no anotaciones humanas; no hay garantía de que correspondan a criterios clínicos validados.
- Uso previsto únicamente para investigación y demostración; no es un dispositivo médico ni debe emplearse para decisiones clínicas.
- Idioma limitado al inglés y ventana de 256 tokens, insuficiente para documentos largos sin truncado o segmentación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente fuera de la distribución sintética.
- Sesgos potenciales derivados de las personas sembradas para generar los datos sintéticos; no documentados por el autor.
- Licencia MIT permite uso comercial, pero la naturaleza sintética y no validada clínicamente desaconseja su uso en producción sanitaria sin una reevaluación sobre datos reales anotados.
- Sin métricas de calibración ni análisis por subgrupo publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gsingh07/medlinguist-pubmedbert-qol
- Dataset sintético: https://huggingface.co/datasets/gsingh07/medlinguist-synthetic-qol
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract
