# FlagRelease/Qwen3.8-27B-BF16-hygon-FlagOS

## Resumen

Qwen3.8-27B es un modelo de visión y lenguaje (VLM) de código abierto publicado por Alibaba, adaptado al ecosistema FlagOS por la comunidad Zhongzhi (众智) de BAAI para su ejecución en aceleradores Hygon DCU. El repositorio FlagRelease/Qwen3.8-27B-BF16-hygon-FlagOS contiene los pesos en BF16 (27.781.427.952 parámetros, 55,6 GB en el Hub) junto con scripts de despliegue y una imagen de contenedor lista para vLLM sobre la pila FlagOS (FlagTree 0.6.1, FlagGems 5.0.2, plugin-FL 0.1.1).

El modelo resuelve dos necesidades: por un lado, tareas multimodales de imagen y texto en chino e inglés; por otro, la portabilidad entre silicios, ya que la adaptación Day 0 cubre 11 fabricantes de chips (NVIDIA, Ascend, Hygon, Kunlunxin, Moore Threads, MetaX, Iluvatar CoreX, T-Head, Tsingmicro, Enflame y Sunrise), con soporte FP8 en NVIDIA y Moore Threads y BF16 en el resto. El contexto configurado en la guía de despliegue es de 262.144 tokens y la licencia es Apache 2.0.

Su relevancia actual es que permite validar el rendimiento de un modelo fronterizo de 27B sobre hardware no NVIDIA (en la guía, 2× Hygon DCU BW1100 de 144 GB con tensor parallelism 2) sin reescribir el stack de inferencia, manteniendo métricas de benchmark comparables a la ejecución nativa en NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (tag `qwen3_5`); número de capas y cabezas no disponible |
| Parametros totales | 27.781.427.952 (27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (`--max-model-len 262144` en la guía) |
| Tipos de cuantizacion | BF16 (pesos de este repo); FP8 en NVIDIA y Moore Threads vía FlagOS; W4A8 en versiones edge ARM |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 archivos, 51,8 GiB en disco, 55,6 GB de repo) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de identificarla como Qwen3.8-27B, un modelo de visión-lenguaje de 27,8B parámetros. El tag del Hub `qwen3_5` sugiere la familia Qwen3.5, pero no se detallan capas, mecanismos de atención, número de expertos ni si se emplea decodificación especulativa o atención lineal. La inferencia multimodal se realiza mediante la API compatible con OpenAI de vLLM, con mensajes que combinan `text` e `image_url` en base64.

Tampoco se publican datos sobre el corpus de entrenamiento (número de tokens, composición, fases de RLHF o DPO). Lo que sí se documenta es el trabajo de adaptación de FlagOS: alineación de precisión y verificación de despliegue sobre 11 tipos de acelerador, con una versión W4A8 de baja precisión para plataformas ARM edge. La guía incluye variables de entorno específicas de Hygon (`VLLM_FL_HYGON_CUSTOM_AR=2`, `VLLM_FL_USE_FLASH_PREFILL_ONE_SEQ=1`, `VLLM_SPARSE_THRESHOLD=0.01`) y una lista blanca de kernels FlagGems (cos, cumsum, fill, full, gather, gt, le, lt, max, mul, sin, softmax, to, where, zeros, zeros_like).

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Comprensión de imágenes: la guía muestra una petición con `image_url` en base64 y pregunta "describe el contenido de esta imagen".
- Modo de razonamiento: el servidor se arranca con `--reasoning-parser qwen3`, lo que implica soporte de cadenas de razonamiento (etiquetas think) separadas de la respuesta final.
- Puntuación alta en razonamiento científico y de sentido común: GPQA Diamond 90,91 y MuSR Murder Mysteries 78,31 en la ejecución Hygon.
- Capacidades visuales medidas con MMBench-en (91,3) y MMStar (80,6).
- Compatibilidad con clientes OpenAI: se documenta la integración con AnythingLLM y con `curl` sobre `/v1/chat/completions`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponibles en la información proporcionada.
- Audio: no disponible.

## Casos de uso

- Atención al usuario multimodal en chino e inglés: el modelo gestiona peticiones que mezclan texto e imágenes en una única conversación; con 262.144 tokens de contexto se pueden adjuntar manuales, capturas o informes extensos sin truncar.
- Documentación técnica asistida por imagen: interpretación de diagramas, capturas de pantalla o figuras de papers y generación de explicaciones en chino o inglés, desplegando vLLM en local con el contenedor FlagOS.
- Asistentes internos sobre AnythingLLM: la model card incluye una guía paso a paso para conectar el endpoint `localhost:8000` a AnythingLLM, lo que permite un chatbot corporativo sobre documentos sin salida a la nube.
- Verificación de razonamiento científico: con GPQA Diamond 90,91 en la variante Hygon, es utilizable para resolución de preguntas de nivel posgrado en ciencias como paso previo a revisión humana.
- Evaluación de portabilidad de modelos: sirve como referencia para equipos que quieran migrar inferencia de formato VLM a aceleradores no NVIDIA manteniendo el mismo servidor vLLM y las mismas métricas.
- Benchmarking comparado de stack: el par de métricas NVIDIA-Origin frente a Hygon-FlagOS (MMBench-en 90,9 vs 91,3; MMStar 79,47 vs 80,6) permite auditar la calidad numérica de la pila FlagOS en un clúster propio.
- Generación en long-context sobre corpus largos: con 262K tokens se pueden analizar contratos o informes extensos acompañados de imágenes, aunque el throughput con `--no-enable-prefix-caching` será menor.

## Benchmarks y rendimiento

| Metrica | Qwen3.8-27B-Nvidia-Origin | Qwen3.8-27B-Hygon-FlagOS |
|---|---:|---:|
| MMBench-en | 90,9 | 91,3 |
| MMStar | 79,47 | 80,6 |
| MuSR Murder Mysteries | no disponible | 78,31 |
| GPQA Diamond | no disponible | 90,91 |

La referencia NVIDIA proviene de FlagEval (id 3880). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Los pesos BF16 ocupan 51,8 GiB en disco (33 archivos); en memoria unificada o repartida requieren al menos ~55 GB de VRAM/HBM sumando activaciones y caché KV.
- Configuración de referencia probada: 2× Hygon DCU BW1100 de 144 GB con tensor parallelism 2, `--gpu-memory-utilization 0.925`, `--max-num-batched-tokens 8192` y `--max-model-len 262144`.
- No es desplegable en una GPU consumer de 24 GB en BF16 ni a contexto largo; harían falta versiones cuantizadas (FP8 en NVIDIA/Moore Threads, W4A8 en ARM edge) no presentes en este repo.
- Despliegue: vLLM 0.20.0 sobre PyTorch 2.10 y DTK 2604 (imagen `qwen3.8-27b-hygon001-...-vllm0.20.0-cp310-pt210-dtk2604-x64-6.3.30-v1.4.1a`).
- Clientes compatibles: API OpenAI (`/v1/chat/completions`), AnythingLLM.
- Latencia y throughput no disponibles: la model card no publica cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (este repo, Hygon-FlagOS) | 27,8B | 262.144 | MMBench-en 91,3; MMStar 80,6; MuSR 78,31; GPQA Diamond 90,91 | Apache 2.0 | Hugging Face + contenedor FlagOS |
| Qwen3.8-27B-Nvidia-Origin | no disponible | no disponible | MMBench-en 90,9; MMStar 79,47 | Apache 2.0 (según repo) | Referencia FlagEval |
| Otros modelos de la categoría VLM ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- No se describen sesgos ni estrategias de mitigación; el modelo hereda los del corpus de Alibaba, cuyas características no se publican aquí.
- Riesgo de alucinación propio de modelos generativos; con contexto de 262K y sin prefix caching (`--no-enable-prefix-caching`), el coste por petición recomputada es alto y puede incentivar prompts más cortos de lo óptimo.
- La licencia Apache 2.0 permite uso comercial, pero la model card no cubre restricciones adicionales de datos o de terceros.
- Pese a ser "version align-precisión" en Hygon, las variaciones frente a NVIDIA (MMBench-en +0,4; MMStar +1,13) indican que la equivalencia numérica no es exacta.
- El despliegue está fuertemente acoplado a Hygon DTK 2604 y a las variables de entorno de FlagOS; cambiar de acelerador requiere otra imagen de contenedor.
- Algunos benchmarks (GPQA Diamond, MuSR) solo tienen dato en la variante Hygon, por lo que no hay línea base NVIDIA para compararlas.
- No se documenta soporte de tool calling ni de agentes; no es recomendable asumir estas capacidades sin pruebas propias.
- El repositorio todavía tiene un uso muy bajo (27 descargas, 0 likes), por lo que no hay comunidad que haya validado el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen3.8-27B-BF16-hygon-FlagOS
- FlagEval (referencia NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3880
- AnythingLLM (cliente documentado): https://anythingllm.com/
