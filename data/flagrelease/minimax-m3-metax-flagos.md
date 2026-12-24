# FlagRelease/MiniMax-M3-metax-FlagOS

## Resumen

MiniMax-M3-metax-FlagOS es la adaptación cross-chip de MiniMax-M3 realizada por la comunidad FlagOS (Zhongzhi FlagOS Community) para aceleradores MetaX C550. Se trata de un modelo multimodal de tipo vision-language (tag `minimax_m3_vl`) con 434.531.722.752 parámetros en pesos completos y un repositorio de 451,6 GB en formato safetensors con cuantización MXFP8. La model card sitúa el lanzamiento original de MiniMax-M3 el 1 de junio y lo describe como el primer modelo chino que combina capacidades frontier de código y agentes, contexto ultra-largo de 1M de tokens y multimodalidad nativa.

La innovación técnica declarada es una arquitectura de atención dispersa propietaria denominada MSA, que según la model card reduce el coste de cómputo por token a 1/20 respecto a la generación anterior en contexto de 1M, con una aceleración de 9x en prefilling y 15x en decoding. Esta ficha cubre específicamente la variante Metax-FlagOS, orientada a despliegue en hardware MetaX mediante el stack FlagOS (FlagTree, FlagGems y plugin-FL) sobre vLLM.

La relevancia de esta variante es de infraestructura: permite ejecutar un modelo de más de 400.000 millones de parámetros en aceleradores MetaX con scripts y parámetros preconfigurados, validando la consistencia de resultados frente al stack nativo de NVIDIA en benchmarks públicos como MMBench, MMStar y GPQA Diamond.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención dispersa MSA (según model card); tag de arquitectura `minimax_m3_vl` |
| Parámetros totales | 434.531.722.752 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1M tokens (capacidad declarada del modelo base); el ejemplo de despliegue usa `--max-model-len 40960` |
| Tipos de cuantización | MXFP8 (tag `mxfp8`); el despliegue de ejemplo usa `--dtype bfloat16` con pesos en formato FP8 |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `custom_code` (requiere `--trust-remote-code`) |

## Arquitectura y entrenamiento

La model card describe MiniMax-M3 como un modelo multimodal nativo con una arquitectura de atención dispersa propietaria llamada MSA, diseñada para mantener el coste de cómputo bajo en contextos de hasta 1M de tokens. Los datos disponibles indican que a 1M de contexto el cómputo por token es 1/20 del de la generación anterior, con 9x de aceleración en prefilling y 15x en decoding. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La variante Metax-FlagOS no modifica la arquitectura del modelo: es una adaptación de despliegue que sustituye los kernels nativos por componentes de FlagOS (FlagTree 0.7.0+metax3.6, FlagGems 0.0+gaa32cd100 y plugin-FL 0.5.0-dev@59f94f1) sobre vLLM 0.32.0. El despliegue de referencia emplea 16 aceleradores MetaX C550 en configuración de 2 nodos, con tensor-parallel de 8 y pipeline-parallel de 2, y desactiva explícitamente varios kernels MXFP8 de NVIDIA (Marlin, B12x, Humming, FlashInfer CuteDSL/Cutlass/Trtllm) mediante `VLLM_DISABLED_KERNELS`.

## Capacidades

- Generación de texto y razonamiento en chino e inglés.
- Capacidades frontier de programación y agentes, según la model card (puntuación de 59,0% en SWE-Bench Pro).
- Contexto ultra-largo de hasta 1M de tokens con la atención dispersa MSA.
- Multimodalidad nativa de visión: el ejemplo de invocación acepta imágenes en base64 mediante `image_url` en el endpoint compatible con OpenAI.
- Ejecución autónoma de tareas de larga duración: la model card cita una reproducción autónoma de un paper premiado en ICLR durante casi 12 horas y la optimización de un kernel FP8 GEMM de 7,6% a 71,3% de utilización en unas 24 horas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana declarada de 1M de tokens, lo que permite mantener el historial completo de un cliente sin resúmenes intermedios; el despliegue de ejemplo limita a 40.960 tokens por motivos de memoria.
- Generación y revisión de código en producción: con un 59,0% en SWE-Bench Pro según la model card, es adecuado para tareas de resolución de issues y parcheo de repositorios; se integraría como servicio vLLM expuesto por HTTP compatible con OpenAI.
- Agentes autónomos de larga duración: la capacidad demostrada de ejecutar tareas durante horas permite usarlo en bucles de investigación o ingeniería con múltiples pasos y verificación intermedia.
- Procesamiento de documentos con visión: el soporte de entrada de imágenes y la puntuación declarada en OmniDocBench lo hacen apto para extracción de información de documentos escaneados, tablas e informes.
- Análisis de repositorios completos: el contexto de 1M tokens permite cargar codebases extensos para búsqueda, refactorización y explicación de arquitectura sin troceado agresivo.
- Despliegue en infraestructura no NVIDIA: el caso de uso diferencial de esta variante es ejecutar un modelo de más de 400.000 millones de parámetros en clústeres MetaX C550 mediante el contenedor FlagOS y vLLM, evitando dependencia de CUDA.
- Evaluación comparativa de stacks: la variante incluye validación de consistencia frente al stack nativo de NVIDIA en MMBench, MMStar y GPQA Diamond, útil para equipos que migran cargas de inferencia entre proveedores de aceleradores.

## Benchmarks y rendimiento

| Métrica | MiniMax-M3-Nvidia-Origin | MiniMax-M3-Metax-FlagOS |
|---|---:|---:|
| MMBench_en | 91,4 | 91,0 |
| MMStar | 67,33 | 67,17 |
| GPQA_Diamond | no disponible | 78,24 |
| SWE-Bench Pro | 59,0 (dato de la model card para M3) | no disponible |
| OmniDocBench | superior a Gemini 3.1 Pro (según model card, sin cifra) | no disponible |

La línea base de NVIDIA procede de FlagEval (enlace en la sección de enlaces). No se han publicado en la información disponible resultados adicionales de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra directa; el repositorio de pesos ocupa 451,6 GB en MXFP8, por lo que la inferencia requiere agregar memoria de activaciones y caché KV. El despliegue de referencia usa 16 aceleradores MetaX C550 con `--gpu-memory-utilization 0.92`.
- GPU recomendadas: MetaX C550 en configuración de 16 unidades (2 nodos, tensor-parallel 8, pipeline-parallel 2). Para el modelo base, la model card solo menciona la línea base NVIDIA sin especificar modelo de GPU.
- GPU de consumo: no cabe en GPU de consumo; 434.531 millones de parámetros y 451,6 GB de pesos exceden cualquier tarjeta individual.
- Opciones de despliegue: vLLM 0.32.0 con plugin-FL y FlagGems sobre el contenedor `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minimax-m3-metax-20261218`. No se documenta soporte de llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponible. La model card cita aceleraciones relativas de 9x en prefilling y 15x en decoding respecto a la generación anterior gracias a MSA, pero sin valores absolutos.
- Parámetros de servicio del ejemplo: `--max-model-len 40960`, `--block-size 128`, `--max-num-seqs 32`, `--max-num-batched-tokens 8192`, `--no-enable-prefix-caching`, `--disable-custom-all-reduce`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3-metax-FlagOS | 434.531.722.752 | 1M (declarado) | Sí (visión) | Apache 2.0 | Hugging Face y ModelScope (FlagRelease) |
| MiniMax-M3-Nvidia-Origin | no disponible | 1M (declarado) | Sí (visión) | Apache 2.0 (según model card) | Línea base de FlagEval |
| GPT-5.5 | no disponible | no disponible | no disponible | propietaria | API |
| Gemini 3.1 Pro | no disponible | no disponible | no disponible | propietaria | API |
| Opus 4.7 | no disponible | no disponible | no disponible | propietaria | API |

La model card sitúa a M3 por encima de GPT-5.5 y Gemini 3.1 Pro en SWE-Bench Pro (59,0%) y cercano a Opus 4.7, y por encima de Gemini 3.1 Pro en OmniDocBench. No se dispone de datos de parámetros ni de contexto de los modelos propietarios citados.

## Limitaciones y advertencias

- Idiomas: solo se declaran chino e inglés; el rendimiento en castellano u otras lenguas no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible; como en cualquier modelo generativo, requiere verificación en tareas factuales.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo requiere `--trust-remote-code` y carga código personalizado (`custom_code`), lo que implica revisar el código del repositorio antes de desplegarlo en producción.
- Dependencia de hardware específico: esta variante está adaptada a MetaX C550 y al stack FlagOS; el despliegue en otras plataformas debe usar la versión correspondiente del modelo.
- El ejemplo de despliegue limita la longitud de contexto a 40.960 tokens, muy por debajo del 1M declarado, por lo que la ventana completa exige configuración adicional y probablemente más memoria.
- El despliegue de referencia desactiva numerosos kernels MXFP8 y aplica listas negras de operadores de FlagGems, lo que puede afectar al rendimiento frente al stack nativo.
- El repositorio tiene 15 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El tamaño del repositorio (451,6 GB) y la necesidad de 16 aceleradores implican un coste de infraestructura elevado y descargas largas.
- No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO).

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniMax-M3-metax-FlagOS
- FlagEval (línea base NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=4164
- AnythingLLM: https://anythingllm.com/
- Contenedor FlagOS: harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:minimax-m3-metax-20261218
