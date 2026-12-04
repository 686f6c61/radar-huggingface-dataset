# frgonzba/clasificador-punta-cana

## Resumen

`clasificador-punta-cana` es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado del modelo base `mrm8488/electricidad-base-discriminator`, un transformer de tipo ELECTRA preentrenado en espanol. Lo publica el usuario frgonzba en Hugging Face y esta pensado para una tarea concreta de clasificacion binaria o multiclase relacionada con el fenomeno de la "punta cana", si bien la model card no documenta la taxonomia exacta de etiquetas ni el dataset de entrenamiento utilizado.

El modelo cuenta con 109.854.725 parametros (unos 110 millones), lo que lo situa en la gama de modelos compactos tipo BERT-base, adecuados para inferencia en CPU o GPU de consumo con latencia baja. El repositorio ocupa 0.4 GB en formato safetensors y es compatible con la libreria transformers y con endpoints de inferencia estandar.

Su relevancia es limitada fuera del nicho para el que fue entrenado: se trata de un modelo de investigacion o uso interno, sin licencia declarada, sin idiomas documentados y con una model card generada automaticamente por el Trainer de Hugging Face que deja multiples apartados como "More information needed". Aun asi, resulta un ejemplo representativo del flujo de fine-tuning de ELECTRA en espanol para tareas de clasificacion especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder con discriminador estilo BERT) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base ELECTRA suele usar 512 tokens, pero no se declara en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es de espanol, pero el autor no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Tamano del repositorio | 0.4 GB |
| Libreria | transformers 5.26.0 (entrenado), PyTorch 2.14.1+cu130 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `mrm8488/electricidad-base-discriminator`, un ELECTRA base entrenado en espanol. ELECTRA emplea un esquema de preentrenamiento con discriminador y generador: el generador reemplaza tokens y el discriminador aprende a detectar cuales han sido sustituidos, lo que produce representaciones mas eficientes por token que el enmascaramiento clasico de BERT. El resultado es un encoder de 12 capas y ~110 M de parametros, apropiado para tareas de clasificacion y extraccion de caracteristicas.

El entrenamiento se realizo con el Trainer de Hugging Face sobre un dataset no documentado ("unknown dataset" segun la model card). Los hiperparametros declarados son: learning rate 5e-05, batch size de 64 en entrenamiento y evaluacion, semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal y 3 epocas. El entrenamiento consta de 1215 pasos (405 por epoca). No se especifica si hubo aumentacion de datos, balanceo de clases ni validacion cruzada.

## Capacidades

- Clasificacion de texto: el modelo devuelve etiquetas de clasificacion para secuencias de entrada, segun la tarea para la que fue ajustado.
- Fine-tuning supervisado sobre un corpus no documentado, probablemente de dominio especifico (el nombre sugiere un fenomeno oceanografico o meteorologico).
- No soporta generacion de texto: es un encoder discriminativo, no un modelo causal.
- No dispone de tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni uso como agente.
- Capacidades multilingues: no declaradas; el modelo base es de espanol, por lo que se espera un rendimiento muy inferior en otros idiomas.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de documentos o noticias relacionadas con el fenomeno de la punta cana: el modelo puede etiquetar textos de entrada en funcion de la categoria aprendida, siempre que el dominio coincida con el dataset de entrenamiento.
- Filtrado de contenidos en un pipeline de ingestion de datos: dado su tamano compacto, puede ejecutarse en CPU para descartar o priorizar documentos antes de pasarlos a modelos mayores.
- Etiquetado asistido en proyectos de investigacion: util para preanotar un corpus y reducir el esfuerzo manual de revision.
- Prototipado rapido de clasificadores de dominio en espanol: sirve como linea base para comparar con otros modelos ELECTRA o BERT en espanol.
- Despliegue en entornos con recursos limitados: con ~110 M de parametros, cabe en cualquier GPU de consumo e incluso en CPU con latencias de milisegundos por muestra.
- Integracion en APIs de clasificacion mediante el pipeline `text-classification` de transformers o endpoints compatibles.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

| Metrica | Valor |
|---|---|
| Loss de evaluacion (epoca 3) | 0.4427 |
| Accuracy de evaluacion (epoca 3) | 0.8395 |
| Accuracy en epoca 1 | 0.8368 |
| Accuracy en epoca 2 | 0.8405 |
| Loss de validacion en epoca 1 | 0.4331 |
| Loss de validacion en epoca 2 | 0.4301 |

El model-index oficial no contiene resultados adicionales (`results: []`). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0.44 GB (110 M parametros x 4 bytes); en fp16: ~0.22 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier RTX (incluso series antiguas), GTX 1050 o superior, y en iGPU con suficiente memoria compartida.
- Inferencia en CPU viable: si, con latencias tipicas de pocos milisegundos por muestra en CPUs modernas.
- Opciones de despliegue: pipeline de transformers, Text Generation Inference no aplica (no es generativo), vLLM no aplica, ONNX Runtime, TorchScript, endpoints de Hugging Face.
- Throughput y latencia: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-punta-cana | 109.854.725 | no disponible | Clasificacion de texto | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 (tipico en ELECTRA) | Modelo base encoder | no disponible en esta ficha | Hugging Face |
| BETO (bert-base-spanish-wwm-cased) | ~110 M | 512 | Modelo base encoder en espanol | MIT (segun su model card publica) | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamano; no hay datos de rendimiento comparables publicados para este fine-tuning concreto.

## Limitaciones y advertencias

- Model card incompleta: apartados de descripcion, usos previstos, limitaciones y datos de entrenamiento marcados como "More information needed".
- Dataset de entrenamiento no documentado: se desconoce la composicion, el dominio y el balance de clases, lo que impide evaluar la generalizacion.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados: aunque el modelo base es de espanol, no se garantiza un comportamiento correcto en variantes dialectales ni en otros idiomas.
- Riesgo de alucinacion y sesgos: al ser un clasificador, el riesgo se manifiesta como falsos positivos o negativos sistematicos, no como texto inventado; los sesgos dependeran del dataset de entrenamiento, no documentado.
- Sin garantias de produccion: al no haber validacion externa ni benchmarks estandar, no se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo.
- Fecha de creacion futura (2026-12-04) en los metadatos de Hugging Face, lo que sugiere posibles inconsistencias en el registro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frgonzba/clasificador-punta-cana
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
