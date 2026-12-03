# kriss/qwen3-4b-helpdesk-rules-lora

## Resumen

Qwen3-4B-helpdesk-rules-lora es un adaptador LoRA de tipo PEFT publicado por el usuario kriss como entrada para la competicion Halo (track `ft-hf`). Se entrena sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 y su proposito es convertir ese modelo en un agente de help-desk capaz de leer una pagina de reglas escritas que recibe como system prompt, consultar y modificar registros mediante herramientas y cerrar cada peticion con una linea de resultado estructurada. El adaptador no modifica los pesos del modelo base: se distribuye como un fichero LoRA de rango 64 (repo de 0,3 GB) que se carga junto a Qwen3-4B-Instruct-2507.

El interes del artefacto es doble. Por un lado, demuestra que un ajuste SFT de bajo coste sobre un modelo de 4B puede multiplicar el cumplimiento de reglas de negocio en tareas de agente: pasa del 18,2% al 58,6% de exito en un escritorio de gimnasio nunca visto durante el entrenamiento y alcanza el 99,1% en cuatro escritorios retenidos cuando al modelo base se le anade texto de guia. Por otro, mantiene practicamente intactas las capacidades generales del modelo base (matematicas 92,5 frente a 91,0; formato de respuesta 94,2 frente a 95,0; llamadas a herramientas 81,9 frente a 84,5), lo que sugiere que el ajuste es selectivo y no degrada el comportamiento general.

La relevancia practica esta en el patron: reglas en lenguaje natural como system prompt, herramientas de consulta y cambio, y una salida final parseable. Es un diseno directamente trasladable a produccion para agentes de atencion al cliente, back-office o cumplimiento normativo, siempre que el dominio se parezca a los escritorios sinteticos con los que se entreno. Las limitaciones declaradas por el autor (fallos en reservas nuevas, tipos de regla no vistos, peticiones de un solo mensaje) acotan ese uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA rango 64; modelo base 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 entrenado mediante SFT con el framework Halo (repositorio whitecircle/halo) sobre Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 4B parametros de la familia Qwen3. No se modifica la arquitectura del modelo base: el adaptador inyecta matrices de bajo rango en las capas del transformer y se carga con la libreria PEFT. El repo ocupa 0,3 GB, coherente con un adaptador de rango 64 sobre un modelo de 4B.

Los datos de entrenamiento provienen de un generador propio del autor: episodios de help-desk con una pagina de reglas como system prompt, un conjunto de herramientas de consulta y cambio, y una linea final de resultado con formato `OUTCOME: <id>=done, <id>=declined`. Las filas de entrenamiento estan publicadas en el dataset kriss/helpdesk-rules-episodes. No se especifica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO; el autor describe el proceso como SFT con LoRA. La innovacion principal es el formato de tarea: el modelo debe razonar sobre reglas escritas, decidir que cambios permite la pagina, rechazar el resto y emitir una salida parseable que se evalua junto con el estado final de los datos.

## Capacidades

- Generacion de texto y razonamiento sobre reglas de negocio en lenguaje natural recibidas como system prompt.
- Uso de herramientas (tool calling): consultas de registros y cambios controlados sobre los mismos.
- Comportamiento de agente con multiples pasos: leer reglas, consultar, decidir, actuar y cerrar con una linea de resultado.
- Cumplimiento de reglas: aplica solo los cambios que la pagina permite y rechaza explicitamente el resto.
- Salida estructurada final con formato `OUTCOME: <id>=done, <id>=declined`.
- Capacidades generales heredadas del modelo base, evaluadas por el autor en matematicas (92,5), formato de respuesta (94,2) y llamadas a herramientas (81,9).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con reglas de negocio: el modelo recibe la politica de la empresa como system prompt y gestiona peticiones (cambios de reserva, cancelaciones, devoluciones) consultando y modificando registros mediante herramientas, rechazando lo que la politica no permite y emitiendo una linea de resultado auditable.
- Back-office de reservas: en escenarios similares al escritorio de gimnasio del benchmark, el adaptador decide que cambios autoriza la pagina de reglas y aplica solo esos, lo que encaja en flujos donde cada accion debe quedar registrada con su resultado.
- Automatizacion de tramites con auditoria: la salida `OUTCOME` permite registrar por peticion si se completo o se rechazo, util para trazabilidad y para validar el comportamiento del agente en produccion.
- Agentes de cumplimiento normativo: el patron de reglas escritas mas herramientas de consulta y cambio es trasladable a validacion de solicitudes contra una normativa interna, siempre que los tipos de regla esten representados en el entrenamiento.
- Prototipado rapido de agentes sobre hardware modesto: al ser un LoRA sobre un modelo de 4B, permite experimentar con agentes de help-desk sin entrenar un modelo completo, cargando el adaptador junto al base.
- Evaluacion de frameworks de agentes: sirve como caso de referencia para medir cumplimiento de reglas y uso de herramientas en pipelines propios, comparando contra el modelo base sin adaptador.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (exito de tarea; un episodio cuenta solo si los datos finales y la linea de resultado son correctos):

| Conjunto | Modelo base | Este adaptador |
|---|---|---|
| Gym desk, nunca entrenado ni ajustado, pagina de reglas simple, 3 semillas | 18,2% | 58,6% |
| Mismo desk, modelo base con texto de guia y un recordatorio | 37,7% | no disponible |
| Cuatro temas de desk retenidos (base con guia y recordatorio) | 47,2% | 99,1% |
| Library desk, nunca entrenado (base con guia y recordatorio) | 53,7% | 91,2% |
| Chequeo general: matematicas / formato de respuesta / llamadas a herramientas | 91,0 / 95,0 / 84,5 | 92,5 / 94,2 / 81,9 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; al ser un LoRA sobre un modelo de 4B, el requisito lo determina el modelo base y su cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada para este adaptador; depende del modelo base Qwen3-4B-Instruct-2507 y de la cuantizacion elegida.
- Opciones de despliegue: carga mediante la libreria PEFT junto al modelo base; no se detallan en la informacion proporcionada opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kriss/qwen3-4b-helpdesk-rules-lora | LoRA rango 64 sobre base 4B | no disponible | 58,6% gym desk sin ajustar; 99,1% en desks retenidos con guia | apache-2.0 | Hugging Face (repo 0,3 GB) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | 18,2% gym desk; 47,2% desks retenidos con guia | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las reservas nuevas en el escritorio de gimnasio fallan en su mayoria porque el modelo no reintenta una consulta con un nombre mas corto.
- Los tipos de regla que no aparecen en el entrenamiento mejoran solo ligeramente.
- Todos los escritorios de evaluacion provienen del generador propio del autor, por lo que la generalizacion a dominios reales no esta demostrada.
- Solo se evaluan peticiones de un unico mensaje; no hay evidencia sobre conversaciones multi-turno.
- No se han publicado datos sobre sesgos, riesgo de alucinacion ni comportamiento en idiomas distintos del usado en el entrenamiento.
- La licencia apache-2.0 del adaptador no exime de comprobar la licencia y condiciones del modelo base Qwen/Qwen3-4B-Instruct-2507 antes de un uso comercial.
- El adaptador requiere cargar el modelo base; no es un modelo autonomo y su rendimiento depende de la version exacta del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kriss/qwen3-4b-helpdesk-rules-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Writeup, codigo y evaluacion: https://huggingface.co/spaces/kriss/helpdesk-rules-writeup
- Dataset de entrenamiento: https://huggingface.co/datasets/kriss/helpdesk-rules-episodes
- Framework Halo: https://github.com/whitecircle/halo
