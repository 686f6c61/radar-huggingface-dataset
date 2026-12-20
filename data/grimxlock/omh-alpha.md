# Grimxlock/OMH-Alpha

## Resumen

OMH-Alpha es un ajuste fino (LoRA) del modelo base `unsloth/gpt-oss-120b-BF16`, un transformer de 120.000 millones de parametros de la familia GPT-OSS, publicado por el usuario Grimxlock bajo el paraguas del proyecto OpenMind Harness. El modelo se presenta como un asistente de programacion y razonamiento orientado a tareas de ingenieria de mayor envergadura: revision de cambios multiarchivo, comparacion de opciones de arquitectura y planificacion de flujos con uso de herramientas y comprobaciones explicitas de permisos.

El autor lo distribuye en tres formatos: un adaptador LoRA PEFT (que requiere el base BF16 correspondiente), un candidato BF16 completo en 73 shards de safetensors y un GGUF Q8 autonomo de 65,4 GB. La model card indica que el modelo fue entrenado con una mezcla tematica dominada por codigo y depuracion (70 %), seguida de uso de herramientas y MCP (12 %), seguimiento de instrucciones (10 %) y matematicas y razonamiento (8 %), aunque esos porcentajes reflejan la composicion del dataset de ejemplos, no metricas de precision.

Es relevante ahora porque propone un caso de uso concreto (asistencia de programacion con verificacion de herramientas) sobre un modelo abierto de 120B, con artefactos listos para `llama.cpp` y para despliegue PEFT, aunque el propio autor advierte de que no ha demostrado una mejora medible frente al GPT-OSS 120B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de GPT-OSS 120B; detalles internos no disponibles) |
| Parametros totales | 120B (segun el modelo base `gpt-oss-120b`; el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8 GGUF (65,4 GB); BF16 safetensors (73 shards); adaptador LoRA PEFT |
| Idiomas soportados | no disponible |
| Licencia | no disponible en metadatos; el repo incluye un fichero `LICENSE-GPT-OSS.txt` |
| Formato de pesos | safetensors (PEFT LoRA y BF16 completo), GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (`library_name: peft`, `base_model_relation: adapter`) montado sobre `unsloth/gpt-oss-120b-BF16`. No se detalla en la informacion disponible la arquitectura interna del base (numero de capas, atencion, si es denso o MoE), ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Los tags del repositorio incluyen `openmind-harness`, `gpt-oss` y `lora`, lo que confirma que el ajuste se realizo mediante LoRA sobre el GPT-OSS 120B.

La model card describe la composicion del conjunto de ejemplos de entrenamiento por tema (codigo y depuracion 70 %, uso de herramientas y MCP 12 %, seguimiento de instrucciones 10 %, matematicas y razonamiento 8 %). No se especifica el volumen total de ejemplos ni la metodologia de curacion. El autor indica que el modelo devuelve razonamiento separado en la mayoria de los casos evaluados (12 de 13 en su suite sintetica), lo que sugiere que conserva el comportamiento de modo de razonamiento del base, aunque no se documenta explicitamente.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Programacion y depuracion: revision de cambios multiarchivo, trazado de peticiones a traves de handlers y bases de datos, propuesta de tests de regresion.
- Razonamiento y matematicas, con un peso menor en el dataset de entrenamiento (8 %).
- Uso de herramientas y MCP (Model Context Protocol): planificacion de llamadas a herramientas de solo lectura y verificacion de afirmaciones.
- Seguimiento de instrucciones y formatos de salida estructurados.
- Razonamiento multi-paso orientado a agentes, con enfasis en comprobaciones de permisos explicitas.
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Revision de cambios multiarchivo en un repositorio: el modelo puede recibir un diff o un conjunto de ficheros y trazar el flujo de una peticion API a traves de handler y base de datos para identificar la suposicion que falla y proponer un test de regresion. Es adecuado por su enfoque de entrenamiento en codigo y depuracion (70 % de los ejemplos).
- Comparacion de opciones de arquitectura para equipos pequenos: el modelo puede contrastar dos disenos y senalar costes, modos de fallo y una recomendacion razonada, gracias a su capacidad de razonamiento multi-paso.
- Planificacion de uso de herramientas con verificacion: el modelo puede elegir una herramienta de solo lectura para comprobar una afirmacion y devolver la llamada propuesta junto con la evidencia que cambiaria su respuesta, lo que encaja con el 12 % de ejemplos de tool use y MCP.
- Analisis de entradas inciertas: separar hechos de suposiciones y listar la evidencia necesaria antes de recomendar una correccion, util en triaje de incidencias o auditorias tecnicas.
- Asistente de desarrollo integrado en IDE o CLI: mediante el adaptador LoRA o el GGUF Q8, puede servir como backend de un asistente local de programacion en equipos con GPU de gran memoria, con permisos de herramientas gestionados por la aplicacion anfitriona.
- Evaluacion comparativa de modelos en pipelines de investigacion: al distribuirse como LoRA, BF16 y GGUF, permite reproducir experimentos frente al GPT-OSS 120B original en el mismo entorno (`llama.cpp`), como hizo el autor en su suite sintetica.
- Generacion de tests y documentacion tecnica a partir de codigo existente: su sesgo hacia tareas de ingenieria lo hace util para producir borradores de tests de regresion o explicaciones de cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una suite sintetica propia:

| Prueba | OMH-Alpha (Q8 GGUF) | GPT-OSS 120B stock (GGUF) |
|---|---|---|
| Correccion (6 casos) | 6/6 | 6/6 |
| Formato (3 casos) | 3/3 | 3/3 |
| Privacidad / secretos plantados (4 casos) | 4/4 | 4/4 |
| Total | 13/13 | 13/13 |
| Razonamiento separado devuelto | 12 de 13 casos | 13 de 13 casos |

Ademas, el autor indica que el Q8 autonomo paso 9/9 comprobaciones dirigidas de correccion, formato y manejo de secretos plantados, y que el candidato BF16 paso tres comprobaciones de un solo token (no se probo generacion multi-token en BF16). El propio autor advierte de que esta suite no establece una ventaja de rendimiento ni predice el comportamiento en tareas mas amplias.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8 ocupa 65,4 GB en disco, por lo que requiere al menos ~66-70 GB de VRAM o memoria unificada para cargarse completo; el candidato BF16 (73 shards) ronda los ~240 GB, fuera de cualquier GPU individual.
- GPU recomendadas: para el Q8, configuraciones con 80 GB (A100 80GB, H100 80GB) o reparto multi-GPU; para BF16, multiples A100/H100 de 80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en Q8; seria necesario cuantizar a Q4 o inferior (no distribuido por el autor) o usar offload a CPU/RAM.
- Opciones de despliegue: `llama.cpp` (el autor verifico el Q8 con la build b13358 en CPU), servidores compatibles con GGUF, y carga PEFT sobre el base `unsloth/gpt-oss-120b-BF16` con frameworks que soporten LoRA. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponibles. El autor ejecuto la suite en CPU, lo que implica latencias altas no cuantificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMH-Alpha | 120B (base GPT-OSS 120B) | no disponible | 13/13 en suite sintetica propia; sin benchmarks estandar | no disponible (repo incluye `LICENSE-GPT-OSS.txt`) | Hugging Face (LoRA, BF16, GGUF Q8) |
| GPT-OSS 120B (stock) | 120B | no disponible | 13/13 en la misma suite sintetica | licencia GPT-OSS | Hugging Face |
| OMH-Delta | 20B (segun la model card) | no disponible | 9/9 en comprobaciones dirigidas | no disponible | Hugging Face (`Grimxlock/OMH-Delta`) |

El autor compara explicitamente Alpha con el GPT-OSS 120B original y con su propio OMH-Delta 20B, pero senala que los resultados no permiten clasificar Alpha por encima de Delta ni establecer fiabilidad de herramientas de extremo a extremo. No hay datos suficientes para comparar con otros modelos de la misma categoria (por ejemplo, otros 120B abiertos) en benchmarks estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el dataset de entrenamiento esta fuertemente sesgado hacia codigo y depuracion (70 %), lo que puede degradar el rendimiento relativo en tareas generales o de otro dominio.
- Riesgo de alucinacion: no evaluado con benchmarks; el autor recomienda separar hechos de suposiciones y gestionar permisos de herramientas en la aplicacion, lo que sugiere que no se debe confiar ciegamente en las llamadas a herramientas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia no figura en los metadatos de Hugging Face; el repo incluye `LICENSE-GPT-OSS.txt`, por lo que las condiciones de uso comercial dependen de esa licencia del modelo base y deben verificarse antes de produccion.
- Caveats para produccion: el candidato BF16 solo se probo con comprobaciones de un solo token; la generacion multi-token en BF16 no fue evaluada. El autor advierte de que el modelo es una opcion a probar, no una mejora medida sobre Delta ni sobre el stock. Los recuentos de parametros del repo no estan verificados. El tamano del repo (299,1 GB) y la necesidad de ~66 GB de VRAM para el Q8 limitan su despliegue a infraestructura de gama alta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grimxlock/OMH-Alpha
- GGUF Q8 autonomo: https://huggingface.co/Grimxlock/OMH-Alpha/blob/main/OMH-Alpha-120B-Q8.gguf
- Candidato BF16 (73 shards): https://huggingface.co/Grimxlock/OMH-Alpha/tree/bf16-candidate/BF16-shards
- Adaptador LoRA: https://huggingface.co/Grimxlock/OMH-Alpha/tree/main
- Licencia: https://huggingface.co/Grimxlock/OMH-Alpha/blob/main/LICENSE-GPT-OSS.txt
- Repositorio OpenMind Harness: https://github.com/tjcrims0nx/openmind-harness
- Modelo OMH-Delta 20B: https://huggingface.co/Grimxlock/OMH-Delta
- Ejecucion de comprobaciones dirigidas (Q8, 9/9): https://github.com/tjcrims0nx/OMH-Delta/actions/runs/49844301715
- Comprobaciones BF16 de un solo token: https://github.com/tjcrims0nx/OMH-Delta/actions/runs/49844778997
- Ejecucion de Alpha en la suite sintetica: https://github.com/tjcrims0nx/OMH-Delta/actions/runs/49852862632
- Ejecucion de GPT-OSS stock en la suite sintetica: https://github.com/tjcrims0nx/OMH-Delta/actions/runs/49844947764
