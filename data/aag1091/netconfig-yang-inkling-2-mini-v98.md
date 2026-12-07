# aag1091/netconfig-yang-inkling-2-mini-v98

## Resumen

netconfig-yang-inkling-2-mini-v98 es un adaptador LoRA de rango 32 entrenado sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario aag1091 dentro del proyecto NetConfig SLM. Su proposito es dotar a un modelo de lenguaje pequeno de capacidad para razonar sobre el esquema YANG nativo de Cisco IOS XE (release 26.2.1, modulo cat9k para Catalyst 9300): interpretar el tipo de una hoja, validar instancias de configuracion contra el esquema, reconstruir estados completos de interfaz, expresar ediciones tipadas y comprobar si un valor satisface restricciones de rango o perfil.

Se trata de una release experimental y no del adaptador recomendado por defecto del proyecto (que es la v71, publicada como netconfig-yang-inkling-2-mini). El autor la publica por transparencia y reproducibilidad mientras siguen ejecutandose experimentos de seguimiento. Su evaluacion es mixta: iguala al adaptador por defecto en el benchmark interno del proyecto y mejora de forma muy marcada en composicion de multiples ediciones, pero retrocede de forma significativa en la deteccion de conflictos del benchmark externo NetConfEval.

El repositorio contiene unicamente los pesos del adaptador (1,5 GB), no el modelo completo, y debe cargarse sobre el modelo base mediante PEFT. La relevancia actual reside en que aborda una tarea de nicho critica para la automatizacion de redes: la validacion semantica de configuraciones Cisco generadas por IA contra un esquema YANG real, usando herramientas deterministas (pyang y yangson) para generar las etiquetas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre transformer decoder-only (modelo base Inkling-2-Mini); modulos lineales objetivo |
| Parametros totales | No disponible para el adaptador (1.484.522.693 bytes en safetensors, 434 tensores, 217 pares LoRA A/B); parametros del modelo base no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), cargable con PEFT |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 con alpha 32 sobre todos los modulos lineales del modelo base thinkingmachines/Inkling-2-Mini. El entrenamiento consistio en una sola epoca sobre 118.325 registros del corpus yang-learn v98 (snapshot de diciembre de 2026, commit de corpus ef4958f2, commit de snapshot 5ff98d90, sha256 de datos b9a1ad691462ffb2ebf4163b8759ef534e68f837fd1028a8f09d617b14a673fa), con batch 32, 3.697 pasos, learning rate 5,4e-4 con schedule lineal, ejecutado en el tier gratuito de Tinker a coste cero. La perdida de entrenamiento (NLL media) paso de 4,012 a 0,020.

Los datos combinan las familias de tareas de la v71 (significado de rutas, validez de instancias, reconstruccion de estado, ediciones tipadas, juicios sobre esquema revisado y vistas emparejadas) con la nueva tanda de composicion de la v98, centrada en cambios de configuracion con multiples ediciones. Cada hecho del corpus fue extraido con pyang y cada veredicto de instancia fue producido por yangson contra una libreria RFC 7895 acotada para IOS XE 26.2.1. Antes del entrenamiento se eliminaron siete registros cuyos prompts colisionaban con prompts de benchmark o de desarrollo (detalle en EXCLUSION_LEDGER.json del repositorio del proyecto). El checksum del adaptador es 61999ad87930d6c964da04591fe335262763c7893b90a6e9c2a29c7448e031c5.

## Capacidades

- Razonamiento sobre el esquema YANG nativo de Cisco IOS XE 26.2.1 (modulo cat9k): interpretacion del tipo de una hoja y de sus restricciones.
- Validacion de instancias de configuracion contra el esquema, con explicacion del veredicto.
- Reconstruccion de estados completos de interfaz a partir de configuracion.
- Expresion de ediciones tipadas sobre la configuracion.
- Juicios sobre esquema revisado (comparacion entre versiones del esquema).
- Composicion de multiples ediciones: aplicacion de varios cambios de configuracion en una sola operacion, con calculo del estado resultante.
- Comprobacion de si un valor satisface restricciones de rango o perfil de una hoja.
- Deteccion de conflictos de configuracion (con regresion respecto al adaptador por defecto, ver benchmarks).
- Generacion de texto en ingles; sin soporte multilingue declarado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Validacion previa de configuraciones generadas por IA: el adaptador puede comprobar si una instancia de configuracion Cisco IOS XE es valida contra el esquema YANG y explicar por que, actuando como filtro antes de aplicar cambios en un dispositivo real.
- Composicion de cambios multi-edicion: dado un conjunto de ediciones sobre la configuracion, el modelo calcula el estado final resultante (120/120 en el holdout sellado de composicion), lo que lo hace adecuado para pipelines que agregan varios cambios antes de un commit.
- Explicacion de esquema para ingenieros de red: el modelo interpreta el significado de una ruta YANG y el tipo de una hoja, util en herramientas de documentacion o asistencia interna.
- Reconstruccion de estado para auditoria: a partir de una configuracion, generar el estado completo de una interfaz para comparar con el estado observado en el dispositivo.
- Comprobacion de restricciones de valor: verificar si un valor propuesto satisface el rango o perfil de una hoja antes de inyectarlo en un template de automatizacion.
- Reconciliacion de requisitos: dado un conjunto de requisitos, generar las ediciones correspondientes (38,5% de correccion completa en el dev set interno, con fallo dominante por direcciones incompletas), util como borrador asistido con revision humana.
- Generacion de ediciones tipadas en flujos de aprovisionamiento: producir cambios estructurados sobre la configuracion que luego se validan con yangson antes de su aplicacion.

## Benchmarks y rendimiento

| Benchmark | Este adaptador (v98) | Adaptador por defecto (v71) |
|---|---|---|
| Bench214 (benchmark del proyecto, exacto) | 203/214 = 94,9% | 203/214 = 94,9% |
| Composicion, holdout sellado (120 casos, semantico) | 120/120 | 40/120 |
| Composicion, holdout sellado (120 casos, exacto estricto) | 120/120 | 0/120 |
| Composicion, dev set (56 casos, semantico) | 56/56 | 18/56 |
| NetConfEval, traduccion de especificacion (set completo) | 0,963 | 0,982 |
| NetConfEval, deteccion de conflictos (1.680 items, exactitud media) | 0,707 | 0,946 |
| NetConfEval, deteccion de conflictos (exactitud de flag) | 0,704 | 0,971 |
| NetConfEval, deteccion de conflictos (falsos positivos) | 0 | 0 |
| Dev set interno, orden de conflictos (52 casos, exactitud de veredicto) | 84,6% | 59,6% |
| Dev set interno, orden de conflictos (52 casos, exacto completo) | 57,7% | 19,2% |
| Dev set interno, reconciliacion de requisitos (52 casos, correccion completa) | 38,5% | 15,4% |

En la regresion de deteccion de conflictos, una auditoria diagnostica independiente (etiquetas del benchmark reproducidas 1.680/1.680, cero errores de etiqueta) atribuye la mayor parte de la brecha oficial a un problema de formato: el 57% de los fallos de flag de este adaptador contenian el veredicto correcto en forma ilegible (veredictos de una linea en lugar del sobre JSON que parsea el scorer). Sus veredictos legibles son correctos el 87,3% de las veces frente al 97,7% de la v71, por lo que persiste una brecha real de deteccion de aproximadamente diez puntos, concentrada en contradicciones del tipo forbid-then-allow. En casos sinteticos de desarrollo nuevos el colapso de veredicto desnudo no se reproduce (cumplimiento de sobre del 95,8%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Inkling-2-Mini, cuyo tamano no se especifica; el adaptador anade 1,5 GB de pesos.
- GPU recomendadas: no disponible. La eleccion depende del modelo base y de la cuantizacion aplicada.
- Ajuste en GPU de consumo: no disponible por la misma razon.
- Opciones de despliegue: carga mediante transformers y PEFT (AutoModelForCausalLM + PeftModel). No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netconfig-yang-inkling-2-mini-v98 (este) | LoRA r32 sobre Inkling-2-Mini (no disponible) | No disponible | Bench214 94,9%; composicion 120/120 semantico; NetConfEval conflicto 0,707 | Apache 2.0 | Hugging Face (experimental) |
| netconfig-yang-inkling-2-mini (v71) | LoRA sobre Inkling-2-Mini (no disponible) | No disponible | Bench214 94,9%; composicion 40/120 semantico; NetConfEval conflicto 0,946 | Apache 2.0 | Hugging Face (adaptador por defecto) |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |

No se dispone de informacion sobre otros adaptadores o modelos especializados en YANG de Cisco IOS XE comparables.

## Limitaciones y advertencias

- Release experimental: el autor recomienda explicitamente el adaptador v71 como opcion por defecto; la v98 solo debe preferirse si se busca su comportamiento de composicion.
- Regresion sustancial en deteccion de conflictos de NetConfEval (0,707 frente a 0,946 en exactitud media; 0,704 frente a 0,971 en exactitud de flag), con una brecha real de deteccion de unos diez puntos una vez descontado el problema de formato.
- Problema de formato: el 57% de los fallos de flag oficiales contenian el veredicto correcto en forma ilegible (veredictos de una linea sin el sobre JSON esperado). El fallo es en parte especifico de la distribucion.
- Fallo dominante en reconciliacion de requisitos: direcciones de edicion incompletas que omiten selectores de clave de lista (correccion completa del 38,5%).
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el modelo opera sobre un esquema concreto y puede generar rutas o valores no presentes en el esquema si se le consulta fuera de dominio.
- Limitacion de idioma: solo ingles declarado; sin soporte multilingue.
- Ambito restringido: entrenado exclusivamente para el esquema YANG de IOS XE 26.2.1 (modulo cat9k, Catalyst 9300); no se garantiza su comportamiento en otras releases ni plataformas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia (Apache 2.0 segun la model card) que debe respetarse.
- Requiere validacion determinista en produccion: dado el fallo de formato y las regresiones, se recomienda validar las salidas con yangson o herramientas equivalentes antes de aplicar cambios en dispositivos reales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini-v98
- Adaptador por defecto (v71): https://huggingface.co/aag1091/netconfig-yang-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del proyecto NetConfig SLM: https://github.com/aag1091-alt/netconfig-slm
- Blog del proyecto: https://slm.aag1091.com
