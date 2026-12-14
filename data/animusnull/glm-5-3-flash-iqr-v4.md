# animusnull/glm-5.3-flash-iqr-v4

## Resumen

GLM-5.3-Flash IQR-V4 es una conversión del modelo zai-org/GLM-5.3-Flash, publicado por Z.AI, a un único contenedor `.rad` para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. Lo desarrolla el usuario animusnull y no es un modelo nuevo, sino una reempaquetación cuantizada del release original en FP8 por bloques. El objetivo es servir un modelo de arquitectura MoE de gran tamaño en cuatro tarjetas de consumo profesional (32 GB cada una) mediante el reparto de los expertos enrutados entre VRAM y memoria de host.

La pieza central es la receta IQR-V4: los expertos enrutados se almacenan como códigos de celosía calculados de 4 bits tras una rotación de Walsh-Hadamard de 128 puntos, con una escala f32 por fila. El tronco denso, las proyecciones MLA y las capas compartidas se guardan como int8 rotado (IQ8R) con una escala por cada 256 columnas. El contenedor incluye además la capa borrador MTP (capa 45) para decodificación especulativa serial nativa.

El contexto servido es de 262.144 tokens y el tamaño del fichero es de 162,6 GiB (174.594.022.936 bytes). Es relevante para quien quiera evaluar modelos MoE grandes en hardware AMD sin depender de CUDA, aunque su utilidad práctica está atada al ecosistema radiance y a un hardware muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (modelo base GLM-5.3-Flash) con atención MLA, proyecciones KDA, indexador DSA y conexiones mHC; capa MTP adicional |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (servido a 262.144) |
| Tipos de cuantizacion | 4 bits (códigos de celosía IQR-V4) en expertos enrutados; int8 rotado (IQ8R) en tronco y proyecciones MLA; pesos restantes en el formato del release (FP8 por bloques); caché KV en i8 o fp8; capa MTP con expertos IQR-V4 y lineales IQ8R |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (contenedor del motor radiance); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención MLA (multi-head latent attention), proyecciones KDA, un indexador DSA y conexiones mHC, según los nombres de módulos citados en la model card. Esta conversión no entrena nada: toma el release FP8 por bloques de Z.AI y aplica una receta de cuantización sin datos de calibración (redondeo al más cercano). Los expertos enrutados pasan a códigos de celosía de 4 bits tras una rotación Walsh-Hadamard de 128 puntos; el tronco denso, las capas feed-forward compartidas y las proyecciones MLA q_a, kv_a, q_b y salida pasan a IQ8R. El resto de pesos (proyecciones y estado KDA, kv_b de MLA, indexador DSA, routers, normas, conexiones mHC, embedding, lm_head y torre de visión) se conservan tal cual venían en el release.

La innovación destacable es la inclusión de la capa borrador MTP (capa 45) para decodificación especulativa serial nativa, con 599 pesos `mtp.*`. El motor redacta en serie, un pase por token borrador, de modo que cada token adicional de profundidad cuesta un pase completo aunque no se acepte. El autor recomienda profundidad 2; a profundidad 3 midió decodificación más lenta que con MTP desactivado (45–58 tokens/s frente a 56–61 en un solo flujo). No se documenta el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con ventana de 262.144 tokens.
- Entrada de imagen: el pipeline es image-text-to-text y la torre de visión está incluida en el contenedor, aunque no se han publicado benchmarks de imagen para este release.
- Tool calling y salida estructurada vía API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`).
- Decodificación especulativa nativa mediante MTP, activable con `num-speculative-tokens`.
- Caché de prefijo (32 GiB configurados en el ejemplo del autor).
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido, visión o audio más allá de lo indicado: no disponible.

## Casos de uso

- Servicio de chat de largo contexto en hardware AMD: con 262.144 tokens de ventana y caché de prefijo, el modelo puede mantener conversaciones o procesar documentos extensos en cuatro Radeon AI PRO R9700, evitando GPUs NVIDIA.
- Análisis de repositorios y documentación técnica: el autor midió divergencia KL sobre posiciones de código, documentación y chat, lo que lo hace apto para tareas de comprensión de código en pipelines internos.
- Procesamiento de documentos largos (hasta 33.000 tokens en las pruebas de calidad): resumen y extracción de información con coherencia verificada y needle-in-a-haystack de 9/10 hasta 116k tokens.
- Backend de agentes con tool calling: la API compatible con OpenAI y la salida estructurada permiten integrarlo en orquestadores de agentes existentes sin adaptadores propietarios.
- Inferencia multimodal ligera: al incluir la torre de visión, puede recibir pares imagen-texto, aunque el autor no ha validado el rendimiento en imagen.
- Despliegue de bajo paralelismo: con `max-num-seqs: 4` y decodificación de 58,4 tokens/s en un flujo, encaja en entornos de pocos usuarios concurrentes donde prima el contexto largo sobre el throughput.
- Evaluación e investigación en cuantización: sirve como referencia para estudiar el impacto de IQR-V4 e IQ8R frente al release FP8, con métricas de KL y acuerdo top-1 publicadas.

## Benchmarks y rendimiento

Calidad frente a una referencia con expertos MXFP4 y tronco FP8 (no el release original):

| Configuración | KL media | Acuerdo top-1 | Perplejidad vs referencia | Documento largo 16k–33k |
|---|---|---|---|---|
| Contenedor, caché latente int8 | 0,149 | 87,14% | x0,985 | 0,084 |
| Contenedor, caché latente fp8 | 0,151 | 87,10% | x0,989 | 0,083 |

Coherencia 20/20; needle in a haystack 9/10 hasta 116k tokens.

Rendimiento en 4x Radeon AI PRO R9700 (gfx1201, PCIe Gen4 x16), Threadripper PRO 3955WX, 512 GB RAM, Radiance 2.2, MTP desactivado:

| Métrica | Valor |
|---|---|
| Decodificación (1 flujo) | 58,4 tokens/s |
| Decodificación 1 / 2 / 3 / 4 flujos | 55,3 / 85,6 / 93,7 / 100,3 tokens/s |
| Prefill 2k / 32k / 128k | 1780 / 2168 / 2102 tokens/s |
| TTFT p50 | 272 ms |

Con MTP a profundidad 3: 45–58 tokens/s en un flujo frente a 56–61 con MTP desactivado. No hay mediciones publicadas a profundidad 2.

## Requisitos de hardware

- VRAM: cuatro GPUs de 32 GB; los expertos enrutados no caben íntegramente y se reparten con `placement: expert_tiered`.
- RAM de host: unos 64 GiB libres para el pool fijado (pinned) de expertos; el sistema de referencia usa 512 GB.
- GPU probadas: 4x Radeon AI PRO R9700 (gfx1201, RDNA4). El motor requiere ROCm y builds con `plugin/glm` para la caché latente int8.
- No cabe en GPU de consumo individual; requiere un nodo multi-GPU AMD.
- Despliegue: motor radiance 2.4.0 o superior (`docker.io/stilldeadcode/radiance:2.4.1`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato `.rad`.
- Latencia y throughput: ver tabla de benchmarks; TTFT p50 de 272 ms y decodificación de 58,4 tokens/s en un flujo con MTP desactivado.
- Configuración del ejemplo: `tp: 4`, `host-pool-mib: 65536`, `max-num-seqs: 4`, `max-model-len: 262144`, `max-num-batched-tokens: 2048`, `kv-cache-dtype: i8`, `prefix-cache-mib: 32768`, `vision-tower-placement: ram`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware |
|---|---|---|---|---|---|
| animusnull/glm-5.3-flash-iqr-v4 | no disponible | 262.144 | IQR-V4 4 bits + IQ8R int8 | MIT | 4x AMD RDNA4 32 GB + 64 GiB RAM host |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | FP8 por bloques | MIT | no disponible |
| Revisión a2d63477 de este repo (sin MTP) | no disponible | 262.144 | IQR-V4 4 bits + IQ8R int8 | MIT | 4x AMD RDNA4 32 GB; 3,7 GiB menos |

No se dispone de datos de benchmarks ni de especificaciones de parámetros de alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor radiance y del hardware AMD RDNA4 con ROCm; no es portable a vLLM, llama.cpp ni Ollama.
- El formato `.rad` no es un formato estándar de pesos; requiere conversión previa si se quiere usar en otro stack.
- Los expertos enrutados no caben en VRAM y se transmiten desde RAM de host, lo que limita el throughput y exige 64 GiB de RAM fijada.
- La cuantización se hizo sin datos de calibración (redondeo al más cercano), lo que puede degradar tareas sensibles; la KL media de 0,149 y el acuerdo top-1 del 87,14% implican divergencia respecto a la referencia.
- La referencia de calidad es una build con expertos MXFP4 y tronco FP8, no el release original de Z.AI; las cifras no son directamente comparables con el modelo base.
- MTP a profundidad 3 rinde peor que sin MTP; el autor recomienda 2, pero no hay mediciones publicadas a esa profundidad.
- La torre de visión está incluida pero no se ha evaluado el rendimiento en imagen; el pipeline image-text-to-text no está validado en este release.
- No hay información sobre idiomas soportados, sesgos ni tasas de alucinación.
- Licencia MIT, lo que permite uso comercial, pero el modelo base y su licencia deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/animusnull/glm-5.3-flash-iqr-v4
- Revisión sin capa MTP: https://huggingface.co/animusnull/glm-5.3-flash-iqr-v4/tree/a2d63477dd
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker del motor: docker.io/stilldeadcode/radiance:2.4.1
