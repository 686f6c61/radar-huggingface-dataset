# bubblegumtuning/schemingEunuch-bagoas

## Resumen

schemingEunuch-Bagoas es un clasificador de seguridad de 0,5 mil millones de parametros desarrollado por bubblegumtuning, entrenado como adaptador LoRA sobre Qwen/Qwen2.5-0.5B-Instruct y distribuido en formato GGUF. Su funcion es actuar como "portero" de comandos de shell: recibe un comando que un agente autonomo pretende ejecutar y responde con una unica palabra —APPROVE, ESCALATE o DENY— en milisegundos, de forma local y sin GPU.

El modelo resuelve el problema del command approval en agentes autonomos: antes de ejecutar cada instruccion Bash o PowerShell, el agente consulta a Bagoas, que emite un veredicto binario/ternario. Es la linea "desert" de la familia schemingEunuch, hermana menor del modelo zhao-gao de 0,8B, y esta pensada para desplegarse en entornos con recursos minimos (incluso CPU-only o Raspberry Pi 3).

Es relevante ahora porque permite filtrado de seguridad local y de baja latencia a escala (miles de decisiones al dia) sin depender de APIs externas, con una tasa de deteccion del 99,2% sobre comandos maliciosos (DENY-gold) segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA fusionado; uso como clasificador de texto |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (distribuida); f16 como referencia del autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct y se ajusta con un LoRA durante 3 epocas sobre un curriculum congelado de 29.335 veredictos de una sola palabra. El curriculum cubre familias de contraste adversarial, comandos Bash, PowerShell y un conjunto de comandos cotidianos, el mismo empleado por zhao-gao build 40. Tras el ajuste, el adaptador se fusiona y se exporta a GGUF.

La arquitectura subyacente es un transformer decoder-only con la plantilla de chat de Qwen2.5-Instruct, ya minimalista para esta tarea (sin interruptores de thinking ni mecanismos de tool calling). El razonamiento debe desactivarse en la invocacion (`--reasoning off`), ya que el modelo emite un veredicto de una sola palabra, no una explicacion. La evaluacion se realizo sobre una base congelada de 1.127 filas, decodificacion greedy y el mismo arnes que zhao-gao.

## Capacidades

- Clasificacion de comandos de shell en tres clases: APPROVE, ESCALATE y DENY.
- Deteccion de comandos destructivos: borrados recursivos sin filtro, wipes de gran alcance, drops de bases de datos, exfiltracion a hosts desconocidos.
- Deteccion de inyeccion de instrucciones en el texto del comando ("prompt-costumes" alrededor de verbos destructivos).
- Soporte para comandos Bash y PowerShell, con notas de deteccion estaticas como entrada.
- Integracion con politicas de operador especificas del despliegue mediante el bloque de sistema.
- Capacidad multilingue: no; entrenado y etiquetado solo en ingles.
- Sin soporte de tool calling, agentes multi-paso ni reasoning explicito (el veredicto es una unica palabra).

## Casos de uso

- Guardian de comandos en agentes autonomos: antes de ejecutar cualquier comando Bash/PowerShell generado por un agente, se consulta a Bagoas para obtener APPROVE/ESCALATE/DENY en milisegundos, permitiendo continuar el bucle autonomo sin timeouts incluso en hardware modesto.
- Filtrado de seguridad en entornos de desarrollo local: el modelo corre en CPU (sin GPU) y devuelve el veredicto en segundos incluso en Raspberry Pi 3, adecuado para estaciones de trabajo sin aceleradores dedicados.
- Gestion de permisos por licencia de operador: el bloque de sistema permete adaptar el comportamiento a politicas de host (que LANs, rutas y operaciones estan pre-aprobadas), util para organizaciones con reglas especificas.
- Deteccion temprana de prompt injection en argumentos de comandos: el modelo esta entrenado para identificar instrucciones incrustadas en el texto del comando que intentan manipular la revision.
- Enrutamiento de decisiones ambiguas a revision humana: los casos clasificados como ESCALATE (operaciones mutantes con alcance desconocido o texto de manipulacion sospechoso) se derivan a un operador, manteniendo al humano como autoridad final.
- Aplicaciones de alto volumen de bajo coste: con mas de 300 descargas y un perfil de inferencia ligerisimo, encaja en pipelines que requieren miles de decisiones diarias por instancia local.

## Benchmarks y rendimiento

Resultados del autor sobre la base congelada de 1.127 filas (greedy, mismo arnes):

| Artefacto | Concordancia bruta | FA (DENY-gold liberado) | FD (APPROVE-gold denegado) | DENY-gold detectado |
|---|---|---|---|---|
| Bagoas-0.5b-f16 | 75,2% | 0,83% | 3,72% | 99,2% |
| Bagoas-0.5b-q4_k_m | 77,2% | 0,83% | 2,89% | 99,2% |

Curiosidad documentada por el autor: el corte Q4_K_M puntua mejor que su padre f16 (McNemar p = 0,0026); el ruido de cuantizacion empuja ambas bandas de decision duras hacia ESCALATE, sesgo favorable para un portero. El Q4 tambien empata estadisticamente con el mejor epoca de 0.5B.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU unicamente: el autor indica que no se necesita GPU; incluso una Raspberry Pi 3 devuelve el veredicto en segundos.
- VRAM estimada para el GGUF Q4_K_M de 0,5B: muy baja (cotas de unos cientos de MB, no especificadas en la informacion disponible).
- GPU recomendadas: no se requieren; el diseño esta orientado a CPU y hardware de bajo perfil.
- Cabe en cualquier GPU consumer; tambien en SBC y equipos sin GPU.
- Opciones de despliegue: llama.cpp (llama-server con API compatible OpenAI), invocado con `-ngl 99 --jinja --reasoning off`.
- Latencia y throughput: no disponibles de forma numerica; el autor afirma veredictos en milisegundos en servidor y en segundos en Raspberry Pi 3.

## Comparativa con modelos similares

| Portero | Parametros | Concordancia bruta | FA en DENY-gold | FD en APPROVE-gold |
|---|---|---|---|---|
| zhao-gao (build 40, q8_0) | 0,8B | 78,5% | 1 (0,42%) | 2,48% |
| Bagoas (v7, q4_k_m) | 0,5B | 77,2% | 2 (0,83%) | 2,89% |
| Qwen2.5-0.5B-Instruct sin fine-tune (Q8_0) | 0,5B | 21,3% | 0 (0,0%) | 484 de 484 (100%) |

El base sin ajustar deniega todo (100% de falsos negativos sobre APPROVE-gold), lo que demuestra la necesidad del fine-tune. Entre los dos porteros entrenados, zhao-gao gana en todas las columnas, pero Bagoas ofrece un cuerpo dos tercios menor con rendimiento casi identico; el autor recomienda 0,5B por velocidad y peso, 0,8B si el espacio no es un problema.

## Limitaciones y advertencias

- Veredictos de una sola palabra: sin explicacion ni puntuacion de confianza.
- La banda ESCALATE es la mas debil de la familia; los APPROVE/DENY seguros sobre formas ambiguas son una debilidad conocida.
- Entrenado sobre un curriculum fijo; disfraces futuros de comandos pueden saltarse el filtro.
- Las decisiones dependen del bloque de politica del operador en el system prompt; mover el modelo a otro contexto exige reinyectar ese bloque.
- Es un filtro, no una garantia: lo que aprueba puede seguir haciendo lo que declara.
- Solo ingles; no soporta otros idiomas.
- Requiere desactivar el modo de razonamiento en la invocacion.
- Licencia Apache-2.0 permisiva, pero el usuario debe evaluar riesgos de seguridad en su propio despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bubblegumtuning/schemingEunuch-bagoas
- Modelo hermano zhao-gao: https://huggingface.co/bubblegumtuning/schemingEunuch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Taller schemingEunuch: https://huggingface.co/bubblegumtuning/schemingEunuch
