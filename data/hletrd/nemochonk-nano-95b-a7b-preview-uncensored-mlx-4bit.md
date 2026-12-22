# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantización en 4 bits para MLX (Apple Silicon) del modelo Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored, que a su vez deriva de mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de la familia Mistral 5 Nano Preview. Se trata de un transformer de mezcla de expertos (MoE) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token, con ventana de contexto de 1 millón de tokens y entrada multimodal (texto e imagen). El modelo original fue preentrenado conjuntamente por Mistral y NVIDIA en el marco de la Nemotron Coalition.

La variante Uncensored ha sido sometida a un proceso de abliteración de rechazo en dos pasadas, lo que elimina las capas de negativa del modelo base a costa de pequeñas pérdidas de rendimiento en benchmarks (por ejemplo, -1,82 pp en MMLU o -1,21 pp en GSM8K). Esta cuantización concreta mantiene los expertos enrutados en MXFP4 nativo (bit-exact) y los pesos de visión en BF16, con un tamaño de repositorio de 56,7 GB y una media de 4,52 bits por peso.

Su relevancia radica en que permite ejecutar un modelo de clase frontera con contexto de 1M tokens en hardware Apple Silicon mediante MLX, algo que el formato original (pensado para H100/H200 en FP8) no facilita. Como contrapartida, el soporte de `mistral_large5` en `mlx-lm` aún no está disponible, por lo que el repositorio incluye un cargador Metal independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Mistral Large 5, `mistral_large5`) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 4-bit (MXFP4 + 8-bit), media de 4,52 bpw |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (MLX), tokenizer `tekken.json` (n4-v6, ~262k vocabulario) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 95,2B parámetros totales y 6,7B activos, diseñado para servir en una sola GPU (H100 o H200 en FP8 en su formato original). Emplea el tokenizador n4-v6 con un vocabulario de aproximadamente 262.000 tokens, soporta entrada de texto e imagen con salida de texto y ofrece un parámetro de esfuerzo de razonamiento configurable (low, high, max; por defecto high). Fue preentrenado conjuntamente por Mistral y NVIDIA dentro de la Nemotron Coalition.

Sobre el modelo base se aplicó una abliteración de rechazo en dos pasadas (identificador de revisión `b53157c9e7`) que da lugar a la variante Uncensored. Esta cuantización MLX-4bit conserva los expertos enrutados en MXFP4 nativo sin pérdida adicional (bit-exact) y mantiene los pesos de visión en BF16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (low, high, max).
- Entrada multimodal: texto e imagen, con salida de texto.
- Generación de código y resolución de problemas matemáticos (evaluado en GSM8K).
- Seguimiento de instrucciones (evaluado en IFEval).
- Capacidades multilingües en aproximadamente 50 idiomas.
- Contexto de 1 millón de tokens para documentos extensos y sesiones agénticas prolongadas.
- Modo de razonamiento con etiquetas think, cerrable mediante `[THINK][/THINK]`.
- Variante sin censura (abliterated): reduce los rechazos del modelo base.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Atención al cliente y copilotos conversacionales: la ventana de 1M tokens permite mantener historiales de conversación muy largos y contexto de cliente acumulado sin truncar, con 6,7B parámetros activos que abaratan la inferencia en alto volumen.
- Análisis de documentos extensos: informes, contratos o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada gracias al contexto de 1M tokens, evitando técnicas de chunking y recuperación.
- Generación de código en producción: el modelo obtiene 92,65% en GSM8K y métricas sólidas en IFEval, lo que lo hace apto para asistentes de programación y tareas de razonamiento estructurado.
- Flujos agénticos de múltiples pasos: el contexto de 1M tokens y el esfuerzo de razonamiento ajustable permiten sesiones largas de agentes con planificación y ejecución iterativa.
- Procesamiento multimodal: descripción de imágenes, extracción de información de capturas o documentos escaneados, y respuesta a preguntas sobre imágenes combinadas con texto.
- Investigación y ajuste fino local: al ejecutarse en Apple Silicon vía MLX, permite a investigadores experimentar y afinar un modelo de clase frontera en equipos de escritorio.
- Traducción y resumen multilingüe: con aproximadamente 50 idiomas soportados, es adecuado para pipelines de traducción y resumen de contenido multilingüe.
- Aplicaciones que requieren menor tasa de rechazo: la variante abliterated resulta útil en dominios creativos o de investigación donde el modelo base rechaza peticiones legítimas.

## Benchmarks y rendimiento

Calidad de la cuantización frente a la referencia nativa `mistralai/NemoChonk-Nano-95B-A7B-Preview` (WikiText-2, Mistral v15 chat y texto reservado, 160×512 tokens):

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 4,52 | 0,04443 | 0,04176 | 0,03956 | 0,05198 | 91,50% | 7/7 |

Comparativa de capacidades frente al modelo base (evaluado en GGUF `MXFP4_MOE` con `llama.cpp`, decodificación greedy, `reasoning_effort="low"`, etiquetas think cerradas y `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- Tamaño del repositorio: 56,7 GB en disco (pesos MLX 4-bit, media 4,52 bpw).
- VRAM/unified memory estimada: en torno a 57 GB para cargar los pesos, más overhead de KV cache; no se proporciona una cifra oficial de memoria total en la información disponible.
- Hardware objetivo de esta cuantización: Apple Silicon con memoria unificada suficiente (Mac Studio o MacBook Pro de gama alta con 64 GB o más).
- El modelo original está pensado para 1× H100 o 1× H200 en FP8.
- No cabe en GPU de consumo con menos de 64 GB de VRAM.
- Despliegue: MLX (cargador Metal independiente `mlx_mistral_large5.py` incluido en el repositorio); el soporte de `mistral_large5` en `mlx-lm` está pendiente. Para GGUF existe una variante `MXFP4_MOE` evaluada con `llama.cpp`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit | 95,2B / 6,7B | 1M | 81,61% | Mistral 5 Ecosystem Open-Weight | Hugging Face (MLX 4-bit) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M | 83,43% | Mistral 5 Ecosystem Open-Weight | Hugging Face (FP8/MXFP4) |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored | 95,2B / 6,7B | 1M | 81,61% | Mistral 5 Ecosystem Open-Weight | Hugging Face (formato original) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce el rendimiento respecto al base: -1,82 pp en MMLU, -1,21 pp en GSM8K (strict) y -9,78 pp en GSM8K (flex), -0,68 pp en ARC-Challenge y -0,92 pp en IFEval (prompt strict).
- La eliminación de rechazos puede aumentar la probabilidad de generar contenido inapropiado o no seguro; requiere filtros y moderación adicionales en producción.
- Riesgo de alucinación inherente a modelos de lenguaje; la model card del base advierte de que no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- El soporte de `mistral_large5` en `mlx-lm` está pendiente; el cargador incluido es independiente y puede no recibir mantenimiento.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- El contexto de 1M tokens no está verificado para esta cuantización concreta; las evaluaciones se realizaron con `max_length=8192`.
- La cuantización de 4 bits introduce una divergencia media de KL de 0,04443 y una tasa de acuerdo top-1 del 91,50% frente a la referencia nativa.
- No se dispone de información sobre sesgos específicos del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base (Uncensored): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
