# FlagRelease/Qwen4-35B-A3B-BF16-zhenwu-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo publicado por Alibaba Qwen que acepta entradas de texto, imagen y vídeo, activa aproximadamente 3B de parámetros por token y soporta una ventana de contexto de 1M tokens. La variante aquí documentada, FlagRelease/Qwen4-35B-A3B-BF16-zhenwu-FlagOS, es una adaptación del repositorio original realizada por la comunidad Zhongzhi FlagOS para su despliegue sobre el stack unificado multi-chip FlagOS, con validación de consistencia frente a vLLM 0.32 nativo sobre los mismos pesos.

El modelo emplea una arquitectura híbrida que combina atención lineal y atención dispersa (sparse attention), orientada a flujos de trabajo de agentes de horizonte largo y tareas especializadas. Según la model card, obtiene 61.8 en DeepSWE v1.1 y 57.9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y, en la mayoría de benchmarks evaluados, a Qwen3.8-27B e Inkling2 Mini.

La relevancia de esta ficha concreta reside en su empaquetado: FlagOS ha publicado 11 variantes de despliegue para 10 chips distintos (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Iluvatar, AMD y Mac ARM), cubriendo desde BF16 hasta cuantizaciones de 4 bits. El repositorio pesa 113.7 GB y contiene 31 shards safetensors en BF16, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa), multimodal nativo |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M tokens (nativo); el ejemplo de despliegue arranca con `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (esta variante); el ecosistema FlagOS incluye W4A16, W8A8 y W4A8 en otras builds |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (31 shards, ~106 GB / 105,84 GiB en BF16) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) con 56,8B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representación propia de un modelo mucho mayor. La arquitectura combina atención lineal con atención dispersa, un diseño híbrido pensado para sostener contextos de hasta 1M tokens y flujos de agentes de horizonte largo sin el coste cuadrático de la atención densa completa. El modelo es multimodal nativo: procesa texto, imagen y vídeo dentro del mismo stack.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; esa información no está disponible en la documentación proporcionada. La innovación técnica destacable documentada es la arquitectura híbrida de atención y el soporte de contexto de 1M tokens, junto con el índice disperso configurable (`--sparse-indexer-topk-backend`) expuesto en el servidor vLLM. La variante FlagOS añade una capa de portabilidad multi-chip mediante FlagTree, FlagGems y vllm-plugin-FL, validada contra vLLM 0.32 nativo sobre los mismos pesos y plantilla.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta texto, imagen y vídeo como entrada.
- Razonamiento matemático: 93,8 en Math_500 con la build nativa NVIDIA.
- Razonamiento científico y de conocimiento: 84,85 en GPQA_Diamond (build nativa).
- Comprensión visual: 93,2 en MMBench_en y 79,93 en MMStar (build nativa).
- Ingeniería de software: 61,8 en DeepSWE v1.1 según resultados oficiales de Qwen.
- Automatización de tareas y agentes: 57,9 en AutomationBench-AA, con soporte declarado para flujos de agentes de horizonte largo.
- Contexto largo: ventana nativa de 1M tokens, adecuada para documentos extensos y bases de conocimiento.
- Multilingüismo limitado a chino e inglés según los metadatos del repositorio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos: con 1M tokens de contexto nativo, el modelo puede ingerir informes anuales, expedientes completos o corpus normativos en una sola pasada sin troceado agresivo, manteniendo coherencia entre secciones distantes.
- Bases de conocimiento empresariales: la combinación de contexto largo y multimodalidad permite indexar documentación con tablas, capturas e imágenes y responder consultas que cruzan texto y material visual.
- Automatización de tareas de oficina: el rendimiento en AutomationBench-AA (57,9) lo hace adecuado para orquestar flujos multi-paso sobre herramientas corporativas, con la ventaja de activar solo 3B parámetros por token y abaratar el coste por paso.
- Agentes de ingeniería de software: la puntuación de 61,8 en DeepSWE v1.1 respalda su uso en pipelines de resolución de issues, generación de parches y revisión asistida, integrándolo en CI/CD mediante el servidor vLLM compatible con API OpenAI.
- Procesamiento de vídeo para monitorización o análisis de contenido: la entrada de vídeo nativa permite resumir grabaciones, extraer eventos y generar descripciones estructuradas sin un pipeline separado de visión.
- Despliegue en infraestructura heterogénea: gracias a las 11 variantes de FlagOS para 10 chips (incluidos Ascend, Hygon, Kunlunxin y Mac ARM en W4A8), una organización puede servir el mismo modelo en centros de datos con aceleradores distintos o en endpoints personales.
- Atención al cliente multilingüe (chino/inglés): conversaciones multi-turno con contexto largo para historiales extensos, limitado a los dos idiomas soportados.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B-Nvidia-Origin (vLLM 0.32) | Qwen4-35B-A3B-Zhenwu-FlagOS |
|---|---|---|
| Math_500 | 93,8 | 91,8 |
| GPQA_Diamond | 84,85 | 82,8 |
| MMBench_en | 93,2 | 92,7 |
| MMStar | 79,93 | 79,13 |

Evaluación realizada el 2026-12-01 con evalscope 1.11.1 contra un servicio en modo grafo, 32 peticiones concurrentes, parámetros de generación del `generation_config.json` del modelo (temperature=1.0, top_k=20, top_p=0.95, max_tokens=32000), 0 errores. La columna Nvidia-Origin corresponde a vLLM 0.32 nativo sobre los mismos pesos, prompts y plantilla. La diferencia entre ambas columnas cuantifica la sobrecarga del stack FlagOS sobre hardware T-Head PPU-ZW810E.

Resultados adicionales citados en la model card, sin tabla detallada: 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y, en la mayoría de benchmarks, a Qwen3.8-27B e Inkling2 Mini.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~106 GB de pesos, más overhead de KV cache; el despliegue de referencia usa 2× T-Head PPU-ZW810E de 96 GB con tensor-parallel-size 2 y `--gpu-memory-utilization 0.9`.
- GPU recomendadas: el ejemplo validado emplea 2× T-Head PPU-ZW810E (96 GB); por capacidad, configuraciones equivalentes de 2× A100 80GB o 2× H100 80GB son el mínimo razonable en BF16. El ecosistema FlagOS cubre además NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar.
- GPU de consumo: BF16 no cabe en una GPU consumer. Las variantes cuantizadas del ecosistema FlagOS (W4A16 para Iluvatar MR100, W8A8 para AMD, W4A8 para Mac ARM) amplían el despliegue a endpoints personales, pero no se detallan requisitos de VRAM para esas builds.
- Opciones de despliegue: vLLM 0.32 con vllm-plugin-FL (imagen `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:v0.32.0-thead-ci-qwen4-35b-a3b-zhenwu-20261204`), FlagTree 0.7.0, FlagGems 5.5.0 y FlagGems-vllm. La imagen incluye caché de compilación Triton.
- Latencia y throughput: no disponible en la información proporcionada; solo se documenta la configuración de evaluación (32 concurrentes, `--max-num-batched-tokens 8192`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | 56,8B totales / ~3B activos | 1M tokens | DeepSWE 61,8; AutomationBench 57,9; Math_500 93,8 (nativo) | Apache 2.0 | Pesos abiertos, 11 variantes FlagOS |
| Qwen3.8-Flash-Next | no disponible | no disponible | Inferior en DeepSWE v1.1 y AutomationBench-AA según la model card | no disponible | no disponible |
| Qwen3.8-27B | 27B (según nombre) | no disponible | Superado en la mayoría de benchmarks evaluados | no disponible | no disponible |
| Inkling2 Mini | no disponible | no disponible | Superado en la mayoría de benchmarks evaluados | no disponible | no disponible |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de especificaciones detalladas de contexto, licencia ni parámetros para Qwen3.8-Flash-Next e Inkling2 Mini.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés según los metadatos; el rendimiento en castellano no está validado y probablemente sea inferior.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible; un modelo entrenado principalmente con datos zh/en puede reflejar sesgos culturales y lingüísticos de esas fuentes.
- Alucinación: no hay datos publicados de tasas de alucinación ni de calibración; el contexto de 1M tokens no elimina el riesgo y puede agravarlo si se ingieren documentos ruidosos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes del stack FlagOS (vllm-plugin-FL, FlagGems, FlagTree) antes de distribuir un producto.
- Brecha de rendimiento del port: la build FlagOS pierde entre 0,5 y 2,0 puntos frente a vLLM nativo en los benchmarks publicados (Math_500 −2,0; GPQA_Diamond −2,05); hay que asumir esa merma en producción sobre hardware no NVIDIA.
- Configuración de contexto: el ejemplo de servicio arranca con `--max-model-len 32768` pese al contexto nativo de 1M; usar la ventana completa exige ajustar KV cache y memoria, con coste asociado.
- Madurez del repositorio: 32 descargas y 0 likes en el momento de la consulta, actualizado un día después de su creación; es un artefacto reciente con poca validación comunitaria independiente.
- Dependencia de hardware específico: el flujo documentado asume T-Head PPU y drivers concretos (`2.1.1-rbd225`, PyTorch 2.10.0 de proveedor); replicarlo en otro hardware requiere las variantes correspondientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-zhenwu-FlagOS
- Imagen de contenedor: `harbor.baai.ac.cn/flagrelease-public/vllm-plugin-fl:v0.32.0-thead-ci-qwen4-35b-a3b-zhenwu-20261204` (digest sha256:ce29eb50eb7ed94b4c030e1cceb6354dd28dfc1e33176fdd286965808742cbc2)
- Modelo base Qwen4-35B-A3B (Alibaba Qwen): no disponible en la información proporcionada
- Paper técnico: no disponible en la información proporcionada
- Blog oficial de Qwen: no disponible en la información proporcionada
- Repositorio FlagOS / FlagRelease en ModelScope: no disponible en la información proporcionada
