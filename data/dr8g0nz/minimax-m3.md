# Dr8g0nZ/MiniMax-M3

## Resumen

MiniMax-M3 es un modelo multimodal nativo de tipo Mixture-of-Experts (MoE) desarrollado por MiniMax. Cuenta con aproximadamente 428.000 millones de parametros totales y unos 23.000 millones de parametros activos por token, con una longitud de contexto de 1 millon de tokens. El modelo procesa texto, imagen y video de forma conjunta desde la primera fase de entrenamiento, lo que permite una fusion semantica profunda entre modalidades.

Su principal innovacion tecnica es MiniMax Sparse Attention (MSA), un operador de atencion dispersa disenado para contextos de millon de tokens que, segun la model card, ofrece aceleraciones de 9x en prefill y 15x en decode frente a MiniMax-M2 a 1M de contexto, reduciendo el computo por token a 1/20. El modelo esta orientado a tareas de codigo, agentes de largo horizonte y flujos de trabajo colaborativos ("cowork"), e incluye tres modos de razonamiento configurables mediante el parametro `thinking` (`enabled`, `adaptive`, `disabled`).

La ficha corresponde al repositorio `Dr8g0nZ/MiniMax-M3` en Hugging Face, que replica el modelo original de MiniMaxAI. El modelo se distribuye bajo licencia `minimax-community` y esta disponible en formato safetensors con codigo personalizado (`custom_code`) y soporte en la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con MiniMax Sparse Attention (MSA) |
| Parametros totales | ~428B (427.040.140.160 segun metadatos del Hub) |
| Parametros activos | ~23B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | no disponible (la model card menciona guias MXFP4/MXFP8 para ATOM/ROCm) |
| Idiomas soportados | no disponible |
| Licencia | minimax-community (etiquetada como `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MiniMax-M3 es un transformer de tipo Mixture-of-Experts con ~428B de parametros totales y ~23B activos por token. Incorpora entrenamiento multimodal mixto desde el primer paso, combinando texto, imagen y video en el mismo pipeline de entrenamiento, lo que segun la model card habilita una fusion semantica mas profunda entre modalidades. El modelo usa MiniMax Sparse Attention (MSA), un operador de atencion dispersa optimizado para contextos de millon de tokens que reduce el coste computacional y de memoria de la atencion frente a GQA sin degradar la calidad del modelo.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Se menciona un informe tecnico en arXiv (2606.13392) y un repositorio de GitHub dedicado a MSA. El modelo expone tres modos de razonamiento (`enabled`, `adaptive`, `disabled`) que permiten controlar el equilibrio entre latencia y calidad de razonamiento. Los parametros de inferencia recomendados son `temperature=1.0` y `top_p=0.95`.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto, imagen y video).
- Procesamiento de video como modalidad de entrada nativa.
- Generacion y asistencia de codigo, orientada a benchmarks agenticos de largo horizonte.
- Soporte de agentes y razonamiento multi-paso ("cowork").
- Tres modos de razonamiento configurables via parametro `thinking`: `enabled`, `adaptive` y `disabled`.
- Capacidades conversacionales multi-turno con contexto de hasta 1M de tokens.
- Integracion con tool calling y function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y editores para tareas de generacion, refactorizacion y revision de codigo, aprovechando su entrenamiento orientado a coding y su soporte de agentes de largo horizonte.
- Agentes autonomos de largo horizonte: con 1M de contexto y modo `thinking` adaptativo, es adecuado para tareas que requieren mantener estado a lo largo de muchas interacciones, como automatizacion de flujos de trabajo o navegacion web asistida.
- Analisis de video y documentos extensos: la multimodalidad nativa (texto, imagen, video) y el contexto de 1M tokens permiten resumir, responder preguntas y extraer informacion de grabaciones largas o corpus documentales extensos en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo permiten mantener historial extenso y adjuntar imagenes o capturas sin perder coherencia.
- Procesamiento de documentos tecnicos con imagenes: extraccion de informacion de planos, diagramas, capturas de pantalla o PDFs escaneados combinando vision y texto.
- Generacion de codigo asistida por contexto de repositorio: el contexto de 1M tokens permite cargar archivos multiples de un proyecto para tareas de analisis estatico o generacion de parches.
- Analisis de video para monitorizacion o accesibilidad: transcripcion, descripcion y Q&A sobre contenido audiovisual en un unico modelo.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmarks (`figures/benchmark.jpeg`) y menciona "rendimiento de frontera en benchmarks agenticos de largo horizonte", pero no se proporcionan cifras numericas en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~428B de parametros totales en safetensors (pesos en BF16/FP16), el modelo completo requiere del orden de cientos de GB de VRAM; se recomienda cuantizacion (la model card menciona guias MXFP4/MXFP8 para ATOM/ROCm).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el despliegue en precision completa requiere nodos multi-GPU de clase H100 o similar; no se detallan configuraciones concretas.
- Cabe en consumer GPU: no disponible; con ~428B de parametros totales no es viable en GPU de consumo sin cuantizacion extrema y aun asi es dudoso.
- Opciones de despliegue documentadas: SGLang, vLLM, Transformers, KTransformers, unsloth y ATOM (ROCm).
- Latencia y throughput: no se publican cifras absolutas; la model card indica aceleraciones de 9x en prefill y 15x en decode frente a MiniMax-M2 a 1M de contexto, con reduccion del computo por token a 1/20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3 | ~428B totales / ~23B activos | 1M | Texto, imagen, video | minimax-community | Hugging Face (repositorio Dr8g0nZ/MiniMax-M3 y MiniMaxAI/MiniMax-M3) |
| MiniMax-M2 | no disponible | no disponible | Texto | no disponible | Referenciado en la model card |
| MiniMax-M3.1-Flash | no disponible | no disponible | no disponible | no disponible | Referenciado como nueva version en la model card |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos generativos; no se documentan evaluaciones especificas en la informacion disponible.
- Idiomas soportados: no se detallan; no se puede garantizar cobertura multilingue.
- Restricciones de licencia: licencia `minimax-community` (etiquetada como `other`); es necesario revisar los terminos del archivo LICENSE antes de uso comercial.
- El repositorio `Dr8g0nZ/MiniMax-M3` es una replica no oficial del modelo original (`MiniMaxAI/MiniMax-M3`); conviene verificar la integridad de los pesos y preferir el repositorio oficial.
- El modelo requiere `custom_code` y `trust_remote_code` en Transformers, lo que implica ejecutar codigo del autor.
- El tamano del repositorio (854,2 GB) y el numero de parametros implican requisitos de hardware muy elevados para despliegue local.
- No se proporcionan datos de benchmarks numericos verificables en la informacion disponible.

## Enlaces

- Hugging Face (repositorio de la ficha): https://huggingface.co/Dr8g0nZ/MiniMax-M3
- Hugging Face (organizacion MiniMaxAI): https://huggingface.co/MiniMaxAI
- Hugging Face (modelo oficial MiniMax-M3): https://huggingface.co/MiniMaxAI/MiniMax-M3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-M3/blob/main/LICENSE
- Paper arXiv: https://arxiv.org/abs/2606.13392
- Hugging Face Papers: https://huggingface.co/papers/2606.13392
- GitHub MiniMax-M3: https://github.com/MiniMax-AI/MiniMax-M3
- GitHub MSA: https://github.com/MiniMax-AI/MSA
- MiniMax Code: https://agent.minimax.io/
- MiniMax API: https://platform.minimax.io/
- Documentacion API: https://platform.minimax.io/docs/guides/text-generation
- Web oficial: https://www.minimax.io
- ModelScope: https://modelscope.cn/organization/minimax
- Discord: https://discord.com/invite/DPC4AHFCBw
- SGLang: https://docs.sglang.io/
- SGLang cookbook: https://docs.sglang.io/cookbook/autoregressive/MiniMax/MiniMax-M3
- vLLM: https://github.com/vllm-project/vllm
- vLLM recipes: https://recipes.vllm.ai/MiniMaxAI/MiniMax-M3
- Transformers docs: https://huggingface.co/docs/transformers/model_doc/minimax_m3_vl
- KTransformers: https://github.com/kvcache-ai/ktransformers
- KTransformers tutorial: https://github.com/kvcache-ai/ktransformers/blob/main/doc/en/kt-kernel/MiniMax-M3-Tutorial.md
- unsloth: https://unsloth.ai
- unsloth tutorial: https://unsloth.ai/docs/models/minimax-m3
- ATOM (ROCm): https://github.com/ROCm/ATOM/tree/main
- Guia ATOM: https://github.com/ROCm/ATOM/blob/main/recipes/MiniMax-M3.md
