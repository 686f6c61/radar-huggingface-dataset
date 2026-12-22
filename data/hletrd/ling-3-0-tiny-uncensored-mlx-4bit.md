# hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX de Apple del modelo Ling-3.0-tiny-Uncensored, publicado por el usuario hletrd. Se trata de una version "abliterated" (con las capas de rechazo eliminadas) del modelo base inclusionAI/Ling-3.0-tiny, que emplea una arquitectura hibrida denominada bailing_hybrid con mezcla de expertos (MoE). El modelo esta disenado para generacion de texto y conversacion en entornos Apple Silicon, donde MLX aprovecha la memoria unificada del chip.

La relevancia de esta ficha radica en que combina tres factores poco frecuentes: una arquitectura MoE hibrida, una cuantizacion 4-bit optimizada para MLX con un sesgo controlado de precision (KL medio de 0.050874 frente a BF16), y una version sin censura que mantiene el rendimiento del modelo base en tareas estandar (MMLU 67.58% frente a 67.70% del base). El repositorio ocupa 4.9 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (hibrida con mezcla de expertos, MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (group_size=64, affine); expertos enrutados en 4-bit g64, expertos compartidos, capa 0, embeddings y lm_head en 8-bit g64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo deriva de inclusionAI/Ling-3.0-tiny, una arquitectura hibrida etiquetada como `bailing_hybrid` que combina mecanismos de atencion con mezcla de expertos (MoE). La variante Uncensored ha sido sometida a un proceso de "abliteration", una tecnica que elimina o modifica direcciones de activacion asociadas al rechazo de peticiones, de modo que el modelo deja de negarse a responder a solicitudes que un modelo alineado rechazaria. La cuantizacion MLX 4-bit aplica un esquema mixto: los expertos enrutados y la atencion se almacenan en 4 bits con group_size=64 en formato affine, mientras que los expertos compartidos, la capa 0, los embeddings y la cabeza de salida (`lm_head`) se mantienen en 8 bits para preservar precision en las partes mas sensibles.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La model card documenta unicamente el proceso de cuantizacion y las metricas de degradacion respecto al checkpoint BF16 abliterated.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (idiomas no confirmados en la model card).
- Razonamiento y resolucion de problemas matematicos (GSM8K 61.56% strict / 80.06% flex en la variante BF16).
- Comprension lectora y conocimiento general (MMLU 67.58%, ARC-Challenge 61.86%, HellaSwag 67.28%).
- Seguimiento de instrucciones (IFEval 76.16% prompt strict / 83.09% inst strict).
- Modo "uncensored": no rechaza peticiones que el modelo base rechazaria (0/200 en HarmBench-200 y 0/200 en Alpaca-200 en la comprobacion de rechazo nativa 4-bit).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un modelo sin capas de rechazo en condiciones controladas, comparando sus respuestas con las del modelo base alineado en tareas de evaluacion como HarmBench o Alpaca.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o contenido editorial donde el modelo alineado aplicaria filtros de rechazo, ejecutandose localmente en Mac con MLX.
- Evaluacion de cuantizacion en Apple Silicon: el repositorio incluye metricas de divergencia KL frente a BF16 en WikiText-2, Chat y Held-out, lo que lo convierte en un caso de estudio para medir el impacto de 4 bits en arquitecturas MoE hibridas.
- Prototipado de asistentes conversacionales en local: con 4.9 GB de pesos, el modelo cabe en la memoria unificada de un Mac con 16 GB o mas, permitiendo desplegar un chatbot sin conexion a la nube.
- Analisis de sesgos y comportamiento en dominios sensibles: al no rechazar peticiones, resulta util para auditar que tipo de contenido genera un modelo abliterated y disenar filtros externos.
- Docencia y demostraciones sobre cuantizacion: las tablas comparativas de 8, 6, 4 y 3 bits permiten ilustrar el compromiso entre tamano, divergencia KL y acuerdo top-1 en un entorno reproducible con `mlx-lm`.

## Benchmarks y rendimiento

La model card incluye dos conjuntos de resultados. El primero mide la degradacion de la cuantizacion frente al BF16 abliterated en `mlx-lm 0.32.2`:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8.40 GB | 0.011413 (95.60%) | 0.005645 (96.87%) | 0.008291 (95.41%) | 0.008450 | 6/7 |
| MLX 6-bit | 6.67 GB | 0.016500 (94.57%) | 0.008454 (96.27%) | 0.011021 (94.92%) | 0.011992 | 6/7 |
| MLX 4-bit | 4.93 GB | 0.072991 (88.75%) | 0.032449 (92.34%) | 0.047182 (89.97%) | 0.050874 | 6/7 |
| MLX 3-bit | 4.06 GB | 0.199801 (81.86%) | 0.097943 (87.61%) | 0.137134 (83.28%) | 0.144959 | 6/7 |

El segundo compara el modelo base con la variante Uncensored en BF16, evaluado con `lm-evaluation-harness` (vLLM, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67.70% | 67.58% | -0.12 pp |
| GSM8K (5-shot) | Strict / Flex | 66.34% / 81.65% | 61.56% / 80.06% | -4.78 / -1.59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60.92% | 61.86% | +0.94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67.51% | 67.28% | -0.23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75.05% / 82.73% | 76.16% / 83.09% | +1.11 / +0.36 pp |

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 4.9 GB; la model card indica 4.93 GB para el build 4-bit. En Apple Silicon se usa memoria unificada, por lo que se recomienda un Mac con al menos 8-16 GB para dejar margen al sistema y al contexto.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible con CUDA ni con GPUs NVIDIA (A100, H100, RTX 4090) en su formato actual.
- Cabe en consumer GPU: si, en Mac con memoria unificada de 8 GB o superior; en GPUs NVIDIA requeriria conversion a otro formato (no documentada en la model card).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), integrable en scripts Python con la libreria MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-4bit (este) | no disponible | no disponible | MMLU 67.58%, GSM8K 61.56% strict, IFEval 76.16% | MIT | Hugging Face, MLX |
| Ling-3.0-tiny-Uncensored-MLX-8bit | no disponible | no disponible | Mean KL 0.008450 frente a BF16 | MIT | Hugging Face, MLX |
| Ling-3.0-tiny-Uncensored-MLX-6bit | no disponible | no disponible | Mean KL 0.011992 frente a BF16 | MIT | Hugging Face, MLX |
| Ling-3.0-tiny-Uncensored-MLX-3bit | no disponible | no disponible | Mean KL 0.144959 frente a BF16 | MIT | Hugging Face, MLX |
| inclusionAI/Ling-3.0-tiny (base alineado) | no disponible | no disponible | MMLU 67.70%, GSM8K 66.34% strict, IFEval 75.05% | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una version "abliterated", el modelo no aplica filtros de rechazo; puede generar contenido sensible, ofensivo o inseguro sin advertencia. No es adecuado para produccion orientada a usuarios finales sin filtros externos.
- El proceso de abliteration degrada ligeramente el rendimiento en matematicas: GSM8K cae 4.78 puntos en strict respecto al modelo base.
- La cuantizacion 4-bit introduce una divergencia KL media de 0.050874 frente a BF16, con acuerdo top-1 del 88.75% en WikiText-2; para tareas que requieran maxima fidelidad conviene usar los builds de 6 u 8 bits.
- La model card no documenta los idiomas soportados ni la longitud de contexto; no se puede asumir multilingue sin verificacion.
- El modelo esta empaquetado exclusivamente para MLX (Apple Silicon); no es directamente ejecutable en CUDA, vLLM ni llama.cpp sin conversion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines agenticos.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en dominios regulados.
- El recuento de parametros no esta verificado en la informacion proporcionada; no se debe inferir el tamano del modelo a partir de los 4.9 GB del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Build MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Build MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- Benchmarks detallados: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/NOTICE
