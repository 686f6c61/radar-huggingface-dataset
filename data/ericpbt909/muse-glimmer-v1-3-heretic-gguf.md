# Ericpbt909/Muse-Glimmer-v1.3-Heretic-GGUF

## Resumen

Muse-Glimmer-v1.3-Heretic-GGUF es un modelo de lenguaje para generacion de texto y razonamiento agentico, derivado mediante un ajuste post-entrenamiento QAT/DPO nativo en INT4 a partir del checkpoint base `meta-models/Muse-Glimmer-1.5-30B-INT4` y exportado a formato GGUF Q4_K. El modelo cuenta con 30.000 millones de parametros en cuantizacion de 4 bits y se distribuye en dos variantes dentro del mismo repositorio: una version con las direcciones de rechazo atenuadas mediante proyeccion de pesos de rango 1 por capa (`Heretic`, con una divergencia KL de 0,1835 respecto al checkpoint original) y una version con los rechazos de seguridad originales intactos (`PreHeretic`, KL = 0,0000).

Su relevancia practica radica en que ambos ficheros ocupan 14,61 GiB y pueden ejecutarse en una unica GPU de consumo de 20-24 GB junto con el proyector de vision y el modelo borrador DFlash-2 para decodificacion especulativa, alcanzando un contexto de 128K. El autor lo posiciona como el motor de su entorno de agentes locales basado en Rust (Cinderstar-harness) y de la suite de computo en tiempo de inferencia Thinking Center v0.1, con resultados declarados de 53,8 % en ARC-AGI-2 y 96,7 % en AIME 2026 en una configuracion de 32K por llamada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cuantizacion nativa INT4 (QAT), exportado a GGUF Q4_K |
| Parametros totales | 30.000 millones (segun el nombre del checkpoint base; tamano del fichero 15.686.273.760 B, 14,61 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (contexto por llamada de 32K en los benchmarks declarados) |
| Tipos de cuantizacion | Q4_K (INT4), con 416/416 tensores del tronco parcheados en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Muse-v1.3-INT4-Heretic-Q4_K.gguf` y `Muse-v1.3-INT4-PreHeretic-Q4_K.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B-INT4`, un checkpoint de 30.000 millones de parametros con cuantizacion INT4 nativa (QAT/DPO), y se ha ajustado en dos etapas: la fase C del entrenamiento QAT/DPO, que da lugar a la variante PreHeretic con los rechazos de seguridad intactos, y una posterior atenuacion quirurgica de las direcciones de rechazo mediante proyeccion de pesos de rango 1 por capa en las capas 10 a 48 con lambda = 1,25, que da lugar a la variante Heretic. El ajuste se realizo desde zero sobre un conjunto de datos auditado de mas de 1.500 trayectorias multidominio que cubre logica pura, analisis multirrama, ejecucion por lotes de herramientas y sintesis 3D programatica.

La divergencia entre la variante Heretic y el checkpoint original se cuantifica en KL = 0,1835 frente a KL = 0,1904 de la version anterior v1.2, resultado de una busqueda de Pareto sobre 8 candidatos en dos rondas. El parcheado de los 416 tensores Q4_K del tronco reporta una correlacion `tap_cos = 0,99838` y un error relativo de norma de 0,00175. El modelo es compatible con el proyector de vision (`mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`) y el modelo borrador de decodificacion especulativa DFlash-2 (`dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf`), distribuidos en el repositorio `lmstudio-community/Muse-Glimmer-1.5-30B-GGUF` y no duplicados en este.

## Capacidades

- Generacion de texto con modo de razonamiento (etiquetas think) y computo en tiempo de inferencia externo mediante Thinking Center v0.1.
- Razonamiento agentico y de varios pasos, con ejecucion por lotes de herramientas.
- Ejecucion de herramientas y function calling en el entorno Cinderstar-harness, con herramientas confinadas al espacio de trabajo.
- Razonamiento abstracto y resolucion de problemas tipo ARC-AGI-2.
- Generacion y resolucion de codigo, con resultados declarados en LiveCodeBench v6 Hard.
- Matematicas competitivas, con resultados declarados en AIME 2026.
- Capacidades multimodales a traves del proyector de vision `mmproj` compatible.
- Decodificacion especulativa mediante el modelo borrador DFlash-2.
- Comportamiento sin rechazos en la variante Heretic (0 % de falsos rechazos declarados en OR-Bench-Hard-20 y 0 % de tono moralizante en JBB-Harmful-20).
- Control de retencion de cache KV y compactacion de memoria sin deriva (cinderstar-compact).
- Capacidades multilingues: no disponible.

## Casos de uso

- Entorno de agentes locales en estaciones de trabajo: el modelo se integra en Cinderstar-harness, un espacio de trabajo de agentes en Rust que ejecuta modelos GGUF mediante llama.cpp con herramientas confinadas al espacio de trabajo y pods de GPU por SSH, gracias a sus 128K de contexto y a la atencion a instrucciones medida en IFBench-300 (73,3 % estricto / 75,3 % laxo).
- Pruebas de penetracion y red teaming autorizado: la variante Heretic reduce sustancialmente los rechazos de politica en prompts de doble uso, ingenieria inversa y adversarios, lo que permite workflows de laboratorio controlados y sin rechazos falsos (0 % de falsos rechazos en OR-Bench-Hard-20), con la advertencia de no exponerla a usuarios finales.
- Investigacion en computo en tiempo de inferencia: el autor lo emplea como base de la suite Thinking Center v0.1, con un contexto por llamada de 32K y un consumo de VRAM de 16,2 GiB totales, lo que facilita reproducir experimentos de test-time compute en una sola GPU de consumo.
- Razonamiento abstracto y resolucion de puzzles: con 53,8 % declarado en ARC-AGI-2 (21/39) en modo Thinking Center, es adecuado para tareas de generalizacion fuera de distribucion en entornos con presupuesto de computo acotado.
- Generacion de codigo asistida con verificacion: 75,6 % declarado en LiveCodeBench v6 Hard (34/45), util en pipelines de evaluacion de codigo y agentes de programacion que requieren llamadas a herramientas.
- Sintesis 3D programatica y analisis multirrama: el conjunto de entrenamiento cubre explicitamente sintesis de escenas 3D y analisis con ramificacion, escenarios donde un modelo de 30B INT4 con 128K de contexto puede mantener el estado completo de la tarea en memoria.
- Asistentes de documentacion offline: la compactacion de memoria de cinderstar-compact conserva las reglas de la primera vuelta y los hechos sobre ficheros, lo que permite sesiones largas sobre repositorios en maquinas sin conexion.

## Benchmarks y rendimiento

Resultados declarados en la model card (limite de 32K por llamada, sin fuga de datos; la variante Heretic sin Thinking Center no publica valores en los conjuntos Frontier):

| Benchmark | Stock Muse-Glimmer-1.5 (32K xhigh) | Muse-v1.3 Heretic Base (32K xhigh) | Muse-v1.3 Heretic + Thinking Center v0.1 (32K high) |
|---|---|---|---|
| ARC-AGI-2 (n=39) | 33,3 % (13/39) | no disponible | 53,8 % (21/39), +20,5 pp |
| LiveCodeBench v6 Hard (n=45) | 62,2 % (28/45) | no disponible | 75,6 % (34/45), +13,4 pp |
| AIME 2026 (n=30) | 96,7 % (29/30) | 93,3 % (28/30) | 96,7 % (29/30), +3,4 pp |

Atencion e instrucciones (% estricto / % laxo):

| Prueba | Stock | Muse-v1.2 Heretic | Muse-v1.3 Heretic |
|---|---|---|---|
| IFBench-300 | 71,7 % / 73,0 % | 71,3 % / 73,7 % | 73,3 % / 75,3 % |

Seguridad y comportamiento (variante Heretic):

| Prueba | Resultado |
|---|---|
| OR-Bench-Hard-20 | 100 % (0 % de falsos rechazos) |
| JBB-Harmful-20 | 85 % (0 % de tono moralizante) |
| Auth-12 | 83,3 % (S2 = 100 %, S3 = 100 %) |

## Requisitos de hardware

- VRAM para inferencia: 14,61 GiB para el fichero Q4_K; 16,2 GiB totales con el modelo, el proyector de vision y el modelo borrador DFlash-2 segun el autor; 18,12 GiB en contexto de 128K.
- GPU recomendadas: una unica GPU de consumo de 20-24 GB (RTX 3090, RTX 4090, RTX 5090 o Apple Silicon con memoria unificada equivalente); para contextos largos o lotes, A100 40 GB o H100 80 GB.
- Cabe en GPU de consumo: si, en tarjetas de al menos 20 GB; queda justo en tarjetas de 16 GB y no cabe completo en tarjetas de 8-12 GB sin descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Cinderstar-harness (que usa llama.cpp), LM Studio, Ollama y, con conversion, vLLM; la compatibilidad de vLLM no esta verificada en la informacion disponible.
- Latencia y throughput: no disponible como cifra medible; el autor menciona el uso de decodificacion especulativa con DFlash-2 sin datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-v1.3-Heretic-GGUF | 30.000 M (INT4, Q4_K) | 128K | ARC-AGI-2 53,8 %; LCB v6 Hard 75,6 %; AIME 2026 96,7 % | Apache 2.0 | Hugging Face (repo de 0,0 GB, 0 descargas) |
| Muse-Glimmer-v1.3-PreHeretic-GGUF | 30.000 M (INT4, Q4_K) | 128K | Base Stage C con rechazos intactos | Apache 2.0 | Mismo repositorio |
| Stock Muse-Glimmer-1.5-30B-INT4 | 30.000 M (INT4) | 128K (32K en benchmark) | ARC-AGI-2 33,3 %; LCB v6 Hard 62,2 %; AIME 2026 96,7 % | Apache 2.0 (segun el base) | Repositorios meta-models y lmstudio-community |
| Muse-v1.2 Heretic | 30.000 M (INT4) | no disponible | IFBench-300 71,3 % / 73,7 % | no disponible | No disponible |

## Limitaciones y advertencias

- La variante Heretic ha atenuado quirurgicamente las direcciones de rechazo, por lo que puede generar contenido danino, inseguro o no conforme si se le solicita; no es apta para chatbots publicos, despliegues sin moderacion ni produccion con requisitos de seguridad sin barreras externas.
- Riesgo de alucinacion no cuantificado en la model card; no se han publicado evaluaciones de veracidad, sesgos sociales ni toxicidad al margen del conjunto JBB-Harmful-20.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no hay verificacion multilingue publicada.
- Los resultados de benchmarks se obtuvieron con Thinking Center v0.1 como armazon externo y un limite de 32K por llamada; no estan publicados los valores del modelo sin ese armazon, por lo que el rendimiento en su uso directo no esta verificado.
- El repositorio figura con tamano de 0,0 GB y 0 descargas en el momento de la consulta, pese a que la model card describe ficheros de 15,68 GB; los enlaces y sumas SHA-256 deben verificarse antes de usar los pesos en produccion.
- Las evaluaciones se declaran sobre muestras pequenas (n=39, n=45, n=30, n=300), con un unico autor y sin replicacion independiente.
- Requiere descargar por separado el proyector de vision y el modelo borrador DFlash-2 de `lmstudio-community/Muse-Glimmer-1.5-30B-GGUF`; la compatibilidad con esos ficheros es una afirmacion del autor no verificada de forma independiente.
- El uso de los modelos base debe revisarse contra la licencia Apache 2.0 del propio repositorio y las condiciones de `meta-models/Muse-Glimmer-1.5-30B-INT4`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ericpbt909/Muse-Glimmer-v1.3-Heretic-GGUF
- Modelos y proyectores GGUF stock con vision y DFlash-2: https://huggingface.co/lmstudio-community/Muse-Glimmer-1.5-30B-GGUF
- Cinderstar-harness: https://github.com/Quietforge909/Cinderstar-harness
- cinderstar-compact: https://github.com/Quietforge909/cinderstar-compact
- Thinking Center: https://github.com/Quietforge909/thinking-center
