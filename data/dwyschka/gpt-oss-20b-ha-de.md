# dwyschka/gpt-oss-20b-ha-de

## Resumen

`dwyschka/gpt-oss-20b-ha-de` es un adaptador LoRA (entrenado como QLoRA) sobre el modelo base `unsloth/gpt-oss-20b`, que a su vez es una version cuantizada a 4 bits del modelo `openai/gpt-oss-20b`. Lo desarrolla el usuario dwyschka y su proposito es especializar el modelo en tool calling y function calling para Home Assistant en aleman, empleando un system prompt con 45 entidades. Resuelve el problema de que un modelo generalista no conoce el esquema concreto de herramientas y entidades de un despliegue domestico, de modo que el adaptador ensena al modelo a emitir llamadas estructuradas coherentes con ese entorno.

El adaptador es pequeno (repo de 0,8 GB) y se distribuye bajo licencia Apache 2.0, lo que facilita su redistribucion y su uso comercial. Se entreno con 5000 ejemplos durante una epoca sobre una unica RTX 4090 en aproximadamente 1 hora y 11 minutos, con una perdida de entrenamiento final de 0,083. No es un modelo autonomo: requiere cargar el modelo base `unsloth/gpt-oss-20b` y aplicar el adaptador encima.

La relevancia actual radica en el auge de los asistentes domesticos basados en LLM y en la necesidad de adaptaciones ligeras y economicas (LoRA/QLoRA) que ajusten modelos de 20 000 millones de parametros a dominios concretos sin reentrenar el modelo completo. Al tratarse de un adaptador sobre gpt-oss-20b, hereda la arquitectura y la ventana de contexto del modelo base, aunque la model card no detalla esos valores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador LoRA (QLoRA r16/a32) sobre transformer gpt-oss-20b |
| Parametros totales | no disponible (el adaptador ocupa 0,8 GB; el modelo base no se especifica en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de carga usa max_seq_length=4096) |
| Tipos de cuantizacion | QLoRA 4 bits en entrenamiento; el adaptador se distribuye en safetensors |
| Idiomas soportados | aleman (de) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `openai/gpt-oss-20b` cargado mediante unsloth en 4 bits, y aplica LoRA con rango 16 y alpha 32. A diferencia de un LoRA clasico limitado a las proyecciones de atencion, aqui se inyectan adaptadores tanto en la atencion (q, k, v, o) como en las proyecciones de los expertos MoE (gate_up y down), cubriendo 64 proyecciones de expertos. Esto indica que el modelo base emplea una arquitectura de mezcla de expertos (MoE), aunque la model card no detalla el numero total de parametros ni de expertos.

El entrenamiento uso 5000 ejemplos en una sola epoca, con tasa de aprendizaje 1e-4, batch de 1 y acumulacion de gradiente de 8, sobre una unica RTX 4090 durante aproximadamente 1 hora y 11 minutos, alcanzando una perdida de entrenamiento de 0,083. El dataset es un conjunto aleman de Home Assistant con mensajes en estilo OpenAI y un system prompt que describe 45 entidades. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional en aleman, heredados del modelo base.
- Tool calling y function calling en formato de mensajes estilo OpenAI, especializados en el esquema de Home Assistant.
- Emision de llamadas estructuradas coherentes con un system prompt de 45 entidades.
- Comprension de conversaciones multi-turno en el dominio del hogar inteligente.
- Capacidad multilingue limitada al aleman segun la model card (aunque el modelo base puede tener otras, no se documentan aqui).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Control de dispositivos por voz o texto en un asistente domestico: el adaptador traduce ordenes en aleman ("enciende la luz del salon") a llamadas de funcion estructuradas sobre las entidades de Home Assistant, gracias al entrenamiento con system prompts de 45 entidades.
- Automatizaciones de hogar generadas dinamicamente: el modelo puede proponer acciones encadenadas (ajustar termostato, cerrar persianas) emitiendo varias llamadas de herramienta en secuencia.
- Asistente conversacional multi-turno en aleman: mantiene contexto de la conversacion para resolver referencias ambiguas ("apaga eso") y mapearlas a la entidad correcta.
- Integracion en pipelines de agentes: al soportar function calling en formato OpenAI, puede conectarse a frameworks de agentes que esperan ese protocolo y delegar la ejecucion real a Home Assistant.
- Prototipado rapido de asistentes domesticos: al ser un adaptador de 0,8 GB, permite iterar y desplegar sobre el modelo base sin reentrenar, ideal para entornos de desarrollo y pruebas.
- Personalizacion de un asistente existente: sirve como punto de partida para reentrenar con las entidades propias de cada instalacion, ajustando el adaptador a un nuevo conjunto de dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,8 GB en disco; el requisito real lo marca el modelo base `unsloth/gpt-oss-20b`.
- Entrenamiento realizado con exito en una unica RTX 4090 usando QLoRA a 4 bits, lo que sugiere que la inferencia cuantizada a 4 bits cabe en GPUs de consumo con VRAM suficiente (orden de 24 GB), aunque no se aportan cifras exactas de VRAM.
- Para inferencia a mayor precision se requeririan GPUs profesionales (A100, H100) o varias consumer GPU, sin datos concretos disponibles.
- Opciones de despliegue: el ejemplo oficial usa unsloth (`FastLanguageModel` con `load_in_4bit=True` y `load_adapter`); al ser un adaptador PEFT, tambien es compatible con el ecosistema PEFT/Hugging Face Transformers. No se documenta soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dwyschka/gpt-oss-20b-ha-de | adaptador sobre gpt-oss-20b (no disponible) | no disponible | Home Assistant DE, tool calling | apache-2.0 | Hugging Face (35 descargas) |
| unsloth/gpt-oss-20b (base) | no disponible | no disponible | generalista | no disponible en esta ficha | Hugging Face |
| openai/gpt-oss-20b (original) | no disponible | no disponible | generalista | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: sin cargar `unsloth/gpt-oss-20b` no funciona.
- Entrenado exclusivamente en aleman y en el dominio de Home Assistant con 45 entidades; su rendimiento fuera de ese esquema o idioma puede degradarse notablemente.
- Riesgo de alucinacion en la generacion de llamadas de funcion: puede inventar entidades o parametros no presentes en el system prompt.
- La perdida de entrenamiento de 0,083 con solo 5000 ejemplos y una epoca sugiere posible sobreajuste al conjunto de entidades de entrenamiento; conviene validar con entidades nuevas.
- No se han publicado evaluaciones independientes ni benchmarks, por lo que la calidad real en produccion es incierta.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `unsloth/gpt-oss-20b` y del original `openai/gpt-oss-20b` antes de desplegar en produccion.
- Uso de QLoRA a 4 bits: la inferencia con el adaptador puede introducir perdida de precision respecto al modelo base en precision completa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dwyschka/gpt-oss-20b-ha-de
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
