# cyankiwi/Qwen4-35B-A3B-QAT-HAWQ

## Resumen

Qwen4-35B-A3B-QAT-HAWQ es una versión cuantizada del modelo multimodal Qwen4-35B-A3B desarrollado por Qwen (Alibaba). La ficha corresponde al repositorio publicado por cyankiwi en Hugging Face, que aplica entrenamiento consciente de cuantización (QAT) junto con una técnica propietaria denominada HAWQ para reducir el peso del modelo original. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 60.431 millones de parámetros totales según los pesos en safetensors, de los cuales aproximadamente 3.000 millones estarían activos por token según la nomenclatura A3B del nombre.

El modelo base emplea una arquitectura híbrida de atención lineal y atención dispersa que permite una ventana de contexto nativa de 1.000.000 de tokens, con un footprint de caché reducido y embeddings de n-gramas que mejoran la calidad sin coste adicional de cómputo. Está diseñado para aplicaciones agénticas de largo horizonte, generación de código, desarrollo de frontend, modelado 3D y tareas multimodales de imagen a texto. Es relevante ahora porque la versión cuantizada reduce el tamaño del repositorio a 26,71 GB (frente a los 117,6 GB del repo completo), lo que facilita su despliegue en infraestructura más modesta manteniendo el contexto de un millón de tokens.

La cuantización QAT-HAWQ busca preservar la calidad del modelo original mediante calibración específica (dataset cyankiwi/calibration-medium) y un módulo de embeddings de n-gramas en FP8 de 20,52 GB. La licencia es la cyankiwi Community Model License 1.0, distinta de la del modelo base, lo que debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hibrido de atencion lineal y atencion dispersa, mas embeddings de n-gramas |
| Parametros totales | 60.431.411.859 (segun safetensors) |
| Parametros activos | Aproximadamente 3.000 millones (por la nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card) |
| Tipos de cuantizacion | QAT + HAWQ (calibracion con cyankiwi/calibration-medium); embeddings de n-gramas en FP8 |
| Idiomas soportados | No disponible |
| Licencia | cyankiwi-community-model-license-1.0 (modelo base con licencia propia de Qwen) |
| Formato de pesos | Safetensors, formato compressed-tensors; compatible con transformers, vLLM, SGLang, TokenSpeed |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre una arquitectura Mixture of Experts que combina atención lineal y atención dispersa, lo que permite manejar secuencias de hasta 1.000.000 de tokens con un coste de caché drásticamente reducido. Incorpora embeddings de n-gramas que mejoran la calidad del modelo sin incrementar el cómputo ni la memoria del acelerador. Según la model card, el módulo de Multi-Token Prediction (MTP) fue actualizado el 2026/12/07 para mejorar la velocidad de generación, sin cambios en los pesos principales. El modelo base ha sido post-entrenado (post-trained) y está orientado a tareas agénticas de largo horizonte y productividad profesional.

La versión de cyankiwi aplica entrenamiento consciente de cuantización (QAT) junto con HAWQ, un esquema de cuantización que emplea un dataset de calibración específico (cyankiwi/calibration-medium). El resultado es un repositorio de 26,71 GB que incluye un módulo de embeddings de n-gramas en FP8 de 20,52 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el modelo base, más allá de la mención genérica a "post-training" en la model card.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con contexto nativo de 1.000.000 de tokens.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text): entrada de imágenes y generación de texto asociado.
- Generación de código, incluyendo desarrollo de frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas multi-paso y entrega sostenida de tareas de largo plazo ("long-horizon agentic capabilities").
- Eficiencia de tokens mejorada según la model card (detalle completo no disponible).
- Compatibilidad con tool calling y function calling a través de los runtimes soportados (vLLM, SGLang, TokenSpeed), aunque la model card no detalla el formato exacto.
- Soporte multilingüe: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistentes de conocimiento de largo plazo: el contexto de 1.000.000 de tokens permite mantener conversaciones o documentos extensos (informes, bases de código, expedientes) sin truncamiento, adecuado para tareas de investigación y análisis documental.
- Desarrollo de frontend y creativos visuales: la model card destaca mejoras en generación de código para frontend, modelado 3D y videojuegos, por lo que encaja en pipelines de generación de UI y prototipado rápido con herramientas profesionales.
- Agentes autónomos multi-paso: sus capacidades agénticas de largo horizonte lo hacen apto para orquestar flujos de trabajo que requieren decenas de pasos con memoria persistente del contexto.
- Análisis de imágenes con descripción textual: al ser un modelo image-text-to-text, puede emplearse para accesibilidad (descripción de imágenes), moderación de contenido visual o extracción de información de capturas y documentos escaneados.
- Despliegue self-hosted en infraestructura moderada: la versión cuantizada de 26,71 GB permite servir el modelo en GPUs de gama alta de consumo o profesionales, reduciendo costes frente al repo completo de 117,6 GB.
- Automatización de soporte técnico con contexto largo: la ventana de un millón de tokens permite adjuntar manuales, historiales de tickets y bases de conocimiento completas en una sola llamada.
- Generación de código en producción: integrable en pipelines de CI/CD mediante vLLM o SGLang, con tool calling para consultar repositorios, ejecutar tests o abrir pull requests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio cuantizado ocupa 26,71 GB en disco, por lo que se requiere al menos esa cantidad de VRAM más overhead de activaciones y caché KV. El módulo de embeddings de n-gramas añade 20,52 GB en FP8, lo que puede elevar el requisito total por encima de los 47 GB si se carga completo.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs profesionales con 48 GB o más para cargar el modelo cuantizado completo con el módulo de n-gramas.
- GPU de consumo: posible en RTX 4090 (24 GB) solo si se aplica cuantización adicional o se descarga parcialmente el módulo de embeddings; no cabe completo en 24 GB.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed según la model card; también es compatible con endpoints_compatible y compressed-tensors.
- Latencia y throughput: no disponibles en la información proporcionada. La model card menciona mejoras de velocidad por la actualización del módulo MTP, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyankiwi/Qwen4-35B-A3B-QAT-HAWQ | 60.431 M (MoE, ~3B activos) | 1.000.000 tokens | cyankiwi Community Model License 1.0 | Hugging Face (repo cuantizado, 26,71 GB) |
| Qwen/Qwen4-35B-A3B (base) | 60.431 M (MoE, ~3B activos) | 1.000.000 tokens | Licencia de Qwen (no detallada) | Hugging Face (repo completo, 117,6 GB) |
| Qwen4-Max | No disponible | No disponible | No disponible | API / blog de Qwen |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La licencia cyankiwi-community-model-license-1.0 es distinta de la del modelo base; debe revisarse el archivo LICENSE antes de cualquier uso comercial o redistribución.
- La cuantización QAT-HAWQ puede introducir degradación de calidad respecto al modelo original, aunque el objetivo del QAT es minimizarla; no se han publicado evaluaciones comparativas que lo confirmen.
- El módulo de embeddings de n-gramas en FP8 añade 20,52 GB, lo que puede complicar el despliegue en GPUs de 24 GB y requiere planificación de memoria.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado tasas de error en la información disponible.
- Idiomas soportados no especificados; no se puede garantizar un rendimiento multilingüe homogéneo.
- El contexto de 1.000.000 de tokens es nativo según la model card, pero el rendimiento efectivo en el extremo de la ventana no está documentado con benchmarks.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación comunitaria; conviene evaluar en producción antes de adoptarlo.
- La fecha de creación (2026-12-07) y la versión "cyankiwi 26.12.01" sugieren un artefacto reciente; verificar la integridad de los pesos y la compatibilidad con la versión de transformers instalada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cyankiwi/Qwen4-35B-A3B-QAT-HAWQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/cyankiwi/Qwen4-35B-A3B-QAT-HAWQ/blob/main/LICENSE
- Dataset de calibración: https://huggingface.co/datasets/cyankiwi/calibration-medium
- Web de cyankiwi: https://cyan.kiwi/
- Perfil de cyankiwi en Hugging Face: https://huggingface.co/cyankiwi
- Perfil de cyankiwi en ModelScope: https://www.modelscope.ai/organization/cyankiwi
- X de cyankiwi: https://x.com/cyankiwi_ai
- Reddit de cyankiwi: https://www.reddit.com/r/cyankiwi/
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
