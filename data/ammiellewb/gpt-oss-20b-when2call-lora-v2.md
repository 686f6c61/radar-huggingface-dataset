# ammiellewb/gpt-oss-20b-when2call-lora-v2

## Resumen

gpt-oss-20b-when2call-lora-v2 es un adaptador LoRA sobre el modelo gpt-oss-20b de OpenAI (en su variante BF16 publicada por Unsloth), desarrollado por el usuario ammiellewb para la competicion White Circle Halo, en la pista `ft-gpt-oss`. El adaptador no busca mejorar la capacidad general del modelo base, sino especializarlo en una tarea concreta: decidir cuando invocar una herramienta, cuando pedir un argumento que falta y cuando responder que una pregunta no puede resolverse con las herramientas disponibles. Es, por tanto, un ajuste de comportamiento orientado a agentes y tool calling, no un modelo nuevo.

El entrenamiento se realizo con el algoritmo offline GRPO de Halo sobre 1.500 prompts del conjunto When2Call, generando 8 completaciones por prompt durante una sola epoca en una GPU H200. Segun la model card, el macro-F1 sobre las tres decisiones en el conjunto de test subio de 0,601 a 0,732, y la tasa de llamadas a herramienta indebidas bajo del 23 % al 16 %. Estos datos son los unicos publicados y no se acompanan de otros benchmarks generales.

La relevancia del adaptador esta en su nicho: los modelos de razonamiento con tool calling tienden a invocar funciones de forma excesiva o a inventar argumentos, y este tipo de ajuste fino con recompensa por resultado intenta corregir ese sesgo. El repositorio ocupa 1,8 GB, la licencia es Apache 2.0 y el formato es PEFT con safetensors, por lo que se carga sobre el modelo base sin necesidad de fusionar pesos manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer gpt-oss-20b; adaptadores de atencion en formato PEFT y adaptadores de expertos en grouped expert LoRA de Halo, fusionados en checkpoint al guardar |
| Parametros totales | no disponible (adaptador LoRA; el modelo base gpt-oss-20b tiene 20 mil millones) |
| Parametros activos | no disponible (el modelo base es MoE; el adaptador no especifica el reparto) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre gpt-oss-20b, un transformer con mezcla de expertos (MoE) del que la model card no detalla la configuracion interna. La innovacion tecnica del adaptador esta en el esquema de adaptadores: los de atencion usan el formato estandar de PEFT, mientras que los de los expertos emplean el grouped expert LoRA de Halo, que se fusiona en un checkpoint unico al guardar. El repositorio incluye un fichero `training_provenance.json` que registra la politica de sink bajo la que se entreno la ejecucion, un detalle de trazabilidad poco habitual en adaptadores comunitarios.

El entrenamiento consistio en una epoca sobre 1.500 prompts de When2Call con 8 completaciones muestreadas por prompt, usando offline GRPO de Halo en una sola GPU H200. No se documentan el numero total de tokens, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO. El objetivo de recompensa es la correccion de la decision de llamada a herramienta, no la calidad general de la respuesta, lo que explica que el ajuste se centre en la politica de invocacion.

## Capacidades

- Decision de tool calling: distingue entre invocar una herramienta, solicitar un argumento faltante o declarar que la pregunta no es respondible con las herramientas disponibles.
- Razonamiento multi-paso orientado a agentes: el modelo base conserva su capacidad de planificacion, y el adaptador modula cuando se materializa en una llamada.
- Generacion de texto y codigo: heredadas del modelo base gpt-oss-20b, no evaluadas de forma especifica en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado para este adaptador; la model card no menciona etiquetas think.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes de atencion al cliente con herramientas: el adaptador reduce las llamadas innecesarias a APIs internas (de 23 % a 16 % en el conjunto de test), lo que abarata y acelera las conversaciones multi-turno en produccion.
- Orquestacion de funciones en asistentes de codigo: cuando el usuario pide una operacion ambigua, el modelo aprende a pedir el argumento que falta en lugar de inventarlo, evitando ejecuciones erroneas en pipelines de CI/CD.
- Enrutadores de consultas en sistemas RAG: el modelo decide si la pregunta requiere recuperacion externa o puede responderse directamente, reduciendo latencia y coste de retrieval.
- Validacion de flujos de agentes antes de desplegar: sirve como componente de referencia para medir la tasa de llamadas indebidas en un entorno controlado con el conjunto When2Call.
- Investigacion en aprendizaje por refuerzo: el adaptador y su dataset de rollouts (`ammiellewb/when2call-gptoss-rollouts`) permiten reproducir experimentos de offline GRPO sobre decisiones discretas.
- Base para ajustes especificos de dominio: al ser un LoRA ligero (1,8 GB) sobre un modelo de 20 mil millones, se puede reentrenar con prompts propios de un vertical concreto sin tocar los pesos base.
- Evaluacion comparativa de politicas de tool calling: util para contrastar heuristicas de prompting frente a ajuste fino en tareas de decision con tres clases.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los del conjunto de test de When2Call, sin comparacion con otros modelos:

| Metrica | Antes (base) | Despues (adaptador) |
|---|---|---|
| Macro-F1 sobre las tres decisiones | 0,601 | 0,732 |
| Tasa de llamadas a herramienta indebidas | 23 % | 16 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base gpt-oss-20b y de su cuantizacion. El repositorio del adaptador ocupa 1,8 GB en disco.
- GPU recomendadas: el entrenamiento se realizo en una H200; para inferencia se recomienda una GPU con memoria suficiente para el modelo base en BF16 o cuantizado (A100, H100, H200 o equivalentes).
- GPU de consumo: no confirmado; el modelo base de 20 mil millones requiere cuantizacion agresiva para caber en tarjetas de 24 GB, y la model card no documenta ese escenario.
- Opciones de despliegue: carga via PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no compara el adaptador con otras alternativas de tool calling ni con adaptadores equivalentes de la competicion, y no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo se ha evaluado en el conjunto When2Call; no hay evidencia de que la mejora en la decision de llamada se generalice a otros dominios o esquemas de herramientas.
- El modelo base gpt-oss-20b puede alucinar contenido y argumentos; el ajuste reduce llamadas indebidas, pero no elimina el riesgo de invocar funciones con parametros incorrectos.
- No se documentan sesgos conocidos, limitaciones de contexto ni cobertura idiomatica del adaptador.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento antes de desplegar en produccion.
- El adaptador depende de la variante BF16 de Unsloth del modelo base; cambios de version o de tokenizer pueden alterar el comportamiento.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.
- No se especifica si el adaptador conserva el modo thinking del modelo base ni como interactua con el.

## Enlaces

- Hugging Face: https://huggingface.co/ammiellewb/gpt-oss-20b-when2call-lora-v2
- Dataset de rollouts: https://huggingface.co/datasets/ammiellewb/when2call-gptoss-rollouts
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Codigo, receta y evaluacion: repositorio de la entrada de la competicion, ruta `competition/when2call/` (no se proporciona URL directa en la informacion disponible)
