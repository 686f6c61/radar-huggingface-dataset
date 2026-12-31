# FlagRelease/Qwen3.8-27B-BF16-metax-FlagOS

## Resumen

Qwen3.8-27B-BF16-metax-FlagOS es la adaptacion oficial para aceleradores MetaX (familia C550) del modelo vision-lenguaje Qwen3.8-27B de Alibaba, publicada por el consorcio FlagRelease dentro del proyecto FlagOS. El repositorio contiene los pesos completos en BF16 (55,6 GB repartidos en 18 shards safetensors) junto con scripts e imagenes de contenedor que permiten desplegar el modelo sobre chips MetaX en el mismo dia del lanzamiento del modelo original ("Day 0").

El modelo resuelve un problema concreto de infraestructura: ejecutar un VLM de 27.781 millones de parametros con calidad numerica equivalente a la referencia NVIDIA sobre hardware no-CUDA, sin reescribir el stack de inferencia. FlagOS aporta el compilador FlagTree, la libreria de operadores FlagGems, el plugin vllm-plugin-fl y la capa de comunicacion FlagCX, de modo que el mismo artefacto puede servir sobre 11 familias de chips distintas.

Es relevante ahora porque la adaptacion cubre por primera vez plataformas ARM de borde con una variante W4A8 de bajo bit, y porque las metricas publicadas (MMBench_en 91,3 frente a 90,9 del baseline NVIDIA; MMStar 79,33 frente a 79,47) muestran una alineacion de precision casi exacta entre stacks. La licencia Apache 2.0 y el soporte de chino e ingles lo hacen utilizable en produccion comercial sin restricciones de peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (familia Qwen3.5, transformer multimodal; detalles internos no disponibles) |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de servidor de referencia (`--max-model-len 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | BF16 (este repo); FP8 en NVIDIA y Moore Threads; W4A8 en plataformas ARM de borde; GGUF no disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (18 shards, 55,59 GB en BF16) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna mas alla de identificar el modelo como vision-lenguaje de la familia qwen3_5 y confirmar que procesa entradas de texto e imagen en el mismo endpoint de chat completions (`image_url` con data URI base64). El conteo de parametros del Hub (27.781.427.952) incluye, por tanto, tanto el backbone de lenguaje como el codificador visual, aunque el reparto entre ambos no se detalla. Tampoco se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF, DPO o RL con verificacion.

La innovacion tecnica destacable de este artefacto no esta en el modelo sino en su capa de portabilidad. FlagOS sustituye los operadores CUDA por implementaciones de FlagGems y compila con FlagTree, y la receta de despliegue desactiva explicitamente un conjunto de kernels (`mm`, `mm_out`, `bmm`, `bmm_out`, `w8a8_dynamic_per_token_linear`, `linear`, `mul`, `mul_out`, `addmm`, `copy`, `copy_`) mediante `VLLM_FL_FLAGOS_BLACKLIST` para caer a las rutas nativas de MetaX cuando estas rinden mejor. El servidor se lanza con vLLM 0.24.0 sobre MACA 3.8.1.3, con `--data-parallel-size 2 --tensor-parallel-size 2` sobre cuatro GPU MetaX C550 de 64 GB, `--max-num-seqs 64` y `--gpu-memory-utilization 0.90`, con captura de CUDA graphs limitada a tamano 8.

## Capacidades

- Generacion de texto en chino e ingles con un modelo de ~27,8 B de parametros.
- Comprension de imagenes: descripcion de contenido visual, preguntas y respuestas sobre imagenes y tareas multimodales (MMBench_en, MMStar).
- Razonamiento de nivel experto: la evaluacion GPQA_Diamond alcanza 89,34 en la version MetaX.
- Razonamiento de sentido comun y narrativo multi-paso: MuSR_Murder_Mysteries con 75,6.
- Servido como API compatible con OpenAI (`/v1/chat/completions`), lo que habilita tool calling y function calling en cualquier cliente que hable ese protocolo; la model card no detalla esquemas de tools nativos.
- Integracion con clientes de terceros: se documenta explicitamente la conexion con AnythingLLM.
- Variante de bajo bit W4A8 para plataformas ARM de borde, orientada a despliegue en dispositivo.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo atiende conversaciones multi-turno con hasta 32.768 tokens de contexto en el servidor de referencia, aceptando capturas o fotos del producto enviadas como `image_url` en base64, de modo que el usuario puede preguntar sobre una imagen dentro del mismo hilo.
- Analisis documental con imagenes: extraccion y descripcion de contenido de capturas, formularios o graficos combinando el encodificador visual con el razonamiento textual, sin pipeline OCR separado.
- Asistente de codigo y soporte tecnico en chino e ingles: el modelo cubre ambos idiomas de forma nativa y se expone por API OpenAI-compatible, por lo que se integra en IDE o bots internos sin adaptadores adicionales.
- Despliegue soberano sobre hardware no-CUDA: el valor diferencial del repo es ejecutar un VLM de 27,8 B en aceleradores MetaX, Ascend, Kunlunxin, Hygon o Iluvatar CoreX con una sola receta de contenedor, algo critico en entornos con requisitos de localizacion de infraestructura.
- Inferencia en el borde con ARM: la version W4A8 de FlagOS permite llevar el modelo a plataformas ARM edge para tareas de inspeccion visual o asistencia en campo con conectividad limitada.
- Evaluacion comparativa de stacks: los scripts y la imagen `vllm0.24.0-metax-maca3.8.1.3:qwen3.8-27b-metax-20261215` permiten reproducir la comparativa frente al baseline NVIDIA y validar la paridad numerica antes de migrar cargas de produccion.
- Razonamiento cientifico asistido: con 89,34 en GPQA_Diamond, el modelo es adecuado como base para asistentes de preguntas de posgrado en fisica, quimica o biologia, siempre con revision humana.

## Benchmarks y rendimiento

| Metrica | Qwen3.8-27B-Nvidia-Origin | Qwen3.8-27B-Metax-FlagOS |
|---|---:|---:|
| MMBench_en | 90,9 | 91,3 |
| MMStar | 79,47 | 79,33 |
| MuSR_Murder_Mysteries | no disponible | 75,6 |
| GPQA_Diamond | no disponible | 89,34 |

El baseline NVIDIA procede de FlagEval (https://flageval.baai.ac.cn/#/eval/detail?id=3880). No se publican resultados para HumanEval, GSM8K, MMLU ni otros benchmarks de texto en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: 55,59 GB de pesos mas cache KV; la receta oficial usa 4 GPU MetaX C550 de 64 GB con `--gpu-memory-utilization 0.90` y paralelismo DP=2 / TP=2.
- GPU recomendadas: MetaX C550 64GB (configuracion validada). En el ecosistema FlagOS se citan tambien NVIDIA, Moore Threads, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, Enflame, Sunrise y T-Head, con FP8 en NVIDIA y Moore Threads y BF16 en el resto.
- GPU de consumo: no cabe en una GPU consumer de 24 GB en BF16; se requiere la variante W4A8 o cuantizacion adicional, cuya huella exacta no se documenta.
- Host: memoria del sistema >= 512 GB, disco >= 60 GB para los pesos (18 shards safetensors, 55,59 GB en BF16), con aviso de amplificacion de bloques sobre NFS.
- Software: driver 3.8.1 (mx-smi 2.3.1), MACA 3.8.1.3, FlagTree 3.6.0, FlagGems 5.5.0.dev0, plugin-FL 0.3.0, vLLM 0.24.0.
- Opciones de despliegue: imagen Docker `harbor.baai.ac.cn/flagrelease-public/vllm0.24.0-metax-maca3.8.1.3:qwen3.8-27b-metax-20261215` con vLLM; descarga de pesos via ModelScope. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | Qwen3.8-27B-BF16-metax-FlagOS | Qwen3.8-27B (baseline NVIDIA) | Otras adaptaciones FlagOS (11 chips) |
|---|---|---|---|
| Parametros | 27,78 B | 27,78 B | 27,78 B |
| Precision | BF16 | FP8 (NVIDIA, Moore Threads) | BF16; W4A8 en ARM edge |
| Contexto | 32.768 en la receta | no disponible | 32.768 en la receta |
| MMBench_en | 91,3 | 90,9 | no disponible |
| MMStar | 79,33 | 79,47 | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (modelo base) | Apache 2.0 (modelo base) |
| Disponibilidad | Hub FlagRelease, 64 descargas | FlagEval / release oficial | Contenedores FlagOS |

No se dispone de datos de modelos comparables de otros fabricantes (por ejemplo, alternativas de 27-32 B con vision) en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada a chino e ingles; no se declara soporte de castellano ni de otros idiomas.
- La model card corresponde a una adaptacion de hardware: no documenta sesgos del modelo, datos de entrenamiento, ni filtros de seguridad.
- Riesgo de alucinacion no cuantificado; en tareas factuales y de razonamiento cientifico conviene validacion humana.
- La variable `VLLM_FL_FLAGOS_BLACKLIST` de la receta oficial excluye numerosos operadores de FlagGems: reproducir el rendimiento exige respetar esa lista, y cambios en ella pueden degradar precision o velocidad.
- Requisitos de host elevados (>= 512 GB de RAM) y aviso de amplificacion de bloques en NFS al copiar los 18 shards.
- La variante W4A8 para ARM edge no publica metricas de calidad: hay que asumir perdida de precision no medida.
- El nombre "Qwen3.8" no corresponde a una nomenclatura oficial conocida de Alibaba; conviene verificar la version y el linaje del checkpoint antes de usarlo en produccion.
- Repositorio con 64 descargas y 0 likes: validacion comunitaria escasa, sin issues de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-27B-BF16-metax-FlagOS
- Evaluacion de referencia FlagEval: https://flageval.baai.ac.cn/#/eval/detail?id=3880
- AnythingLLM: https://anythingllm.com/
- Repositorio de pesos (descarga via ModelScope): `modelscope download --model FlagRelease/Qwen3.8-27B-BF16-metax-FlagOS`
- Imagen de contenedor: `harbor.baai.ac.cn/flagrelease-public/vllm0.24.0-metax-maca3.8.1.3:qwen3.8-27b-metax-20261215`
