# duckpage/hy4-flash-mls4

## Resumen

hy4-flash-mls4 es una conversion a cuantizacion de 4 bits (formato MLS4) del modelo tencent/Hy4-flash, realizada por el usuario duckpage para el motor de inferencia Malleus, disenado especificamente para APU AMD RDNA 3.5 (gfx1150 / gfx1151). El modelo acepta entrada de texto e imagen y declara una ventana de contexto nativa de 1 millon de tokens, con una arquitectura MoE de 42 capas en el backbone de texto, una torre de vision en bf16 y una tabla Engram de 32 GB que se lee por filas desde disco en lugar de cargarse en el dispositivo.

El archivo ocupa 115,50 GB en disco y contiene una unica copia de pesos: backbone de texto, torre de vision y un draft DFly2 de 5 capas para decodificacion especulativa. La relevancia practica es que permite ejecutar un modelo multimodal de contexto largo en hardware AMD de consumo (gfx1151) mediante un motor dedicado, con una API compatible con OpenAI en el puerto 8090. La cuantizacion aplica GPTQ en 542 de las 611 tensores MLS4, manteniendo round-to-nearest en las proyecciones Engram y en el draft DFly2 para no degradar el recuerdo en contexto largo.

El modelo base es tencent/Hy4-flash y la licencia es Tencent Hy License 1.0 (Apache-2.0 con terminos adicionales de MaaS); este archivo cuantizado se redistribuye como obra derivada bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (backbone de texto de 42 capas) + torre de vision ViT bf16 + tabla Engram + draft DFly2 de 5 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE con expertos compartidos y latentes) |
| Longitud de contexto | 1 048 576 tokens (1M) |
| Tipos de cuantizacion | 4-bit MLS4; GPTQ en 542/611 tensores; round-to-nearest en proyecciones Engram y draft DFly2; torre de vision en bf16 |
| Idiomas soportados | no disponible (la model card menciona pruebas con prosa en italiano) |
| Licencia | Tencent Hy License 1.0 (Apache-2.0 con terminos adicionales de MaaS) |
| Formato de pesos | MLS4 (formato propietario del motor Malleus); archivo unico de 115,50 GB en disco |
| Tamano del repo | 93,6 GB |
| Libreria | malleus |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El backbone de texto tiene 42 capas y una arquitectura MoE con atencion latente (MLA), expertos compartidos, una capa densa y una tabla Engram de 32 GB. Esta tabla Engram no se carga en el dispositivo: permanece en el archivo y se lee por filas a traves de la cache de paginas. El modelo incorpora ademas un draft DFly2 de 5 capas para decodificacion especulativa; el modo `malleus spec-exact` mantiene cada fila verificada y cada token comprometido bit-identico al paso serial. La torre de vision es el ViT en bf16 del checkpoint original.

La cuantizacion MLS4 aplica GPTQ en el espacio rotado a 542 de los 611 tensores, incluyendo MLA, MoE latente, expertos compartidos, capa densa y proyecciones de valor y clave de Engram. Las proyecciones Engram y el draft DFly2 se mantienen en round-to-nearest porque una pasada GPTQ sobre Engram empeoraba el recuerdo en contexto largo. Sobre el prompt dorado bf16 de 21 casos (`duckpage/malleus-golden`) en gfx1151, el archivo mejora frente a la version sin calibrar: top-1 del ultimo token 17/21 frente a 13/21, argmax en todas las posiciones 87,28 % frente a 82,10 %, y peor KL 1,79 frente a 4,05. El autor indica que no alcanza la paridad con Qwen3.8-Flash-Next (peor KL 0,225). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento; el modelo razona por defecto y requiere `chat_template_kwargs: {"enable_thinking": false}` para respuestas directas.
- Entrada multimodal de imagen y texto mediante la torre ViT bf16 y el endpoint de chat compatible con OpenAI.
- Ventana de contexto nativa de 1M tokens, verificada con la prueba `needle` en posicion 0,5 hasta 1 037 046 tokens.
- Decodificacion especulativa con DFly2 (`--spec 5`), con modo exacto bit-identico al paso serial.
- API compatible con OpenAI: `/v1/chat/completions`, `/v1/models` y `/health` en el puerto 8090.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; solo hay referencias a pruebas con prosa en italiano.

## Casos de uso

- Recuperacion de informacion en documentos extensos: la ventana de 1M tokens y el recuerdo verificado hasta 1 037 046 tokens permiten localizar hechos plantados en corpus muy largos sin trocear ni usar RAG, con un prefill de 1M a ~292-310 tok/s.
- Analisis de documentos con imagenes: al aceptar texto e imagen por el endpoint de chat compatible con OpenAI, puede procesar informes, capturas o paginas escaneadas junto con texto largo en una misma peticion.
- Asistente de codigo en local: la decodificacion especulativa DFly2 con `--spec 5` alcanza ~27,9 tok/s en codigo frente a ~20,6 tok/s en modo serial, lo que hace viable la autocompletacion interactiva en un APU gfx1151.
- Despliegue en estaciones de trabajo AMD sin GPU dedicada: el motor Malleus esta orientado a APU RDNA 3.5 (gfx1150/gfx1151), y el diseno de lectura por filas de la tabla Engram reduce la memoria necesaria en dispositivo.
- Procesamiento por lotes de contexto medio: con `--ctx 32768` y un throughput de prefill de 396-408 tok/s (pp8192) y 18,2-18,6 tok/s de generacion (tg16), es adecuado para tareas de resumen o extraccion sobre documentos de decenas de miles de tokens.
- Evaluacion comparativa de cuantizaciones: el archivo sirve como referencia calibrada con GPTQ frente a round-to-nearest usando el prompt dorado de 21 casos, con metricas de top-1, argmax y KL.

## Benchmarks y rendimiento

Calidad frente a la version sin calibrar (prompt dorado bf16 de 21 casos, gfx1151):

| Metrica | Sin calibrar | Este archivo |
|---|---|---|
| Top-1 del ultimo token | 13/21 | 17/21 |
| Argmax en todas las posiciones | 82,10 % | 87,28 % |
| Peor KL | 4,05 | 1,79 |

Rendimiento en gfx1151 (`bench --depth`, `--chunk 8192 --decode 16`):

| Metrica | Valor |
|---|---|
| Prefill pp8192 | 396-408 tok/s |
| Generacion tg16 | 18,2-18,6 tok/s (plano hasta 131k) |
| Prefill de 1M tokens | ~292-310 tok/s |
| Estado de sesion a 1M | ~18,4 GiB |
| DFly2 `--spec 5` en codigo | ~27,9 tok/s (frente a ~20,6 serial) |
| DFly2 `--spec 5` en prosa italiana | ~22,3 tok/s (frente a ~20,6 serial) |
| Recuerdo `needle` en posicion 0,5 | correcto en 46k, 180k, 305k, 355k, 802k y 1 037 046 tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor compara la peor KL con Qwen3.8-Flash-Next (0,225) y reconoce que no hay paridad de calidad.

## Requisitos de hardware

- VRAM/dispositivo: el archivo ocupa 115,50 GB en disco; la tabla Engram de 32 GB permanece en archivo y se lee por cache de paginas, no se carga en el dispositivo. El estado de sesion a 1M tokens es de ~18,4 GiB, y el motor realiza una comprobacion previa de pesos, estado y conjunto de trabajo.
- Hardware objetivo: APU AMD RDNA 3.5, gfx1150 y gfx1151. No hay datos de soporte para A100, H100 ni RTX 4090.
- GPU de consumo: el despliegue esta pensado para APU gfx1151; no se indica compatibilidad con otras GPU de consumo.
- Despliegue: motor Malleus (`malleus serve`), con API compatible con OpenAI en el puerto 8090. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de contexto: `--ctx 32768` para contexto corto/medio y `MALLEUS_CTX=1048576` (o 1050000) para la ventana nativa de 1M, con el watchdog de peticion elevado a 2 h.
- Latencia y throughput: ver la seccion de benchmarks (prefill 396-408 tok/s, generacion 18,2-18,6 tok/s, especulativa hasta ~27,9 tok/s en codigo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hy4-flash-mls4 (este) | no disponible (MoE, 42 capas) | 1M | Peor KL 1,79 en golden de 21 casos; tg16 18,2-18,6 tok/s en gfx1151 | Tencent Hy License 1.0 | Hugging Face, formato MLS4 para Malleus |
| tencent/Hy4-flash | no disponible | 1M | Referencia bf16 del que deriva este archivo; no se publican metricas comparativas en la informacion disponible | Tencent Hy License 1.0 | Hugging Face |
| Qwen3.8-Flash-Next | no disponible | no disponible | Peor KL 0,225, citado como referencia de paridad de calidad no alcanzada | no disponible | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto y rendimiento de alternativas equivalentes en formato MLS4.

## Limitaciones y advertencias

- La calidad no alcanza la paridad con el checkpoint bf16 ni con Qwen3.8-Flash-Next: el autor descarta explicitamente cualquier afirmacion de paridad.
- El formato MLS4 y el motor Malleus son especificos y no son compatibles con vLLM, llama.cpp, Ollama ni TGI; el modelo no es portable a otros entornos sin reconversion.
- El despliegue esta limitado a APU AMD RDNA 3.5 (gfx1150/gfx1151); no hay datos de ejecucion en GPU NVIDIA.
- La ventana de 1M exige un estado de ~18,4 GiB y un watchdog de 2 h; el prefill de 1M tarda del orden de una hora a 292-310 tok/s.
- Las proyecciones Engram y el draft DFly2 no estan calibradas con GPTQ; el autor indica que calibrarlas empeoraba el recuerdo en contexto largo, por lo que su precision es menor que la del resto de tensores.
- Licencia Tencent Hy License 1.0 (Apache-2.0 con terminos adicionales de MaaS): es necesario revisar `LICENSE` y `NOTICE` del modelo base antes de uso comercial o de ofrecerlo como servicio.
- Idiomas soportados no declarados; solo hay evidencia de pruebas en ingles e italiano.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones al respecto en la informacion disponible.
- El modelo razona por defecto y consume tokens de razonamiento salvo que se desactive con `enable_thinking: false`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el archivo es reciente (creado el 2026-11-22) y con poca validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/duckpage/hy4-flash-mls4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia del modelo base: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Motor Malleus: https://github.com/duckpage/malleus
- Prompt dorado de evaluacion: https://huggingface.co/duckpage/malleus-golden
