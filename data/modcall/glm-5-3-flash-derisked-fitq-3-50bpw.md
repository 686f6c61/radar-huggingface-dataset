# Modcall/GLM-5.3-Flash-Derisked-FITQ-3.50bpw

## Resumen

GLM-5.3-Flash-Derisked-FITQ-3.50bpw es una cuantizacion de 3,50 bits por peso (bpw) del checkpoint Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16, que a su vez deriva del modelo zai-org/GLM-5.3-Flash de Z.AI. Se trata de un transformer de mezcla de expertos (MoE) con 321.000 millones de parametros totales y 18.000 millones activos por token. La cuantizacion la firma Modcall y emplea el formato FITQ 1.0 (herramienta Morrowmake/fitq v1.0.1), un esquema de cuantizacion con escalas FP16, rutas de activacion INT8 rotadas y asignacion de precision por tensor.

El modelo resuelve un problema muy concreto de despliegue: hacer que un MoE de 321B quepa en dos GPU de 80 GB (A100 80 GB o CMP 170HX 80 GB) con paralelismo tensorial TP=2. El contenedor `model.fitq` ocupa 142,89 GB en disco y deja una huella en VRAM de 129,044 GiB, es decir, unos 64,5 GiB por GPU. Con decodificacion especulativa mediante un drafter externo y saltando la capa MTP 45, permite mantener hasta tres flujos concurrentes de cache KV BF16 con contexto de 128K.

Es relevante ahora porque demuestra que un modelo de frontera de 321B puede servirse en hardware de dos aceleradores de 80 GB sin degradar de forma apreciable la perplexity (+0,91 % frente al BF16 de referencia). La contraccion es la licencia: los pesos heredan la licencia `blackfrost-commercial` del modelo base, y el drafter recomendado (incoai/GLM-5.3-Flash-DFlash2) lleva una licencia CC BY-NC-ND 4.0 aparte que no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 321B |
| Parametros activos | 18B (MoE) |
| Longitud de contexto | 128K tokens (cache KV BF16); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | FITQ 1.0 a 3,50 bpw (t3, t3p5, t4, t5, t6, plain8, int8row, exact) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | `blackfrost-commercial` (heredada del modelo base) |
| Formato de pesos | Contenedor FITQ unico `model.fitq` (142,89 GB); requiere runtime FITQ |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 321B parametros totales con 18B activos, distribuido en expertos y con soporte nativo de paralelismo tensorial TP=1 y TP=2. La cuantizacion FITQ 1.0 asigna precision por tensor segun una mezcla de codigos: `t3` (13.336 tensores), `t3p5` (2.612), `t4` (5.986), `t5` (2.981), `t6` (112), `plain8` (57), `int8row` (125) y `exact` (1.177). Las escalas se almacenan en FP16 (104.170.112 escalas verificadas como finitas) y la ruta de activacion usa INT8 rotado con `dtype=bf16`. La verificacion `fitq verify` pasa con 38.972 hashes de tensor correctos.

El checkpoint conserva la estructura de decodificacion especulativa del modelo original, incluida una capa MTP (multi-token prediction) en la posicion 45 que puede saltarse cuando se sirve con un drafter externo. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es el propio formato FITQ: un contenedor de archivo unico con longitudes exactas y SHA-256 de los ocho ficheros auxiliares embebidos en `meta.source_files`, de modo que cualquier modificacion de `config.json`, `tokenizer.json` o similares invalida la verificacion de la carpeta.

## Capacidades

- Generacion de texto y conversacion multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y matematicas: el corpus de evaluacion incluye dominios de math y structured con buena preservacion (Top-1 del 96,59 % en math).
- Generacion de codigo: dominio code evaluado con Top-1 del 95,68 % y desviacion de perplexity del +2,69 %.
- Tool calling y function calling: el dominio tools es el mejor preservado tras la cuantizacion (Top-1 del 98,79 %, KL de 0,00975).
- Soporte de agentes y razonamiento multi-paso mediante tool calling y contexto de 128K.
- Capacidades multilingues limitadas a ingles y chino.
- Decodificacion especulativa compatible con drafter externo DFlash2 (no incluido).
- Capacidad de prediccion multi-token (capa MTP) en el checkpoint original, opcional en despliegue.

## Casos de uso

- Atencion al cliente automatizada: con contexto de 128K y hasta tres flujos concurrentes de cache KV, el modelo puede gestionar conversaciones multi-turno largas con historial extenso en dos GPU de 80 GB.
- Agentes con tool calling en produccion: el dominio tools conserva un Top-1 del 98,79 % frente al BF16, lo que lo hace adecuado para pipelines donde el modelo invoca APIs y funciones externas de forma encadenada.
- Generacion de codigo asistida: el dominio code mantiene un Top-1 del 95,68 %; puede integrarse en entornos de desarrollo con contexto de repositorio amplio gracias a la ventana de 128K.
- Razonamiento matematico y resolucion de problemas estructurados: el dominio math conserva el 96,59 % de Top-1, util para asistentes de analisis cuantitativo.
- Procesamiento de documentos estructurados (JSON, tablas, formularios): el dominio structured mantiene un Top-1 del 92,00 %, adecuado para extraccion y validacion de datos.
- Investigacion en seguridad y evaluacion de cuantizaciones: el checkpoint esta etiquetado como `security-research` y `de-risked`, pensado para estudiar el impacto de la cuantizacion FITQ sobre un MoE de gran escala.
- Servicio de inferencia en clústeres de A100 80 GB: el formato TP=2 permite desplegar el modelo en pares de GPU sin necesidad de nodos de 8 aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye una evaluacion de calidad de la cuantizacion frente al checkpoint BF16 de referencia sobre un corpus propio de seis dominios (48 documentos x 1.928 tokens):

| Metrica | FITQ 3,50 bpw vs. BF16 |
|---|---|
| Forward KL (media) | 0,046439 nats/tok |
| Forward KL (macro) | 0,032097 nats/doc |
| Reverse KL (media / macro) | 0,046318 / 0,032017 |
| Ruido de referencia BF16 | 0,017897 nats/tok (ratio 2,60x) |
| Acuerdo Top-1 / Top-5 | 93,51 % / 99,68 % |
| Flips de alta confianza (p >= 0,90) | 0,1921 % (32 / 16.654) |
| Perplexity | 3,122 (BF16: 3,094; +0,91 %) |

Desglose por dominio:

| Dominio | KL media | Top-1 | dPPL |
|---|---:|---:|---:|
| tools | 0,00975 | 98,79 % | +0,92 % |
| math | 0,01183 | 96,59 % | +0,19 % |
| structured | 0,04024 | 92,00 % | +1,82 % |
| code | 0,04719 | 95,68 % | +2,69 % |
| multilingual | 0,05391 | 89,52 % | +2,26 % |
| chat | 0,07564 | 92,64 % | -0,88 % |

## Requisitos de hardware

- VRAM estimada: 129,044 GiB de pesos en GPU, unos 64,5 GiB por GPU con TP=2. Con drafter BF16 y tres flujos de cache KV de 128K, la huella total ronda los 78,5 GiB por GPU.
- GPU objetivo: 2x NVIDIA A100 80 GB o 2x CMP 170HX 80 GB con TP=2. No cabe en GPU de consumo (RTX 4090 de 24 GB o similares).
- Almacenamiento: 142,89 GB para el contenedor `model.fitq`; se recomienda descarga con `huggingface_hub` y `hf_xet` habilitado.
- Despliegue: requiere un runtime compatible con FITQ 1.0. La verificacion end-to-end se hizo con una build parcheada de TensorFold v1.4.2 (soporte GLM-5.3 FITQ TP=2, correccion de lanzamiento DFlash2 en `sm_80` y salto de la capa MTP 45 en modo drafter externo). La version upstream de TensorFold v1.4.2 no incluye soporte GLM-5.3 FITQ de serie.
- Decodificacion especulativa: opcional con incoai/GLM-5.3-Flash-DFlash2 en BF16; saltar la capa MTP 45 ahorra unos 2,67 GiB por GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Derisked-FITQ-3.50bpw | 321B | 18B | 128K | FITQ 3,50 bpw | blackfrost-commercial |
| Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16 | 321B | 18B | no disponible | BF16 | blackfrost-commercial |
| zai-org/GLM-5.3-Flash | 321B | 18B | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de benchmarks estandar para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo base de Z.AI con datos de entrenamiento no publicados, cabe esperar sesgos propios del corpus original.
- Riesgo de alucinacion: inherente a los modelos generativos; la cuantizacion introduce un 6,49 % de desacuerdo en Top-1 y un 0,1921 % de flips en predicciones de alta confianza.
- Idiomas: solo ingles y chino; el dominio multilingual es el segundo peor preservado tras la cuantizacion (Top-1 del 89,52 %).
- Licencia: `blackfrost-commercial`, heredada del modelo base; revisar los terminos exactos antes de cualquier uso comercial. El drafter DFlash2 recomendado lleva CC BY-NC-ND 4.0 y no se incluye.
- Dependencia de runtime: no funciona con llama.cpp, Ollama, vLLM ni TGI estandar; requiere un runtime con soporte FITQ 1.0 y, para GLM-5.3, parches especificos no incluidos en la version upstream de TensorFold.
- Integridad del contenedor: no se deben editar ni eliminar los ocho ficheros auxiliares; cualquier cambio invalida `fitq verify`.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion comunitaria independiente.
- Huella de hardware elevada: exige 2x 80 GB; no es viable en GPU de consumo ni en configuraciones de una sola GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Modcall/GLM-5.3-Flash-Derisked-FITQ-3.50bpw
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/GLM-5.3-Flash-Derisked-BF16
- Modelo original de Z.AI: https://huggingface.co/zai-org/GLM-5.3-Flash
- Herramienta de cuantizacion FITQ: https://github.com/Morrowmake/fitq
- Runtime TensorFold: https://github.com/ashhart/TensorFold
- Drafter DFlash2 (licencia CC BY-NC-ND 4.0): https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
