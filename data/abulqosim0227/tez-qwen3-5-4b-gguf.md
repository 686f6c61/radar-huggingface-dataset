# Abulqosim0227/Tez-Qwen3.5-4B-GGUF

## Resumen

Tez-Qwen3.5-4B-GGUF es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B, publicado por el desarrollador Abulqosim0227, especializado en una tarea muy concreta: convertir una peticion en lenguaje natural sobre una tabla de datos en un plan estructurado de llamadas a herramientas (tool calls) que un software posterior ejecuta sobre DuckDB. El modelo no calcula nada por si mismo; solo escribe el plan en JSON, con un maximo de 4 pasos, o formula una unica pregunta de aclaracion cuando la peticion es ambigua. Esta disenado para un flujo de trabajo totalmente local y offline, donde tanto la inferencia (via llama.cpp) como la ejecucion del plan ocurren en el ordenador del usuario.

El modelo tiene 4.205.751.296 parametros y se distribuye unicamente en formato GGUF cuantizado a Q4_K_M (2,71 GB), lo que le permite ejecutarse en CPU sin necesidad de GPU. Soporta peticiones en uzbek (latino y cirilico), ruso, ingles y peticiones mixtas, y esta pensado para el analisis de tablas de negocio (por ejemplo, prestamos bancarios) mediante un conjunto fijo de 18 herramientas de manipulacion de datos: filtrado, agrupacion y totalizacion, comparacion de periodos, top-n, limpieza de fechas y numeros, deduplicacion, generacion de graficos y exportacion a XLSX o HTML.

Su relevancia actual radica en su enfoque de "planificador de herramientas" para entornos sin conectividad y con requisitos de privacidad estrictos: el modelo nunca ve los datos completos, solo una descripcion de la tabla (nombres de columnas, tipos y valores de muestra), y por defecto el servidor de inferencia escucha solo en 127.0.0.1. Es, por tanto, una pieza de infraestructura para asistentes de analisis de datos locales mas que un modelo conversacional de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), ajuste fino para tool calling |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion de referencia en llama.cpp) |
| Tipos de cuantizacion | Q4_K_M (unico publicado, 2,71 GB) |
| Idiomas soportados | uzbeko (latino y cirilico), ruso, ingles, peticiones mixtas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.200 millones de parametros, y se ajusta especificamente para la generacion de planes de herramientas con una gramatica de salida restringida. La innovacion principal no reside en la arquitectura, sino en el diseno del prompt y de la gramatica: el modelo recibe una descripcion de la tabla (`table.json`), un glosario de terminos de negocio (`glossary.json`) y dos o tres ejemplos de peticion-respuesta (`examples.json`), y debe producir un JSON que cumpla un esquema estricto. Para columnas con valores enumerados, la gramatica solo permite esos valores en el plan, lo que reduce drasticamente las alucinaciones de valores inexistentes.

No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el benchmark interno de desarrollo se uso mientras se desarrollaban el prompt y las herramientas con modelos ajustados en el bucle, lo que sugiere un proceso iterativo de ajuste guiado por evaluacion. El modelo se ejecuta con las etiquetas think desactivadas, decodificacion greedy (temperatura 0) y un maximo de 200 tokens de salida, lo que refleja un diseno orientado a la latencia y la determinacion.

## Capacidades

- Generacion de planes de tool calling en JSON con un maximo de 4 pasos por plan.
- Comprension de peticiones sobre tablas en uzbeko (latino y cirilico), ruso, ingles y mezclas de idiomas.
- Formulacion de una unica pregunta de aclaracion cuando la peticion es ambigua (campo `ask`).
- Seleccion entre 18 herramientas: `filter`, `remove_rows`, `filter_dates`, `group_and_total`, `period_compare`, `top_n`, `fix_dates`, `fix_numbers`, `unify_spelling`, `remove_duplicates`, `fill_empty`, `make_chart`, `sort`, `select_columns`, `export_xlsx`, `export_html`, `add_computed_column`, `add_value_column`.
- Restriccion gramatical de valores: para columnas con valores enumerados, el plan solo puede usar esos valores.
- No realiza calculos numericos: delega la ejecucion en DuckDB.
- No es un modelo conversacional general ni conoce los datos mas alla de la descripcion de tabla proporcionada.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp mediante `--jinja`.

## Casos de uso

- Analisis de prestamos bancarios en oficina: un empleado escribe "suma de saldos por oficial de credito" en uzbeko y el modelo genera un plan `group_and_total` que DuckDB ejecuta localmente, sin que los datos salgan del ordenador.
- Limpieza de datos tabulares: peticiones como "corrige las fechas y unifica la ortografia de las sucursales" se traducen en planes con `fix_dates` y `unify_spelling`, adecuados para ficheros CSV o Excel con calidad irregular.
- Generacion de informes exportables: el modelo puede planificar `make_chart` seguido de `export_xlsx` o `export_html`, permitiendo a un analista obtener un informe visual a partir de una peticion en lenguaje natural.
- Deteccion de duplicados y relleno de vacios: en procesos de consolidacion de datos, el modelo planifica `remove_duplicates` y `fill_empty` sobre tablas descritas, con la ventaja de que la gramatica restringe los valores a los enumerados.
- Comparacion de periodos y ranking: peticiones como "compara las ventas de este trimestre con el anterior" o "muestra los 10 mejores clientes" se convierten en planes `period_compare` y `top_n` ejecutables sobre DuckDB.
- Asistente de analisis offline para entornos sin conectividad: al ejecutarse en CPU con llama.cpp y escuchar solo en 127.0.0.1, es adecuado para portatiles de campo, entornos air-gapped o situaciones con requisitos de privacidad estrictos.
- Soporte multilingue para equipos en Asia Central: la cobertura de uzbeko latino y cirilico, ruso e ingles permite que distintos miembros de un equipo formulen peticiones en su idioma habitual sobre la misma tabla.

## Benchmarks y rendimiento

La model card reporta un benchmark interno de desarrollo con 1.410 peticiones sobre 63 conjuntos de peticiones: 1.248 peticiones claras y 162 que deberian recibir una pregunta de aclaracion. Idiomas: uzbeko latino 565, ruso 315, ingles 270, uzbeko cirilico 168, mixto 92. Se trata de un conjunto de desarrollo interno, no de un test independiente, escrito y revisado por agentes de IA del proyecto (Claude y GPT) con reglas aprobadas por el desarrollador, y utilizado durante el desarrollo del prompt y las herramientas.

Las condiciones de ejecucion fueron llama.cpp b11946 en CPU, gramatica activada, etiquetas think desactivadas y decodificacion greedy. Cada modelo dio una respuesta por peticion, sin muestreo ni best-of-k. No se han publicado en la informacion disponible los resultados numericos desagregados de este benchmark (las tres condiciones de evaluacion —modelo solo, comprobaciones de resultado y guardia completa— re-puntuan la misma respuesta guardada), por lo que no es posible presentar una tabla de metricas comparativas.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU.
- RAM medida con el servidor en ejecucion: aproximadamente 5,4 GB (fichero del modelo: 2,71 GB).
- GPU recomendadas: no necesarias; una CPU es suficiente.
- Cabe en GPU consumer: si, aunque no es el objetivo; puede ejecutarse en cualquier GPU con al menos 3-4 GB de VRAM libre usando llama.cpp con offload parcial o total.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -c 8192 --host 127.0.0.1 --port 8080`), con compatibilidad de endpoints declarada. El notebook de referencia usa llama.cpp b11946.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tez-Qwen3.5-4B-GGUF | 4.205.751.296 | 8192 | GGUF (Q4_K_M) | Apache 2.0 | Planificador de tool calls para tablas, offline, CPU |
| Qwen/Qwen3.5-4B (base) | ~4.200 millones | no disponible | safetensors y derivados | Apache 2.0 | Modelo generalista; no especializado en planes de herramientas |
| Otros fine-tunes de tool calling sobre modelos de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas de la misma categoria (planificadores de tool calls para analisis de tablas en uzbeko/ruso) no esta disponible en la informacion proporcionada. El modelo base Qwen3.5-4B es la referencia natural, pero no comparte la especializacion ni la gramatica restringida de Tez.

## Limitaciones y advertencias

- No es un modelo conversacional general: solo genera planes de herramientas o una pregunta de aclaracion; no responde preguntas abiertas.
- No realiza calculos numericos; depende de DuckDB para ejecutar los planes.
- No conoce los datos reales, solo la descripcion de tabla que se le proporciona; los resultados deben verificarse antes de tomar decisiones.
- El benchmark reportado es interno y de desarrollo, escrito por agentes de IA, con peticiones de seguimiento que reciben el historial de referencia del benchmark y no las respuestas previas del propio modelo; no existe ningun estudio con usuarios reales.
- No se ha publicado ninguna prueba de red que demuestre que nada sale del ordenador; la model card lo indica explicitamente.
- La cobertura linguistica se limita a uzbeko, ruso, ingles y mezclas; no hay soporte declarado para otras lenguas.
- La gramatica restringe los valores de columnas enumeradas, lo que puede impedir planes validos si la descripcion de la tabla esta incompleta o desactualizada.
- El modelo requiere su prompt y gramatica exactos; el notebook automatico de Hugging Face no los envia y no produce respuestas validas.
- Las comprobaciones de resultado, la puerta de confianza y las confirmaciones de la app antes de pasos que modifican valores no estan incluidas en el repositorio.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abulqosim0227/Tez-Qwen3.5-4B-GGUF
- Repositorio GitHub del proyecto: https://github.com/Abulqosim0227/Tez-Qwen3.5-4B
- Notebook de Colab: https://colab.research.google.com/github/Abulqosim0227/Tez-Qwen3.5-4B/blob/main/tez_colab.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
