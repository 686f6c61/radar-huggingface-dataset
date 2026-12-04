# FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo de código abierto desarrollado por Alibaba Qwen. Acepta entradas de texto, imagen y vídeo, activa aproximadamente 3.000 millones de parámetros por inferencia y soporta de forma nativa una ventana de contexto de 1 millón de tokens. La variante aquí documentada, `FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS`, es una adaptación cruzada de chip publicada por la comunidad Zhongzhi FlagOS el 3 de diciembre de 2026, empaquetada en BF16 para su despliegue sobre hardware Kunlunxin (P800) mediante la pila unificada FlagOS.

El modelo emplea una arquitectura híbrida que combina atención lineal con atención dispersa (sparse attention), diseñada para flujos de trabajo de agentes de largo horizonte y tareas especializadas. Según los resultados oficiales citados en la model card, obtiene 61,8 en DeepSWE v1.1 (ingeniería de software) y 57,9 en AutomationBench-AA (automatización de tareas), superando a Qwen3.8-Flash-Next y a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados.

La relevancia de esta ficha concreta radica en que FlagOS ha publicado 11 variantes de despliegue para 10 chips distintos (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads e Iluvatar), con cuantizaciones desde 16 bits hasta 4 bits (W4A16, W8A8, W4A8). Esto extiende la cobertura de despliegue desde centros de datos hasta endpoints personales con hardware heterogéneo. La licencia es Apache 2.0 con pesos abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida (atención lineal + atención dispersa) |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | ~3B por inferencia (etiqueta A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo); el script de servicio limita a 32.768 por defecto |
| Tipos de cuantización | BF16 (esta variante); el ecosistema FlagOS incluye W4A16, W8A8 y W4A8 en otras variantes |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamaño del repo | 113,7 GB |
| Hardware objetivo de esta variante | Kunlunxin P800 (1 tarjeta) |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La model card describe Qwen4-35B-A3B como un modelo MoE nativamente multimodal con una arquitectura híbrida que combina atención lineal y atención dispersa. Esta combinación busca reducir el coste computacional en secuencias largas, habilitando el contexto de 1 millón de tokens sin el crecimiento cuadrático típico de la atención densa. El modelo activa solo unos 3.000 millones de parámetros por token generado, lo que lo sitúa en un régimen de eficiencia propio de los MoE de activación reducida.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. El script de servicio incluido en la model card referencia un parser de razonamiento (`--reasoning-parser qwen3`) y un parámetro `enable_thinking` en la plantilla de chat, lo que indica soporte de modo de razonamiento con etiquetas think. Tampoco se detalla el mecanismo concreto de atención lineal ni la innovación en decodificación especulativa más allá de la mención genérica a la arquitectura híbrida.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable mediante `enable_thinking` en la plantilla de chat.
- Comprensión multimodal nativa: entrada de imágenes y vídeo además de texto (el script de ejemplo limita a 1 imagen y 0 vídeos por prompt).
- Razonamiento matemático y de conocimiento experto (Math_500, GPQA_Diamond en la evaluación).
- Comprensión visual y multimodal (Mmmbench_en, MmStar en la evaluación).
- Ingeniería de software y automatización de tareas (DeepSWE v1.1, AutomationBench-AA).
- Soporte de contexto largo de hasta 1 millón de tokens, orientado a agentes de largo horizonte.
- Capacidades multilingües limitadas a chino e inglés según los metadatos.
- Servido compatible con la API de chat completions de OpenAI a través de vLLM con plugin FlagOS.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Análisis de documentos largos: con 1M de tokens de contexto nativo, el modelo puede ingerir informes completos, expedientes o bases de conocimiento extensas en una sola pasada sin fragmentación, lo que resulta adecuado para auditoría documental y resumen corporativo.
- Bases de conocimiento empresariales: la combinación de contexto largo y multimodalidad permite indexar y consultar repositorios mixtos de texto, imágenes y vídeo, integrándose en despliegues Kunlunxin mediante el contenedor FlagOS preconfigurado.
- Automatización de tareas de agente: con 57,9 en AutomationBench-AA, el modelo es idóneo para pipelines de agentes multi-paso que requieren planificación y ejecución sostenida sobre herramientas externas.
- Ingeniería de software asistida: la puntuación de 61,8 en DeepSWE v1.1 lo posiciona para generación y revisión de código en flujos de CI/CD, aunque la integración con tool calling debe validarse empíricamente.
- Despliegue en borde y endpoints personales: las variantes W4A8 para CPU ARM de Mac y W4A16 para Iluvatar MR100 permiten ejecutar el modelo fuera de centros de datos, útil para prototipado local y demos sin GPU de datacenter.
- Sustitución de hardware en producción: la adaptación Day 0 a Kunlunxin P800 permite migrar cargas existentes a aceleradores nacionales manteniendo la API de OpenAI, reduciendo la dependencia de NVIDIA en entornos con requisitos de soberanía tecnológica.
- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o imágenes adjuntas por el usuario junto con texto en conversaciones multi-turno, aprovechando el contexto largo para mantener historial extenso.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible comparan la variante NVIDIA nativa con la variante Kunlunxin FlagOS, que aún figura como "Evaluating" en todas las métricas. No se dispone de resultados de la variante FlagOS.

| Métrica | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Kunlunxin-FlagOS |
|---|---|---|
| Math_500 | 90,98 | Evaluando |
| GPQA_Diamond | 82,65 | Evaluando |
| Mmbench_en | 91,8 | Evaluando |
| MmStar | 78,53 | Evaluando |
| DeepSWE v1.1 | 61,8 (oficial Qwen) | no disponible |
| AutomationBench-AA | 57,9 (oficial Qwen) | no disponible |

No se han publicado resultados de benchmarks completos de la variante FlagOS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repo pesa 113,7 GB, por lo que se requiere al menos ~114 GB de memoria de acelerador para los pesos, más overhead de KV cache y activaciones.
- GPU objetivo de esta variante: Kunlunxin P800, una tarjeta por instancia según el script de servicio (`--tensor-parallel-size 1`).
- GPU recomendadas: Kunlunxin P800 para esta variante; las variantes NVIDIA del ecosistema FlagOS cubren A100/H100 y similares; existen builds para Huawei Ascend, Hygon, MetaX, Moore Threads, Iluvatar y T-Head.
- ¿Cabe en GPU de consumo? No en BF16. Las variantes W4A8 (Mac ARM) y W4A16 (Iluvatar MR100) reducen el footprint y habilitan endpoints personales, pero no se especifican requisitos exactos de VRAM para esas builds.
- Opciones de despliegue: vLLM 0.32.0 con plugin FlagOS (`VLLM_PLUGINS=fl`), contenedor Docker `harbor.baai.ac.cn/flagos-inner-models-release/qwen4-35b-a3b-...`; pesos descargables vía ModelScope. También compatible con AnythingLLM como cliente.
- Configuración de servido por defecto: `--max-model-len 32768`, `--max-num-seqs 8`, `--max-num-batched-tokens 2048`, `--block-size 128`, `--gpu-memory-utilization 0.85`, `--dtype bfloat16`, con `cpu_offload` activado en la configuración de engram.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, FlagOS Kunlunxin) | 56,8B totales / ~3B activos | 1M tokens | Apache 2.0 | Hugging Face + ModelScope |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-27B | ~27B (inferido del nombre) | no disponible | no disponible | no disponible |
| Inkling2 Mini | no disponible | no disponible | no disponible | no disponible |

La model card afirma que Qwen4-35B-A3B supera a Qwen3.8-Flash-Next en DeepSWE v1.1 y AutomationBench-AA, y a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados, pero no se aportan cifras de los competidores en la información disponible.

## Limitaciones y advertencias

- Idiomas limitados a chino e inglés según los metadatos; el rendimiento en castellano no está validado y probablemente sea inferior.
- La variante FlagOS Kunlunxin no tiene resultados de benchmarks publicados (todas las métricas figuran como "Evaluando"), por lo que su fidelidad respecto al modelo original NVIDIA no está confirmada.
- El script de servicio limita el contexto a 32.768 tokens pese al soporte nativo de 1M; usar la ventana completa requiere reconfiguración y validación de memoria.
- El despliegue está atado a la pila FlagOS y al hardware Kunlunxin P800; no es portable directamente a otras GPUs sin cambiar de variante.
- Riesgo de alucinación no cuantificado en la información disponible; como todo LLM, requiere verificación en producción.
- Sesgos conocidos: no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los contenedores FlagOS y del SDK Kunlunxin, que pueden tener términos adicionales.
- El modelo activa ~3B parámetros, lo que puede limitar el rendimiento en tareas de razonamiento profundo frente a modelos densos de mayor activación.
- Fecha de creación del repo (diciembre de 2026) y ausencia de descargas o likes: ecosistema muy reciente, con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS
- AnythingLLM: https://anythingllm.com/
- Contenedor FlagOS: `harbor.baai.ac.cn/flagos-inner-models-release/qwen4-35b-a3b-mthreads001-gems5.4.0-tree0.7.0-cx0.14.1-plugin0.5.0-vllm0.32.0-sglangnone-sglangflnone-cp310-pt29-musanone-x64-none:202612040254`
- ModelScope (descarga de pesos): `modelscope download --model FlagRelease/Qwen4-35B-A3B-BF16-kunlunxin-FlagOS`
- Paper, blog o repositorio oficial de Qwen4-35B-A3B: no disponible en la información proporcionada.
