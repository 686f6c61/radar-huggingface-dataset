# alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF es una cuantizacion GGUF publicada por el usuario alesha-pro sobre el modelo Qwen4-35B-A3B de Qwen y sobre la variante GSQ-RCO de ISTA-DASLab. El modelo es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto y con una ventana de contexto que la model card situa en 256K tokens. La publicacion incluye ademas un vector de control de rechazo (refusal control vector) que desactiva por defecto los mecanismos de rechazo del modelo base, de ahi la etiqueta "uncensored".

La relevancia de esta ficha radica en su enfoque de despliegue: el autor empaqueta cuantizaciones de baja precision (IQ3_XXS e IQ3_S, en torno a 3,25 bits por peso y 14,03 GB) junto con una tabla n-gram de 11 GB mapeada en RAM, un proyector de vision F16 que se ejecuta en CPU sin consumir VRAM, un drafter de decodificacion especulativa DFlash 2 y perfiles de expertos precalculados. El objetivo declarado es ejecutar el modelo completo con KV cache int8 de 256K y los 10.240 expertos residentes en VRAM en una unica RTX 3090.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para entornos de investigacion y desarrollo que necesiten un MoE de gran contexto en hardware de consumo, asi como para experimentacion con tecnicas de abliteration y control vectors. No se dispone de informacion sobre la composicion del dataset de entrenamiento ni sobre los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun tags del repo |
| Parametros totales | 79.872 (dato de safetensors); nominal 35B segun nombre del modelo |
| Parametros activos | Aproximadamente 3B (inferido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | 256K tokens (segun model card, con KV cache int8) |
| Tipos de cuantizacion | IQ3_XXS e IQ3_S (GSQ-RCO, ~3,25 bpw); tabla n-gram en IQ4_NL; proyector de vision F16; drafter DFlash 2 en q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-shard, split en dos ficheros) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un transformer con arquitectura mixture-of-experts: el nombre Qwen4-35B-A3B sugiere 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque la model card no detalla el numero de expertos ni la estrategia de enrutamiento. El repositorio incluye un perfil de expertos de 40x256 (expert-profile-40x256.bin) y la model card menciona "10.240/10.240 experts resident", lo que apunta a una capa MoE con 256 expertos por capa en 40 capas, si bien esta interpretacion no se confirma explicitamente.

La variante GSQ-RCO procede de ISTA-DASLab e incorpora, segun los tags, tecnicas de control-vector y abliteration. La model card afirma que los pesos no se han modificado ("weights untouched") y que el comportamiento sin censura se consigue mediante un vector de control de rechazo (qwen4-35b-a3b-cvec-nht.gguf) que se aplica en tiempo de inferencia con --control-vector-scaled y queda activado por defecto. El autor no documenta el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) ni las innovaciones del modelo base. La publicacion anade infraestructura propia: decodificacion especulativa DFlash 2, tabla n-gram para lookup de tokens, kernels nativos IQ2/IQ3 en el fork Strata y un encoder de vision que se ejecuta en CPU.

## Capacidades

- Generacion de texto y razonamiento en contextos largos (hasta 256K tokens con KV cache int8).
- Procesamiento de vision: el pack incluye un proyector mmproj-F16 que, segun la model card, se ejecuta en CPU con 0 MiB de VRAM.
- Comportamiento sin censura por defecto mediante vector de control de rechazo, reversible por peticion con "experimental_speed_projection": false.
- Decodificacion especulativa con drafter DFlash 2 empaquetado (dflash2-q4_0-sel4.pack).
- Servidor compatible con la API OpenAI (/v1/chat/completions), lo que permite conectar clientes como Claude Code, OpenCode, Cursor, Cline, OpenWebUI o SillyTavern.
- Soporte de batching concurrente: 32 slots a 967 tok/s o 48 slots a 1.026 tok/s en 2x RTX 3090.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Analisis de documentos extensos: con 256K tokens de contexto y KV cache int8 en una sola RTX 3090, el modelo puede procesar contratos, informes o bases de codigo completas sin fragmentacion, manteniendo coherencia entre secciones distantes.
- Servicio de chat self-hosted para equipos pequenos: el modo batching en 2x RTX 3090 ofrece 32-48 slots concurrentes a cerca de 1.000 tok/s, suficiente para dar servicio a un grupo de desarrollo con la API compatible con OpenAI.
- Experimentacion en seguridad y alineamiento: el vector de control de rechazo y la tecnica de abliteration permiten estudiar el comportamiento del modelo con y sin mecanismos de rechazo, comparando respuestas bajo la misma configuracion de inferencia.
- Asistente de codigo en IDE: al exponer un endpoint compatible con OpenAI, herramientas como Cursor, Cline o Claude Code pueden conectarse directamente sin adaptadores, aprovechando el contexto largo para incluir varios ficheros del proyecto en cada consulta.
- Procesamiento de imagenes con presupuesto de VRAM ajustado: el proyector de vision en CPU permite incorporar capturas, diagramas o documentos escaneados sin desplazar los expertos del modelo fuera de la GPU.
- Investigacion sobre cuantizacion extrema: los formatos IQ3_XXS e IQ3_S con kernels nativos en el fork Strata sirven para evaluar la degradacion de calidad de un MoE de 35B a ~3,25 bpw frente a cuantizaciones de mayor precision como UD-Q4_K_XL.
- Prototipado de agentes conversacionales multi-turno: el contexto largo y el batching permiten mantener sesiones extensas con varios usuarios simultaneos en hardware de consumo.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmarks (benchmarks.png) y afirmaciones cualitativas, pero no presenta una tabla con resultados numericos de MMLU, HumanEval, GSM8K u otras pruebas estandar. Los unicos datos cuantitativos publicados son de throughput:

| Metrica | Valor declarado |
|---|---|
| Throughput en 2x RTX 3090 (32 slots) | 967 tok/s |
| Throughput en 2x RTX 3090 (48 slots) | 1.026 tok/s |
| Tamano de la cuantizacion IQ3_XXS | 14,03 GB (~3,25 bpw) |
| Comparacion declarada | supera a UD-Q4_K_XL de 23 GB con solo 14 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion IQ3_XXS ocupa 14,03 GB; con KV cache int8 para 256K y los 10.240 expertos residentes, la model card afirma que cabe en una unica RTX 3090 (24 GB).
- GPU recomendadas: RTX 3090 (sm_86) como objetivo principal; el fork Strata permite compilar para sm_89 (RTX 4090) y sm_120 (RTX 5090). Para batching se recomiendan 2x RTX 3090.
- GPU de consumo: si, en RTX 3090 con 24 GB; el autor no confirma otras GPU de consumo con menos VRAM.
- Opciones de despliegue: motor Strata (fork CUDA propio, recomendado por el autor), llama.cpp, LM Studio y Ollama (con la salvedad del renombrado del segundo shard). vLLM y TGI no se mencionan.
- Notas de despliegue: el segundo shard debe enlazarse o renombrarse a *-00002-of-00002.gguf para llama.cpp, LM Studio y Ollama; se requiere descargar con hf download o git lfs pull para obtener los binarios reales.
- Latencia y throughput: 967-1.026 tok/s en 2x RTX 3090 segun la model card; no se publican cifras de latencia por peticion ni de una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion comparada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Uncensored (este) | 35B nominales, ~3B activos | 256K | IQ3_XXS, IQ3_S (~14 GB) | Apache 2.0 | Hugging Face, motor Strata, llama.cpp |
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | segun repositorio original | no disponible | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B nominales, ~3B activos | no disponible | GSQ-RCO GGUF | no disponible | Hugging Face |
| UD-Q4_K_XL (cuantizacion citada por el autor) | 35B nominales | no disponible | ~23 GB | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la unica comparacion es la afirmacion del autor de que la cuantizacion de 14 GB supera a UD-Q4_K_XL de 23 GB.

## Limitaciones y advertencias

- El modelo aplica por defecto un vector de control que desactiva los rechazos; esto puede producir contenido inapropiado, inseguro o legalmente problematico en produccion y requiere revision adicional.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad; el modelo base Qwen4-35B-A3B tampoco los detalla en la informacion disponible.
- Los idiomas soportados no estan especificados; no se puede garantizar calidad fuera del ingles o el chino sin evaluacion previa.
- El contexto de 256K depende del motor Strata y de la configuracion de KV cache int8; en llama.cpp, LM Studio u Ollama el comportamiento puede diferir y el autor no lo garantiza.
- El repositorio depende de un fork CUDA propio (Strata) con compilacion manual (CUDA 12.8+, CMake 3.24+, Ninja); no es un despliegue estandar y anade coste de mantenimiento.
- El segundo shard se comparte entre cuantizaciones mediante enlace simbolico; un uso incorrecto en llama.cpp u Ollama puede provocar fallos de carga.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento sin censura ni sobre el cumplimiento normativo en jurisdicciones concretas.
- No hay datos publicados de calidad (benchmarks estandar), por lo que la idoneidad para tareas de razonamiento o codigo debe validarse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Strata (fork CUDA del autor): https://github.com/alesha-pro/Strata
- Paper referenciado arxiv:2604.18556: https://arxiv.org/abs/2604.18556
- Paper referenciado arxiv:2605.00649: https://arxiv.org/abs/2605.00649
