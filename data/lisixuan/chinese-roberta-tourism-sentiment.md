# lisixuan/chinese-roberta-tourism-sentiment

## Resumen

chinese-roberta-tourism-sentiment es un clasificador de sentimiento en tres clases (negativo, neutro, positivo) para resenas turisticas en chino. Lo desarrolla el usuario lisixuan como parte de su trabajo de fin de grado en la Universidad de Ciencia y Tecnologia de Macao (MUST), dentro de un proyecto de analisis multimodal de sentimiento sobre publicaciones de turismo en Xiaohongshu. El modelo es el componente textual (T2) de ese proyecto y se obtiene mediante fine-tuning de hfl/chinese-roberta-wwm-ext.

Se trata de un BERT base chino con 102.269.955 parametros, adaptado a una tarea de clasificacion de secuencias con ventana de 128 tokens. Su relevancia es acotada: no es un modelo generativo ni compite en benchmarks generales, sino un clasificador especializado y ligero que puede ejecutarse en CPU o en GPU de consumo para tareas de moderacion, analisis de opinion o enriquecimiento de pipelines de datos turisticos en chino.

El modelo se publica con licencia "other" y uso restringido a investigacion academica, dado que el repositorio del dataset original (SenTARev) no declara licencia. No cuenta con descargas ni likes en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), fine-tuning de hfl/chinese-roberta-wwm-ext |
| Parametros totales | 102.269.955 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion dinamica via PyTorch, no documentada por el autor) |
| Idiomas soportados | chino (zh) |
| Licencia | other (uso solo para investigacion academica segun la model card) |
| Formato de pesos | safetensors |
| Tarea | clasificacion de texto (3 clases: 0 negativo, 1 neutro, 2 positivo) |
| Tamano del repo | 0.4 GB |

## Arquitectura y entrenamiento

El modelo parte de hfl/chinese-roberta-wwm-ext, un BERT base con whole word masking entrenado sobre corpus chino, y se ajusta como clasificador de secuencias con tres etiquetas de salida. No hay innovaciones arquitectonicas propias: es un fine-tuning estandar de clasificacion sobre un encoder preentrenado.

El entrenamiento utiliza el dataset SenTARev (resenas de atracciones turisticas chinas), deduplicado y dividido de forma estratificada por etiqueta en 24.077 ejemplos de entrenamiento, 3.010 de validacion y 3.010 de test. Se aplican pesos de clase iguales a la raiz cuadrada de la inversa de la frecuencia. Hiperparametros: longitud maxima 128, 3 epocas, learning rate 2e-5, batch size 16, semilla 42, conservando la epoca con mejor Macro-F1 de validacion. Para entradas de mas de 128 tokens, el autor trunca manteniendo el primer cuarto y los tres cuartos finales de los tokens durante el entrenamiento; el pipeline de Hugging Face, en cambio, solo conserva el inicio. No se documenta uso de RLHF ni DPO (no aplica a un clasificador).

## Capacidades

- Clasificacion de sentimiento en tres clases (negativo, neutro, positivo) sobre texto en chino.
- Especializado en resenas de atracciones turisticas y, con menor rendimiento, en publicaciones de redes sociales sobre turismo.
- Inferencia ligera: 102 M de parametros, ejecutable en CPU.
- Integracion directa con `transformers.pipeline("text-classification")`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al chino; no se documenta soporte de otros idiomas.

## Casos de uso

- Moderacion y triaje de resenas turisticas: clasificar automaticamente resenas de plataformas de viajes en chino para priorizar las negativas y derivarlas a atencion al cliente. Adecuado por su bajo coste de inferencia y su especializacion en el dominio.
- Analisis de opinion agregado: procesar lotes de resenas de atracciones para calcular la distribucion de sentimiento por destino y detectar caidas de satisfaccion. La ventana de 128 tokens cubre resenas cortas tipicas.
- Enriquecimiento de datasets: etiquetar grandes volumenes de texto turistico chino como paso previo a un analisis estadistico o a un modelo multimodal, dado que el modelo es ligero y puede ejecutarse en CPU.
- Monitorizacion de redes sociales: aplicar el clasificador a publicaciones de Xiaohongshu u otras plataformas, con la advertencia de que el rendimiento cae en ese dominio (Macro-F1 0.646 en transferencia zero-shot).
- Filtrado previo en pipelines de NLP: usar el clasificador como primera etapa para separar resenas positivas y negativas antes de un analisis mas costoso (por ejemplo, extraccion de entidades o resumen).
- Investigacion academica en analisis de sentimiento: servir de linea base reproducible (semilla 42, hiperparametros documentados) para comparar con otros enfoques en el dominio turistico chino.
- Clasificacion en dispositivos con recursos limitados: al tener 102 M de parametros y pesos de 0.4 GB, puede desplegarse en entornos sin GPU para tareas de etiquetado por lotes.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Macro-F1 |
|---|---|
| SenTARev validacion | 0.854 |
| SenTARev test | 0.838 |
| Publicaciones de Macao en Xiaohongshu (462, anotadas por LLM, transferencia zero-shot) | 0.646 |

En las semillas 42/43/44, el Macro-F1 de test sobre SenTARev es 0.834 ± 0.004. La clase neutra es la mas debil. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (102 M de parametros, pesos de aproximadamente 0.4 GB); menos de 0.5 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, T4 o incluso en CPU.
- Cabe en cualquier GPU de consumo e integrada; la inferencia en CPU es viable para lotes moderados.
- Opciones de despliegue: `transformers` pipeline, TorchServe, FastAPI con PyTorch, ONNX Runtime. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chinese-roberta-tourism-sentiment | 102 M | 128 tokens | Clasificacion de sentimiento turistico (3 clases) | other (solo investigacion) | Hugging Face |
| hfl/chinese-roberta-wwm-ext | 102 M | 512 tokens | Modelo base chino (no clasificador) | no disponible en la informacion | Hugging Face |
| Modelos de sentimiento chino genericos | no disponible | no disponible | Clasificacion binaria/multiclase | no disponible | no disponible |

La comparacion con alternativas especializadas no esta disponible en la informacion proporcionada. El modelo base hfl/chinese-roberta-wwm-ext sirve como referencia de arquitectura y tamano, pero no es un clasificador de sentimiento por si mismo.

## Limitaciones y advertencias

- Licencia restrictiva: el repositorio de SenTARev no declara licencia, por lo que el modelo se comparte solo para investigacion academica; el uso comercial no esta autorizado segun la model card.
- Entrenado sobre resenas de atracciones turisticas; el rendimiento cae en publicaciones largas de redes sociales, sarcasmo y textos dependientes de imagenes.
- La clase neutra es la mas debil, lo que puede generar confusiones entre neutro y las clases polares.
- Las etiquetas del conjunto de Xiaohongshu provienen de un LLM y no han sido verificadas completamente por humanos, por lo que el Macro-F1 de 0.646 es una estimacion preliminar.
- Ventana de contexto de 128 tokens: el pipeline de Hugging Face solo conserva el inicio del texto, lo que puede perder informacion relevante en entradas largas.
- Riesgo de alucinacion no aplica (no es generativo), pero si de clasificacion erronea en dominios distintos al de entrenamiento.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El codigo del proyecto esta en un repositorio privado, lo que limita la reproducibilidad externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lisixuan/chinese-roberta-tourism-sentiment
- Modelo base: https://huggingface.co/hfl/chinese-roberta-wwm-ext
- Dataset SenTARev: https://github.com/peterpan23/SenTARev-
- Codigo del proyecto (repositorio privado): https://github.com/MUST-FYP-2026/FYP-2026-015
