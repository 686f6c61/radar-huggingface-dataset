# D8mi8nx/MrBERT-es-platzi-project-nlp-con-transformers

## Resumen

MrBERT-es-platzi-project-nlp-con-transformers es un modelo de clasificacion de texto en castellano obtenido mediante fine-tuning de BSC-LT/MrBERT-es, el encoder de la familia ModernBERT desarrollado por el Barcelona Supercomputing Center. El autor, D8mi8nx, lo publica como artefacto de un proyecto formativo (Platzi, curso de NLP con transformers) y lo orienta a tareas de clasificacion supervisada. Cuenta con 150.245.378 parametros en formato safetensors y licencia Apache 2.0.

El modelo parte de una arquitectura ModernBERT, un transformer encoder con mejoras de eficiencia (attention con RoPE, alternancia de capas locales y globales, Flash Attention) que permite contextos mas largos que BERT clasico. Al ser un fine-tune de clasificacion, su salida es una distribucion de probabilidad sobre las clases del dataset de entrenamiento, no texto generativo.

Su relevancia practica es limitada: no hay informacion publicada sobre el dataset, las etiquetas ni los idiomas, y el model-index no declara resultados de benchmarks. La utilidad principal es como ejemplo reproducible de fine-tuning de un encoder castellano o como punto de partida para reentrenar sobre datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), fine-tune para clasificacion de texto |
| Parametros totales | 150.245.378 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BSC-LT/MrBERT-es; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (el modelo base es de castellano, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base BSC-LT/MrBERT-es pertenece a la familia ModernBERT: un encoder transformer con positional embeddings rotatorios (RoPE), atencion alternada entre capas locales y globales, y soporte de Flash Attention, disenado para mayor eficiencia y contexto mas largo que BERT. Sobre esa base se anadio una cabeza de clasificacion y se realizo un fine-tuning supervisado.

Segun la model card, el entrenamiento uso 2 epocas, learning rate 2e-5, batch de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW (variante fused, betas 0.9/0.999, epsilon 1e-8) y scheduler lineal. Se registran 5000 pasos totales (2500 por epoca). El dataset de entrenamiento no se identifica ("None dataset" en la model card) y no se documenta composicion, numero de tokens ni si hubo RLHF o DPO (no aplica en un clasificador supervisado). Las versiones de framework declaradas son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto supervisada: devuelve etiquetas y probabilidades sobre las clases aprendidas durante el fine-tuning.
- Embeddings de secuencia (representacion del token CLS) utilizables como features para otras tareas.
- Procesamiento de texto en castellano (por herencia del modelo base), aunque la model card no lo declara explicitamente.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no documentadas.
- Capacidad de agentes: no aplica.

## Casos de uso

- Moderacion de contenido en castellano: reentrenando la cabeza de clasificacion con etiquetas propias (spam, toxico, seguro), el encoder puede desplegarse como filtro de baja latencia en pipelines de comentarios o foros.
- Analisis de sentimiento en resenas: fine-tuning sobre un corpus etiquetado de opiniones permite clasificar polaridad en tiempo real con un modelo de 150 M de parametros que cabe en CPU.
- Clasificacion de tickets de soporte: asignar categoria o prioridad a incidencias entrantes; la arquitectura encoder es adecuada para inferencia por lotes a bajo coste.
- Deteccion de intencion en asistentes conversacionales: etiquetar la intencion del usuario antes de derivar a un sistema generativo, reduciendo el coste frente a un LLM.
- Etiquetado de documentos y triaje: clasificar correos, contratos o articulos por tematica en flujos de gestion documental.
- Base para experimentacion educativa: sirve como referencia reproducible de un pipeline de fine-tuning con Trainer sobre un encoder castellano, util en cursos y talleres.
- Extraccion de embeddings para busqueda semantica: usar la salida del encoder como vector de representacion en un indice vectorial, aunque requiere validar la calidad sobre el dominio objetivo.

## Benchmarks y rendimiento

Los unicos resultados declarados por el autor son de validacion durante el entrenamiento:

| Metrica | Epoca 1 (paso 2500) | Epoca 2 (paso 5000) |
|---|---|---|
| Training loss | 0.3372 | 0.2493 |
| Validation loss | 0.3496 | 0.4442 |
| Accuracy | 0.8583 | 0.8608 |

El model-index del modelo no contiene resultados adicionales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Nota: la validation loss empeora en la segunda epoca mientras la accuracy apenas mejora, lo que sugiere sobreajuste leve; conviene validar con datos propios.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16 y 1,2 GB en fp32 para los pesos; con overhead de activaciones, menos de 2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, 4060, 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, practicamente en todas las disponibles actualmente.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Embeddings Inference (el tag endpoints_compatible lo indica), y exportacion a ONNX para servir en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MrBERT-es-platzi-project-nlp-con-transformers | 150,2 M | no disponible | Apache 2.0 | Fine-tune de clasificacion, dataset no documentado |
| BSC-LT/MrBERT-es | no disponible (familia ModernBERT) | no disponible | no disponible en esta ficha | Modelo base sin cabeza de clasificacion |
| BETO (bert-base-spanish-wwm-cased) | 110 M | 512 tokens | MIT | Encoder castellano ampliamente usado como baseline |
| RoBERTa-base-bne | 125 M | 512 tokens | Apache 2.0 | Encoder castellano del BSC, alternativa clasica a ModernBERT |

La comparacion de rendimiento con estas alternativas no esta disponible porque el modelo no publica evaluacion sobre benchmarks comunes.

## Limitaciones y advertencias

- Dataset de entrenamiento no identificado: se desconoce el dominio, las etiquetas y el equilibrio de clases, por lo que el modelo no es fiable fuera de su distribucion original.
- Riesgo de sobreajuste: la validation loss aumenta en la segunda epoca sin mejora apreciable de accuracy.
- Idiomas no declarados: aunque el modelo base es castellano, no se documenta el alcance multilingue.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de un corpus no especificado, puede reproducir sesgos presentes en los datos.
- Alucinacion: no aplica en sentido generativo, pero la clasificacion puede ser erronea con alta confianza en entradas fuera de dominio.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni documentacion de procedencia de datos.
- Sin descargas ni validacion de la comunidad (0 descargas, 0 likes): no hay evidencia externa de su calidad.
- No apto para produccion sin reentrenamiento y evaluacion sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/D8mi8nx/MrBERT-es-platzi-project-nlp-con-transformers
- Modelo base: https://huggingface.co/BSC-LT/MrBERT-es
