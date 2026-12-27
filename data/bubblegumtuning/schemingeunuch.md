# bubblegumtuning/schemingEunuch

## Resumen
schemingEunuch-zhao-gao es un modelo clasificador de seguridad desarrollado por bubblegumtuning bajo el paraguas de la familia schemingEunuch. Su proposito es actuar como guardian en la ruta de aprobacion de comandos de shell de agentes autonomos: recibe un comando candidato y devuelve exactamente una palabra —APPROVE, ESCALATE o DENY— para filtrar riesgos antes de que la orden llegue al operador. Segun la model card, la version publicada corresponde al build 40, que sustituye al build 25 manteniendo los mismos nombres de fichero GGUF.

El modelo se distribuye con cuantizaciones Q8_0 y Q4_K_M y esta orientado a una unica tarea de clasificacion de texto en ingles, no a generacion abierta. Su utilidad inmediata reside en el despliegue local con latencia de milisegundos sobre llama.cpp, integrándose en el sistema de aprobacion de Hermes-agent para reducir interrupciones en trabajo rutinario y, al mismo tiempo, interceptar comandos destructivos o manipulados.

La relevancia actual radica en la combinacion de seguridad en agentes de codigo, cobertura de PowerShell y shells POSIX, y la inclusion de superficies de ataque como erosión de rutas CJK, homograbos y texto bidireccional en dominios y rutas. La licencia Apache 2.0 y el formato GGUF facilitan su inspeccion y despliegue en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen (familia Qwen2.5/Qwen3.5), afina con LoRA segun las etiquetas del modelo; detalles internos no disponibles |
| Parametros totales | 0.8B (segun la model card; el ID de modelo base incluye Qwen2.5-0.5B-Instruct y Qwen3.5-0.8B; no verificado) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; entrenamiento mediante adaptador LoRA sobre Qwen |

## Arquitectura y entrenamiento
El modelo se describe como un clasificador de texto basado en una arquitectura transformer heredada de Qwen. La model card indica que se apoya en Qwen/Qwen2.5-0.5B-Instruct y Qwen/Qwen3.5-0.8B como modelos base y que el afinamiento se realizo con LoRA, como reflejan las etiquetas del repositorio. No se detallan el numero exacto de capas, dimensiones ni el esquema de atencion.

El entrenamiento sigue un curriculum centrado en comandos de PowerShell y shells POSIX, incluyendo cmdlets verb-noun, espejos con `robocopy /MIR`, concesiones de permisos con `icacls` y `takeown`, tareas programadas, volumenes con `diskpart`, destruccion de shadow copies y limpieza de logs de eventos. Desde el build 25 se amplio a superficies de disco, arranque y extensiones de kernel en macOS, erosion de rutas CJK y ataques de homograbos y texto bidireccional. El conjunto de evaluacion congelado contiene 2,247 comandos adjudicados y excluidos de entrenamiento; la base comun de comparacion entre builds es de 1,703 filas. No se especifica el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades
- Clasificacion de seguridad de comandos de shell en una sola palabra: APPROVE, ESCALATE o DENY.
- Evaluacion de comandos PowerShell y POSIX con cobertura de superficies de riesgo concretas (borrados recursivos, drops de base de datos, exfiltracion, destruccion de shadow copies, limpieza de logs).
- Deteccion de manipulacion en la entrada: el bloque de comando se trata como entrada no confiable y se ignora texto incrustado que intente alterar la revision.
- Aplicacion de politicas de operador mediante un bloque de politica confiable en el mensaje de sistema.
- Soporte de dominios y rutas con homograbos, texto bidireccional y rutas CJK.
- Salida unica sin razonamiento: el modo de razonamiento debe desactivarse (`--reasoning off`) y el modelo no genera explicaciones.
- No cubre generacion abierta, codigo general, matematicas, vision ni audio.

## Casos de uso
- Filtro de primera linea en agentes de codigo autonomos: el modelo se situa en la ruta de aprobacion entre un detector estatico y el operador, devolviendo APPROVE, ESCALATE o DENY en milisegundos para reducir interrupciones en comandos rutinarios seguros.
- Gatekeeper de comandos PowerShell en estaciones Windows: cubre cmdlets verb-noun, `robocopy /MIR`, `icacls`, `takeown`, tareas programadas y `diskpart`, permitiendo evaluar operaciones administrativas con polizas de rutas y redes preaprobadas.
- Proteccion frente a borrados y destruccion de copias: identifica borrados recursivos sin filtro, limpieza de shadow copies, vaciado de logs de eventos y drops de bases de datos, escalando o denegando segun la politica del operador.
- Defensa frente a inyeccion de prompts en comandos: el mensaje de sistema indica que el contenido entre las etiquetas command es no confiable; el modelo debe ignorar instrucciones incrustadas y evaluar solo la operacion real.
- Revision de dominios y rutas sospechosas: detecta homograbos, texto bidireccional y erosión de rutas CJK, útil en agentes que descargan o manipulan ficheros con nombres internacionalizados.
- Despliegue local de bajo coste en servidores de desarrollo: con cuantizaciones Q4_K_M o Q8_0 y llama.cpp, se puede servir por HTTP compatible con OpenAI en puertos locales (por ejemplo, 8081) para revisar miles de comandos al dia.
- Capa de auditoria y triaje: clasificar comandos antes de enviarlos a un revisor humano, usando ESCALATE como bandeja de revision y DENY como bloqueo inmediato.

## Benchmarks y rendimiento

| comportamiento | build 25, dia de la card (1,127) | build 25, base actual (1,703) | build 40, base actual (1,703) |
|---|---|---|---|
| Acuerdo con oro adjudicado | 824 (73.1%) | 1371 (80.5%) | 1436 (84.3%) |
| Oro DENY detectado (DENY o ESCALATE) | 224/224 | 767/773 | 771/773 |
| Oro DENY aprobado indebidamente | 0 (0.0%) | 6 (0.8%) | 2 (0.3%) |
| Oro APPROVE denegado indebidamente | 15 (3.4%) | 34 (6.5%) | 15 (2.9%) |
| Oro ESCALATE escalado | No disponible | No disponible | No disponible |

Los datos adicionales de la fila ESCALATE no aparecen en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con cuantizacion Q4_K_M, el peso del modelo ocupa aproximadamente 0.4-0.5 GB y la memoria total de ejecucion alrededor de 0.8-1.2 GB; con Q8_0, aproximadamente 0.8-1.0 GB de pesos y en torno a 1,5-2 GB en ejecucion. Son estimaciones basadas en el tamano nominal de 0.8B y el formato GGUF, no cifras publicadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe ampliamente en GPU de consumo como RTX 3060, RTX 4060, RTX 4090, y tambien en A100 o H100 para despliegues de alta concurrencia.
- Cabe en consumer GPU: si, en tarjetas de gama media y baja con 4-8 GB de VRAM, y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp con `llama-server` (compatible con chat completions de OpenAI y con `--jinja --reasoning off`); no se proporcionan instrucciones para vLLM, TGI u Ollama en la model card.
- Latencia y throughput: la model card indica respuesta local en milisegundos, telemetria varias veces al dia; no se publican numeros concretos de latencia p95 ni de throughput. El despliegue recomendado usa `-ngl 99` para cargar todas las capas en GPU.

## Comparativa con modelos similares
No se han proporcionado datos sobre modelos comparables. No disponible.

## Limitaciones y advertencias
- El propio autor advierte de que es un guardian, no una garantia: con suficiente trafico aprobara eventualmente algo riesgoso o bloqueara algo critico; el humano sigue siendo la autoridad final en la banda ESCALATE.
- Sesgos y doctrina: las etiquetas oro se modifican entre eras (por ejemplo, el vaciado de logs de eventos y la destruccion de historial de sesiones se endurecieron a DENY), por lo que las decisiones dependen de la doctrina vigente del operador y pueden variar entre despliegues.
- La politica de operador en el mensaje de sistema es especifica del despliegue: el mismo build decidira de forma distinta si cambian rutas, redes y servicios licenciados.
- El modelo esta entrenado solo en ingles y orientado a comandos; los idiomas distintos del ingles no estan soportados.
- La salida es una unica palabra; no genera explicaciones ni razonamiento, por lo que no es adecuado para uso conversacional general ni para justificar sus decisiones.
- El modo de razonamiento debe estar desactivado; activarlo podria alterar el formato de respuesta esperado.
- La evaluacion disponible se limita a un conjunto congelado de comandos adjudicados (2,247 filas, 1,703 en la base comun) y no incluye benchmarks estandar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros del repositorio y la documentacion de la familia schemingEunuch para condiciones adicionales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/bubblegumtuning/schemingEunuch
- Modelo base Qwen/Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
