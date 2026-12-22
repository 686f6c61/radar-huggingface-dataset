# jesdga/Mistral-5-Nano-Basalt

## Resumen

Mistral-5-Nano-Basalt es un empaquetado en un unico archivo del checkpoint de Mistral 5 Nano Preview (95B parametros totales, unos 7B activos por token) para el motor de inferencia local Basalt, desarrollado por jesdga. El modelo base es una arquitectura MoE hibrida de Mistral AI que combina mezcladores DeltaProduct, atencion dispersa y capas MoE, y que incorpora vision, uso de herramientas y un bloque MTP (multi-token prediction) para decodificacion especulativa.

El archivo redistribuye los pesos cuantizados en MXFP4 para los expertos enrutados (sin modificar los bits originales) y MXFP8 para el resto de proyecciones, con un tamano de 59,2 GB. Su relevancia practica reside en que permite ejecutar un modelo de 95B con contexto de hasta 1.048.576 tokens en una sola GPU Blackwell de 32 GB (clase RTX 5090) apoyandose en RAM del sistema para los expertos no residentes en VRAM.

Basalt expone una API compatible con OpenAI y Anthropic, soporta hasta 64 peticiones concurrentes y requiere Basalt 0.9.0 o superior. El modelo piensa siempre antes de responder, con niveles de esfuerzo de razonamiento `low`, `high` (por defecto) y `max`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con mezcladores DeltaProduct, atencion dispersa y bloque MTP |
| Parametros totales | 95B |
| Parametros activos | Aproximadamente 7B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (por defecto 32.768) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados y bloque MTP), MXFP8 (proyecciones, expertos compartidos, MLP densos), BF16 (embeddings, routers, torre de vision), F32 (norms, convoluciones cortas, sesgos) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (MIT modificada) |
| Formato de pesos | `.basalt` (archivo unico de 59,2 GB / 55,15 GiB) |

## Arquitectura y entrenamiento

El modelo consta de 72 bloques: 32 mezcladores DeltaProduct, 8 capas de atencion dispersa, 28 capas MoE y 4 MLP densos, mas un bloque MTP adicional. Cada capa MoE tiene 512 expertos con top-10, dimension oculta de 3.072, anchura de experto de 4.096 y latente de 768. Los expertos enrutados y el bloque MTP conservan los bits MXFP4 originales del release de Mistral; el resto de proyecciones se redondean como maximo una vez desde BF16 a MXFP8 con escalas de bloque 32.

La torre de vision, el merger y el adaptador se mantienen en BF16. El bloque MTP actua como drafter en decodificacion especulativa: el bloque MTP propone tokens y el modelo principal los verifica, de modo que la salida es la del propio modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto con modo de razonamiento obligatorio y esfuerzo configurable (`low`, `high`, `max`).
- Procesamiento de imagenes mediante torre de vision (requiere `--vision dynamic`).
- Tool calling / function calling, con respuestas `tool_calls` completas o en streaming.
- Capacidades de agente y razonamiento multi-paso, con contexto de hasta 1.048.576 tokens.
- Decodificacion especulativa integrada mediante el bloque MTP (`--spec 4` por defecto, `--spec 0` para desactivar).
- Servidor con API compatible con OpenAI y Anthropic y hasta 64 peticiones concurrentes.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener historiales largos y documentos de referencia sin truncar, con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: soporta tool calling con respuestas `tool_calls` en streaming e integracion via API compatible con OpenAI, adecuado para pipelines de CI/CD y asistentes de codigo.
- Analisis de documentos e imagenes: la torre de vision en BF16 y el contexto extendido permiten extraer informacion de capturas, diagramas y documentos extensos en una sola pasada.
- Agentes autonomos de varios pasos: el modo de razonamiento y el soporte de herramientas facilitan bucles de planificacion y ejecucion con verificacion intermedia.
- Despliegue local en estacion de trabajo: con una RTX 5090 de 32 GB y RAM del sistema del orden del archivo (59,2 GB), se obtiene inferencia local a 200-450 tok/s en decodificacion.
- Servicio de inferencia con concurrencia: hasta 64 peticiones simultaneas sobre una o dos GPU Blackwell, util para entornos de desarrollo compartidos o prototipos de producto.
- Procesamiento de contexto largo en lote: la lectura de prompt alcanza 11.620 tok/s a 16K tokens y 11.956 tok/s a 64K en una RTX 5090, adecuada para tareas de resumen y clasificacion sobre entradas extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de calidad y velocidad publicados por el autor son los siguientes.

Calidad frente al release ejecutado con el fork de vLLM de Mistral (activaciones BF16), suite de calidad v2 de Basalt con el modelo pensando:

| Metrica | Valor |
|---|---|
| KLD | 0.00601 |
| Acuerdo top-1 | 97,32 % |
| Ratio de perplejidad | 1,00529 |

Velocidad de decodificacion (`basalt-bench`, `--kv int8`, una peticion a la vez, RTX 5090 a 400 W):

| Tarjetas | Drafter | Conversacion (tok/s) | Estructurado (tok/s) | Prosa (tok/s) |
|---|---|---:|---:|---:|
| 5090 | off | 204 | 203 | 203 |
| 5090 | MTP | 283 | 447 | 268 |
| 5090 + 5060 Ti | MTP | 302 | 435 | 302 |

Lectura de prompt en la RTX 5090: 11.620 tok/s a 16K tokens y 11.956 tok/s a 64K.

## Requisitos de hardware

- GPU: una tarjeta Blackwell de 32 GB (clase RTX 5090) para proyecciones, caches y unos 270 de los 512 expertos por capa; el resto de expertos reside en RAM paginada.
- RAM del sistema: aproximadamente el tamano del archivo (59,2 GB).
- Segunda GPU opcional: `--gpu-mode peer` reparte expertos y aumenta el decode; no hay soporte de division por capas.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) con RAM del sistema suficiente; con una RTX 5060 Ti como peer se alcanzan 302 tok/s en conversacion.
- Despliegue: motor Basalt 0.9.0 o superior (`basalt serve Mistral-5-Nano-Preview-MXFP4.basalt --vision dynamic`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en el formato `.basalt`.
- Latencia y throughput: ver tabla de velocidad; 204-447 tok/s en decode y unos 11.600-11.960 tok/s en lectura de prompt en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-Basalt | 95B totales / ~7B activos | 1.048.576 tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (formato `.basalt`) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (checkpoint original) |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo piensa siempre antes de responder; no es posible desactivar el modo de razonamiento, lo que anade tokens de salida y latencia.
- El formato `.basalt` solo es ejecutable con el motor Basalt sobre GPU NVIDIA Blackwell (sm_120); no hay conversion documentada a GGUF ni a safetensors estandar.
- Requiere RAM del sistema del orden de 59,2 GB ademas de la VRAM, porque parte de los expertos se descargan desde memoria paginada.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion.
- La licencia es MIT modificada: se exige licencia comercial de Mistral para negocios de Model-as-a-Service y para organizaciones con ingresos superiores a 1.000 millones de dolares; debe conservarse el aviso de `LICENSE.md` del checkpoint original.
- Los numeros de calidad se midieron con el modelo pensando y no son directamente comparables con fichas de otros modelos.
- No hay soporte de division por capas (layer split); el escalado se limita a repartir expertos entre GPU mediante `--gpu-mode peer`.
- Los benchmarks de velocidad se obtuvieron con una sola peticion concurrente y `--kv int8`; el rendimiento con 64 peticiones simultaneas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Checkpoint base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del checkpoint base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Motor Basalt: https://github.com/jesdga95/basalt
- Web de Basalt: https://basaltllm.com
- Documentacion de precision: https://github.com/jesdga95/basalt/blob/main/docs/precision/mistral5.md
