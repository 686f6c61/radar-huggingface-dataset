# aag1091/netconfig-yang-inkling-2-mini

## Resumen
`netconfig-yang-inkling-2-mini` es un adaptador LoRA publicado por el usuario `aag1091` sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su proposito es especializar al modelo en el razonamiento sobre el esquema YANG nativo de Cisco IOS XE (release 26.2.1, modulo cat9k / Catalyst 9300): interpretar el significado de una hoja, validar instancias de configuracion contra el esquema, reconstruir estados completos de interfaz, expresar ediciones tipadas y juzgar si un valor cumple restricciones de rango o perfil.

El repositorio agrupa seis checkpoints (v71, v98, v143, v270, v247-control y v247-blend) entrenados con la misma receta (LoRA de rango 32, alpha 32, un epoch, batch 32, LR 5.4e-4) sobre distintas instantaneas del corpus yang-learn, con etiquetas extraidas mediante pyang y veredictos generados por yangson contra una biblioteca RFC 7895 delimitada. El checkpoint v71 (105.406 registros) es el recomendado por defecto; el resto se marca como experimental.

Es relevante para equipos de automatizacion de redes que necesitan un modelo pequeno y desplegable localmente para tareas de validacion y generacion de configuracion Cisco, con licencia Apache 2.0 y pesos en formato PEFT/safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (adaptador de 1.484.522.693 bytes, 434 tensores / 217 pares LoRA A/B) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (longitud maxima de entrenamiento en v143, v270, v247-control y v247-blend) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (`adapter_model.safetensors`) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 32 y alpha 32 aplicado sobre todos los modulos lineales del modelo base `thinkingmachines/Inkling-2-Mini`. Cada checkpoint corresponde a una instantanea del corpus yang-learn: v71 (105.406 registros, 3.294 pasos, NLL 4.01 -> 0.096), v98 (118.325 registros, 3.697 pasos, NLL 4.012 -> 0.020), v143 (141.884 registros, 4.433 pasos, 27.708.334 tokens entrenados, NLL 3.1221 -> 0.0297), v270 (195.635 registros, 6.113 pasos, 41.426.510 tokens entrenados, NLL 3.5693 -> 0.0179), v247-control (105.399 registros, 3.294 pasos, 17.903.427 tokens, NLL 4.6439 -> 0.0205) y v247-blend (105.472 registros, 3.296 pasos, 17.907.733 tokens, NLL 4.4875 -> 0.0395).

Las familias de tareas del corpus incluyen: significado de rutas, validez de instancias, reconstruccion de estado, ediciones tipadas, juicios sobre esquema revisado (perfil/rango), vistas emparejadas, composicion de multiples ediciones (desde v98) y datos de reconciliacion de requisitos y orden de conflictos. Las etiquetas se generaron con pyang y los veredictos con yangson contra una biblioteca RFC 7895 delimitada, de modo que etiquetas y veredictos no provienen del modelo ni de la misma herramienta. Los entrenamientos se ejecutaron en el nivel gratuito de Tinker con coste total de 0 USD. Los checkpoints v143 y v270 se entrenaron con la mezcla natural del corpus sin rebalanceo; v247-control y v247-blend forman un par control/blend disenado para medir el efecto de datos de composicion y skill-tranche.

## Capacidades
- Razonamiento sobre el esquema YANG nativo de Cisco IOS XE 26.2.1 (modulo cat9k).
- Interpretacion del tipo y semantica de una hoja YANG.
- Validacion de instancias de configuracion contra el esquema y explicacion del motivo de validez o invalidez.
- Reconstruccion de un estado completo de interfaz a partir de datos parciales.
- Generacion de ediciones tipadas sobre configuracion existente.
- Evaluacion de si un valor satisface restricciones de rango o perfil de una hoja.
- Composicion de multiples ediciones y reconciliacion de requisitos con orden de conflictos (disponible desde v98).
- Generacion de texto en ingles; no se documenta soporte multilingue.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Validacion previa de configuraciones: el modelo puede comprobar si una instancia de configuracion IOS XE es conforme al esquema YANG y devolver la causa de la invalidez, util como paso de pre-commit en pipelines de aprovisionamiento.
- Generacion asistida de ediciones tipadas: a partir de una configuracion existente y una intencion de cambio, el modelo produce la edicion concreta respetando los tipos de hoja del esquema, reduciendo errores de sintaxis en scripts de automatizacion.
- Reconstruccion de estado de interfaz: dado un conjunto parcial de atributos observados por SNMP o NETCONF, el modelo completa el estado esperado segun el esquema, util para diagnostico y comparacion con el estado real.
- Revision de cambios en esquema: al actualizarse el esquema YANG de IOS XE, el modelo puede evaluar si los valores existentes siguen cumpliendo las nuevas restricciones de rango o perfil.
- Composicion de cambios multi-edicion: en escenarios donde varios cambios interactuan (por ejemplo, reconfiguracion de interfaces relacionadas), el modelo puede ordenar y reconciliar requisitos en conflicto.
- Asistencia en documentacion tecnica: explicar el significado de rutas YANG concretas para ingenieros que no dominan el esquema, acelerando la incorporacion a proyectos de automatizacion Cisco.
- Formacion y evaluacion interna: al ser un adaptador pequeno y de coste cero, sirve como banco de pruebas para comparar estrategias de datos (control frente a blend) en tareas de dominio especifico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones sobre suites de skills y la existencia de un benchmark, pero no se incluyen cifras numericas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 1.484.522.693 bytes (aproximadamente 1,5 GB) en safetensors; la VRAM total depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyas dimensiones no se detallan en la informacion disponible.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga sobre el modelo base con la libreria `peft` de Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| netconfig-yang-inkling-2-mini | thinkingmachines/Inkling-2-Mini | No disponible (adaptador LoRA) | 4096 | Apache 2.0 | Especializado en YANG IOS XE 26.2.1 |
| netconfig-yang-qwen3-4b | Qwen3-4B | No disponible | No disponible | No disponible en la informacion | Modelo hermano del mismo proyecto para las mismas tareas |
| thinkingmachines/Inkling-2-Mini | - | No disponible | No disponible | Apache 2.0 | Modelo base sin especializacion en YANG |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador esta entrenado exclusivamente para el esquema YANG nativo de Cisco IOS XE 26.2.1 (modulo cat9k / Catalyst 9300); su uso fuera de ese esquema o version no esta validado.
- Solo soporta ingles; no se documenta comportamiento en castellano ni en otros idiomas.
- La longitud maxima de entrenamiento es de 4096 tokens, lo que limita el tamano de configuraciones o contextos que puede procesar en una sola pasada.
- Los checkpoints v98, v143, v270, v247-control y v247-blend estan marcados como experimentales; solo v71 se recomienda como valor por defecto.
- Los checkpoints v98 y v143 se publicaron originalmente en repos separados que ahora solo contienen tarjetas de redireccion; los adaptadores residen en este repositorio.
- El repositorio contiene unicamente pesos de adaptador; es obligatorio cargar el modelo base `thinkingmachines/Inkling-2-Mini` para su uso.
- No se documentan evaluaciones de sesgo, riesgo de alucinacion ni comportamiento fuera del dominio YANG; en produccion conviene validar las salidas contra el propio esquema con pyang o yangson.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia (Apache 2.0 segun la informacion disponible) que debe respetarse.

## Enlaces
- Hugging Face: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo hermano (Qwen3-4B): https://huggingface.co/aag1091/netconfig-yang-qwen3-4b
- Repositorio del proyecto NetConfig SLM: https://github.com/aag1091-alt/netconfig-slm
- Blog del proyecto: https://slm.aag1091.com
