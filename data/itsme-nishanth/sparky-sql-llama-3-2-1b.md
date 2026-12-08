# itsme-nishanth/Sparky-SQL-Llama-3.2-1B

## Resumen

Sparky-SQL-Llama-3.2-1B es un ajuste fino (fine-tuning) del modelo base Llama-3.2-1B de Meta, desarrollado por el usuario itsme-nishanth y publicado en Hugging Face. Su proposito es la generacion de consultas SQL a partir de instrucciones en lenguaje natural, un caso de uso clasico de text-to-SQL. El modelo se entreno sobre el dataset shreeyashm/SQL-Queries-Dataset y esta pensado como una herramienta ligera y especializada para tareas de traduccion lenguaje natural a SQL.

Con 1.235.814.400 parametros, es un modelo pequeno que puede ejecutarse en hardware modesto, incluida una GPU de consumo. El contexto de Llama-3.2-1B es de 128.000 tokens, lo que permite manejar esquemas de bases de datos y conversaciones de cierta longitud, aunque el ajuste fino se realizo con un numero muy limitado de pasos (60), lo que sugiere un entrenamiento acotado y orientado a un dominio concreto.

Su relevancia radica en ser un ejemplo de especializacion de un modelo pequeno para una tarea de nicho con recursos minimos (una Tesla T4 de Google Colab). No obstante, su publico objetivo es reducido y su calidad debe validarse empiricamente antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama-3.2-1B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de la familia Llama) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Llama-3.2-1B de Meta, un transformer decoder-only con atencion causal estandar y 1.235 millones de parametros. No se introducen cambios arquitectonicos respecto al modelo base; el ajuste se realizo con la libreria Unsloth, orientada a fine-tuning eficiente en memoria, y se ejecuto en una GPU Tesla T4 de Google Colab.

El entrenamiento utilizo el dataset shreeyashm/SQL-Queries-Dataset, tras eliminar los registros vacios. Los hiperparametros documentados son: gradient_accumulation_steps = 4, warmup_steps = 5, max_steps = 60, learning_rate = 2e-4, optimizador adamw_8bit, weight_decay = 0.01, scheduler linear y semilla 3407, con fp16 o bf16 segun soporte del hardware. El numero de pasos (60) es muy reducido, lo que apunta a un ajuste ligero y no a un entrenamiento exhaustivo. No se documenta el uso de RLHF ni DPO, ni el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de consultas SQL a partir de instrucciones en lenguaje natural, tarea principal del ajuste fino.
- Generacion de texto general, heredada del modelo base Llama-3.2-1B.
- Comprension de esquemas de tablas y campos mencionados en la instruccion (por ejemplo, tablas y columnas citadas en el prompt).
- Conversacion de un solo turno orientada a la tarea; el ejemplo de la model card usa el pipeline de transformers con un mensaje de usuario.
- Soporte de tool calling: no disponible de forma nativa documentada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de consultas SQL en asistentes de BI: el modelo traduce preguntas en lenguaje natural a SQL sobre un esquema conocido, util para prototipos de consulta self-service en herramientas de analitica.
- Educacion y aprendizaje de SQL: sirve como generador de ejemplos de consultas a partir de enunciados, para materiales docentes o practicas guiadas.
- Automatizacion de tareas repetitivas de reporting: dado un conjunto acotado de tablas y plantillas, puede generar consultas de extraccion para informes periodicos.
- Pruebas de concepto en pipelines de datos: por su tamano reducido, se puede desplegar en entornos de desarrollo para validar flujos text-to-SQL antes de invertir en modelos mayores.
- Generacion de borradores de consultas para revision humana: el modelo produce una primera version que un analista revisa y corrige, reduciendo el tiempo de escritura manual.
- Integracion en herramientas de bajo coste: al caber en GPU de consumo y en CPU con cuantizacion, puede ejecutarse en local para tareas de generacion de SQL sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en fp16 (pesos de 1,24 mil millones de parametros); en torno a 1,3-1,5 GB en cuantizacion de 8 bits y menos de 1 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; Tesla T4, RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4070 y equivalentes; tambien puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers (pipeline documentado), text-generation-inference (tag endpoints_compatible), vLLM, llama.cpp y Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sparky-SQL-Llama-3.2-1B | 1,24 B | 128.000 | Text-to-SQL (fine-tuning) | Apache 2.0 | Hugging Face |
| Llama-3.2-1B (base) | 1,24 B | 128.000 | Proposito general | Llama 3.2 Community License | Hugging Face |
| Modelos text-to-SQL especializados de mayor tamano | no disponible | no disponible | Text-to-SQL | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy acotado (60 pasos), lo que limita la calidad y generalizacion del ajuste fino; el modelo puede no superar al base en tareas SQL fuera del dataset de entrenamiento.
- Riesgo elevado de alucinacion: puede inventar tablas, columnas o sintaxis SQL incorrecta, especialmente con esquemas que no haya visto.
- Idioma limitado al ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No se documentan evaluaciones de sesgo ni de seguridad.
- Aunque la licencia es Apache 2.0, el modelo base Llama-3.2-1B esta sujeto a la Llama 3.2 Community License, cuyos terminos pueden aplicar al uso derivado; conviene revisarlos antes de un uso comercial.
- No apto para produccion sin validacion previa: no hay benchmarks publicados ni garantias de exactitud en la generacion de SQL.
- El contexto de 128.000 tokens es teorico; el ajuste fino no entreno para aprovechar ventanas largas, por lo que el rendimiento con contextos extensos es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itsme-nishanth/Sparky-SQL-Llama-3.2-1B
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-1B
- Dataset de entrenamiento: https://huggingface.co/shreeyashm/SQL-Queries-Dataset
- Libreria Unsloth: https://github.com/unslothai/unsloth
