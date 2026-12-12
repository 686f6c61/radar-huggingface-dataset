# diffbot/MiMo-V2.6-Flash-RL-FP8KV-W4A8-2x-RTX-PRO-6000

## Resumen

MiMo-V2.6-Flash-RL-FP8KV-W4A8-2x-RTX-PRO-6000 es una receta de despliegue, no un modelo nuevo: empaqueta los pesos oficiales de XiaomiMiMo/MiMo-V2.6-Flash-MOPD (309B parametros totales, 15B activos, expertos MXFP4) junto con las modificaciones de runtime necesarias para servirlos en dos tarjetas RTX PRO 6000 Blackwell (sm_120, 96 GB cada una, PCIe sin NVLink) mediante vLLM con tensor-parallel 2. El autor es diffbot, que publica la imagen Docker, los parches a vLLM, los kernels CUDA y los scripts de benchmark bajo licencia MIT.

El modelo base es un Mixture-of-Experts multimodal de Xiaomi que acepta texto, imagen, video y audio como entrada. La contribucion de este repositorio es de ingenieria de inferencia: cache KV en FP8 (E4M3) para las capas de atencion DiffKV, expertos MXFP4 con activaciones FP8 sobre Marlin (W4A8), tres correcciones al kernel Triton DiffKV de vLLM y un kernel CUDA de atencion para prefill en las 9 capas globales. El resultado declarado es 2,1x la velocidad de decodificacion y 1,6x la de prefill frente a la imagen estandar de vLLM en el mismo hardware.

Es relevante porque demuestra que un MoE de 309B con ventana de 512K puede servirse en hardware de gama profesional (no SXM/HGX) manteniendo calidad: GSM8K-200 pasa del 98,0% al 98,0-99,0% segun configuracion, y las pruebas needle de 29K y 336K tokens, tool calls y sondas de imagen, video y audio pasan con la configuracion por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts transformer multimodal (any-to-any); atencion DiffKV con capas globales y locales |
| Parametros totales | 309B |
| Parametros activos | 15B |
| Longitud de contexto | 512K tokens (desde 2026-10-12; los benchmarks se tomaron a 256K) |
| Tipos de cuantizacion | Expertos MXFP4 (checkpoint oficial), densas FP8, MoE W4A8-FP8 sobre Marlin, cache KV FP8 E4M3 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (checkpoint oficial de Xiaomi, no redistribuido en este repositorio) |
| Hardware objetivo | 2x RTX PRO 6000 Blackwell Max-Q (sm_120, 96 GB, PCIe, sin NVLink), TP2 |
| Backend de inferencia | vLLM (imagen propia basada en vllm/vllm-openai:mimo-v26-x86_64-cu130) |
| Decodificacion especulativa | DFlash con 3 tokens de borrador |
| Pool KV | 479K tokens con FP8 y todos los encoders cargados |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion DiffKV, que combina capas de atencion locales con 9 capas globales; el checkpoint oficial de Xiaomi ya trae los expertos en MXFP4 y las capas densas en FP8. Este repositorio no reentrena ni modifica pesos: aplica cuantizacion de runtime sobre ese checkpoint. La cache KV se almacena en FP8 E4M3 para las capas DiffKV, algo que la imagen estandar de vLLM no permite (solo bf16 alli), lo que duplica el pool de KV. Los expertos MXFP4 se ejecutan con activaciones FP8 sobre el backend Marlin mediante `VLLM_MARLIN_INPUT_DTYPE=fp8`, con una mejora declarada del 15% en prefill sin perdida de calidad.

Las innovaciones de ingenieria incluyen tres correcciones al kernel Triton DiffKV de vLLM (split-KV para el paso de verificacion de decodificacion especulativa, tiles de prefill anchos y K/V en fp8), un kernel CUDA de atencion de prefill escrito a medida para las 9 capas globales (1,34x el kernel Triton), un kernel de decodificacion MoE para lotes pequenos sobre el layout FP4 de b12x (optativo, supera a Marlin entre 8 y 32 tokens enrutados), el drafter DFlash a 3 tokens de borrador y el tier de KV en CPU de vLLM para abanicos multiagente. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en un MoE de 309B con 15B parametros activos.
- Entrada multimodal completa: texto, imagen, video y audio (pipeline any-to-any); las sondas de las cuatro modalidades pasan con la configuracion por defecto.
- Tool calling / function calling, con parser de tool calls de MiMo sobre vLLM y correcciones especificas para streaming.
- Razonamiento multi-paso y cargas multiagente: el benchmark de fan-out ejecuta 20 agentes x 3 turnos de ~40K tokens cada uno a traves de 8 slots.
- Contexto largo efectivo: pruebas needle de 29K y 336K tokens superadas; decodificacion plana de 2K a 46K y 131 tok/s a 180K.
- Decodificacion especulativa con DFlash a 3 tokens de borrador, que acelera la generacion autoregresiva.
- Capacidad de servir con cache KV en CPU para despliegues con muchos agentes concurrentes.

## Casos de uso

- Analisis de documentos largos con preguntas needle: con 512K de contexto y un pool KV de 479K tokens en FP8, el modelo puede ingerir informes completos o bases de codigo y responder preguntas puntuales sobre fragmentos concretos, como demuestran las pruebas needle de 29K y 336K tokens.
- Pipelines multiagente: el benchmark de fan-out (20 agentes x 3 turnos, 8 slots, 76,8 s en la configuracion por defecto frente a 346 s de la base) lo hace adecuado para orquestaciones con muchos agentes concurrentes compartiendo prefijos largos.
- Procesamiento de video y audio en lote: al aceptar las cuatro modalidades de entrada, sirve para transcripcion con contexto visual, moderacion de contenido audiovisual o indexacion multimodal.
- Asistente de codigo en produccion: el soporte de tool calling con parser corregido para streaming permite integrarlo en IDE o CI/CD donde las llamadas a herramientas deben emitirse incrementalmente sin romper el JSON.
- Atencion al cliente con contexto largo: conversaciones multi-turno con historial extenso y adjuntos de imagen o audio, aprovechando la decodificacion plana hasta 46K tokens.
- Investigacion sobre inferencia eficiente: el repositorio incluye receta reproducible (build de imagen, launcher, parches, kernels, tests y scripts de benchmark) para estudiar cuantizacion W4A8, cache KV FP8 y decodificacion especulativa en Blackwell sm_120.
- Despliegue on-premise con GPU profesionales: dos RTX PRO 6000 en PCIe bastan para un modelo de 309B, lo que evita depender de nodos SXM con NVLink.

## Benchmarks y rendimiento

Medidos en 2x RTX PRO 6000 Blackwell Max-Q a 300 W, PCIe, TP2, carga de 20 agentes con prompts de ~46K tokens y ratio prefill:decode de 61:1. Base = imagen estandar de vLLM con ajustes del vendor hasta donde caben en dos tarjetas (solo texto, KV bf16, contexto 262K).

| Configuracion | Prefill 46K, 1 stream (tok/s) | TTFT 46K | Decode 46K, 1 stream | 46K, 4 streams: prefill / decode | 100K, 4 streams: prefill / decode | Fan-out 20 agentes | GSM8K-200 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base (imagen estandar) | 6.230 | 7,4 s | 87-94 | 12.588 / 263 | no disponible | 346 s | 98,0% |
| + split-KV para verificacion | 6.130 | 7,5 s | 156-164 | 12.340 / 335 | no disponible | 344 s | 98,5% |
| + 3 tokens de borrador en vez de 7 | 6.160 | 7,4 s | 168-175 | 12.320 / 386 | no disponible | no disponible | no disponible |
| + tiles de prefill anchos, KV en CPU | 8.460 | 5,4 s | 158-175 | 16.873 / 385 | no disponible | 97,9 s | 98,5% |
| + todas las modalidades, cache KV FP8 | 8.210 | 5,6 s | 180-188 | 16.413 / 397 | no disponible | 92,0 s | 98,5% |
| + un programa por verificacion completa | 8.337 | 5,5 s | 187-191 | 16.608 / 412 | 13.334 / 348 | 92,3 s | 99,0% |
| + MoE W4A8-FP8 (Marlin) | 9.532 | 4,8 s | 184-199 | 18.964 / 411 | 14.757 / 367 | 80,7 s | 98,5% |
| + kernel de atencion de prefill propio (por defecto) | 10.177 | 4,5 s | 189-193 | 20.514 / 416 | 16.840 / 366 | 76,8 s | 98,0% |

Configuracion por defecto: 2,1x la velocidad de decodificacion y 1,6x la de prefill de la base. Decodificacion plana de 2K a 46K y 131 tok/s a 180K. Probado y descartado en este hardware: MoE MXFP4 de b12x en solitario (+15% prefill, -45% decode a 4 streams), MTP en lugar de DFlash, chunks de prefill de 8192 tokens (pool KV de 467K a 293K), all-reduce propio o FlashInfer (las reducciones de 32 MB estan limitadas por PCIe), kernels fused-attention SM120 192x128 de FlashInfer (inalcanzables desde los wrappers 0.6.18/0.7.0), FP8 QK en el kernel de atencion (-8% tiempo, 7x error) y 2 CTAs/SM (spills).

## Requisitos de hardware

- VRAM: 2x 96 GB (RTX PRO 6000 Blackwell, sm_120). Los pesos oficiales son MXFP4 en expertos y FP8 en densas; el pool KV FP8 ocupa 479K tokens con todos los encoders cargados.
- GPU recomendadas: exclusivamente RTX PRO 6000 Blackwell (sm_120) segun la receta; requiere los kernels y parches incluidos para esa arquitectura.
- Consumer GPU: no cabe en ninguna GPU de consumo; el modelo tiene 309B parametros totales y la receta asume dos tarjetas de 96 GB.
- Despliegue: vLLM con la imagen propia del repositorio (`recipe/docker/build.sh`), tensor-parallel 2, backend Marlin para el MoE y DFlash como drafter. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Interconexion: PCIe sin NVLink; el autor senala que las reducciones de 32 MB estan limitadas por el enlace y que NCCL ya esta en el suelo del mismo.
- Throughput y latencia: 10.177 tok/s de prefill a 46K con un stream y TTFT de 4,5 s; 189-193 tok/s de decode a 46K con un stream; 20.514 / 416 tok/s con 4 streams a 46K; 131 tok/s de decode a 180K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash (esta receta, W4A8 + KV FP8) | 309B totales / 15B activos | 512K | MIT | 2x RTX PRO 6000, vLLM TP2 | 10.177 tok/s prefill, 189-193 tok/s decode a 46K, GSM8K-200 98,0% |
| MiMo-V2.6-Flash-MOPD (checkpoint oficial) | 309B totales / 15B activos | no disponible en la informacion | no disponible en la informacion | requiere receta de serving | Base de esta cuantizacion; pesos no redistribuidos aqui |
| vLLM estandar (misma maquina, ajustes del vendor) | 309B totales / 15B activos | 262K | MIT (vLLM) | 2x RTX PRO 6000, vLLM TP2 | 6.230 tok/s prefill, 87-94 tok/s decode a 46K, solo texto, KV bf16, GSM8K-200 98,0% |

No se dispone en la informacion proporcionada de datos de otros modelos de la misma categoria (por ejemplo, otros MoE abiertos de ~300B) para una comparacion cuantitativa.

## Limitaciones y advertencias

- Es una receta de serving, no un modelo: los pesos no se redistribuyen; hay que descargar el checkpoint oficial de XiaomiMiMo/MiMo-V2.6-Flash-MOPD y aplicar la cuantizacion de runtime.
- Dependencia fuerte de hardware concreto: sm_120, dos RTX PRO 6000 de 96 GB y PCIe. Los kernels y parches no estan validados en otras arquitecturas segun la informacion disponible.
- El repositorio tiene 0 descargas y 16 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-09-22) sin adopcion amplia documentada.
- Riesgo de alucinacion: no se documenta en la informacion disponible; aplican los riesgos habituales de un LLM de este tamano.
- Sesgos: no se documentan en la informacion disponible.
- Idiomas: no disponibles en la model card; no se puede confirmar cobertura multilingue.
- Tool calling: el parser de streaming tiene una limitacion conocida. Un valor de cadena que contenga un opener de parametro sin cerrar (por ejemplo, un documento que diga "type `<parameter=` seguido del nombre") termina en el opener en ambos modos; la correccion del 2026-10-19 garantiza que streaming y no-streaming coincidan, no que el valor se preserve completo. Ademas, bajo esquemas que admiten string y numero a la vez, las cadenas con forma de numero se tratan como cadenas (vLLM #62254).
- La ventana anunciada es de 512K, pero los benchmarks publicados se tomaron a 256K; el rendimiento a 512K no esta medido en la informacion disponible.
- Licencia MIT en el repositorio de la receta; conviene verificar por separado la licencia del checkpoint base de Xiaomi antes de uso comercial.

## Enlaces

- Repositorio de la receta: https://huggingface.co/diffbot/MiMo-V2.6-Flash-RL-FP8KV-W4A8-2x-RTX-PRO-6000
- Modelo base (MOPD): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- Modelo base alternativo (RL): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Imagen de referencia de vLLM: vllm/vllm-openai:mimo-v26-x86_64-cu130
- Issues y PRs de vLLM citados: #58019, #62443, #62254, #62252
