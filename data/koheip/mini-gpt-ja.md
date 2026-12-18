# koheip/mini-gpt-ja

## Resumen

Mini-GPT-ja es un repositorio de investigación de koheip que agrupa 18 experimentos de implementación desde cero de arquitecturas y técnicas de IA moderna, todos ejecutados en una única GPU de consumo (NVIDIA GeForce RTX 4070 Ti, 12 GB). Incluye modelos pequeños (Mini-GPT, Mini-Llama3-JA, Mini-Mamba-2, Mini-Jamba, DiffuLLaMA, Mini-LLaVA, Mini-Agent, Mini-Audio), implementados únicamente con PyTorch y operaciones básicas, con el objetivo de reproducir y estudiar de forma transparente arquitecturas, leyes de escalado y fenómenos de fallo (colapso de modelo, knowledge distillation, RL con recompensas verificables, etc.).

El componente de mayor tamaño es un Mini-Llama3 en japonés de 125,26 M de parámetros entrenado con 2.500 M de tokens de FineWeb-2 (`jpn_Jpan`) en una H100 y ajustado con SFT sobre `databricks-dolly-15k-ja`. El repositorio también incluye un estudio independiente sobre el "paradox de olvido de `modules_to_save`" en PEFT, con 57 modelos evaluados.

Es relevante porque ofrece un laboratorio reproducible y educativo para estudiar desde dentro el comportamiento de modelos pequeños en japonés, con código, logs y pesos abiertos bajo licencia MIT. No está pensado como un modelo de producción de propósito general: el propio autor advierte de que los modelos de 125M presentan alucinaciones en conversación libre y no sustituyen a modelos de 7B o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT/Llama3 (con variantes MoE, Mamba-2, Jamba, DiffuLLaMA, VLM, DiT, WorldModel, Audio RVQ en los distintos experimentos) |
| Parametros totales | 125,26 M (Mini-Llama3-JA); 15,3 M máximo en los experimentos A–R; 540 K en el estudiante de destilación |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona uso de un modelo 7B cuantizado a 4 bits como referencia, no del propio modelo) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | PyTorch (safetensors no confirmado) |

## Arquitectura y entrenamiento

El repositorio implementa desde cero un conjunto de arquitecturas con PyTorch puro: un Mini-GPT estilo GPT, un Mini-Llama3-JA (con embeddings compartidos en la versión de 125M), un Mini-Mamba-2 (state-space model), un Mini-Jamba híbrido, un DiffuLLaMA basado en diffusion transformer con flow matching, un Mini-LLaVA multimodal, un Top-K Sparse Autoencoder para interpretabilidad mecanicista, un Neural Process Reward Model, un Mini-DiT, un Mini-WorldModel, un Mini-Agent con tool use y un Mini-Audio con RVQ codec. El tokenizador es Byte-BPE propio.

El entrenamiento del Mini-Llama3 de 125,26 M usa 2.500 M de tokens de FineWeb-2 (`jpn_Jpan`), siguiendo la regla de Chinchilla (20× parámetros), con un mejor PPL de validación held-out de 33,45. Después se aplica SFT sobre `databricks-dolly-15k-ja` (14.798 ejemplos tras eliminar 217 duplicados), reduciendo el PPL de validación de asistente de 27,17 a 23,68. El repositorio también cubre DPO/RPO, GRPO, STaR, QLoRA, distillation con Forward-KL, self-distillation recursiva y un estudio de retención tras SFT con 57 modelos y tests estadísticos.

## Capacidades

- Generación de texto en japonés con modelos pequeños (Mini-GPT, Mini-Llama3-JA).
- Razonamiento con recompensas verificables (estilo STaR / DeepSeek-R1) en el experimento C.
- Auto-mejora recursiva con self-distillation (experimento B) y estudio del colapso de modelo.
- Tool calling y agentes multi-paso (Mini-Agent, experimento Q).
- Capacidades multimodales de visión (Mini-LLaVA, experimento L) y de audio (Mini-Audio con RVQ, experimento R).
- Generación de imágenes con diffusion transformer / flow matching (Mini-DiT, experimento O).
- Interpretabilidad mecanicista con Sparse Autoencoder y activation steering.
- Procesos de razonamiento con Neural Process Reward Model y test-time compute.
- World modeling en el experimento P.
- Alineación mediante SFT, DPO, GRPO y QLoRA.

## Casos de uso

- Educación e investigación en arquitecturas de LLM: el repositorio permite reproducir y modificar implementaciones desde cero (GPT, Llama3, Mamba-2, Jamba) en una sola GPU de consumo, ideal para cursos, tesis y laboratorios de interpretabilidad.
- Estudio de colapso de modelo y self-distillation: los experimentos B y C permiten reproducir en 10 generaciones cómo el entrenamiento recursivo con datos sintéticos degrada el PPL (de 19,25 a 689,77) y cómo el anclaje con Forward-KL lo mitiga.
- Análisis de PEFT y retención de conocimiento: el estudio de `modules_to_save` con 57 modelos sirve para evaluar estrategias de ajuste fino en modelos japoneses pequeños antes de escalar a modelos mayores.
- Prototipado de agentes con tool use: el Mini-Agent (experimento Q) puede usarse como banco de pruebas para diseñar políticas de tool calling y evaluación de agentes en un entorno controlado y de bajo coste.
- Experimentos de multimodalidad ligera: Mini-LLaVA y Mini-Audio permiten validar pipelines de visión-lenguaje y audio-lenguaje con modelos de pocos millones de parámetros antes de pasar a modelos grandes.
- Interpretabilidad y steering: el Top-K SAE y las técnicas de activation steering permiten estudiar representaciones internas y controlar el comportamiento de modelos pequeños con fines didácticos.
- Reproducción de resultados de papers recientes: el repositorio implementa variantes de STaR, GRPO, DPO, diffusion LLM y flow matching con código abierto y logs completos, útil para validar afirmaciones de artículos en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos reportados por el autor son métricas propias de sus experimentos:

| Metrica | Valor |
|---|---|
| PPL de validación held-out (Mini-Llama3 125M, pre-entrenamiento) | 33,45 |
| PPL de validación de asistente (SFT sobre dolly-15k-ja) | 27,17 → 23,68 |
| Destilación Forward-KL (estudiante 4,9% del profesor) | ValPPL 21,78 → 20,35; Top-1 37,41% → 38,72% |
| Colapso tras 10 generaciones (naive) | ValPPL 19,25 → 689,77; 44,6% del vocabulario extinto |
| Self-distillation + RSI (10 generaciones) | ValPPL 25,45; Distinct-3 48,05% |

## Requisitos de hardware

- VRAM estimada para inferencia: el Mini-Llama3 de 125M en fp16 ocupa aproximadamente 250 MB de pesos; el estudiante de destilación de 266 K parámetros ocupa alrededor de 1 MB; el repositorio completo pesa 0,9 GB.
- GPU recomendadas: el autor ha ejecutado todos los experimentos en una NVIDIA GeForce RTX 4070 Ti (12 GB) y el pre-entrenamiento del modelo de 125M en una H100 (80 GB).
- Cabe en cualquier GPU de consumo con 4 GB o más, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: el repositorio usa PyTorch puro y `torchrun` para DDP; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Existe una demo en Hugging Face Spaces con inferencia en JavaScript puro en el navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| koheip/mini-gpt-ja (Mini-Llama3-JA) | 125,26 M | no disponible | MIT | Hugging Face y GitHub |
| llm-jp/llm-jp-3-150m | 150 M | no disponible | no disponible en la información | Hugging Face |
| Modelos GPT-2 pequeños (124M) | 124 M | 1.024 tokens | MIT | Hugging Face |

La comparación con llm-jp-3-150m aparece en el propio estudio del autor (16 modelos entrenados con 2,1 T de tokens y embeddings no compartidos), lo que convierte a Mini-Llama3-125M en una alternativa reproducible y de menor coste computacional para investigación en japonés.

## Limitaciones y advertencias

- Los modelos de 125M presentan alucinaciones frecuentes en conversación libre y no sustituyen a modelos de 7B o superiores.
- La mayoría de los experimentos (16 de 18) se han ejecutado con una única semilla (seed=42); solo los experimentos A y R tienen validación multi-semilla.
- Los resultados de los experimentos H, L, O, P, Q y R provienen de entornos sintéticos y plantillas controladas; las métricas del 95–100% reflejan reproducción de comportamiento algorítmico, no rendimiento en datos reales.
- No hay experiencia documentada en entrenamiento multi-nodo, desarrollo en equipo ni operación en producción.
- El soporte multilingüe se limita al japonés; no se documentan capacidades en otros idiomas.
- Aunque la licencia es MIT (permite uso comercial), el tamaño y las limitaciones de los modelos desaconsejan su uso en producción sin validación adicional.
- No se han publicado benchmarks estándar, por lo que no es posible comparar directamente con modelos de la misma categoría mediante métricas convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koheip/mini-gpt-ja
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/koheip/mini-gpt-ja-demo
- Repositorio GitHub: https://github.com/koheip/mini-llm
- Informe técnico (japonés): PAPER.md en el repositorio
- Informe técnico (inglés): PAPER_EN.md en el repositorio
- Estudio sobre `modules_to_save` (inglés): sft_retention_study/REPORT_SFT_RETENTION.md
- Fuente LaTeX del estudio: sft_retention_study/arxiv_paper/main.tex
- Logs del entrenamiento de 125M: runs_125m_logs/ en el repositorio
