# kangdawei/PAAT-Desktop-Planner-4B

## Resumen

PAAT-Desktop-Planner-4B es un modelo de lenguaje de 4.660 millones de parametros derivado de Qwen/Qwen3.5-4B mediante fine-tuning supervisado (SFT) y destilacion on-policy desde Qwen3.8-27B. Lo publica el usuario kangdawei en Hugging Face y forma parte de la arquitectura PAAT (Planner-Actor), un sistema dividido en dos modelos donde este planner decide la siguiente accion en un entorno de escritorio y emite una instruccion de una frase acompanada de un plan corto.

Su relevancia reside en el rol concreto que desempena: no es un asistente generalista, sino el componente de planificacion de un agente de automatizacion de escritorio, pensado para ejecutarse junto con PAAT-Desktop-Executor-4B. Al estar construido sobre un modelo base de 4B, el objetivo es ofrecer latencia y requisitos de memoria moderados en un bucle de agentes que debe invocarse repetidamente.

Los metadatos del Hub no incluyen licencia, idiomas ni pipeline declarados, y la model card es muy escueta: solo confirma el base model, el proceso de entrenamiento en dos fases y el checkpoints companion. Toda la informacion sobre arquitectura interna, datos de entrenamiento o cuantizaciones no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 (metadatos del Hub) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna; el modelo hereda la del base model Qwen/Qwen3.5-4B, sobre el que se ha aplicado un pipeline de dos fases: primero SFT especifico para la tarea de planificacion (planner SFT) y despues destilacion on-policy usando Qwen3.8-27B como modelo profesor. No se indican numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF o DPO.

El proposito declarado es producir, en cada paso, "what to do next" en forma de una instruccion de una sola frase mas un plan corto, lo que sugiere un formato de salida acotado y orientado a agentes. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Planificacion de acciones en entornos de escritorio: decide el siguiente paso y emite una instruccion de una frase.
- Generacion de planes cortos junto a la instruccion.
- Integracion en un bucle Planner-Executor con PAAT-Desktop-Executor-4B.
- Razonamiento multi-paso en el contexto de la tarea de planificacion.
- Generacion de texto y codigo: no disponible en la documentacion (el modelo es un fine-tune de un LLM base, pero no se documentan estas capacidades especificas).
- Tool calling / function calling: no disponible.
- Capacidades multilingues: no disponibles.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Automatizacion de escritorio en bucle cerrado: el planner decide la siguiente accion y la pasa al executor PAAT-Desktop-Executor-4B; su tamano de 4B permite invocarlo en cada iteracion del bucle con un coste de memoria reducido.
- Agentes de escritorio con pasos repetitivos: generar instrucciones de una frase para tareas como abrir aplicaciones, navegar menus o rellenar formularios, donde el plan corto sirve de traza auditable.
- Orquestacion de tareas de larga duracion: usar el plan generado como guia intermedia para mantener coherencia entre pasos del executor.
- Entornos de investigacion en agentes Planner-Actor: comparar planners SFT frente a planners destilados on-policy partir del mismo base model Qwen3.5-4B.
- Despliegue en hardware con presupuesto de VRAM contenido: el modelo cabe en GPU de consumo con cuantizacion (no se publican cifras concretas), lo que facilita prototipos locales de agentes.
- Generacion de trazas para evaluacion de politicas: cada salida (instruccion mas plan) puede registrarse como dataset para futuros fine-tunes o analisis de fallos del bucle.
- Punto de partida para destilacion adicional: el repo se puede descargar y continuar el fine-tune sobre la misma tarea de planificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,3 GB en safetensors (pesos de 4.659.865.088 parametros), lo que corresponde a un checkpoint en float16/bfloat16 y requiere un entorno de al menos ~10-12 GB de VRAM si se carga sin cuantizar. La VRAM exacta con cuantizacion no esta disponible.
- GPU recomendadas: no se indican en la model card. Por tamano, encaja en GPU con 16 GB o mas (RTX 4080/4090, A10, L4) en precision completa; con cuantizacion no documentada cabria en GPU de 8-12 GB, pero este dato no ha sido publicado.
- Opciones de despliegue: el formato safetensors permite usar vLLM, TGI o transformers; llama.cpp, Ollama y GGUF no estan disponibles porque no se proporcionan conversiones cuantizadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| PAAT-Desktop-Planner-4B | 4,66 B | no disponible | no disponible | Publicado en HF, 0 descargas, 0 likes |
| PAAT-Desktop-Executor-4B | no disponible | no disponible | no disponible | Modelo companion citado en la model card |
| Qwen/Qwen3.5-4B | 4 B (modelo base) | no disponible | no disponible en esta ficha | Modelo base declarado |

No disponible: no se documentan benchmarks ni comparativas de rendimiento frente a modelos similares.

## Limitaciones y advertencias

- Licencia no declarada: al no constar licencia, el uso comercial no puede asumirse; hay que consultar al autor y las condiciones del base model Qwen/Qwen3.5-4B.
- Modelo especializado: por su training (SFT de planner mas destilacion on-policy) no hay garantia de que mantenga las capacidades generales del base model; la model card solo documenta la tarea de planificacion.
- Dependencia de un executor externo: su utilidad real solo se evalua junto con PAAT-Desktop-Executor-4B, que es un modelo distinto.
- Riesgo de alucinacion: no cuantificado; no se aportan evaluaciones de seguridad o fidelidad.
- Idiomas no declarados: no se puede asumir soporte multilingue ni calidad en castellano.
- Contexto no declarado: se desconoce el maximo de tokens soportado.
- Reputacion nula: 0 descargas y 0 likes en el repositorio; el modelo esta recien subido (diciembre de 2026) y sin validacion externa.
- Formato de salida restringido: el planner esta entrenado para una instruccion de una frase mas un plan corto, por lo que no se espera que sea adecuado para generacion abierta.

## Enlaces

- Hugging Face: https://huggingface.co/kangdawei/PAAT-Desktop-Planner-4B
- Base model: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo companion: PAAT-Desktop-Executor-4B, referenciado en la model card sin URL directa en la informacion disponible.
- Descarga del checkpoint: `hf download kangdawei/PAAT-Desktop-Planner-4B --local-dir "YOUR_CHECKPOINTS_PATH/desktop/planner-4b-paat-r3"`
