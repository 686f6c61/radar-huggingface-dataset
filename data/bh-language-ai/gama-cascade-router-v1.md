# BH-Language-AI/gama-cascade-router-v1

## Resumen

GAMA-Cascade Router v1 es una capa de enrutamiento y cascada basada en reglas publicada por BH-Language-AI. No es un modelo de lenguaje entrenado: no contiene pesos, ni claves de API, ni realiza llamadas de red, sino que expone una funcion `route()` que devuelve un identificador de modelo primario, una cadena de respaldo (*fallback*), un nivel de confianza, una razon y un dominio de la peticion.

El componente resuelve un problema de orquestacion: decidir, en funcion del contenido de la consulta, si conviene servirse desde un modelo local (visión y *computer use*, decision, agentes, bosnio) o escalar a proveedores externos de suscripcion (Claude, Codex, DeepSeek, Gemini), indicando ademas la ruta de respaldo si el primario falla.

Su relevancia es organica y temprana: el repositorio se ha creado el 2026-12-27, registra 0 descargas y 0 likes, y solo documenta un *self-test* de 13 casos escritos a mano. Es util leerlo como especificacion de contrato de enrutamiento reutilizable en un *harness* de agentes, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Router basado en reglas (rule-based); no es un clasificador entrenado |
| Parametros totales | No disponible (no hay pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bosnio (bs) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible; el repositorio contiene con codigo `our_cascade_router.py`, `router_config.example.yaml`, `golden_cases.json` y `LICENSE` |

## Arquitectura y entrenamiento

El componente no sigue una arquitectura neurals de transformer, SSM ni hibrida: es un router heuristico de capas deterministas. El orden de evaluacion documentado es: reglas deterministas (matematicas, estado, peticion explicita de agente "hermana", vision, decision, uso de herramientas, razonamiento), despues marcadores de idioma bosnio y, por defecto, el modelo Mujo (`agentmujo-4b`).

La politica de escalado marca `escalate=true` cuando la confianza es inferior a 0.6 o cuando el dominio es de razonamiento o de revision/codigo delegados a agentes hermanos. No hay datos de entrenamiento ni hitos de RLHF/DPO porque no se entrena ningun parametro; el autor indica que un futuro clasificador entrenado podria sustituir a `route()` manteniendo el mismo contrato de salida.

La tabla de dominios y cadenas de respaldo documentada es la siguiente:

| Dominio | Primario | Cadena de fallback |
|---|---|---|
| `vision_cua` | `local:lumi-vl` | lumi-vl → lumi-9b |
| `decision` | `local:bh-decision` | bh-decision → lumi-9b → deepseek-v4-pro |
| `agent_tool` | `local:agentmujo-4b` | agentmujo-4b → lumi-9b → deepseek-v4-pro |
| `bosnian` | `local:lumi-9b` | lumi-9b → bs375 → deepseek-flash |
| `reasoning` | `deepseek:deepseek-v4-pro` | deepseek-v4-pro → claude-sonnet |
| `sister_review` | `subscription:claude-sonnet` | claude-sonnet → codex-plus → deepseek-v4-pro |
| `sister_code` | `subscription:codex-plus` | codex-plus → claude-sonnet → deepseek-v4-pro |
| `deterministic` | `internal:deterministic` | internal |
| `chat_default` | `local:agentmujo-4b` | agentmujo-4b → lumi-9b → deepseek-flash |

## Capacidades

- Clasificacion de peticiones en nueve dominios operativos (`vision_cua`, `decision`, `agent_tool`, `bosnian`, `reasoning`, `sister_review`, `sister_code`, `deterministic`, `chat_default`).
- Devolucion de un contrato estructurado con `ok`, `domain`, `model_id`, cadena de respaldo, confianza y razon.
- Politica de escalado explicita (`escalate=true`) por umbral de confianza (< 0.6) y por dominio.
- Deteccion de peticiones escritas en bosnio mediante marcadores linguisticos.
- Interfaz de linea de comandos (CLI) con los subcomandos `explain` y `self-test`.
- Rutado hacia dominios de vision y *computer use* (CUA) y hacia agentes de codigo y revision.
- Soporte de registro de proveedores "hermanos" de nivel suscripcion (Claude, Codex, Gemini) en el registro del *harness* GAMA.
- Sin capacidad de generacion de texto, razonamiento, matematicas, tool calling ni agentes por si mismo: solo decide a que modelo llamar.

## Casos de uso

- Orquestacion de un *harness* multiagente: `route()` decide si una peticion la resuelve un modelo local (`lumi-vl`, `lumi-9b`, `agentmujo-4b`) o si se delega a DeepSeek, Claude o Codex, lo que permite centralizar la politica de enrutamiento en un unico fichero de configuracion YAML.
- Atencion de peticiones en bosnio con fallback en cascada: el dominio `bosnian` enruta a `lumi-9b`, luego a `bs375` y por ultimo a `deepseek-flash`, de modo que una caida del modelo local no interrumpe la conversacion.
- Automatizacion de escritorio y *computer use*: peticiones del tipo "haz clic en el boton Guardar del captura de pantalla" se clasifican como `vision_cua` y se envian a `lumi-vl`, con `lumi-9b` como respaldo.
- Delegacion de revisiones de codigo: una instruccion como "Pide a Claude que revise este codigo" dispara la regla de peticion explicita y enruta a `sister_review` con la cadena `claude-sonnet → codex-plus → deepseek-v4-pro`.
- Control de costes por suscripcion: al concentrar en `subscription:` las llamadas a Claude y Codex, todas quedan registradas en el registro del *harness* GAMA, lo que facilita la contabilidad de cuotas y evita claves dispersas por el codigo.
- Separacion de tareas deterministas: operaciones de matematicas o de estado se enrutan a `internal:deterministic` sin coste de inferencia ni riesgo de alucinacion.
- Validacion previa de politicas: antes de cambiar trafico en produccion, se puede ejecutar `self-test` y el conjunto `golden_cases.json` para comprobar que las reglas de enrutamiento se comportan como se espera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico resultado de evaluacion mencionado es el *self-test* propio del autor: `self-test: 13/13 pass` sobre 13 casos de enrutamiento escritos a mano (`golden_cases.json`).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el componente no ejecuta pesos y funciona como script de Python.
- GPU recomendadas: no aplica; no se necesita GPU para el router, solo para los modelos a los que enruta.
- Cabe en cualquier maquina, incluidos entornos de CPU y contenedores sin acelerador.
- Opciones de despliegue: ejecucion directa como modulo Python (`from our_cascade_router import route`) o mediante CLI (`python3 our_cascade_router.py explain ...`).
- Latencia y throughput estimados: no disponibles; al ser reglas heuristicas en Python puro, el coste se limita al de evaluacion de reglas y a la posterior llamada al modelo seleccionado.
- Variables de entorno requeridas para el despliegue completo: `GAMA_VLM_URL`, `GAMA_GROUND_LUMI_URL`, `GAMA_DECISION_URL` y las URL base y claves de los proveedores externos; no vienen incluidas en el repositorio.

## Comparativa con modelos similares

| Aspecto | GAMA-Cascade Router v1 | Router entrenado (generico) | Orquestador de agentes (LangGraph y similares) |
|---|---|---|---|
| Parametros | 0 (reglas) | Depende del modelo (10M-1B) | No aplica |
| Contexto | No aplica | Depende del modelo | No aplica |
| Mecanismo | Reglas deterministas con tabla de dominios | Clasificacion aprendida | Grafos de estado y politicas de codigo |
| Licencia | Apache-2.0 | Variada | Variada |
| Datos de evaluacion | 13 casos manuales | Benchmarks publicados | No disponible |
| Trazabilidad | Explicita (`reason`, `domain`, confianza) | Probabilistica | Explicita por definicion del grafo |

No se han identificado en la informacion proporcionada routers publicados del mismo autor ni modelos directamente comparables con este contrato de salida concreto.

## Limitaciones y advertencias

- Las reglas son heuristicas y solo estan probadas sobre 13 casos escritos a mano; el autor advierte explicitamente de que no representan una distribucion de produccion y recomienda medir la precision de enrutamiento sobre un conjunto dorado propio antes de redirigir trafico.
- Es un router de reglas, no un clasificador entrenado: la confianza devuelta no es una probabilidad calibrada.
- Los identificadores de modelo se refieren al despliegue GAMA (`models.yaml`); si se usa otro registro de modelos (por ejemplo, un sistema de notacion `local:` o `subscription:` distinto), hay que adaptarlos.
- No incluye endpoints ni credenciales; hay que inyectarlos por variables de entorno. El autor advierte de no escribir claves directamente en el repositorio.
- El soporte linguistico declarado se limita a bosnio e ingles; no hay evidencias de cobertura para el castellano u otros idiomas.
- Las llamadas a proveedores externos (Claude, Codex, Gemini) pertenecen a niveles de suscripcion y quedan registradas en el *harness* GAMA, lo que puede implicar restricciones de cuota o de condiciones de servicio ajenas a la licencia Apache-2.0 del router.
- El repositorio es muy reciente (creado el 2026-12-27), con 0 descargas y 0 likes, por lo que no hay historial de uso, incidencias reportadas ni validacion por la comunidad.
- Aunque la licencia es Apache-2.0, que permite uso comercial, las licencias de los modelos de destino (locales y de suscripcion) condicionan el uso comercial efectivo del sistema completo.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/gama-cascade-router-v1
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios de codigo o demos.
