# aag1091/netconfig-yang-inkling-2-mini

## Resumen

netconfig-yang-inkling-2-mini es un adaptador LoRA publicado por el desarrollador independiente aag1091 sobre el modelo base thinkingmachines/Inkling-2-Mini, orientado a tareas de automatizacion de redes sobre el esquema YANG nativo de Cisco IOS XE (release 26.2.1, conjunto de modulos Catalyst 9300 / cat9k). El adaptador ensena al modelo a razonar sobre el significado de los tipos de hoja (leaf), la validez de instancias de configuracion frente al esquema, la reconstruccion de estados de interfaz, la expresion de ediciones tipadas y la evaluacion de restricciones de rango y perfil. Forma parte del proyecto NetConfig SLM y tiene como hermano previo a netconfig-yang-qwen3-4b, basado en Qwen3-4B.

El repositorio contiene tres checkpoints del mismo adaptador (v71 como predeterminado recomendado, v98 y v143 como experimentales), con 105.406, 118.325 y 141.884 registros de entrenamiento respectivamente. El adaptador tiene 1.484.522.693 bytes, 434 tensores y 217 pares LoRA A/B, con rango 32 y alpha 32, y se distribuye bajo licencia Apache 2.0. El modelo esta pensado exclusivamente para texto en ingles y su pipeline declarado es text-generation.

La relevancia actual reside en que aborda un nicho tecnico muy concreto (validacion y edicion de configuracion YANG de Cisco IOS XE) con datos generados de forma determinista mediante pyang y yangson contra una biblioteca RFC 7895 acotada, lo que reduce el riesgo de etiquetas ruidosas. El salto medido frente al modelo base sin ajustar es notable: del 3,2% al 94,9% en el banco de evaluacion Bench v1 de 217 elementos retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer thinkingmachines/Inkling-2-Mini; rango 32, alpha 32, todos los modulos lineales |
| Parametros totales | No disponible (adaptador de 1.484.522.693 bytes, 434 tensores, 217 pares LoRA A/B); el modelo base no declara cifra en la informacion disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (longitud maxima de entrenamiento declarada para v143); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), cargable con PEFT |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 aplicado sobre todos los modulos lineales del modelo base thinkingmachines/Inkling-2-Mini. La receta es comun a los tres checkpoints: una epoca, tamano de lote 32, tasa de aprendizaje 5,4e-4 con planificador lineal, entrenado en el nivel gratuito de Tinker con coste total de 0 dolares por ejecucion. Los datos provienen del corpus yang-learn, que cubre familias de tareas de significado de ruta, validez de instancia, reconstruccion de estado, ediciones tipadas, juicios sobre esquema revisado (perfil y rango), vistas emparejadas y, desde v98, la tanda de composicion multi-edicion y datos de habilidad de orden de conflictos y reconciliacion de requisitos.

La innovacion metodologica destacable es la separacion estricta entre generacion de etiquetas y modelo: cada hecho se extrajo con pyang y cada veredicto de instancia se produjo con yangson contra una biblioteca RFC 7895 acotada para IOS XE 26.2.1, de modo que las etiquetas y los veredictos nunca provienen del propio modelo ni de la misma herramienta. Los tres checkpoints difieren en tamano de corpus y numero de pasos: v71 con 105.406 registros y 3.294 pasos (NLL de entrenamiento 4,01 a 0,096), v98 con 118.325 registros y 3.697 pasos (NLL 4,012 a 0,020) y v143 con 141.884 registros, 4.433 pasos y 27.708.334 tokens entrenados (NLL 3,1221 a 0,0297). En v98 y v143 se eliminaron siete registros cuyos prompts colisionaban con prompts de evaluacion y desarrollo antes del entrenamiento, dejando cero solapamiento contra dev, holdouts y benchmarks.

## Capacidades

- Razonamiento sobre el esquema YANG nativo de Cisco IOS XE 26.2.1: interpretacion del significado de tipos de hoja y de rutas del arbol de datos.
- Validacion de instancias de configuracion: determinar si una instancia es valida segun el esquema y justificar el motivo.
- Reconstruccion de estado completo de interfaz a partir de datos parciales o dispersos.
- Expresion de ediciones tipadas sobre la configuracion, incluyendo composicion de multiples ediciones (capacidad plenamente funcional en v98 y v143; v71 falla en estricto).
- Juicios sobre esquema revisado: verificacion de que un valor satisface restricciones de rango y perfil de una hoja.
- Reconciliacion de requisitos y orden de conflictos entre ediciones (datos de habilidad introducidos desde v98).
- Generacion de texto en ingles; sin soporte declarado de otros idiomas.
- No se declara soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Validacion automatizada de configuraciones antes de despliegue: el modelo recibe una instancia de configuracion IOS XE y devuelve un veredicto de validez con justificacion, lo que permite bloquear cambios invalidos en pipelines de aprovisionamiento sin invocar un validador externo en tiempo de ejecucion.
- Asistente de edicion tipada para ingenieros de red: dado un cambio deseado en lenguaje natural, el modelo propone la edicion YANG correcta y comprueba que respeta los rangos y perfiles del esquema, reduciendo errores de sintaxis y de tipos.
- Reconstruccion de estado de interfaz para diagnostico: a partir de fragmentos de configuracion, el modelo reconstruye el estado completo de una interfaz (GigE, TenGig, FortyGig, FiftyGig, TwoHundredGig), util para auditorias y para comparar estado deseado frente a estado observado.
- Composicion de cambios multi-edicion: en v98 y v143, el modelo aplica conjuntos de ediciones y resuelve conflictos y orden de requisitos, adecuado para orquestar cambios que afectan a varias hojas o interfaces de forma coherente.
- Generacion de documentacion tecnica del esquema: el modelo explica el significado de rutas y tipos de hoja, lo que sirve para generar guias internas o comentarios en plantillas de configuracion.
- Formacion y soporte a equipos de red: como tutor interactivo que responde preguntas sobre validez y semantica del esquema YANG de IOS XE, con respuestas ancladas a hechos extraidos por pyang.
- Prechequeo en CI/CD de infraestructura: integrado como paso de validacion semantica en pipelines que gestionan configuracion de switches Catalyst 9300, complementando validadores deterministas con explicaciones en lenguaje natural.

## Benchmarks y rendimiento

Resultados declarados por el autor, decodificacion greedy y condiciones identicas entre checkpoints (v143 con semilla 1234).

| Metrica | v71 (predeterminado) | v98 (experimental) | v143 (experimental) |
|---|---|---|---|
| Bench214 (held-out congelado, 214) | 203 | 203 | 204 |
| Bench v1 (completo, 217) | 206 | no disponible (Bench214 es su comparador) | 206 |
| NetConfEval translation (precision media) | 0,982 | 0,963 | 0,912 |
| NetConfEval conflict (precision media) | 0,946 | 0,707 | 0,705 |
| NetConfEval conflict-flag accuracy | 0,971 | 0,704 | 0,656 |
| Composition holdout 120 (estricto / semantico) | 0 / 40 | 120 / 120 | 120 / 120 |
| Composition dev 56 (estricto / semantico) | 0 / 18 | 56 / 56 | 56 / 56 |

Detalle de Bench v1 (v71, 217 elementos retenidos congelados):

| Variante | Resultado global |
|---|---|
| Inkling 2 Mini base (sin ajuste) | 3,2% (7/217) |
| Checkpoint smoke (320 registros) | 42,4% (92/217) |
| Adaptador v71 (105.406 registros) | 94,9% (206/217) |
| Qwen run 2 (referencia, fine-tune completo de Qwen3-4B) | 77,4% (168/217) |

El 3,2% del modelo base sin ajustar corresponde a un fallo de formato, no de conocimiento: no detiene la generacion ni emite el formato de cita que espera el evaluador; por debajo de ese fallo, sus veredictos de rango fueron 28/28 correctos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador pesa 1,48 GB y debe sumarse a la huella del modelo base Inkling-2-Mini, cuyo tamano no se declara.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base (libreria declarada: peft); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Enfoque | Licencia | Resultado declarado |
|---|---|---|---|---|---|---|
| netconfig-yang-inkling-2-mini (v71) | Inkling-2-Mini | Adaptador LoRA de 1,48 GB | 4096 (entrenamiento) | YANG IOS XE 26.2.1 | Apache 2.0 | 94,9% en Bench v1 (206/217) |
| netconfig-yang-qwen3-4b | Qwen3-4B | Fine-tune completo (tamano no disponible) | No disponible | YANG IOS XE, mismas tareas | No disponible | 77,4% en Bench v1 (168/217) |
| Inkling-2-Mini base | — | No disponible | No disponible | Generico | Apache 2.0 | 3,2% en Bench v1 (fallo de formato) |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de otros adaptadores de automatizacion de red comparables.

## Limitaciones y advertencias

- El adaptador solo cubre el esquema YANG nativo de Cisco IOS XE 26.2.1 con el conjunto de modulos Catalyst 9300 / cat9k; no se declara soporte de otras releases, plataformas o fabricantes.
- Idioma limitado al ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- v71, el checkpoint recomendado, falla de forma sistematica en composicion multi-edicion estricta (0/120) y solo alcanza 40/120 en puntuacion semantica; para cambios compuestos hay que usar v98 o v143, marcados como experimentales.
- v98 y v143 empeoran notablemente las metricas de NetConfEval conflict (0,707 y 0,705 frente a 0,946 de v71) y conflict-flag accuracy (0,704 y 0,656 frente a 0,971), por lo que la eleccion de checkpoint depende de la tarea.
- Riesgo de alucinacion en configuraciones fuera de la distribucion del corpus yang-learn; las etiquetas de entrenamiento son deterministas, pero el modelo puede generalizar de forma incorrecta a hojas o modulos no vistos.
- El contexto de entrenamiento declarado es de 4096 tokens; instancias de configuracion mas largas pueden truncarse o degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre correccion en produccion; conviene mantener un validador determinista (pyang/yangson) como red de seguridad.
- El repositorio contiene solo pesos del adaptador; es obligatorio cargar el modelo base thinkingmachines/Inkling-2-Mini, tambien Apache 2.0.
- No se han publicado datos de sesgos, evaluaciones de seguridad ni comportamiento fuera del dominio de red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo hermano (Qwen3-4B): https://huggingface.co/aag1091/netconfig-yang-qwen3-4b
- Repositorio del proyecto NetConfig SLM: https://github.com/aag1091-alt/netconfig-slm
- Bitacora del proyecto: https://slm.aag1091.com
