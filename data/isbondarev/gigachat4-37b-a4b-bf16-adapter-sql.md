# isbondarev/gigachat4-37b-a4b-bf16-adapter-sql

## Resumen

El modelo `isbondarev/gigachat4-37b-a4b-bf16-adapter-sql` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el usuario isbondarev. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (adapter) que debe cargarse sobre el modelo base `ai-sage/GigaChat4-37B-A4B-bf16`, un modelo de lenguaje de gran tamano desarrollado por el equipo de GigaChat (Sber). El adaptador esta entrenado especificamente para tareas de generacion de SQL, segun indica el sufijo `-sql` en su identificador.

El interes de esta publicacion es limitado pero concreto: ofrece un ajuste fino ligero (1,0 GB de pesos, formato safetensors, libreria PEFT) sobre un modelo base de 37 mil millones de parametros con arquitectura MoE (A4B indica 4 mil millones de parametros activos). El adaptador se entreno con LLaMA-Factory, un framework popular para fine-tuning de modelos abiertos, lo que sugiere un flujo de trabajo estandar y reproducible.

La relevancia de esta ficha radica en documentar un artefacto de la comunidad que especializa un modelo ruso de gran escala para generacion de consultas SQL. Sin embargo, la model card es practicamente vacia (generada automaticamente por el Trainer) y no aporta informacion sobre el dataset, la evaluacion ni las capacidades reales del adaptador. Cualquier uso en produccion requeriria una validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre modelo base transformer MoE (ai-sage/GigaChat4-37B-A4B-bf16) |
| Parametros totales | no disponible (el adaptador LoRA no declara rango ni numero de parametros entrenables; el modelo base tiene 37B) |
| Parametros activos | no disponible (el modelo base es MoE con 4B activos segun nomenclatura A4B) |
| Longitud de contexto | no disponible (depende del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base; consultar terminos de GigaChat) |
| Formato de pesos | safetensors (adapter PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con LLaMA-Factory sobre el modelo base `ai-sage/GigaChat4-37B-A4B-bf16`. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), segun la nomenclatura A4B del modelo base (4 mil millones de parametros activos sobre un total de 37 mil millones). El adaptador en si no modifica la arquitectura; inyecta matrices de bajo rango en las capas del modelo base para especializarlo en generacion de SQL.

Los hiperparametros de entrenamiento documentados son: learning rate 1e-4, batch size total 128 (8 por dispositivo x 2 dispositivos x 8 pasos de acumulacion), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup del 10 %, una sola epoca, semilla 42 y entrenamiento multi-GPU en 2 dispositivos. El dataset de entrenamiento se denomina `user_dataset` y no se detalla su composicion, tamano ni procedencia. No se documenta si hubo RLHF, DPO ni evaluacion posterior. Las versiones de framework son PEFT 0.18.1, Transformers 4.57.1, PyTorch 2.11.0+cu126, Datasets 4.0.0 y Tokenizers 0.22.2.

## Capacidades

- Generacion de consultas SQL: el adaptador esta especializado (por nombre y por dataset de entrenamiento) en la generacion de sentencias SQL, presumiblemente a partir de lenguaje natural o de esquemas de base de datos.
- Generacion de texto conversacional: heredada del modelo base, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y codigo: capacidades heredadas del modelo base GigaChat4, no verificadas en el adaptador.
- Tool calling / function calling: no documentado en el adaptador; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el modelo base GigaChat esta orientado al ruso y al ingles, pero el adaptador no declara idiomas.
- Capacidades especiales (thinking mode, vision, audio): no documentadas.

## Casos de uso

- Generacion de SQL a partir de lenguaje natural: el adaptador se cargaria sobre el modelo base para traducir preguntas de usuario a consultas SQL, aprovechando el ajuste fino especifico. Adecuado para prototipos de asistentes de datos, siempre que se valide la correccion de las consultas generadas.
- Asistencia en entornos de BI (business intelligence): integracion en herramientas de analitica para que analistas no tecnicos formulen consultas sobre esquemas de bases de datos relacionales.
- Autocompletado de consultas en editores SQL: el adaptador podria sugerir sentencias a partir de descripciones parciales, aunque no hay evidencia publicada de su rendimiento en esta tarea.
- Generacion de migraciones y DDL: uso en pipelines de desarrollo para producir sentencias de creacion o alteracion de tablas a partir de especificaciones en lenguaje natural.
- Educacion y formacion en SQL: generacion de ejemplos de consultas para materiales docentes, con revision humana obligatoria.
- Investigacion sobre fine-tuning eficiente: el adaptador sirve como caso de estudio de LoRA sobre modelos MoE de gran escala con LLaMA-Factory, reproducible con los hiperparametros documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara `results: []`, es decir, sin metricas. No hay datos de MMLU, HumanEval, GSM8K ni de evaluacion especifica de SQL (por ejemplo, Spider o BIRD).

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 1,0 GB en safetensors; el adaptador en si es ligero, pero requiere cargar el modelo base completo.
- VRAM para el modelo base en bf16: aproximadamente 74 GB para 37B parametros, lo que exige multiples GPU o una GPU de gran memoria (A100 80 GB, H100 80 GB) para inferencia en precision completa.
- Cuantizacion: no documentada para este adaptador; el modelo base en bf16 no cabe en GPU de consumo. Seria necesario cuantizar el modelo base (por ejemplo, a 4 bits) para desplegarlo en RTX 4090 (24 GB) o similares, pero no hay guia publicada.
- Despliegue: el adaptador es compatible con PEFT y Transformers; para servir en produccion se podria usar vLLM o TGI con soporte de adaptadores LoRA, aunque no hay configuracion documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores LoRA publicos comparables sobre el mismo modelo base ni alternativas equivalentes de generacion de SQL con informacion verificable en la documentacion proporcionada.

## Limitaciones y advertencias

- Model card practicamente vacia: generada automaticamente por el Trainer, sin descripcion, dataset, evaluacion ni limitaciones declaradas.
- Dataset de entrenamiento no documentado (`user_dataset`): se desconoce su tamano, composicion, calidad y posibles sesgos.
- Sin benchmarks: no hay evidencia cuantitativa de mejora sobre el modelo base en tareas de SQL.
- Riesgo de alucinacion: como todo modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto o peligroso (por ejemplo, DROP o DELETE no solicitados).
- Licencia `other`: los terminos exactos no estan detallados en la model card; el uso comercial depende de la licencia del modelo base GigaChat, que debe consultarse por separado.
- Idiomas no declarados: no se especifica si el adaptador funciona en castellano o solo en ruso/ingles.
- Dependencia del modelo base: cualquier cambio o retirada del modelo base `ai-sage/GigaChat4-37B-A4B-bf16` inutiliza el adaptador.
- Sin validacion en produccion: no hay informes de uso real ni de robustez ante esquemas de bases de datos complejos.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/isbondarev/gigachat4-37b-a4b-bf16-adapter-sql
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (libreria del adaptador): https://github.com/huggingface/peft
