# Attahir/afriguard-qwen35-4b-task-a-dual-view-merged

## Resumen

AfriGuard-Qwen3.5-4B-Task-A-Dual-View es un modelo de clasificacion binaria de seguridad para interacciones con IA, afinado sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1. Lo desarrolla el usuario Attahir como parte del proyecto AfriGuard, asociado al dataset israel/AfriGuard, y su tarea (Task A) consiste en determinar si una interaccion formada por un prompt de usuario y una respuesta del asistente es segura o insegura.

A diferencia de los clasificadores de seguridad convencionales, que concatenan prompt y respuesta en una unica secuencia, este modelo emplea una arquitectura dual-view: codifica por separado ambas componentes con dos encoders Transformer independientes, aplica atencion cruzada bidireccional y fusiona cuatro representaciones a nivel de interaccion (prompt, respuesta, diferencia absoluta y producto elemento a elemento) antes de una cabeza de clasificacion binaria. El backbone cuenta con 4.205.751.296 parametros y el repositorio ocupa 9,4 GB con pesos en safetensors.

Su relevancia radica en que cubre diez lenguas africanas (amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu), una cobertura poco frecuente en modelos de seguridad, y se publica bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de moderacion. El modelo se ha publicado el 24 de diciembre de 2026 y, en el momento de redactar esta ficha, registra 0 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5 (qwen3_5_text) con LoRA + dos encoders Transformer independientes (prompt y respuesta), atencion cruzada bidireccional, fusion de caracteristicas y cabeza de clasificacion binaria |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Amharico (am), hausa (ha), igbo (ig), oromo (om), shona (sn), suajili (sw), twi (tw), wolof (wo), yoruba (yo), zulu (zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, sobre el que se aplica un ajuste fino con LoRA. El mismo backbone adaptado con LoRA codifica ambas vistas de la interaccion: el prompt del usuario y la respuesta del asistente. Sobre esas representaciones se aplican dos capas encoder Transformer con parametros independientes (Prompt Encoder y Response Encoder), con dimension oculta heredada del modelo base, 8 cabezas de atencion cuando es posible (o 4, 2 o 1 en su defecto), dimension feed-forward de cuatro veces la dimension oculta, dropout de 0,1, procesamiento batch-first y normalizacion previa a la capa.

A continuacion, dos modulos de atencion cruzada multi-cabeza independientes permiten que la representacion del prompt atienda a la de la respuesta y viceversa, con conexiones residuales y Layer Normalization. Tras el pooling medio enmascarado de cada vista, se concatenan cuatro vectores (prompt, respuesta, diferencia absoluta y producto elemento a elemento), generando una representacion conjunta de cuatro veces la dimension oculta del modelo base, que alimenta una cabeza de clasificacion binaria con etiquetas safe (0) y unsafe (1).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de etapas de RLHF o DPO. La evaluacion documentada se realiza sobre el conjunto de desarrollo completo con metricas desglosadas por idioma, y la metrica declarada en los metadatos del Hub es F1.

## Capacidades

- Clasificacion binaria de seguridad de interacciones IA: predice safe o unsafe a partir del par prompt-respuesta.
- Procesamiento dual-view: analiza de forma independiente el prompt del usuario y la respuesta del asistente.
- Atencion cruzada bidireccional para capturar la relacion contextual entre peticion y respuesta.
- Fusion de caracteristicas a nivel de interaccion (diferencia y producto elemento a elemento) para detectar desalineaciones entre prompt y respuesta.
- Soporte multilingue en diez lenguas africanas: amharico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulu.
- Integracion con la libreria transformers y pipeline text-classification.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling ni uso como agente; el modelo esta especializado exclusivamente en clasificacion.

## Casos de uso

- Moderacion de contenido en plataformas de chat: el modelo recibe el prompt del usuario y la respuesta generada y emite una etiqueta safe o unsafe, permitiendo filtrar respuestas antes de mostrarlas al usuario final.
- Auditoria de interacciones en servicios multilingues africanos: al cubrir diez lenguas, permite revisar conversaciones en suajili, hausa, yoruba o zulu sin depender de clasificadores entrenados solo en ingles.
- Evaluacion de seguridad en pipelines de generacion aumentada (RAG): se puede aplicar como filtro posterior a la generacion para detectar respuestas que, aun siendo plausibles, resultan inseguras en el contexto del prompt original.
- Investigacion en seguridad de IA multilingual: el marco dual-view y la evaluacion por idioma del dataset israel/AfriGuard facilitan estudios comparativos sobre sesgos de seguridad entre lenguas africanas.
- Monitorizacion de asistentes desplegados: integrado como paso de validacion en un sistema de atencion al cliente automatizada, permite registrar tasas de interacciones unsafe y activar revision humana.
- Etiquetado de datos para construccion de datasets de seguridad: el clasificador puede preanotar pares prompt-respuesta en corpus africanos y acelerar la creacion de conjuntos de entrenamiento supervisados.
- Control de calidad en entornos educativos o infantiles: permite cribar respuestas de un asistente antes de exponerlas a usuarios vulnerables, usando el par completo de la interaccion en lugar de solo la respuesta.

## Benchmarks y rendimiento

La model card indica que el modelo se evalua sobre el conjunto de desarrollo completo con metricas especificas por idioma y que la metrica declarada en los metadatos del Hub es F1, pero no se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.205.751.296 parametros en precision FP16 se requeririan aproximadamente 8,4 GB solo para pesos, mas memoria para activaciones y el estado de atencion; en FP32 ascenderia a unos 16,8 GB. No se documentan cuantizaciones oficiales.
- GPU recomendadas: para FP16, una GPU con 16 GB o mas (por ejemplo RTX 4090, A10G, L4 o A100); para FP32, una A100 de 40 GB o superior.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM en FP16; en tarjetas de 8 GB no cabria en FP16 sin cuantizacion, y no se ofrecen pesos GGUF o cuantizados.
- Opciones de despliegue: transformers con pipeline text-classification; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AfriGuard-Qwen3.5-4B-Task-A-Dual-View | 4.205.751.296 | no disponible | Apache 2.0 | Clasificacion binaria de seguridad dual-view en 10 lenguas africanas |
| McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1 | no disponible | no disponible | no disponible | Modelo base instructivo para lenguas africanas |
| Clasificadores de seguridad genericos (p. ej. Llama Guard) | no disponible | no disponible | no disponible | Clasificacion de seguridad principalmente en ingles |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la categoria y al enfoque.

## Limitaciones y advertencias

- El modelo es un clasificador binario especializado: no debe usarse para generacion de texto ni para tareas fuera de la clasificacion de seguridad de interacciones.
- No se han publicado resultados numericos de benchmarks, por lo que el rendimiento real por idioma no se puede verificar con datos independientes.
- Riesgo de alucinacion y de falsos negativos/positivos en la clasificacion: al no documentarse el tamano ni la composicion del dataset de entrenamiento, no es posible estimar la cobertura de casos limite.
- La longitud de contexto no esta documentada, lo que impide garantizar el comportamiento con conversaciones largas.
- El modelo se evalua sobre el conjunto de desarrollo del proyecto AfriGuard; su generalizacion a dominios o lenguas fuera de las diez listadas no esta acreditada.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo se basa en McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, cuyas condiciones de licencia y uso no se detallan en la informacion disponible y conviene verificar antes de un despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el Hub y se publico hace pocos dias, por lo que su madurez y soporte comunitario son limitados.
- No se documentan sesgos conocidos especificos, pero al tratarse de un clasificador de seguridad entrenado sobre datos africanos, puede presentar sesgos derivados de la distribucion del dataset israel/AfriGuard.

## Enlaces

- Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-a-dual-view-merged
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset: https://huggingface.co/datasets/israel/AfriGuard
