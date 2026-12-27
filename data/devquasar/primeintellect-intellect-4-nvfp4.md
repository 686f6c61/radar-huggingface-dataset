# DevQuasar/PrimeIntellect.INTELLECT-4-NVFP4

## Resumen

DevQuasar/PrimeIntellect.INTELLECT-4-NVFP4 es una cuantización NVFP4 del modelo INTELLECT-4 de Prime Intellect, un transformer de tipo mixture-of-experts (MoE) de 284.000 millones de parámetros totales con 13.000 millones activos, ventana de contexto de 1M de tokens y orientado exclusivamente a texto. El checkpoint reduce el peso original de 296,3 GB a 170,3 GB mediante cuantización weight-only en NVFP4 (`W4A16_NVFP4`) aplicada solo a los expertos enrutados, con escalas de bloque optimizadas para minimizar el error de redondeo.

El modelo está pensado para su ejecución con vLLM sobre hardware Blackwell (SM12x), en concreto sobre nodos NVIDIA DGX Spark: las recetas publicadas permiten servir el contexto completo de 1.048.576 tokens con dos o cuatro DGX Spark mediante tensor parallel (TP=2 y TP=4). Incluye una capa MTP independiente (`model-mtp.safetensors`, 3,8 GB) para decodificación especulativa, que eleva el throughput de decodificación de 24,2 a 39,0 tok/s en dos Sparks y de 33,0 a 56,9 tok/s en cuatro.

La relevancia inmediata de esta ficha es de tipo operativo: demuestra que un MoE de 284B con contexto de 1M puede desplegarse en clústeres de memoria unificada relativamente asequibles (DGX Spark) con pérdidas de calidad acotadas frente a los pesos originales (divergencia KL entre 0,016 y 0,066 según el tipo de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), arquitectura base `deepseek_v4`, con capa MTP para decodificación especulativa |
| Parametros totales | 284B |
| Parametros activos | 13B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 weight-only (`W4A16_NVFP4`) en expertos enrutados; MXFP8 en atención y expertos compartidos; BF16/F32 en el resto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint vLLM), más `model-mtp.safetensors` (3,8 GB) y `SHA256SUMS` |

Datos adicionales del repositorio: tamaño total 170,3 GB (frente a 296,3 GB del modelo original), librería `vllm`, pipeline `text-generation`, etiquetas `nvfp4`, `dgx-spark`, `mixture-of-experts`, `mtp`, cuantización de 8 bits mediante `modelopt`. El recuento de parámetros no está verificado por la plataforma.

## Arquitectura y entrenamiento

El checkpoint deriva de PrimeIntellect/INTELLECT-4, un MoE de 284B parámetros totales y 13B activos por token, construido sobre la arquitectura `deepseek_v4` (identificador de arquitectura en vLLM) y entrenado a partir de deepseek-ai/DeepSeek-V4-Flash-Base. La cuantización de DevQuasar no modifica la estructura: los expertos enrutados se almacenan en NVFP4 con escalas de bloque buscadas para minimizar el error de redondeo, mientras que la atención y los expertos compartidos permanecen en MXFP8 y el resto de tensores en BF16/F32.

La capa MTP (multi-token prediction) no venía incluida en los pesos originales de INTELLECT-4 y se ha reconstruido a partir de dos fuentes con licencia MIT: las proyecciones provienen de MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP y la atención, normas y expertos enrutados de DeepSeek-V4-Flash-Base. Esta capa habilita decodificación especulativa en vLLM; las mediciones indican que 2 tokens MTP es el punto óptimo por defecto (39,0 tok/s con un usuario en 2 Sparks frente a 24,2 tok/s sin MTP; 56,9 frente a 33,0 en 4 Sparks). No se dispone de información sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO para el modelo base.

## Capacidades

- Generación de texto en modo chat y base, con formato de chat propio de INTELLECT-4 (parsers integrados en vLLM main vía PR #73587).
- Razonamiento de un solo turno extenso: se han verificado respuestas correctas a preguntas GSM8K y MMLU con esfuerzo de razonamiento bajo.
- Recuperación de información en contextos muy largos: 3 de 3 hechos escondidos en un prompt de 999K tokens fueron localizados en ambas configuraciones (2 y 4 Sparks).
- Decodificación especulativa nativa mediante la capa MTP incluida, con hasta 6 tokens de borrador configurables (2 por defecto).
- Generación de código y documentación con fidelidad alta frente a los pesos originales (95,4% y 95,5% de coincidencia en el token principal).
- Modo texto únicamente: no hay capacidades de visión ni audio.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada (el modelo base puede tenerlos, pero esta ficha no los documenta).
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de repositorios y documentación extensa: el contexto de 1M tokens permite cargar un monorepo o una colección completa de documentación en un único prompt; los tests muestran recuperación fiable de hechos enterrados en 999K tokens, útil para auditorías de código y preguntas sobre normativa interna.
- Atención al cliente sobre bases de conocimiento muy grandes: se pueden adjuntar manuales, contratos y políticas completas sin recuperación previa; con 16 usuarios concurrentes en 4 Sparks el sistema sostiene 21,5 tok/s por usuario y 2,4 s de latencia al primer token.
- Procesamiento por lotes de documentos largos (informes legales, expedientes, papers): el throughput agregado de 374 tok/s con 32 peticiones en 4 Sparks y 252 tok/s en 2 Sparks permite resumir y extraer datos de forma sostenida.
- Generación y revisión de código en producción: la baja divergencia KL en código (0,018, 95,4% de coincidencia de token principal) y la perplejidad prácticamente idéntica al original (4,45 → 4,42) justifican usarlo como generador en pipelines de revisión o autocompletado.
- Razonamiento matemático asistido: 148/150 aciertos en un subconjunto de GSM8K en modo de razonamiento bajo, adecuado para Validación de resúmenes, extracción estructurada y comprobación de cálculos en herramientas internas.
- Investigación sobre cuantización y decodificación especulativa: el repositorio publica recetas, barrido de tokens MTP y métricas de fidelidad, lo que lo convierte en una plataforma reproducible para estudiar NVFP4 en hardware Blackwell.
- Despliegue en clústeres pequeños de memoria unificada: dos DGX Spark con un cable de 200G y TP=2 soportan el contexto completo (~81 GiB de pesos por nodo y 4 GiB libres en el punto más bajo), una alternativa a nodos H100 para pruebas y desarrollo.

## Benchmarks y rendimiento

Calidad (subconjuntos, 2 Sparks, razonamiento bajo, 3 tokens MTP):

| Check | Resultado |
|---|---|
| GSM8K, 150 preguntas | 148 correctas |
| MMLU, 175 preguntas | 160 correctas |
| Hechos ocultos en prompt de 999K tokens | 3 de 3, en ambas configuraciones |

Fidelidad frente a los pesos originales (todas las 43 capas, sin MTP, 9 × 2.048 tokens):

| Texto | Divergencia KL | Mismo token principal | Perplejidad original → NVFP4 |
|---|---:|---:|---:|
| Prosa | 0,066 | 93,2% | 2,34 → 2,43 |
| Código | 0,018 | 95,4% | 4,45 → 4,42 |
| Documentación | 0,016 | 95,5% | 3,94 → 3,96 |

Rendimiento en inferencia (diciembre de 2026, contexto de 1.048.576 tokens, 2 tokens MTP):

| Métrica | 2x DGX Spark | 4x DGX Spark |
|---|---:|---:|
| Decodificación, una petición (media de prosa, código, matemáticas, JSON) | 39,0 tok/s | 56,9 tok/s |
| Igual sin MTP | 24,2 tok/s | 33,0 tok/s |
| 32 peticiones paralelas, total | 252 tok/s | 374 tok/s |
| Contexto por petición | 1.048.576 | 1.048.576 |
| KV cache (FP8) | 1,75M tokens | 5,75M tokens |
| Pesos por Spark | ~81 GiB | ~41 GiB |
| Memoria libre por Spark, punto más bajo | 4 GiB | 28 GiB |
| Prompt de 999K tokens | leído en 18 min, luego 35 tok/s | leído en 16 min, luego 41 tok/s |
| Arranque | ~4 minutos | ~4 minutos |

Escalado con peticiones concurrentes (4 Sparks, prompts de ~510 tokens, 256 tokens de salida): 1 usuario 52,5 tok/s y 0,5 s al primer token; 4 usuarios 41,8 tok/s por usuario y 132,7 tok/s totales; 16 usuarios 21,5 tok/s por usuario y 256,7 tok/s totales; 32 usuarios 15,8 tok/s por usuario y 373,6 tok/s totales con 3,9 s al primer token. Con 2 Sparks: de 35,9 tok/s (1 usuario) a 10,4 tok/s por usuario y 252,0 tok/s totales (32 usuarios).

Barrido de tokens MTP (tok/s, ejecuciones únicas): con 2 Sparks, un usuario pasa de 24,2 (sin MTP) a 35,8 (1), 39,0 (2, por defecto), 40,0 (3) y baja a 36,3 (4) y 31,6 (6); con 32 usuarios el máximo también está en 2 tokens (252 tok/s).

## Requisitos de hardware

- GPU/hardware objetivo: NVIDIA Blackwell SM12x; las recetas oficiales usan 2 o 4 nodos NVIDIA DGX Spark (memoria unificada, 200G interconexión).
- VRAM/memoria por nodo: ~81 GiB de pesos por Spark en TP=2 y ~41 GiB en TP=4; con FP8 KV cache quedan 4 GiB libres en el peor momento (2 Sparks) y 28 GiB (4 Sparks).
- Contexto completo de 1M tokens: requiere 2 Sparks (1,75M tokens de KV cache) o 4 Sparks (5,75M tokens de KV cache).
- No cabe en GPU de consumo: el checkpoint pesa 170,3 GB y necesita tensor parallel sobre memoria agregada de ~160–170 GB mínimo.
- Motor de despliegue: vLLM (imagen `devquasarai/vllm-glm54-dgx-spark:pr77220-f7cfc345-sm121`, arm64) con las recetas `intellect-4-nvfp4-tp2.yaml` y `intellect-4-nvfp4-tp4-ring.yaml` de spark-vllm-docker; requiere el mod `intellect4-sm12x` si la imagen no incluye los parsers de chat de INTELLECT-4.
- Latencia y throughput: ver sección de benchmarks (39,0 tok/s decodificación individual en 2 Sparks; 56,9 tok/s en 4; primer token de 0,5 s con 1 usuario a 3,9 s con 32; arranque de ~4 minutos; lectura de prompt de 999K tokens en 16–18 minutos).
- Alternativas de despliegue (llama.cpp, Ollama, TGI): no disponible/no soportadas documentalmente; el formato NVFP4 y la arquitectura `deepseek_v4` están orientados a vLLM en Blackwell.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DevQuasar/PrimeIntellect.INTELLECT-4-NVFP4 (este) | 284B totales / 13B activos | 1.048.576 | MIT | Hugging Face, vLLM sobre 2–4 DGX Spark | 170,3 GB, incluye capa MTP, KV cache FP8 |
| PrimeIntellect/INTELLECT-4 | 284B totales / 13B activos | 1.048.576 | no disponible en esta información | Hugging Face | Peso original de 296,3 GB; sin pesos MTP publicados |
| deepseek-ai/DeepSeek-V4-Flash-Base | no disponible | no disponible | no disponible en esta información | Hugging Face | Modelo base de INTELLECT-4; fuente de atención, normas y expertos del parche MTP |
| MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP | 284B totales / 13B activos | 1.048.576 | MIT | Hugging Face | Cuantización MLX (Apple Silicon) con MTP; fuente de proyecciones para la capa MTP |
| Alternativas de la misma categoría (otro MoE ~280B con 1M de contexto) | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables directos en la información proporcionada |

No se han publicado resultados de benchmarks comparativos con modelos de otros desarrolladores en la información disponible; las únicas cifras de calidad son los subconjuntos de GSM8K y MMLU y los tests de recuperación en contexto largo frente a los pesos originales, ya recogidos en la sección de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos del modelo base ni del checkpoint cuantizado.
- Riesgo de alucinación: no cuantificado. Las pruebas solo cubren QA sobre hechos explícitos en contexto; no hay evaluaciones de factibilidad factual abierta.
- Idiomas: no disponible; no se declara qué lenguas ni con qué calidad soporta INTELLECT-4.
- Dependencia de hardware: el checkpoint está diseñado para vLLM sobre Blackwell (SM12x) y las recetas solo cubren DGX Spark. No hay evidencia de funcionamiento en GPUs no Blackwell ni en motores alternativos.
- Requisito de versión de vLLM: los parsers y formato de chat de INTELLECT-4 se integraron en vLLM main mediante PR #73587; con imágenes anteriores hay que aplicar el mod `intellect4-sm12x`, y usar la imagen sin él provoca fallos de chat o de parseo.
- Cuantización: los expertos enrutados en NVFP4 introducen una divergencia KL de 0,066 en prosa (frente a 0,016 en documentación), con un aumento de perplejidad de 2,34 a 2,43; en tareas creativas puede haber mayor degradación que en código o documentación.
- Capa MTP reconstruida: no proviene de los pesos oficiales de INTELLECT-4 y combina dos fuentes MIT; su comportamiento en producción está avalado solo por los benchmarks del autor.
- Memoria muy ajustada: con 2 DGX Spark y contexto completo el margen es de solo 4 GiB por nodo en el punto más bajo; cualquier petición adicional o configuración de KV cache distinta puede provocar OOM.
- Latencia de prellenado: un prompt de 999K tokens tarda 16–18 minutos en leerse; no es apto para flujos interactivos con entradas muy largas.
- Licencia MIT declarada para el checkpoint, pero los pesos base y la capa MTP provienen de terceros con sus propias condiciones (no detalladas en la información disponible); conviene verificar antes de uso comercial.
- Objeto recién creado, con 0 descargas y 0 likes en Hugging Face: no existe validación comunitaria ni reportes independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/PrimeIntellect.INTELLECT-4-NVFP4
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Modelo base de la arquitectura: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Fuente de proyecciones MTP: https://huggingface.co/MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP
- PR de vLLM con formato de chat y parsers de INTELLECT-4: https://github.com/vllm-project/vllm/pull/73587
- Recetas vLLM para DGX Spark: https://github.com/devquasar-ai/spark-vllm-recipes
- Mod `intellect4-sm12x`: https://github.com/devquasar-ai/spark-vllm-recipes/tree/main/mods/intellect4-sm12x
- Receta TP=2 (2x DGX Spark): https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/2x-spark-pair/intellect-4-nvfp4-tp2.yaml
- Receta TP=4 (4x DGX Spark): https://github.com/devquasar-ai/spark-vllm-recipes/blob/main/recipes/4x-spark-cluster/intellect-4-nvfp4-tp4-ring.yaml
- Herramienta de despliegue: https://github.com/eugr/spark-vllm-docker
- Imagen Docker: https://hub.docker.com/r/devquasarai/vllm-glm54-dgx-spark
- Sitio del cuantizador: https://devquasar.com
