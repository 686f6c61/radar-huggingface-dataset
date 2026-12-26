# jstarks/LeafWSP

## Resumen

LoopedLeaf v11.0 (repositorio `jstarks/LeafWSP`) es un artefacto de pesos diminuto publicado por el usuario jstarks que se presenta como un "coprocesador Tier-0" de transformer *looped* programado en espacio de pesos (Looped Weight-Space Programmed) y con entrenamiento nulo: sus pesos se generan de forma analitica, sin descenso de gradiente. El modelo invoca como inspiración el trabajo LoopedWSP de MBZUAI-Oryx y se comercializa conceptualmente como una capa determinista situada delante de API de LLM frontera para resolver operaciones acotadas (reparación de JSON, validación de esquemas, coincidencia de grafos, aritmética de planificación, etc.) antes de gastar tokens de un modelo grande.

El paquete ocupa 50,66 KB en disco con `d_model=141` y 16.274 pesos no nulos (el README indica 97,66 % de dispersión), lo que lo sitúa en una categoría muy alejada de un LLM convencional: no es un generador de lenguaje general, sino una colección de circuitos analíticos multiplexados que el autor cifra en 195 operaciones agrupadas en 9 "circuitos neuronales analíticos". Según la model card, incluye además un proxy MCP transparente compatible con la API de OpenAI, servidor HTTP `/mcp`, estado persistente en SQLite, SDK en JavaScript/TypeScript, una extensión de navegador MV3, un motor en C99/WASM y un "auto-distiller" de trazas.

Su relevancia práctica es acotada y debe leerse con cautela: el repositorio tiene 375 descargas y 1 like, los metadatos del Hub informan de 694,159 parámetros de pesos completos, y todas las cifras de rendimiento provienen exclusivamente de la model card del autor, sin benchmarks independientes ni comparaciones con líneas base verificables. Es util como pieza de infraestructura determinista para saneamiento de datos estructurados, no como sustituto de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped con programacion en espacio de pesos (LoopedWSP), multiplexado por familias de circuitos; autores citan `d_model=141` |
| Parametros totales | 694.159 segun metadatos del Hub; el README declara 16.274 pesos no nulos (97,66 % dispersos) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible (la model card describe perfiles de trabajo con 2K, 8K y 16K tokens de contexto, pero no una ventana de contexto del modelo) |
| Tipos de cuantizacion | No disponible (pesos en `.npz` dispersos; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors como libreria declarada en el Hub; el README menciona un `.npz` de 50,66 KB; tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

La model card describe un transformer *looped* (el mismo bloque de atencion aplicado de forma iterativa) cuyos pesos se programan analiticamente en lugar de aprenderse, tomando como referencia el trabajo LoopedWSP de MBZUAI-Oryx. La idea declarada es la "multiplexacion por familias de circuitos": un unico espacio de pesos de dimension `d_model=141` aloja 9 circuitos analiticos que cubren, entre otros, `SORT_NET`, `BELLMAN_FLOW`, `KALMAN_EWMA`, `CONV_FFT`, `UNION_FIND` y `ASSIGN_MATCH`, mas 39 operaciones de dominio vertical (seguridad, legal, finanzas personales, robotica/IoT, comercio electronico, bioquimica, cloud y multimodal). No hay datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO: el autor afirma explicitamente que el entrenamiento por gradiente es cero.

Los componentes tecnicos adicionales que menciona el README son: un proxy MCP transparente (`leaf_mcp_proxy.py`) con endpoint HTTP `/mcp` y estado persistente SQLite (`--db`), degradacion adaptativa de presupuesto en tres niveles (`--tier-map`), coercion de esquemas en llamadas a herramientas sobre SSE, un playground interactivo en `/v1/leaf/playground`, SDK JavaScript/TypeScript con 12 codecs, extension Chrome/Edge MV3, motor C99/WASM de cabecera unica (`c/leaf_wsp.h`, 20,45 KB, 0,172 ms declarados), un auto-distiller de trazas (`leaf_distill.py`), un hook de pre-commit de git y un visualizador de circuitos para Hugging Face Spaces. Toda esta informacion procede unicamente del autor y no se ha podido verificar de forma independiente.

## Capacidades

- Validacion determinista y reparacion automatica de JSON truncado en llamadas a herramientas (el autor reporta 100/100 reparaciones sin reintentos de API en el perfil D).
- Ejecucion de circuitos analiticos de proposito general: ordenacion (`SORT_NET`), flujo de Bellman, filtros Kalman/EWMA, convolucion por FFT, union-find y emparejamiento por asignacion.
- Proxy compatible con la API de OpenAI que intercepta peticiones y desvia operaciones resolubles a Tier-0 antes de llamar a un modelo frontera.
- Soporte del protocolo MCP (Model Context Protocol) sobre HTTP mediante `Streamable-HTTP /mcp`.
- Estado persistente en SQLite entre llamadas, con degradacion de presupuesto en tres niveles.
- Coercion de esquemas en tool calling sobre flujos SSE, orientada a evitar reintentos por respuestas malformadas.
- SDK multiplataforma: JavaScript/TypeScript para navegador, extension MV3 para Chrome/Edge, motor C99/WASM y modulo Python con NumPy.
- Auto-destilacion de trazas para convertir ejecuciones registradas en circuitos reutilizables.
- Capacidad generativa de lenguaje natural, razonamiento abierto, vision o audio: no disponibles en la documentacion.

## Casos de uso

- Saneamiento de respuestas de tool calling: colocado como proxy delante de una API compatible con OpenAI, el componente intercepta JSON truncado o con esquemas rotos y lo repara localmente, reduciendo los reintentos contra el modelo de pago. El perfil D de la model card reporta 100 reparaciones sobre 100 sin reintentos.
- Restriccion de gasto en agentes: admite reglas de guardarrail y bloqueo de bucles en el proxy (perfil K, con un 100 % de bloqueos declarados), lo que permite cortar ejecuciones descontroladas antes de que consuman presupuesto.
- Pasarela de API estructurada: con un contexto de trabajo de 2K tokens, el autor reporta una extension de cuota efectiva de 217 veces y un 100 % de carga esquivada en el perfil C; resulta adecuado para endpoints donde la mayoria de peticiones son transformaciones deterministas.
- Compactacion de contexto en sesiones largas de agentes de programacion: el perfil I describe compactacion progresiva en 30 turnos con un 43,53 % de reduccion de tokens de entrada y una ventana efectiva 1,77 veces mayor.
- Triaje de fallos de pytest y depuracion en Python: el perfil M reporta un 85,66 % de tokens de traza y fallos esquivados, con 11,664 ms de latencia media; encaja en un hook de pre-commit o en un paso de CI.
- Optimizacion de cache de prompts en IDE agentico: el perfil J declara un 85,46 % de tokens efectivos y alineacion de cache del 100 %, lo que puede reducir el coste de prompts repetidos.
- Automatizacion de navegador y DOM: el perfil G reporta un 71,43 % de operaciones de DOM resueltas sin salir del Tier-0, con 2,799 ms de media, util en extensiones de navegador con presupuesto de tokens ajustado.
- Limpieza y poda de JSON en pipelines de datos: el perfil U reporta un 48,58 % de tokens JSON evitados en flujos de DevOps, SQL y PR, aplicable a normalizacion de registros antes de enviarlos a un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card presenta unicamente tablas de "perfiles" internos con porcentajes de ahorro de tokens, extension de cuota RPD y latencias medias calculadas por el propio autor (por ejemplo, 0,172 ms para el motor C99/WASM y latencias por perfil entre 1,488 ms y 24,001 ms), sin conjuntos de evaluacion publicos, sin metodologia reproducible y sin comparacion con modelos o herramientas alternativas.

## Requisitos de hardware

- VRAM estimada: no disponible. El artefacto de pesos ocupa 50,66 KB en `.npz` (0,1 GB de repositorio), por lo que cabe en CPU y en cualquier GPU; no se documentan requisitos de memoria.
- GPU recomendadas: no disponible; no hay dependencia declarada de CUDA salvo la etiqueta `cuda-graph` del repositorio.
- GPU de consumo: el modelo cabe en CPU sin GPU; la ejecucion en GPU no esta documentada.
- Opciones de despliegue: segun el autor, proxy MCP en Python (`leaf_mcp_proxy.py`), servidor HTTP `/mcp`, motor C99/WASM (`c/leaf_wsp.h`), SDK JavaScript/TypeScript, extension MV3 para Chrome/Edge y visualizador en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor declara 0,172 ms para el motor C99/WASM y latencias medias por perfil entre 1,488 ms (perfil H) y 24,001 ms (perfil R); no hay mediciones independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopedLeaf v11.0 (`jstarks/LeafWSP`) | 694.159 en el Hub / 16.274 no nulos segun el autor | No disponible | Transformer looped con pesos programados analiticamente; coprocesador determinista | MIT | Hugging Face, 375 descargas, 1 like |
| LoopedWSP (MBZUAI-Oryx) | No disponible en la informacion | No disponible | Linea de investigacion citada como inspiracion | No disponible | Pagina del proyecto enlazada por el autor |
| Modelos generativos de 0,5B-1B (p. ej. familia Qwen o Llama) | 500M-1.000M | 4K-32K | LLM densos entrenados por gradiente | Variable | Amplia |
| Herramientas deterministas de saneamiento JSON | No aplica | No aplica | Software sin pesos neuronales | Variable | Amplia |

La comparativa con LLM generativos no es homogenea: LoopedLeaf no compite en generacion de lenguaje sino en interceptacion determinista. Frente a bibliotecas de saneamiento JSON convencionales, su ventaja declarada es la integracion como proxy compatible con OpenAI y MCP; su desventaja es la ausencia de evaluaciones independientes.

## Limitaciones y advertencias

- Todas las metricas de rendimiento proceden exclusivamente de la model card del autor; no hay benchmarks publicos, artefactos de evaluacion ni replicaciones independientes.
- El repositorio tiene 375 descargas y 1 like, lo que indica una adopcion muy baja y poca validacion por parte de la comunidad.
- Existe una discrepancia no resuelta entre los metadatos del Hub (694.159 parametros de pesos completos) y la afirmacion del README (16.274 pesos no nulos en un `.npz` de 50,66 KB); conviene verificar el contenido real del repositorio antes de integrarlo.
- El modelo no es un generador de lenguaje: no debe esperarse capacidad de razonamiento abierto, traduccion, resumen ni conversacion general. La ausencia de datos de idiomas soportados refuerza esta limitacion.
- El caracter "zero-training" implica que los circuitos solo cubren las 195 operaciones enumeradas por el autor; fuera de ese conjunto no hay garantia de comportamiento correcto.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de robustez frente a entradas adversariales.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero al no haber auditoria independiente del codigo del proxy y de los circuitos, el riesgo de seguridad recae en quien lo despliegue.
- El despliegue como proxy intermedio implica manejar trafico de API y estado en SQLite; no se documentan garantias de concurrencia, aislamiento ni cifrado del estado persistente.
- Las latencias declaradas (0,172 ms a 24 ms) corresponden a entornos de prueba no descritos; no deben extrapolarse a produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jstarks/LeafWSP
- Proyecto LoopedWSP de MBZUAI-Oryx citado como inspiracion: https://mbzuai-oryx.github.io/LoopedWSP/
- No se han encontrado otros enlaces (paper, blog, demo o repositorio de codigo) en la informacion disponible.
