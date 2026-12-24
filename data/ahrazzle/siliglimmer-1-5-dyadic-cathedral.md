# ahrazzle/SiliGlimmer-1.5-Dyadic-Cathedral

## Resumen

SiliGlimmer-1.5-Dyadic-Cathedral es un derivado cuantizado en precision mixta del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), publicado por el usuario ahrazzle bajo el identificador `ahrazzle/SiliGlimmer-1.5-Dyadic-Cathedral`. Se trata de un artefacto de investigacion archivado, no de una release pensada para uso en produccion: su proposito es preservar la reproducibilidad de un esquema de cuantizacion experimental denominado Dyadic-Cathedral-v1, con grupos de 64 parametros y gauges diadicos mas retroalimentacion de Schur en determinadas proyecciones de lenguaje.

El checkpoint cuenta con 29.776.626.688 parametros y ocupa 16,76 GB en disco (17 shards safetensors), con una tasa media de 4,492 bits por parametro incluyendo metadatos de empaquetado. La distribucion de precision asigna 4 bits a la mayoria de los pesos, 5 bits a proyecciones seleccionadas de lenguaje (capas 0, 1, 2, 50 y 51) y a matrices de atencion y MLP de la torre de vision, y BF16 a normas y otros tensores de vision.

Su relevancia actual es metodologica: el cargador personalizado que acompana al checkpoint expande los pesos empaquetados a BF16 antes de la inferencia, de modo que la descarga de 16,76 GB se convierte en un runtime de 80,37 GB que no cabe en ninguna GPU de consumo. El autor lo mantiene como referencia reproducible y anuncia builds GGUF y MLX del mismo modelo base preparados por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto y vision); detalles internos de la arquitectura base no disponibles |
| Parametros totales | 29.776.626.688 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta: 4 bits (25.273.630.720 parametros), 5 bits (4.250.664.960 parametros), BF16/16 bits (252.331.008 parametros); formato Dyadic-Cathedral-v1 con tamano de grupo 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (17 shards, 16.722.437.408 bytes con sobrecarga de ficheros; 4,492768797 bits por parametro) |
| Tasa efectiva de empaquetado | 4,492676831 bits por parametro incluyendo metadatos (payload de 16.722.095.104 bytes) |
| Integridad | Digests SHA-256 por shard en `SHA256SUMS` y `cathedral_manifest.json` |
| Libreria | `custom` (cargador propio que expande a BF16) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Muse Glimmer 1.5 30B BF16 de Meta Superintelligence Labs, orientado a la tarea `image-text-to-text` (entrada de imagen y texto, salida de texto). El esquema Dyadic-Cathedral-v1 emplea gauges diadicos y retroalimentacion de Schur en proyecciones de lenguaje seleccionadas, combinados con asignacion de precision por capas y por tipo de tensor: capas 0, 1, 2, 50 y 51 mas atencion y MLP de la torre de vision en 5 bits, y normas y otros tensores de vision en BF16. Los gauges registrados son distintos de cero en 241.382 de 2.635.776 canales, repartidos en 246 de 312 proyecciones y en las 52 capas.

No se proporciona informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, composicion de datos ni fases de RLHF o DPO. El trabajo experimental del checkpoint se centra en la reconstruccion de activaciones: sobre un conjunto de 312 proyecciones de lenguaje evaluado con paneles separados de WikiText-2 (16.384 tokens cada uno, sin solape de ventanas de 32 tokens), el brazo diadico obtiene un error total de 5365,22038669046 frente a 6996,562108202372 de PC, 6872,633414402138 de SQ y 6419,394064188469 de SQ con busqueda, con 312/312 victorias en cada comparacion y reducciones del 23,32 %, 21,93 % y 16,42 % respectivamente. La recarga en frio reproduce las huellas de los parametros reconstruidos (`reload_exact: true`) con una KL media BF16-a-cuantizado de 0,05376765214290248 nats por token en el panel de texto retenido de 16.384 tokens, evaluado en secuencias de 512 tokens.

## Capacidades

- Generacion de texto conversacional en modo multimodal imagen-texto a texto, segun el `pipeline_tag` declarado.
- Comprension de imagenes y OCR elemental: la prueba de humo emparejada reporta 11/12 respuestas exactas tanto en BF16 como en cuantizado, con 12/12 respuestas parseadas identicas entre ambos.
- Razonamiento y codigo: no disponible; no hay evidencia en la informacion proporcionada sobre evaluaciones de estas capacidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de razonamiento, vision avanzada, audio): solo se confirma el procesamiento de imagen y texto; el resto no disponible.

## Casos de uso

- Reproducibilidad de investigacion en cuantizacion: usar el checkpoint y su cargador como referencia para replicar las mediciones de error de reconstruccion de activaciones y de KL frente al modelo base BF16, ya que se incluyen manifiestos SHA-256 y `cathedral_manifest.json` para verificar la integridad de cada shard.
- Estudio de esquemas diadicos con retroalimentacion de Schur: comparar las 312 proyecciones de lenguaje del brazo diadico con las alternativas PC, SQ y SQ con busqueda usando los paneles de WikiText-2 documentados, que son reproducibles por construccion.
- Evaluacion de asignacion de precision por capas: analizar el impacto de mantener capas 0, 1, 2, 50 y 51 y la torre de vision en 5 bits frente al resto en 4 bits, con mediciones de KL por token y de memoria reservada.
- Auditoria de requisitos de memoria: el checkpoint sirve para demostrar que un modelo de 29.776.626.688 parametros con un runtime BF16 de 80,37 GB excede las GPU de consumo, lo que convierte al artefacto en una referencia para dimensionar infraestructura de servidores H200 o similares.
- Pruebas de OCR sobre documentos: la prueba de humo con 12 casos (codigos como `MG15-7429`, `135802` o `43-907`) puede reutilizarse como fixture de regresion para comprobar que un cambio en el cargador o en la cuantizacion no degrada la lectura de cadenas alfanumericas.
- Telemetria energetica de referencia: los datos provisionales de H200 (446,076 W de media, 18,464 J por token retenido, 84,033 Wh por ejecucion) sirven como punto de partida para disenar una repeticion controlada de mediciones de eficiencia, aunque el propio autor los marca como no controlados.
- Base para builds alternativos: el autor indica que existen builds GGUF y MLX del mismo modelo base preparados por separado, por lo que este checkpoint no debe usarse directamente como sustituto, sino como referencia cruzada de precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos son de reconstruccion de activaciones, divergencia KL y una prueba de humo de OCR.

Reconstruccion de activaciones en 312 proyecciones de lenguaje (WikiText-2, panel retenido de 16.384 tokens):

| Brazo | Error total | Error medio | Victorias | Reduccion de total | Peor ratio |
|---|---:|---:|---:|---:|---:|
| Dyadic | 5365,22038669046 | 17,19621918811045 | — | — | — |
| PC | 6996,562108202372 | 22,42487855193068 | 312/312 | 23,31633303 % | 0,941682409819184 |
| SQ | 6872,633414402138 | 22,027671200006854 | 312/312 | 21,93355788 % | 0,9913876354108303 |
| Searched SQ | 6419,394064188469 | 20,574980974963044 | 312/312 | 16,42170066 % | 0,9906683974707927 |

Otras metricas registradas:

| Metrica | Valor |
|---|---|
| KL media BF16 a cuantizado | 0,05376765214290248 nats/token |
| Panel de evaluacion | 16.384 tokens de texto retenido, secuencias de 512 tokens |
| Recarga exacta | `reload_exact: true` |
| Memoria CUDA pico reservada (PyTorch) | 80.366.088.704 bytes |
| Prueba de humo OCR (BF16) | 11/12 exactas |
| Prueba de humo OCR (cuantizado) | 11/12 exactas |
| Respuestas pareadas identicas | 12/12 |
| Telemetria energetica H200 (no controlada) | 446,076 W medios; 18,464 J por token retenido; 84,033 Wh por ejecucion; 68 °C pico |

## Requisitos de hardware

- VRAM estimada en runtime: al menos 80.366.088.704 bytes, unos 74,8 GiB, medido en PyTorch durante la ejecucion documentada; el autor recomienda reservar 60 GB solo para parametros mas memoria de runtime y activaciones.
- Disco: 16,76 GB para el repositorio de 17 shards safetensors; el cargador expande los pesos a BF16 en memoria, no en disco.
- GPU recomendadas: una NVIDIA H200 fue la unica configuracion validada por el autor; no se han establecido otros dispositivos.
- GPU de consumo: no cabe en ninguna GPU de consumo segun el propio autor, dado que el runtime expandido supera los 80 GB.
- Opciones de despliegue: no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI; el checkpoint depende de un cargador `custom` incluido en el repositorio. Los builds GGUF y MLX del mismo modelo base se preparan por separado.
- Latencia y throughput: no disponible; solo se publican lecturas de potencia y energia sobre una ejecucion concreta, marcadas como provisionales y no controladas (`UNCONTROLLED_H200_NOT_CLAIMED`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGlimmer-1.5-Dyadic-Cathedral | 29.776.626.688 (precision mixta 4/5/16 bits) | No disponible | Error de reconstruccion y KL descritos arriba; 11/12 en prueba OCR | Apache 2.0 | Hugging Face, 51 descargas, 0 likes |
| Muse Glimmer 1.5 30B (base, BF16) | 30B (segun denominacion) | No disponible | Referencia BF16 del estudio; mismos 11/12 en prueba OCR | Apache 2.0 (enlazada desde la model card) | Hugging Face, `meta-models/Muse-Glimmer-1.5-30B` |
| Variantes alternativas del cuantizado | Mismos 29.776.626.688 | No disponible | PC, SQ y SQ con busqueda; errores totales 6996,56, 6872,63 y 6419,39 | No disponible | No disponible |
| Otros modelos multimodales de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion archivado: el autor desaconseja explicitamente su uso como release operativa y lo conserva solo por reproducibilidad.
- Requisito de memoria efectivo muy superior al tamano de la descarga: el cargador expande a BF16, lo que implica un runtime de 80,37 GB y descarta su uso en GPU de consumo.
- Dependencia de codigo personalizado: no existe integracion estandar con runtimes de inferencia habituales; el campo `library_name` es `custom`.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue.
- Longitud de contexto: no disponible; la evaluacion de KL se realizo en secuencias de 512 tokens, lo que no constituye una prueba de contexto largo.
- Las metricas publicadas miden reconstruccion de activaciones, KL y una prueba de humo de OCR de 12 casos; no son una medida general de calidad en tareas, tal como advierte el autor.
- La prueba de OCR es demasiado pequena para extraer conclusiones sobre rendimiento general; en el caso 6 ambos modelos fallan (`43-907` esperado frente a `43-987` producido).
- Las lecturas de eficiencia energetica son no controladas y pueden variar por temperatura, estado termico y limites dinamicos de potencia.
- Licencia Apache 2.0 declarada en el repositorio, con enlace a la licencia del modelo base; conviene revisar el termino exacto de la licencia base antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGlimmer-1.5-Dyadic-Cathedral
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Codigo de investigacion (GLIMMER, PR de Moissanite-Labs): https://github.com/Moissanite-Labs/glimmer/pull/1
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa/LICENSE
- Integridad de shards: ficheros `SHA256SUMS` y `cathedral_manifest.json` dentro del repositorio
