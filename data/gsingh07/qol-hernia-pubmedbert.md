# gsingh07/qol-hernia-pubmedbert

## Resumen

QoL-Hernia PubMedBERT es un clasificador de texto multi-etiqueta especializado en identificar cinco temas de calidad de vida en narrativas de pacientes con hernia, escritas en primera persona. Lo desarrolla el usuario gsingh07 y se construye mediante fine-tuning del modelo biomédico `microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract`. Su función es etiquetar automáticamente fragmentos de texto según los temas `symptoms_function`, `body_image`, `mental_health`, `relationships` y `employment_financial`, lo que resulta relevante para investigación cualitativa y análisis de experiencias de pacientes a escala.

El modelo es un transformer encoder BERT de 109,5 millones de parámetros, con una ventana de contexto de 256 tokens (longitud máxima de entrenamiento). Se ha entrenado exclusivamente con datos sintéticos generados por un LLM a partir de especificaciones de personas (459 muestras de entrenamiento y 51 de validación), sin emplear datos reales de pacientes. La licencia es MIT y el modelo está disponible en formato safetensors.

Su relevancia radica en demostrar un flujo de trabajo reproducible para clasificación temática en el dominio biomédico con datos sintéticos, alcanzando un macro-F1 de 0,963 sobre un conjunto de evaluación sintético de 149 narrativas. No obstante, al no haberse validado con datos reales, su utilidad en producción clínica es limitada y debe tratarse como herramienta de investigación y demostración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BiomedBERT/PubMedBERT base) |
| Parametros totales | 109.486.085 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones específicas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto multi-etiqueta (5 etiquetas) |
| Modelo base | microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract |
| Tamano del repositorio | 0,4 GB |
| Descargas | 22 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de PubMedBERT base, un transformer encoder con arquitectura BERT estándar (12 capas, atención multi-cabeza, embeddings de 768 dimensiones), adaptado al dominio biomédico mediante preentrenamiento sobre literatura de PubMed. Sobre esa base se añade una cabeza de clasificación con cinco salidas independientes, entrenada con pérdida BCE (entropía cruzada binaria), lo que permite asignación multi-etiqueta: un mismo texto puede activar varios temas simultáneamente.

El fine-tuning se realizó con el `Trainer` de Hugging Face durante 8 épocas, tasa de aprendizaje 3e-5, tamaño de lote 8 y longitud máxima de 256 tokens, seleccionando el mejor checkpoint según macro-F1 en validación. La predicción se activa cuando sigmoid(logit) ≥ 0,5. El conjunto de entrenamiento es enteramente sintético: 459 narrativas de entrenamiento y 51 de validación, generadas por un LLM a partir de especificaciones de personas. No se emplearon datos reales de pacientes ni anotaciones humanas; las etiquetas corresponden a los temas objetivo del generador.

## Capacidades

- Clasificación multi-etiqueta de texto en inglés sobre cinco temas de calidad de vida: `symptoms_function`, `body_image`, `mental_health`, `relationships` y `employment_financial`.
- Procesamiento de narrativas en primera persona de pacientes con hernia, con una ventana de hasta 256 tokens.
- Salida de probabilidades por etiqueta mediante sigmoid, con umbral configurable (por defecto 0,5).
- Especialización en vocabulario biomédico gracias al preentrenamiento de PubMedBERT.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de razonamiento explícito (thinking mode), visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de encuestas abiertas en investigación cualitativa: el modelo puede etiquetar automáticamente respuestas de pacientes con hernia según los cinco temas de calidad de vida, reduciendo el trabajo de codificación manual en estudios con cientos de respuestas.
- Triaje temático de narrativas de pacientes en portales de salud: permite clasificar relatos enviados por pacientes para dirigirlos a los equipos adecuados (por ejemplo, apoyo psicológico si se detecta `mental_health`).
- Investigación sobre impacto laboral y financiero: la etiqueta `employment_financial` facilita extraer menciones sobre limitaciones económicas o laborales en corpus de testimonios.
- Construcción de datasets etiquetados: sirve como etiquetador débil para preanotar corpus que después se revisan manualmente, acelerando la creación de conjuntos de datos anotados.
- Demostración de pipelines de clasificación biomédica con datos sintéticos: útil como ejemplo reproducible de fine-tuning de PubMedBERT para equipos que quieran replicar el flujo con sus propios datos.
- Monitorización de temas en foros o comunidades de pacientes: permite agregar y seguir la evolución de los temas de calidad de vida mencionados a lo largo del tiempo.
- Filtrado y enrutamiento en aplicaciones de investigación: descarta o prioriza textos según los temas de interés antes de un análisis más profundo.

## Benchmarks y rendimiento

Evaluación sobre 149 narrativas sintéticas reservadas (según la model card):

| Modelo | Macro-F1 | Micro-F1 |
|---|---|---|
| TF-IDF + regresión logística (baseline) | 0,911 | 0,914 |
| Este modelo | 0,963 | 0,963 |

No se han publicado resultados de benchmarks en datos reales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,45 GB para los pesos, más memoria para activaciones; en la práctica, menos de 1 GB en la mayoría de configuraciones.
- En fp16, los pesos ocupan alrededor de 0,22 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, T4, A100 o H100 sin problemas.
- Cabe en GPU consumer e incluso en CPU para lotes pequeños; el modelo es pequeño (109,5 M de parámetros).
- Opciones de despliegue: transformers (PyTorch), así como vLLM, TGI o llama.cpp no aplican directamente por ser un encoder de clasificación; para servir el modelo se usaría un endpoint de transformers o un servicio de inferencia tipo FastAPI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QoL-Hernia PubMedBERT | 109,5 M | 256 tokens | Clasificación multi-etiqueta de temas QoL | MIT | Hugging Face |
| PubMedBERT base (modelo base) | ~110 M | 512 tokens | Modelo de lenguaje biomédico (encoder) | MIT | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | No aplica | No aplica | Clasificación multi-etiqueta | No disponible | Repositorio del autor |

No se dispone de comparaciones con otros clasificadores específicos de calidad de vida en hernia en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el texto sintético es más regular que el habla real de pacientes, por lo que se espera un rendimiento inferior en narrativas reales.
- Las etiquetas corresponden a los temas objetivo del generador, no a anotaciones humanas, lo que puede introducir sesgos del LLM generador.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos o negativos en la clasificación, especialmente fuera del dominio sintético.
- Solo admite inglés y textos de hasta 256 tokens; narrativas más largas deben truncarse o dividirse.
- Uso previsto únicamente para investigación y demostración: no es un dispositivo médico ni debe emplearse para decisiones clínicas.
- Licencia MIT permite uso comercial, pero el autor restringe explícitamente el uso a investigación y demo, lo que genera una advertencia de responsabilidad en producción.
- No se han validado sesgos demográficos ni de otro tipo en los datos sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gsingh07/qol-hernia-pubmedbert
- Dataset sintético: https://huggingface.co/datasets/gsingh07/qol-hernia-synthetic
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract
