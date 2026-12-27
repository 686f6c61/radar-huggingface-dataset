# asf0/LFM2.5-24B-A2B-GSQ-W4A16

## Resumen
LFM2.5-24B-A2B-GSQ-W4A16 es una cuantización mixta en precisión W4A16, publicada por el usuario asf0, del modelo base LiquidAI/LFM2.5-24B-A2B de Liquid AI. El modelo base es un transformer híbrido MoE de tipo LFM2.5, con 40 capas, 64 expertos enrutados y una combinación de convoluciones cortas y capas de atención estándar, diseñado para generación de texto conversacional.

La cuantización resulta relevante porque reduce los pesos a formato `compressed-tensors` (`pack-quantized`) compatible con vLLM sin kernels personalizados, pasando de 48,19 GiB de VRAM en BF16 a 14,84 GiB en W4A16, lo que permite desplegar este modelo MoE de 24B en una GPU de 16 GB. Según la model card del autor, la versión v4 reduce la divergencia KL (BOS-KLD) a 0,0639 frente a los 0,1219 de la versión v2, con un acuerdo top-1 del 89,77 % y un rendimiento en GSM8K emparejado de 184/250 (73,6 %) frente a 183/250 (73,2 %) del modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (convolución corta + atención) |
| Parametros totales | No disponible (la model card menciona 24B-A2B en el nombre y 64 expertos enrutados con 38 capas MoE) |
| Parametros activos | No disponible |
| Longitud de contexto | 131072 (según el comando de despliegue con `--max-model-len 131072` en vLLM) |
| Tipos de cuantizacion | W4A16-g32 (`uint4b8`) y W8A16-g128 (`uint8b128`), incluido en `compressed-tensors` |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (heredada del modelo base) |
| Formato de pesos | `safetensors` (`compressed-tensors`, `pack-quantized`) |

## Arquitectura y entrenamiento
El modelo base es un MoE híbrido con 40 capas, 64 expertos enrutados por capa MoE, y una mezcla de convoluciones cortas (`short_conv`) y capas de atención. La cuantización GSQ-W4A16 se aplicó en tres fases: (1) GPTQ dinámico con suavizado SwiGLU sobre los 38 × 64 expertos enrutados, calibrado con 256 secuencias de 1024 tokens procedentes de WikiText-103, código Python, GSM8K y Wikipedia en francés y español; (2) promoción de las 6 capas MoE más sensibles (384 expertos) a W8A16-g128 según el error relativo normalizado por varianza; y (3) ajuste KL-QAD con gradientes exactos de cola, 160 pasos, frente a las top-64 logprobs del profesor BF16. Las 106 proyecciones densas se promovieron a W8A16-g128. Los embeddings, `lm_head`, los kernels de convolución corta y los routers se mantuvieron en BF16.

## Capacidades
- Generación de texto conversacional, con plantilla de chat declarada (`conversational`).
- Razonamiento con modo de pensamiento, con etiquetas think compatibles con el parser `deepseek_r1` de vLLM.
- Uso de herramientas (tool calling) con parser `lfm2` (`--enable-auto-tool-choice`).
- Decodificación especulativa con el borrador `LiquidAI/LFM2.5-24B-A2B-DSpark` (4 tokens especulativos).
- Generación multilingüe parcial, dado que la calibración incluyó datos en francés y español, aunque no se documentan los idiomas oficiales.
- Compatibilidad con `transformers` y con vLLM en NVIDIA (Marlin), AMD ROCm y GPUs de memoria unificada.

## Casos de uso
- Atención al cliente multiplataforma: el modelo soporta conversación multiturno y 128K tokens de contexto, permitiendo mantener historiales largos y consultar políticas y pedidos mediante tool calling.
- Automatización de agentes con herramientas: al integrarse en vLLM con `--tool-call-parser lfm2`, el modelo puede encadenar llamadas a APIs, bases de datos y webs para tareas de varios pasos.
- Generación y análisis de código: está calibrado con código Python y admite razonamiento en modo think, lo que permite revisiones de código y generación de scripts técnicos.
- Razonamiento matemático: el modelo se evaluó y cuantizó con GSM8K, ofreciendo resultados prácticamente idénticos al BF16 (73,6 % vs 73,2 %), lo que lo hace válido para tutores matemáticos y resolución de problemas escolares.
- Asistentes de búsqueda y resumen documental: con 128K tokens de contexto, puede procesar informes extensos y extraer respuestas estructuradas con citas de la fuente.
- Despliegue en hardware con recursos limitados: cabe en una GPU de 16 GB (14,84 GiB de VRAM) o en sistemas con memoria unificada como AMD Strix Halo, siendo viable para equipos de desarrollo con una RTX 4090 o RTX 4080 de 16 GB.
- Chat en línea de bajo coste: al ejecutarse en vLLM con soporte de decodificación especulativa y cuantización mixta, permite servir varias sesiones sobre una sola GPU.

## Benchmarks y rendimiento
La model card del autor incluye los siguientes resultados verificados en vLLM V1 (WikiText-2 held-out, `depth=2048`, y GSM8K emparejado con decodificación greedy):

| Modelo | Disco | VRAM (vLLM) | BOS-KLD @ 2K (↓) | p95 KLD (↓) | Top-1 (↑) | Delta top-20 | PPL vs BF16 (5,917) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 45 GB | 48,19 GiB | 0,00000 | 0,0000 | 100,0 % | 0,0000 | 5,917 | 183/250 (73,2 %) |
| FP8 | 24 GB | 24,53 GiB | 0,04992 | 0,1688 | 90,51 % | -0,0025 | 6,076 (+2,67 %) | — |
| GSQ-W4A16 v2 | 13 GB | 13,57 GiB | 0,12185 | 0,4501 | 84,68 % | +0,0118 | 5,513 (-6,83 %) | — |
| **GSQ-W4A16 v4** | **15,9 GB** | **14,84 GiB** | **0,06390** | **0,2499** | **89,77 %** | **-0,0009** | **5,749 (-2,84 %)** | **184/250 (73,6 %)** |

Mejoras declaradas por el autor: reducción de BOS-KLD del 47,6 % respecto a v2 y del 52,9 % respecto a v1; reducción del error p95 del 44,5 %; mejora del top-1 de +5,09 puntos; y eliminación del sesgo de masa top-20 (+0,0118 → -0,0009). La diferencia en GSM8K emparejado frente a BF16 no es estadísticamente significativa (p = 1,0000).

## Requisitos de hardware
- VRAM para inferencia: 14,84 GiB en vLLM con la cuantización W4A16 v4.
- GPUs recomendadas: cualquier GPU NVIDIA con 16 GB o más (RTX 4080 16 GB, RTX 4090 24 GB, A100, H100) con backend Marlin; GPUs AMD con ROCm; y GPUs con memoria unificada.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080 16 GB y 4080 Super; también en AMD Strix Halo (Radeon 8060S).
- Opciones de despliegue: vLLM upstream (integrado, sin kernels personalizados), `transformers`, y la imagen `ghcr.io/asf0/strix-vllm:latest` para Strix Halo. No se documenta soporte para llama.cpp ni Ollama.
- Rendimiento medido en Strix Halo: 54,3 tok/s en decodificación (+44,0 % frente al vLLM estándar, que obtiene 37,7) y 3.103 tok/s en prefill (+63,4 % frente a 1.899).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión | VRAM (vLLM) | Licencia |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B (BF16) | 24B-A2B (MoE) | No disponible | BF16 | 48,19 GiB | LFM Open License v1.0 |
| LFM2.5-24B-A2B-FP8 | 24B-A2B (MoE) | No disponible | FP8 | 24,53 GiB | LFM Open License v1.0 |
| GSQ-W4A16 v2 | 24B-A2B (MoE) | No disponible | W4A16 | 13,57 GiB | LFM Open License v1.0 |
| **GSQ-W4A16 v4 (este)** | 24B-A2B (MoE) | 131072 | W4A16/W8A16 | 14,84 GiB | LFM Open License v1.0 |

Otras alternativas comparables como Qwen2.5-MoE o Mixtral no se han evaluado en la información disponible; no hay datos disponibles para compararlas.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos específicos, aunque el modelo hereda los del modelo base LFM2.5.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en la model card.
- Idiomas: no se especifica la lista oficial de idiomas; la calibración usó textos en inglés, francés y español.
- Licencia: LFM Open License v1.0, que puede contener restricciones para uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Precisión: aunque el BOS-KLD (0,0639) es cercano al de FP8 (0,0499), no es idéntico al BF16; la PPL empeora un 2,84 %. Aunque GSM8K muestra equivalencia estadística, tareas más sensibles pueden acusar la cuantización.
- Calibración sesgada al dominio: los datos de calibración incluyen WikiText-103, Python, GSM8K y Wikipedia; dominios muy alejados podrían presentar mayor degradación.
- No hay soporte documentado para llama.cpp, Ollama o GGUF, lo que limita el despliegue en entornos sin vLLM o transformers.
- La model card no documenta la longitud exacta de contexto del modelo base, solo el valor usado en el comando de vLLM (`--max-model-len 131072`).

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/asf0/LFM2.5-24B-A2B-GSQ-W4A16)
- [Modelo base LiquidAI/LFM2.5-24B-A2B](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B)
- [Borrador especulativo LiquidAI/LFM2.5-24B-A2B-DSpark](https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-DSpark)
- [Repositorio libstrix de asf0](https://github.com/asf0/libstrix)
- [Imagen Docker strix-vllm](https://github.com/asf0/libstrix)
