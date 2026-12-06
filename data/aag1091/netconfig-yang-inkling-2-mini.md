# aag1091/netconfig-yang-inkling-2-mini

## Resumen

netconfig-yang-inkling-2-mini es un adaptador LoRA de rango 32 sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario aag1091 dentro del proyecto NetConfig SLM. Su proposito es razonar sobre el esquema YANG nativo de Cisco IOS XE (version 26.2.1, conjunto de modulos cat9k para la familia Catalyst 9300): interpretar el tipo de una hoja (leaf), determinar si una instancia de configuracion es valida segun el esquema y explicar por que, reconstruir el estado completo de una interfaz, expresar ediciones tipadas y evaluar si un valor satisface las restricciones de rango o perfil de una hoja.

El adaptador no contiene pesos completos: el repositorio (1,5 GB) solo incluye los pesos del adaptador, que deben cargarse sobre el modelo base mediante PEFT. Se entreno durante una epoca sobre 105.406 registros del corpus yang-learn v71 (diciembre de 2026), con batch 32, 3.294 pasos y tasa de aprendizaje 5,4e-4 con schedule lineal, en la capa gratuita de Tinker. La perdida de entrenamiento (NLL media) paso de 4,01 a 0,096.

La relevancia del modelo radica en su especializacion vertical: frente a un modelo general, un adaptador pequeno y entrenado con etiquetas generadas mecanicamente (pyang para hechos del esquema, yangson para veredictos de instancia) alcanza un 94,9% en el benchmark interno del proyecto, muy por encima del 3,2% del modelo base sin ajustar y del 77,4% de un fine-tune completo previo sobre Qwen3-4B. Es un artefacto de investigacion, no una herramienta de produccion para redes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, alpha 32) sobre transformer decoder-only (Inkling-2-Mini) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no especifica cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 32 sobre todos los modulos lineales del modelo base Inkling-2-Mini, segun `adapter_config.json`. El entrenamiento consistio en una epoca sobre 105.406 registros del snapshot v71 del corpus yang-learn (diciembre de 2026), con batch 32, 3.294 pasos y tasa de aprendizaje 5,4e-4 con schedule lineal, ejecutado en la capa gratuita de Tinker. La perdida de entrenamiento (NLL media) descendio de 4,01 a 0,096.

El corpus cubre seis familias de tareas: significado de rutas, validez de instancias, reconstruccion de estado, ediciones tipadas, juicios sobre esquema revisado (perfil/rango) y vistas emparejadas. Cada hecho se extrajo con pyang y cada veredicto de instancia se produjo con yangson contra una libreria RFC 7895 acotada para IOS XE 26.2.1; las etiquetas y veredictos nunca provienen del propio modelo ni de la misma herramienta. El corpus ha crecido desde este snapshot hasta superar los 112.000 registros.

## Capacidades

- Razonamiento sobre el esquema YANG nativo de Cisco IOS XE 26.2.1 (familia cat9k): interpretacion del tipo de una hoja y de su semantica.
- Validacion de instancias de configuracion contra el esquema, con explicacion del veredicto.
- Reconstruccion del estado completo de una interfaz.
- Expresion de ediciones tipadas sobre la configuracion.
- Evaluacion de satisfacibilidad de restricciones de rango y perfil de una hoja.
- Deteccion de conflictos en politicas de red expresadas en lenguaje natural (evaluado en NetConfEval).
- Traduccion de politica en lenguaje natural a especificacion formal (evaluado en NetConfEval).
- Generacion de texto en ingles; no se documentan capacidades multilingues, de vision, audio ni tool calling.

## Casos de uso

- Validacion de configuraciones antes de aplicarlas: el adaptador puede recibir una instancia de configuracion y emitir un veredicto de validez con justificacion, util como paso de pre-validacion en pipelines de aprovisionamiento antes de tocar el dispositivo.
- Generacion de plantillas de configuracion tipadas: dado un estado de interfaz deseado, el modelo produce la edicion correspondiente en el esquema, lo que facilita la generacion automatizada de cambios.
- Asistencia a ingenieros de red en la interpretacion del esquema: responder preguntas sobre que significa una hoja concreta y que valores admite, reduciendo la consulta manual de la documentacion YANG.
- Auditoria de politicas de red: traduccion de politicas en lenguaje natural a especificacion formal y deteccion de conflictos entre reglas, con una precision de flag de 0,971 en el conjunto completo de NetConfEval.
- Reconstruccion de estado para diagnostico: a partir de datos parciales, el modelo puede reconstruir el estado completo de una interfaz, util en herramientas de inventario o comparacion de configuraciones.
- Verificacion de restricciones de rango en revisiones de cambio: comprobar si un valor propuesto satisface el perfil o rango de una hoja antes de incluirlo en un commit de configuracion.
- Educacion y formacion: entorno de practica para aprender la estructura del esquema IOS XE sin necesidad de un dispositivo real, con la advertencia de que la validez de esquema no equivale a aceptacion por el dispositivo.

## Benchmarks y rendimiento

Bench v1 (benchmark interno del proyecto, 217 items congelados de held-out, decodificacion greedy, mismo scorer para todos los brazos):

| Brazo | Resultado global |
|---|---|
| Inkling 2 Mini base (sin ajustar) | 3,2% (7/217) |
| Checkpoint de humo (320 registros) | 42,4% (92/217) |
| Este adaptador (105.406 registros) | 94,9% (206/217) |
| Qwen run 2 (fine-tune completo de Qwen3-4B) | 77,4% (168/217) |

Por familia, este adaptador frente a Qwen run 2: significado de rutas 94,1% vs 64,7%; validez de instancias 89,0% vs 72,6%; reconstruccion de estado 100% vs 100%; ediciones tipadas 97,6% vs 97,6%; satisfacibilidad de rango 100% (solo veredicto 100%) vs solo veredicto 82,1%. El 3,2% del base sin ajustar es un fallo de formato, no de conocimiento: no detiene la generacion ni emite el formato de cita que espera el evaluador; sus veredictos de rango fueron 28/28 correctos.

NetConfEval step 1 (benchmark externo, CoNEXT 2024), con solapamiento cero verificado contra todos los splits del corpus de entrenamiento:

| Tarea | Metrica | Base | Adaptador |
|---|---|---|---|
| Traduccion de especificacion (1.665 items) | precision media | 0,909 | 0,982 |
| Traduccion de especificacion | coincidencias exactas de spec completa | 1.513 | 1.568 |
| Traduccion de especificacion | errores de formato | 40 | 10 |
| Deteccion de conflictos (1.680 items) | precision media | 0,458 | 0,946 |
| Deteccion de conflictos | precision de flag | 0,454 | 0,971 |
| Deteccion de conflictos | coincidencias exactas de spec completa | 768 | 1.457 (86,7%) |
| Deteccion de conflictos | errores de formato | 909 | 27 |

En deteccion de conflictos: TP 820, TN 811, 0 falsos positivos y 35 falsos negativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini, cuyos parametros no se detallan en la informacion).
- GPU recomendadas: no disponible para el adaptador; el entrenamiento se ejecuto en la capa gratuita de Tinker.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante transformers y PEFT (`PeftModel.from_pretrained`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Bench v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| netconfig-yang-inkling-2-mini | Inkling-2-Mini | no disponible (LoRA r32) | no disponible | 94,9% | apache-2.0 | Hugging Face |
| netconfig-yang-qwen3-4b | Qwen3-4B | 4B (fine-tune completo) | no disponible | 77,4% | no disponible en la informacion | Hugging Face |
| Inkling 2 Mini (base sin ajustar) | - | no disponible | no disponible | 3,2% | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Validez de esquema no equivale a aceptacion por el dispositivo: los veredictos describen el esquema YANG, no el comportamiento real de IOS XE, que aplica comprobaciones adicionales. Verificar contra un dispositivo o laboratorio antes de usar.
- El slice de plataforma es el conjunto de modulos de la familia cat9k; el comportamiento por SKU concreto (por ejemplo, un modelo especifico de Catalyst 9300) no esta verificado por separado.
- Es un artefacto de investigacion de un proyecto abierto construido en publico, no una herramienta de red de produccion.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base sin ajustar ya mostraba fallos de formato, lo que sugiere sensibilidad al formato de prompt.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autonomo.
- No se documentan sesgos conocidos, restricciones adicionales de licencia para uso comercial (la licencia declarada es apache-2.0) ni limitaciones de contexto mas alla de las indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo hermano (Qwen3-4B): https://huggingface.co/aag1091/netconfig-yang-qwen3-4b
- Repositorio del proyecto: https://github.com/aag1091-alt/netconfig-slm
- Blog del proyecto: https://slm.aag1091.com
