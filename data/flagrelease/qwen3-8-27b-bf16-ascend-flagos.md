# FlagRelease/Qwen3.8-27B-BF16-ascend-FlagOS

## Resumen
Qwen3.8-27B-BF16-ascend-FlagOS es un checkpoint de pesos del modelo vision-lenguaje Qwen3.8-27B publicado por el colectivo FlagRelease dentro de la comunidad FlagOS (众智), impulsada desde BAAI. No es un modelo entrenado desde cero: es una adaptación y validación de despliegue del Qwen3.8-27B original de Alibaba sobre hardware Ascend (Huawei) en precisión BF16, empaquetada junto con una imagen de contenedor y scripts de inferencia listos para usar con SGLang sobre NPU.

El interés del release es de infraestructura más que de modelado: FlagOS coordina la adaptación multi-chip del modelo a 11 aceleradores distintos (T-Head, NVIDIA, Moore Threads, MetaX, Kunlunxin, Ascend, Hygon, Iluvatar CoreX, Tsingmicro, Enflame y Sunrise), con FP8 solo en NVIDIA y Moore Threads y BF16 en el resto, además de una variante W4A8 para plataformas ARM de borde. Este repositorio concreto cubre la ruta Ascend.

El checkpoint tiene 27.781.427.952 parámetros en safetensors (unos 27,8 mil millones) y un tamaño de repositorio de 55,6 GB, coherente con pesos BF16. La model card declara licencia Apache 2.0 e idiomas chino e inglés, y el pipeline no está especificado en la ficha de Hugging Face. Es relevante ahora porque permite ejecutar un VLM de casi 28B en clústeres Ascend sin pasar por CUDA, algo crítico en entornos con restricciones de suministro de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en este repo; FP8 en las rutas NVIDIA y Moore Threads; W4A8 en la variante ARM edge |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 55,6 GB |
| Hardware objetivo | Ascend NPU (imagen con CANN 8.5, PyTorch NPU 2.8, SGLang) |
| Fecha de creacion / actualizacion | 2026-08-14 / 2026-11-16 |
| Descargas / likes | 53 / 0 |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base: el tag de Hugging Face es `qwen3_5` y la model card lo describe como un modelo vision-lenguaje, pero no se especifica número de capas, dimensión oculta, mecanismo de atención, tipo de encoder visual ni si emplea mezcla de expertos. Tampoco se documentan el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí está documentado es el trabajo de adaptación de FlagOS: alineación de precisión y verificación de despliegue multi-chip, con comparación de resultados frente al stack nativo. El servidor se lanza con SGLang sobre dispositivo NPU, con `--reasoning-parser qwen3`, lo que sugiere soporte de modo de razonamiento con etiquetas think en la plantilla de chat. La configuración de referencia usa paralelismo de tensor 16, paralelismo de pipeline 4 y 4 nodos, con `--max-prefill-tokens 32768`, `--chunked-prefill-size 16384` y `--max-running-requests 256`, lo que da una idea del régimen de servicio previsto (alto paralelismo en clúster, no en una sola tarjeta).

## Capacidades
- Generación de texto y razonamiento multimodal: el modelo base es vision-lenguaje, por lo que acepta imágenes además de texto.
- Modo de razonamiento: el servidor se arranca con el parser `qwen3`, lo que indica soporte de cadenas de razonamiento con etiquetas think.
- Comprensión de documentos y escenas: implícita en su naturaleza VLM, aunque no se detallan tareas concretas en la información disponible.
- Multilingüe limitado: chino e inglés declarados explícitamente; otros idiomas no están garantizados.
- Servicio compatible con API OpenAI: el ejemplo de invocación usa `/v1/chat/completions`, lo que facilita integración con clientes existentes.
- Integración con interfaces de chat de terceros: la model card incluye una guía para AnythingLLM.
- Tool calling y uso de agentes: no disponible en la información proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso
- Despliegue en clústeres Ascend: el caso principal del repo es ejecutar el modelo en infraestructura Huawei sin CUDA, usando la imagen FlagOS y los scripts de SGLang incluidos, lo que reduce el tiempo de puesta en marcha a minutos según la model card.
- Análisis de documentos en chino e inglés: al ser un VLM de casi 28B, encaja en extracción de información de facturas, contratos o informes escaneados en entornos empresariales con requisitos de soberanía de datos.
- Asistentes conversacionales de atención al cliente: el endpoint compatible con OpenAI y el soporte de 256 peticiones concurrentes en la configuración de referencia permiten servir múltiples conversaciones por nodo.
- Moderación y descripción de contenido visual: descripción automática de imágenes y clasificación semántica en pipelines de contenido, aprovechando la entrada multimodal.
- Sustitución de GPU en producción: organizaciones con parque Ascend pueden mantener un stack de inferencia homogéneo con el resto de chips soportados por FlagOS, simplificando la operación multi-proveedor.
- Evaluación comparativa de stacks: los benchmarks incluidos (musr_murder_mysteries y GPQA_Diamond) permiten validar que la ruta Ascend no degrada la calidad frente al stack nativo NVIDIA antes de promover a producción.
- I+D en razonamiento: el parser qwen3 y las métricas de GPQA sugieren uso en experimentos de razonamiento de nivel graduate, siempre que se disponga del hardware adecuado.

## Benchmarks y rendimiento

| Metrica | Qwen3.8-27B Nvidia (origin) | Qwen3.8-27B Ascend FlagOS |
|---|---|---|
| musr_murder_mysteries | 76,8 | 76,31 |
| GPQA_Diamond | 90,4 | 89,9 |

La diferencia entre ambos stacks es inferior a 0,5 puntos en las dos métricas publicadas, lo que respalda la afirmación de la model card sobre alineación de precisión. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de tareas multimodales en la información disponible. Tampoco se aportan datos de latencia o throughput medidos.

## Requisitos de hardware
- VRAM/NPU: los pesos BF16 ocupan aproximadamente 55,6 GB, por lo que se necesita al menos esa cantidad de memoria agregada más espacio para KV cache y activaciones. La configuración de referencia usa `--mem-fraction-static 0.87` sobre el total disponible.
- Configuración de referencia: 16 NPU Ascend visibles (`ASCEND_RT_VISIBLE_DEVICES=0..15`), `--tp-size 16`, `--pp-size 4` y `--nnodes 4`, es decir, un despliegue multinodo. No cabe en una sola tarjeta Ascend de 64 GB en BF16 con contexto largo.
- GPU consumer: no es viable en RTX 4090 (24 GB) en BF16. Requeriría cuantización agresiva no publicada en este repo; la variante W4A8 mencionada es para plataformas ARM de borde, no para GPU consumer.
- Opciones de despliegue: SGLang sobre NPU mediante la imagen `harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl-qwen3.8-ascend...`; descarga de pesos vía ModelScope. vLLM, llama.cpp, Ollama y TGI no están documentados para esta ruta.
- Software: Docker 25.0.3, Linux aarch64 (kernel 4.19.90), CANN 8.5, PyTorch NPU 2.8, Python 3.11.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B-BF16-ascend-FlagOS | 27,8B | no disponible | Apache 2.0 | Hugging Face + ModelScope, pesos safetensors |
| Qwen3.8-27B (original, ruta NVIDIA) | 27,8B | no disponible | Apache 2.0 | Referenciado en la model card como baseline de comparación |
| Adaptaciones FlagOS para otros chips | 27,8B | no disponible | Apache 2.0 | Mismo modelo en FP8 (NVIDIA, Moore Threads) y W4A8 (ARM edge) |

No se dispone de datos suficientes para comparar con modelos de otros fabricantes de tamaño similar; la información proporcionada solo permite la comparación interna entre stacks de FlagOS.

## Limitaciones y advertencias
- Idiomas: solo chino e inglés declarados; el rendimiento en castellano u otras lenguas no está validado.
- Contexto: la longitud máxima no se documenta; los parámetros de servicio (`--max-prefill-tokens 32768`) no equivalen necesariamente al contexto máximo del modelo.
- Sesgos y alucinación: no hay información sobre evaluación de sesgos ni tasas de alucinación; al ser un VLM, existe riesgo adicional de describir incorrectamente contenido visual.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8 y de los componentes de la imagen Docker (CANN, SGLang, drivers Ascend) antes de distribuir.
- Dependencia de hardware propietario: la ruta está atada a Ascend y a una imagen concreta; actualizar el stack puede romper la compatibilidad.
- Madurez: 53 descargas y 0 likes indican un artefacto de nicho con poca validación externa; el despliegue requiere 16 NPU y 4 nodos, lo que limita la reproducibilidad.
- Nombres inconsistentes: la tabla de benchmarks usa "Qwen3.8-278" en las cabeceras, probablemente una errata por 27B; conviene verificar cifras contra la fuente original.
- Tool calling, agentes y function calling no están documentados; no deben asumirse en producción sin pruebas.

## Enlaces
- Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-27B-BF16-ascend-FlagOS
- Imagen Docker FlagOS (Harbor BAAI): harbor.baai.ac.cn/flagrelease-public/sglang-plugin-fl-qwen3.8-ascend001-gems5.3.0-treenone-cx0.13.0-pluginnone-vllmnone-cp311-ptnpu28-cann85-a64-25.5.0:202608122129
- Descarga de pesos vía ModelScope: `modelscope download --model FlagRelease/Qwen3.8-27B-BF16-ascend-FlagOS`
- AnythingLLM: https://anythingllm.com/
- Paper, blog o repositorio del modelo base Qwen3.8-27B: no disponible en la información proporcionada.
