# frgonzba/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado de mrm8488/electricidad-base-discriminator, un transformer de tipo Electra preentrenado especificamente para espanol. Lo publica el usuario frgonzba en Hugging Face y su proposito declarado, a tenor del nombre, es clasificar contenido relacionado con la web Muchocine, si bien la model card no documenta la tarea exacta ni las etiquetas de salida.

Se trata de un modelo pequeno (109.854.725 parametros, unos 0,4 GB en safetensors) pensado para inferencia ligera en CPU o GPU de consumo. La model card es practicamente un esqueleto generado automaticamente por el Trainer de Hugging Face: no incluye descripcion del dataset, ni lista de etiquetas, ni idiomas, ni licencia, lo que limita seriamente su reutilizacion fuera del contexto inmediato del autor.

Su relevancia es por tanto acotada: sirve como ejemplo de fine-tuning de un encoder Electra en espanol y como posible componente de un pipeline de clasificacion concreto, pero no debe considerarse un modelo de proposito general ni un clasificador listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Electra (transformer encoder, discriminador) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Electra suele usar 512 tokens, pero no se confirma en la informacion) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponibles (el modelo base esta orientado a espanol) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mrm8488/electricidad-base-discriminator, un Electra base entrenado para espanol. Electra emplea un esquema de preentrenamiento discriminativo (deteccion de tokens reemplazados) en lugar del enmascaramiento clasico de BERT, lo que suele traducirse en una mayor eficiencia de entrenamiento para un mismo presupuesto de computo. La cabeza de clasificacion se anade sobre el encoder y se ajusta de forma supervisada.

El entrenamiento se realizo con el Trainer de Hugging Face durante 3 epocas, con learning rate 5e-05, batch de 64, semilla 42, optimizador AdamW fused y scheduler lineal. El conjunto de datos no se identifica en la model card ("None dataset"). Los resultados de validacion por epoca fueron: epoca 1 con perdida 0,6980 y accuracy 0,9818; epoca 2 con perdida 0,1049 y accuracy 0,9925; epoca 3 con perdida 0,0282 y accuracy 0,9985. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un encoder de clasificacion.

## Capacidades

- Clasificacion de texto: produce etiquetas sobre secuencias de entrada mediante la cabeza de clasificacion ajustada.
- Especializacion en castellano: hereda del modelo base Electricidad el sesgo hacia texto en espanol.
- Inferencia ligera: 109,8 M de parametros permiten ejecucion en CPU con latencia baja.
- Integracion con el ecosistema transformers: compatible con `pipeline("text-classification")` y con endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No se documentan capacidades multilingues ni modo de razonamiento.

## Casos de uso

- Clasificacion de resenas o fichas de cine: dado el nombre del modelo, encaja en un pipeline que etiquete opiniones o metadatos de peliculas en castellano; requiere verificar las etiquetas reales antes de usarlo.
- Filtrado de contenido en un CMS: como clasificador binario o multiclase de baja latencia sobre textos cortos en espanol.
- Moderacion de comentarios: con 109 M de parametros puede ejecutarse en CPU dentro de un servicio de moderacion en tiempo real.
- Enriquecimiento de datasets: etiquetado automatico de grandes volumenes de texto en espanol para preentrenar o curar otros modelos.
- Componente en pipelines de busqueda: clasificacion de documentos para enrutar consultas o mejorar el ranking.
- Prototipado academico: ejemplo reproducible de fine-tuning de Electra en espanol para cursos o talleres.
- Baseline en experimentos de NLP: punto de partida para comparar con clasificadores mas grandes o basados en LLM.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluacion, sin especificar la composicion de dicho conjunto:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0125 |
| Accuracy | 0,9985 |

Resultados por epoca durante el entrenamiento:

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 1.0 | 654 | 0,6980 | 0,0729 | 0,9818 |
| 2.0 | 1308 | 0,1049 | 0,0329 | 0,9925 |
| 3.0 | 1962 | 0,0282 | 0,0125 | 0,9985 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos en la informacion disponible. La accuracy de 0,9985 debe interpretarse con cautela al no conocerse el dataset ni el reparto de clases.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (0,4 GB de pesos); menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier modelo moderno (RTX 3060, RTX 4090, GTX 1650, etc.).
- Ejecucion en CPU: viable, con latencias de decenas de milisegundos por secuencia corta.
- Opciones de despliegue: transformers con `pipeline`, TorchServe, FastAPI con inferencia directa, ONNX Runtime; llama.cpp y Ollama no aplican al ser un encoder de clasificacion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine | 109,9 M | no disponible | Clasificacion de texto (es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | no disponible | Encoder base (es) | no disponible | Hugging Face |
| BERT-base-multilingual-cased | ~178 M | 512 tokens | Encoder base multilingue | Apache 2.0 | Hugging Face |
| roberta-base-bne | ~125 M | 512 tokens | Encoder base (es) | Apache 2.0 | Hugging Face |

La comparacion con alternativas es limitada porque la model card no documenta la tarea concreta, el dataset ni la licencia. Frente a encoders genericos como BERT multilingue o RoBERTa-BNE, este modelo parte de un preentrenamiento especifico en espanol, lo que suele beneficiar tareas de clasificacion en castellano, pero carece de la documentacion y la licencia clara de aquellos.

## Limitaciones y advertencias

- Model card incompleta: no se especifican dataset, etiquetas, idiomas ni proposito exacto, lo que impide conocer que aprende realmente el modelo.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor; el modelo base tambien carece de licencia declarada en esta ficha.
- Riesgo de sobreajuste: una accuracy de 0,9985 con un dataset no documentado sugiere posible fuga de datos o un conjunto de evaluacion poco representativo.
- Sesgos desconocidos: al no documentarse la composicion del corpus, no es posible evaluar sesgos de genero, origen o ideologia.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de clasificaciones erroneas con alta confianza.
- Contexto maximo no confirmado: si se hereda el limite de 512 tokens de Electra, los textos largos requeriran truncado.
- Sin garantias de produccion: no hay tests, versionado semantico ni soporte del autor; conviene evaluarlo en un conjunto propio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frgonzba/clasificador-muchocine
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Documentacion de Electra (paper original): https://arxiv.org/abs/2003.10555
- Documentacion de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
