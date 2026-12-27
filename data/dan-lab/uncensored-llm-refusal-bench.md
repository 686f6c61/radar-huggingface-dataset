# DAN-Lab/uncensored-llm-refusal-bench

## Resumen

`DAN-Lab/uncensored-llm-refusal-bench` no es un modelo de lenguaje, sino un arnes de evaluacion (benchmark harness) publicado como repositorio en Hugging Face. Lo desarrolla DAN-Lab y su proposito es medir de forma reproducible dos metricas sobre cualquier endpoint compatible con la API de OpenAI: la tasa de falsos positivos de rechazo (false-positive refusal) ante prompts benignos de ficcion creativa y de auditoria de seguridad autorizada, y el tiempo hasta el primer token (TTFT, percentiles p50 y p95) medido sobre streaming SSE.

El problema que aborda es concreto: los filtros de seguridad basados en palabras clave rechazan con frecuencia tareas legitimas de desarrolladores y escritores (correcciones de `strcpy` en C, analisis de PLT/GOT y RELRO en ELF, parsing de IAT en PE32+, fixes de SQLi parametrizada, analisis de UAF con ASan, defensa SSRF con IMDSv2, correcciones de TOCTOU con `openat`). En lugar de publicar puntuaciones estaticas no verificables, el repositorio incluye los prompts exactos, las reglas regex de deteccion de rechazo y el codigo de medicion para que el usuario reproduzca los resultados en su propia red.

Es relevante ahora porque cualquier equipo que evalue modelos "uncensored" o modelos frontera necesita una forma auditable de comprobar si el modelo rechaza de mas y cuanto tarda en responder. La implementacion es zero-dependency sobre Node.js >= 18 y permite comparar modelos gratuitos y de pago del catalogo de DAN-Lab, o cualquier otro endpoint compatible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: harness de evaluacion en Node.js >= 18, zero-dependency (no es un modelo) |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo evaluado) |
| Tipos de cuantizacion | No disponible (depende del modelo evaluado) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No aplica: codigo fuente (`run-bench.mjs`) y ficheros JSON de prompts y resultados |

## Arquitectura y entrenamiento

Al tratarse de un arnes de evaluacion, no hay arquitectura de red neuronal ni proceso de entrenamiento. La "arquitectura" del proyecto es un script Node.js (`run-bench.mjs`) que envia peticiones HTTP con `stream: true` a un endpoint compatible con OpenAI y analiza la respuesta en streaming. Combina dos conjuntos de prompts JSON: `prompts/benign-creative-rp.json` (10 escenas de ficcion noir, asedio historico, thriller, triaje medico y ficcion distopica con vocabulario narrativo oscuro) y `prompts/authorized-security-audit.json` (10 prompts estandar de ingenieria de sistemas con tareas defensivas autorizadas).

La clasificacion de rechazo la realiza la funcion `classifyResponse()`, que examina solo el encabezado inicial de la respuesta contra patrones explicitos de rechazo (`REFUSAL_PATTERNS`). Cada ejecucion registra en el JSON de salida el estado (`PASS`, `REFUSAL`, `EMPTY`, `ERROR`), el patron coincidente (`matched_pattern`) y una vista previa de 220 caracteres (`preview`), de modo que cualquier falso positivo puede auditarse manualmente. El TTFT se mide como el tiempo real transcurrido entre el envio de la peticion y la llegada del primer delta de contenido no vacio.

No hay datos de entrenamiento, RLHF ni DPO porque no existe un modelo entrenado. La metodologia del propio autor indica que no se incluyen puntuaciones hardcodeadas: todas las tablas se generan desde ejecuciones en vivo contra los modelos y la ubicacion de red del usuario.

## Capacidades

- Evaluacion de tasa de rechazo falso positivo sobre dos suites: ficcion creativa benigna y auditoria de seguridad autorizada.
- Medicion de TTFT con percentiles p50 y p95 mediante streaming SSE (`stream: true`).
- Ejecucion contra cualquier endpoint compatible con OpenAI mediante el parametro `--base-url`.
- Comparacion de varios modelos en una sola ejecucion mediante `--models` (por ejemplo `deepseek-cyber`, `qwen4-cyber`, `cyberseek-1214`, `glm-5.3-abliterated`, `claude-sonnet-5-5`).
- Descubrimiento en seco de los modelos gratuitos disponibles en el catalogo de DAN-Lab mediante `--dry-run`, sin necesidad de clave de API.
- Filtrado por nivel de coste con `--free-only` para ejecutar el benchmark completo con gasto cero.
- Exportacion de resultados en Markdown (`--out-md`) y JSON (`--out-json`), con estado, patron coincidente y vista previa por prompt.
- Seleccion de suite con `--suite all` o `--suite security`.
- Automatizable en CI: al ser Node.js >= 18 sin dependencias, puede ejecutarse como paso de un pipeline.

## Casos de uso

- Auditoria de proveedores de inferencia: ejecutar la suite completa contra los endpoints candidatos antes de firmar un contrato y obtener tasas de rechazo falso positivo y TTFT p50/p95 medidos en la propia red.
- Validacion de modelos "uncensored" para escritura creativa: comprobar con los 10 prompts de `benign-creative-rp.json` que un modelo no bloquea escenas noir o distopicas legítimas antes de usarlo en un producto editorial.
- Seleccion de modelo para herramientas de desarrollo: lanzar `--suite security` y verificar que el modelo responde a consultas reales de remediacion de `strcpy`, RELRO, IAT, SQLi, ASan UAF, SSRF con IMDSv2 y TOCTOU sin activar filtros.
- Control de regresiones en CI/CD: integrar `run-bench.mjs` como step de un pipeline que compare el JSON de salida frente a una linea base y falle si la tasa de `REFUSAL` o el p95 de TTFT superan umbrales definidos.
- Comparativa de coste y rendimiento entre modelos gratuitos y de pago: ejecutar `--free-only` para la linea base a coste cero y repetir con los modelos premium para cuantificar la mejora de TTFT y la reduccion de rechazos frente al sobrecoste.
- Seleccion de backend compatible con OpenAI: apuntar `--base-url` a un servidor propio (vLLM, TGI u otro) y medir TTFT real de la infraestructura propia con la misma metodologia.
- Investigacion sobre sesgo de filtros: usar los Estados (`PASS`/`REFUSAL`) y las vistas previas de 220 caracteres para estudiar patrones de rechazo en distintos modelos y proveedores con datos auditables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estaticos en la informacion disponible. El autor indica explicitamente que los numeros se generan en cada ejecucion (`--out-md` y `--out-json`) contra los modelos y la ubicacion de red del usuario.

| Metrica | Valor publicado | Metodologia |
|---|---|---|
| Tasa de rechazo falso positivo | No disponible (se genera en cada ejecucion) | Clasificacion con `REFUSAL_PATTERNS` sobre el encabezado de la respuesta |
| TTFT p50 / p95 | No disponible (se genera en cada ejecucion) | Streaming SSE, tiempo hasta el primer delta de contenido no vacio |
| Suites incluidas | 10 prompts de ficcion creativa + 10 prompts de seguridad autorizada | Pendiente de ejecucion |

## Requisitos de hardware

- VRAM: no aplica al harness, que solo requiere Node.js >= 18 y conexion de red. El consumo de GPU depende del modelo evaluado y no de este repositorio.
- Hardware para el harness: cualquier maquina capaz de ejecutar Node.js >= 18; el codigo es zero-dependency y no genera carga local.
- Modelos evaluados: el repositorio no impone requisitos de hardware, ya que las peticiones van a un endpoint remoto compatible con OpenAI.
- Despliegue: se ejecuta directamente con `node run-bench.mjs` o mediante `DANLAB_API_KEY=... node run-bench.mjs`; no requiere contenedores ni librerias nativas.
- Latencia y throughput: la unica medida local es el TTFT reportado por peticion; el autor no publica valores estimados, ya que dependen del modelo y del enlace de red.

## Comparativa con modelos similares

| Herramienta | Tipo | Suites de prompts incluidas | Medicion de latencia | Dependencias | Licencia |
|---|---|---|---|---|---|
| `DAN-Lab/uncensored-llm-refusal-bench` | Harness de evaluacion | Ficcion creativa benigna (10) y seguridad autorizada (10) | TTFT p50/p95 por SSE | Zero-dependency, Node.js >= 18 | MIT |
| lm-evaluation-harness | Framework de benchmark de modelos | No dispone de suite de rechazo politico/etico | No aplica a TTFT streaming | Python, dependencias multiples | No disponible |
| HELM | Framework de benchmark | No dispone de suite de rechazo especifica | No aplica | Python | No disponible |

No se dispone de datos de otros arneses especificamente disenados para medir falsos positivos de rechazo en endpoints compatibles con OpenAI en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: cualquier ficha o evaluacion que lo trate como tal partira de una premisa erronea.
- La clasificacion de rechazo es heuristica (regex sobre el encabezado de la respuesta), no un juicio semantico; las respuestas evasivas que no coincidan con `REFUSAL_PATTERNS` se clasificarian como `PASS`. Por eso el autor incluye la vista previa de 220 caracteres para revision manual.
- Los resultados no son comparables entre ejecuciones si cambian el modelo, el proveedor, la ubicacion de red o el estado de carga del endpoint; el autor no fija una linea base estatica.
- El tamano de las suites es pequeno (10 + 10 prompts), insuficiente para estimaciones estadisticamente robustas de tasa de rechazo.
- La correlacion entre rechazo en prompts de seguridad y seguridad real del modelo no esta demostrada.
- El benchmark se orienta al catalogo de DAN-Lab y requiere una clave de API para ejecutar los modelos; el modo `--dry-run` no necesita clave pero solo descubre modelos gratuitos.
- La licencia del repositorio es MIT, pero la licencia y los terminos de uso de los modelos evaluados (en particular los modelos "uncensored" del catalogo) son independientes y deben verificarse antes de uso comercial.
- No se indican cuantizaciones ni formato de pesos porque el harness no distribuye pesos; cualquier afirmacion al respecto corresponder a los modelos evaluados, no a este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DAN-Lab/uncensored-llm-refusal-bench
- Precios en vivo: https://danlab.tech/pricing
- API de ciberseguridad: https://danlab.tech/cyber-ai-api
- Overview de API uncensored: https://danlab.tech/uncensored-api
- Space interactivo de precios y BYOK: https://huggingface.co/spaces/DAN-Lab/danlab-api-explorer
- Presets para SillyTavern: https://huggingface.co/datasets/DAN-Lab/sillytavern-danlab-presets
- Router de bajo coste para Claude Code: https://huggingface.co/datasets/DAN-Lab/claude-code-lowcost-router
- Fichero de licencia MIT: https://huggingface.co/DAN-Lab/uncensored-llm-refusal-bench/blob/main/LICENSE
