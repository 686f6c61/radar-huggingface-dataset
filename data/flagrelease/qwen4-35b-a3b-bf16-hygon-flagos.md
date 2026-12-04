# FlagRelease/Qwen4-35B-A3B-BF16-hygon-FlagOS

## Resumen

Qwen4-35B-A3B es un modelo MoE multimodal nativo desarrollado por Alibaba Qwen, distribuido en este repositorio por la comunidad Zhongzhi FlagOS como adaptación de dia cero para chips Hygon DCU. Acepta entradas de texto, imagen y vídeo, activa aproximadamente 3.000 millones de parámetros por inferencia y soporta de forma nativa una ventana de contexto de 1 millón de tokens. El repositorio concreto que nos ocupa contiene los pesos en BF16 empaquetados para su despliegue sobre el stack FlagOS-Hygon.

La relevancia de esta ficha reside en que no se trata de la publicación original del modelo, sino de una build de portabilidad: FlagOS ha generado 11 variantes de despliegue para 10 chips distintos (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlunxin, MetaX, Moore Threads, Iluvatar, AMD y ARM), cubriendo desde cuantización de 16 bits hasta 4 bits. Esta variante BF16 está pensada para ejecutarse en una única Hygon DCU gfx938 con 144 GiB de HBM, lo que la sitúa en el terreno de la inferencia de centro de datos sobre aceleradores no NVIDIA.

El modelo emplea una arquitectura híbrida que combina atención lineal y atención dispersa, orientada a flujos de trabajo agénticos de horizonte largo. Según la model card, obtiene 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next y a Qwen3.8-27B en la mayoría de benchmarks evaluados. Se distribuye con licencia Apache 2.0 y pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención lineal + atención dispersa), multimodal nativo |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | ~3 B por inferencia |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | BF16 en este repo; el ecosistema FlagOS ofrece variantes W4A16, W8A8 y W4A8 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Tamano del repo | 113,7 GB |
| Pipeline | no disponible |
| Tipo de modelo (tag) | qwen4_moe |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con un diseño híbrido que entrelaza capas de atención lineal con capas de atención dispersa. Este esquema permite manejar contextos de hasta 1 millón de tokens sin el coste cuadrático de una atención completa, y es el que habilita los flujos agénticos de horizonte largo que la model card destaca como caso de uso principal. El modelo es multimodal nativo: procesa texto, imagen y vídeo en el mismo grafo, no mediante adaptadores externos.

Con 56,8 B de parámetros totales y solo ~3 B activos por token, el modelo se sitúa en la categoría de MoE de activación dispersa, lo que reduce el coste computacional por inferencia a cambio de un mayor requisito de memoria para alojar todos los expertos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifica el número de expertos ni el mecanismo de enrutamiento. La información sobre innovaciones técnicas se limita a la mención de la atención lineal y dispersa y al soporte de un modo de razonamiento configurable mediante la variable `VLLM_FL_QWEN4_REASONING_EFFORT` (etiquetas think gestionadas por el parser `qwen3`).

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento configurable a través del parser `qwen3`.
- Comprensión de imágenes y vídeo de forma nativa, además de texto.
- Razonamiento matemático y resolución de problemas cuantitativos (Math_500 = 93,4 en la build Hygon).
- Razonamiento científico y de dominio experto (GPQA_Diamond = 84,2).
- Ingeniería de software y tareas de reparación de código (DeepSWE v1.1 = 61,8).
- Automatización de tareas y flujos agénticos (AutomationBench-AA = 57,9).
- Ventana de contexto de 1M tokens para documentos largos y conversaciones multi-turno extensas.
- Capacidades multilingües limitadas a chino e inglés.
- Soporte de tool calling y function calling a través del servidor compatible con la API de OpenAI (`/v1/chat/completions`) que expone vLLM.
- Despliegue en una sola GPU/DCU de 144 GiB mediante el contenedor FlagOS-Hygon.

## Casos de uso

- Análisis de documentos largos: con 1M tokens de contexto, el modelo puede ingerir informes anuales completos, expedientes o bases de conocimiento extensas en una sola pasada, sin troceado ni recuperación externa, y responder preguntas que cruzan secciones distantes del documento.
- Bases de conocimiento empresariales: la combinación de contexto largo y capacidades multimodales permite indexar manuales con diagramas e imágenes y responder consultas que requieren interpretar figuras junto con texto normativo.
- Agentes de automatización de tareas: los 57,9 puntos en AutomationBench-AA indican que el modelo está entrenado para encadenar acciones y usar herramientas; se integraría como planificador en pipelines que invocan APIs mediante function calling.
- Asistencia en ingeniería de software: con 61,8 en DeepSWE v1.1, es adecuado para tareas de localización y reparación de bugs en repositorios, integrable en flujos de CI/CD que pasan el diff y el contexto del repositorio al endpoint compatible con OpenAI.
- Atención al cliente multi-turno: la ventana de 1M tokens permite mantener historiales de conversación muy largos y adjuntar documentación de producto o capturas de pantalla, manteniendo coherencia a lo largo de sesiones extensas.
- Despliegue en infraestructura nacional o no NVIDIA: al estar empaquetado para Hygon DCU con FlagOS, encaja en organizaciones que operan aceleradores Hygon, Huawei Ascend o Kunlunxin y necesitan un modelo multimodal de gran contexto sin depender de NVIDIA.
- Procesamiento de vídeo para inspección o monitorización: la entrada de vídeo nativa permite resumir grabaciones, extraer eventos o generar descripciones estructuradas en pipelines de análisis por lotes.

## Benchmarks y rendimiento

La model card proporciona una comparación directa entre la build original para NVIDIA y la build FlagOS-Hygon:

| Benchmark | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-Hygon-FlagOS |
|---|---|---|
| Math_500 | 90,98 | 93,4 |
| GPQA_Diamond | 82,65 | 84,2 |
| MMBench_en | 91,8 | En evaluación |
| MMStar | 78,53 | En evaluación |

Además, la model card afirma que el modelo obtiene 61,8 en DeepSWE v1.1 y 57,9 en AutomationBench-AA, superando a Qwen3.8-Flash-Next, y que supera a Qwen3.8-27B e Inkling2 Mini en la mayoría de benchmarks evaluados. No se publican en la información disponible los resultados numéricos de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- Memoria: los pesos BF16 ocupan aproximadamente 106 GiB (113,7 GB de repo), por lo que se requiere un acelerador con al menos 128 GiB de memoria para cargar el modelo completo; la build de referencia usa una Hygon DCU gfx938 de 144 GiB HBM.
- GPU/DCU recomendadas: Hygon DCU gfx938 (objetivo de esta build). El ecosistema FlagOS cubre además T-Head, NVIDIA, Huawei Ascend, Kunlunxin, MetaX, Moore Threads, Iluvatar y AMD (variante W8A8), así como CPU ARM de Mac (variante W4A8).
- GPU de consumo: no cabe en GPU de consumo en BF16; sería necesaria una cuantización de 4 bits (variantes W4A16/W4A8 del ecosistema FlagOS) y, aun así, el tamaño total de parámetros hace inviable su ejecución en tarjetas de 24 GB.
- Despliegue: vLLM 0.32.0 sobre el contenedor FlagOS-Hygon (`harbor.baai.ac.cn/flagrelease-public/...`), con backend MoE Triton, tensor-parallel-size 1 y pipeline-parallel-size 1. Alternativas del ecosistema: llama.cpp, Ollama o TGI para otras variantes cuantizadas, no verificadas en esta información.
- Configuración de servicio sugerida: `--max-model-len auto`, `--max-num-seqs 64`, `--max-num-batched-tokens 8192` (ampliable a 16384 según memoria), `--gpu-memory-utilization 0.92`.
- Latencia de arranque: 2-3 minutos para cargar los 106 GiB de pesos y capturar los CUDA graphs, según la model card. No se proporcionan cifras de throughput ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha) | ~56,8 B | ~3 B | 1M | Apache 2.0 | Multimodal nativo, MoE híbrido |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Superado por Qwen4-35B-A3B en DeepSWE v1.1 y AutomationBench-AA según la model card |
| Qwen3.8-27B | ~27 B (por el nombre) | denso (por el nombre) | no disponible | no disponible | Superado en la mayoría de benchmarks evaluados según la model card |
| Inkling2 Mini | no disponible | no disponible | no disponible | no disponible | Superado en la mayoría de benchmarks evaluados según la model card |

Los datos de los modelos comparables provienen únicamente de las afirmaciones de la model card; no se dispone de sus especificaciones técnicas completas en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés declarados; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni tasas de alucinación; como todo modelo generativo, requiere verificación en producción.
- Sesgos: no se documenta ningún análisis de sesgos en la información disponible.
- Benchmarks incompletos: MMBench_en y MMStar figuran como "Evaluating" en la build Hygon, por lo que la paridad multimodal con la build NVIDIA no está confirmada.
- Es una build de terceros: el repositorio lo publica FlagRelease (comunidad FlagOS), no Alibaba Qwen; los pesos y el comportamiento pueden diferir de la publicación oficial. La licencia Apache 2.0 se hereda del modelo original.
- Dependencia de hardware específico: el contenedor y los scripts están atados a Hygon DCU gfx938, DTK 26.04 y ROCm 6.4.0; el despliegue en otro hardware requiere las variantes correspondientes del ecosistema FlagOS.
- Requisito de memoria elevado: 106 GiB de pesos BF16 impiden el despliegue en hardware de consumo sin cuantización agresiva.
- Fecha de creación del repositorio (2026-12-03) y ausencia de descargas y likes: no hay evidencia de adopción ni validación independiente.
- Sin pipeline declarado en Hugging Face: la integración con herramientas que dependen del campo `pipeline_tag` puede fallar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-BF16-hygon-FlagOS
- ModelScope (descarga de pesos): `modelscope download --model FlagRelease/Qwen4-35B-A3B-BF16-hygon-FlagOS`
- Imagen de contenedor FlagOS-Hygon: `harbor.baai.ac.cn/flagrelease-public/qwen4-35b-a3b-hygon001-gems5.5.0-tree0.7.1-cxnone-plugin0.0.0-gemsvllm0.3.0-vllm0.32.0-cp310-pt210-dtk2604-x64-6.4.0-v1.7.0c:202612041020`
- Documentación de vLLM: no disponible en la información proporcionada
- Paper o blog oficial de Qwen4-35B-A3B: no disponible en la información proporcionada
