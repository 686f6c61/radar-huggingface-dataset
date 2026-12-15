# aag1091/netconfig-yang-inkling-2-mini

## Resumen

netconfig-yang-inkling-2-mini es un adaptador LoRA publicado por el usuario aag1091 sobre el modelo base thinkingmachines/Inkling-2-Mini, especializado en razonamiento sobre el esquema YANG nativo de Cisco IOS XE (version 26.2.1, conjunto de modulos Catalyst 9300 / cat9k). El adaptador resuelve tareas concretas de automatizacion de red: interpretar el significado de una hoja (leaf) del esquema, validar si una instancia de configuracion cumple el esquema y explicar por que, reconstruir estados completos de interfaz, expresar ediciones tipadas y comprobar si un valor satisface restricciones de rango o perfil.

El repositorio contiene cuatro checkpoints del mismo adaptador (v71, v98, v143 y v270), cada uno entrenado sobre una instantanea distinta del corpus yang-learn, con entre 105.406 y 195.635 registros. El checkpoint recomendado por defecto es v71, ubicado en la raiz del repositorio; los otros tres se consideran experimentales. El adaptador se entrena con LoRA de rango 32 y alpha 32 sobre todos los modulos lineales del modelo base, con una sola epoca y tasa de aprendizaje 5.4e-4.

La relevancia actual reside en que la validacion de configuraciones de red contra esquemas YANG es una tarea propensa a errores y costosa de automatizar con reglas; un modelo pequeno ajustado especificamente para ello permite integrar comprobaciones semanticas en pipelines de aprovisionamiento sin depender de un LLM generalista. Todos los hechos del corpus se extrajeron con pyang y los veredictos de instancia se generaron con yangson contra una biblioteca RFC 7895 acotada, de modo que las etiquetas no provienen del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre thinkingmachines/Inkling-2-Mini; rango 32, alpha 32, todos los modulos lineales |
| Parametros totales | No disponible para el adaptador; el archivo adapter_model.safetensors ocupa 1.484.522.693 bytes con 434 tensores (217 pares LoRA A/B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento de v143 y v270 uso longitud maxima 4096 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar sobre el modelo base |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini mediante PEFT con LoRA de rango 32 y alpha 32, dirigido a todos los modulos lineales del modelo base. Cada checkpoint comparte la misma receta: una epoca, tamano de lote 32, tasa de aprendizaje 5.4e-4 con planificacion lineal, entrenado en la capa gratuita de Tinker con coste total de 0 dolares por ejecucion. Los datos provienen del corpus yang-learn, que cubre familias de tareas como significado de rutas, validez de instancias, reconstruccion de estado, ediciones tipadas, juicios sobre esquemas revisados (perfil/rango) y vistas emparejadas; a partir de v98 se anaden la tranche de composicion de multiples ediciones y datos de habilidades de orden de conflictos y reconciliacion de requisitos.

Los cuatro checkpoints difieren en el tamano del corpus y en el numero de pasos: v71 con 105.406 registros y 3.294 pasos (NLL de entrenamiento de 4.01 a 0.096); v98 con 118.325 registros y 3.697 pasos (NLL de 4.012 a 0.020); v143 con 141.884 registros, 4.433 pasos y 27.708.334 tokens entrenados (NLL de 3.1221 a 0.0297); y v270 con 195.635 registros, 6.113 pasos y 41.426.510 tokens entrenados (NLL de 3.5693 a 0.0179). En v143 y v270 se uso la mezcla natural del corpus sin rebalanceo ni proporciones disenadas, con profundidad completa de interfaz en los mapas GigE, TenGig, FortyGig, FiftyGig y TwoHundredGig. Antes del entrenamiento se eliminaron siete registros cuyos prompts colisionaban con prompts de desarrollo, holdout o benchmark, dejando cero solapamiento de prompts frente a esos conjuntos. La extraccion de hechos se realizo con pyang y los veredictos de instancia con yangson contra una biblioteca RFC 7895 acotada para IOS XE 26.2.1.

## Capacidades

- Razonamiento sobre el esquema YANG nativo de Cisco IOS XE 26.2.1 (conjunto de modulos Catalyst 9300 / cat9k).
- Interpretacion del significado y tipo de una hoja (leaf) del esquema.
- Validacion de instancias de configuracion contra el esquema, con explicacion de por que una instancia es o no valida.
- Reconstruccion de estados completos de interfaz.
- Expresion de ediciones tipadas sobre la configuracion.
- Evaluacion de si un valor satisface restricciones de rango o perfil de una hoja.
- Composicion de multiples ediciones (desde v98) y reconciliacion de requisitos y orden de conflictos.
- Generacion de texto en ingles; no se documentan capacidades multilingues adicionales.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Validacion previa de configuraciones en pipelines de aprovisionamiento: antes de aplicar una configuracion a un Catalyst 9300, el adaptador comprueba si la instancia cumple el esquema YANG y explica el motivo del rechazo, lo que permite bloquear despliegues invalidos en CI/CD.
- Generacion asistida de ediciones tipadas: dado un estado de interfaz y un cambio deseado, el modelo expresa la edicion en la forma tipada que exige el esquema, reduciendo errores de sintaxis y de tipos en plantillas de automatizacion.
- Diagnostico de conflictos de configuracion: con los datos de orden de conflictos y reconciliacion de requisitos introducidos desde v98, el adaptador puede senalar que dos ediciones entran en conflicto y en que orden deben aplicarse.
- Auditoria de cumplimiento de rangos y perfiles: el modelo comprueba si un valor concreto satisface las restricciones de rango o perfil de una hoja, util para revisiones de configuracion antes de produccion.
- Reconstruccion de estado para inventario y observabilidad: a partir de fragmentos de configuracion, el adaptador reconstruye el estado completo de una interfaz, lo que facilita comparar el estado deseado con el observado.
- Asistente interno para ingenieros de red: integrado en una herramienta de consulta, responde preguntas sobre el significado de hojas del esquema y sobre la validez de fragmentos de configuracion, con la ventaja de estar ajustado al conjunto de modulos cat9k de IOS XE 26.2.1.
- Generacion de documentacion tecnica: el modelo puede describir el tipo y proposito de una hoja del esquema para alimentar documentacion interna o runbooks de automatizacion.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan los cuatro checkpoints en decodificacion greedy bajo condiciones identicas (ejecucion de v143 con semilla 1234):

| Metrica | v71 (por defecto) | v98 (exp.) | v143 (exp.) | v270 (exp.) |
|---|---|---|---|---|
| Bench214 (held-out congelado, 214 items) | 203 | 203 | 204 | 203 |
| Bench v1 (completo, 217 items) | 206 | no disponible (bench214 es su comparador) | 206 | 205 |
| NetConfEval translation (precision media) | 0.982 | 0.963 | 0.912 | 0.960 |
| NetConfEval conflict (precision media) | 0.946 | 0.707 | 0.705 | 0.347 |
| NetConfEval conflict-flag accuracy | 0.971 | 0.704 | 0.656 | 0.344 |
| Composition holdout 120 (estricto / semantico) | 0 / 40 | 120 / 120 | 120 / 120 | no ejecutado |
| Composition dev 56 (estricto / semantico) | 0 / 18 | 56 / 56 | 56 / 56 | 56 / 56 |

El detalle completo de Bench v1 para v71 (217 items held-out congelados) consta en la model card, pero la informacion proporcionada se interrumpe antes de mostrar el desglose por brazo. El registro completo de evaluacion de v143 esta en BENCH_RESULTS.md del repositorio del proyecto (yang-learn/tinker-candidate-v143/, commit 9e53c760), con auditoria de fallos emparejados en PAIRED_FAILURE_AUDIT.md (commit 40a34bdb); el de v270 esta en yang-learn/tinker-candidate-v270/.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 1,48 GB en safetensors y debe cargarse junto al modelo base thinkingmachines/Inkling-2-Mini, cuyos requisitos de memoria no se detallan.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; depende del modelo base, no especificado en la informacion.
- Opciones de despliegue: carga mediante la libreria peft sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros del adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netconfig-yang-inkling-2-mini | thinkingmachines/Inkling-2-Mini | 1,48 GB (LoRA rango 32) | no disponible | Apache 2.0 | Hugging Face, 61 descargas |
| netconfig-yang-qwen3-4b | Qwen3-4B | no disponible | no disponible | no disponible | Hugging Face (modelo hermano del mismo autor para las mismas tareas) |

No se dispone de datos de rendimiento del modelo hermano netconfig-yang-qwen3-4b en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa. No se identifican otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El adaptador solo cubre el esquema YANG nativo de Cisco IOS XE 26.2.1 para el conjunto de modulos Catalyst 9300 / cat9k; no se documenta generalizacion a otras versiones de IOS XE, otras plataformas u otros esquemas YANG.
- Solo soporta ingles; no se documentan capacidades en otros idiomas.
- El checkpoint v71, recomendado por defecto, obtiene 0 / 40 en composition holdout 120 y 0 / 18 en composition dev 56 (estricto / semantico), frente a 120 / 120 y 56 / 56 de v98 y v143; para tareas de composicion de multiples ediciones conviene usar v98 o v143.
- v270 empeora notablemente en las metricas de conflicto de NetConfEval (0.347 de precision media y 0.344 de accuracy de flag) frente a v71 (0.946 y 0.971), pese a entrenarse con mas datos; no debe asumirse que mas corpus implique mejor rendimiento en todas las tareas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion fuera de los benchmarks descritos; al tratarse de un modelo de generacion de texto, las respuestas sobre hojas o instancias no cubiertas por el corpus pueden ser incorrectas.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base thinkingmachines/Inkling-2-Mini, que la model card cita como Apache 2.0; conviene verificar la licencia vigente del modelo base antes de desplegar.
- El repositorio contiene unicamente pesos del adaptador; es imprescindible cargarlo sobre el modelo base y no funciona de forma autonoma.
- Los checkpoints v98, v143 y v270 estan marcados como experimentales; solo v71 se recomienda como valor por defecto.
- Los repositorios antiguos netconfig-yang-inkling-2-mini-v98 y -v143 contienen ahora tarjetas de redireccion; los adaptadores residen en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo hermano: https://huggingface.co/aag1091/netconfig-yang-qwen3-4b
- Repositorio del proyecto NetConfig SLM: https://github.com/aag1091-alt/netconfig-slm
- Bitacora del proyecto: https://slm.aag1091.com
