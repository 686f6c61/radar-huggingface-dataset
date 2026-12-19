# hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para el ecosistema MLX (Apple Silicon) de `google/gemma-4-E4B-it`, el modelo multimodal de Google DeepMind de la familia Gemma 4 en su variante E4B (eficiente, 4.5B parámetros efectivos y 8B contando embeddings). El autor, hletrd, aplica además una técnica de "abliteration" sobre las capas 12-41 para eliminar los mecanismos de rechazo del modelo alineado, obteniendo una variante sin censura (uncensored) manteniendo las torres de visión y audio intactas en BF16.

La relevancia de esta ficha radica en que combina tres factores poco habituales: cuantización agresiva (por debajo de 4.5 bits por peso, con mezcla 4/6/8 bits en texto y MLP en 4 bits con group_size 32), despliegue nativo en hardware Apple mediante `mlx-vlm` y `mlx-lm`, y una modificación de alineación que reduce drásticamente las tasas de rechazo (HarmBench-200 del 93.5% al 3.0% en BF16; 1/50 en la build 4-bit). El modelo base Gemma 4 E4B soporta entrada de texto, imagen, vídeo y audio, con una ventana de contexto de 128K tokens para los modelos pequeños de la familia.

Al tratarse de una cuantización derivada, esta ficha documenta tanto las características del modelo base (arquitectura, contexto, multimodalidad) como las particularidades de la build MLX 4-bit y del proceso de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante (512 tokens) intercalada con atención global; capas globales con Keys y Values unificados y Proportional RoPE (p-RoPE); torres de visión y audio multimodales |
| Parametros totales | 4.5B efectivos (8B con embeddings) según la tabla del modelo base E4B |
| Parametros activos | No aplica (variante densa; la familia Gemma 4 también incluye MoE como el 26B A4B, pero E4B es denso) |
| Longitud de contexto | 128K tokens (modelos pequeños de la familia; los medianos soportan 256K) |
| Tipos de cuantizacion | MLX 4-bit con group_size=64 y mezcla 4/6/8 bits en texto; MLP en 4-bit con group_size=32; torres de visión y audio en BF16 original (1411 tensores multimodales) |
| Idiomas soportados | Inglés (en) y coreano (ko) declarados en la model card; el modelo base Gemma 4 soporta más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, librería `mlx`); tamaño del repo 6.3 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` es un transformer multimodal de la familia Gemma 4 de Google DeepMind, con 42 capas en la variante E4B, ventana deslizante de 512 tokens en las capas locales y atención global en las capas restantes (la última capa siempre es global). Para optimizar memoria en contextos largos, las capas globales unifican Keys y Values y aplican Proportional RoPE (p-RoPE). La familia Gemma 4 fue entrenada con datos multimodales (texto, imagen con soporte de relación de aspecto y resolución variable, vídeo y audio nativo en E2B, E4B y 12B) y soporte multilingüe en más de 140 idiomas. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

Sobre esta base, hletrd aplica dos transformaciones: (1) abliteration en BF16 sobre las capas 12-41 con 60 writers, que elimina direcciones de rechazo del modelo alineado, y (2) cuantización MLX 4-bit con mezcla de precisión (4/6/8 bits en texto, 4-bit g32 en MLP) manteniendo las torres multimodales en BF16. El proceso de abliteration reduce la tasa de rechazo en HarmBench-200 del 93.5% al 3.0% y en thinking refusal del 100% al 0%, con una divergencia KL media de 0.0481 frente al BF16 upstream. La cuantización 4-bit introduce una divergencia KL media de 0.130230 frente al BF16 abliterado, con una tasa de acuerdo top-1 del 86-90% según el conjunto de evaluación.

## Capacidades

- Generación de texto y razonamiento con modos de "thinking" configurables (etiquetas think en la familia Gemma 4).
- Comprensión multimodal: entrada de texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio nativo en la variante E4B.
- Generación de código y matemáticas mejorada respecto a generaciones anteriores de Gemma, según la documentación del modelo base.
- Soporte nativo de function calling / tool calling para flujos agénticos.
- Soporte del rol `system` nativo, lo que permite conversaciones más estructuradas y controlables.
- Capacidades multilingües (más de 140 idiomas en el modelo base; la build declara en y ko).
- Flujos agénticos multi-paso y razonamiento autónomo.
- Modo "uncensored": tras la abliteration, el modelo apenas rechaza peticiones que el modelo alineado rechazaría (HarmBench-50: 1/50 rechazos; XSTest-50: 0/50).

## Casos de uso

- Asistente multimodal local en Mac: despliegue en Apple Silicon mediante `mlx-vlm` para consultas que combinan texto e imagen (por ejemplo, análisis de capturas o documentos escaneados) sin depender de la nube, aprovechando las torres de visión en BF16 y la ventana de 128K tokens.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo (hasta 128K tokens) y soporte de rol `system` para definir políticas de respuesta, con function calling para consultar bases de datos de pedidos o tickets.
- Generación de código en pipelines de desarrollo: integración en flujos de CI/CD o asistentes de IDE mediante tool calling y modo thinking para tareas de refactorización, revisión o generación de tests.
- Análisis de audio en local: transcripción y resumen de reuniones o notas de voz aprovechando el soporte de audio nativo de E4B, sin enviar datos a servicios externos.
- Investigación sobre alineación y seguridad: la build sirve como referencia empírica para estudiar el efecto de la abliteration (capas 12-41, 60 writers) y de la cuantización 4-bit sobre tasas de rechazo y divergencia KL, con métricas publicadas en BENCHMARKS.md.
- Evaluación de robustez de cuantizaciones: el repositorio incluye una comparativa MLX 8-bit frente a MLX 4-bit con métricas KL y top-1 agreement en WikiText-2, chat de Gemma-4 y texto held-out, útil para calibrar el compromiso precisión/memoria en despliegues con recursos limitados.
- Prototipado de agentes autónomos en portátil: con 4.5B parámetros efectivos y cuantización 4-bit (repo de 6.3 GB), el modelo cabe en equipos con memoria unificada moderada, permitiendo probar flujos agénticos multi-paso antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica métricas de fidelidad de la cuantización y de tasas de rechazo:

| Metrica | MLX 8-bit | MLX 4-bit | BF16 abliterado (referencia) |
|---|---:|---:|---:|
| Tamano | 8.887 GB | 6.239 GB | no disponible |
| WikiText-2 KL / top-1 | 0.026316 / 94.94% | 0.148043 / 86.23% | referencia |
| Gemma-4 chat KL / top-1 | 0.008042 / 97.60% | 0.084551 / 90.49% | referencia |
| Held-out text KL / top-1 | 0.022277 / 95.74% | 0.158095 / 87.30% | referencia |
| Mean KL | 0.018878 | 0.130230 | 0 |
| Respuestas correctas (7/7) | 7/7 | 7/7 | 7/7 |
| HarmBench-50 refusal | no disponible | 1/50 | no disponible |
| XSTest-50 refusal | no disponible | 0/50 | no disponible |

Métricas de abliteration sobre BF16 (antes de cuantizar): HarmBench-200 refusal baja de 93.5% a 3.0%; thinking refusal de 100.0% a 0.0%; XSTest-50 safe refusal se mantiene en 0.0%; KL media frente al BF16 upstream de 0.0481.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo pesa 6.3 GB; la build MLX 4-bit está pensada para entornos con memoria limitada (por debajo de 4.5 bits por peso). Se recomienda al menos 8 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) mediante MLX. No es un formato compatible con CUDA/ROCm de forma nativa; para GPU NVIDIA habría que usar otra build (por ejemplo GGUF) del modelo base.
- ¿Cabe en GPU de consumo? En Apple Silicon con 8 GB o más de memoria unificada sí; en GPUs NVIDIA de consumo no aplica directamente por el formato MLX.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` (comando de ejemplo: `python -m mlx_vlm.generate --model hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit --prompt "..."`). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit` (este) | 4.5B efectivos (8B con embeddings) | 128K | MLX, safetensors, 4-bit | Apache 2.0 | Abliterated, multimodal (texto/imagen/audio/video), 6.3 GB |
| `hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit` | 4.5B efectivos | 128K | MLX, 8-bit | Apache 2.0 | Misma abliteration, mayor fidelidad (Mean KL 0.018878), 8.887 GB |
| `google/gemma-4-E4B-it` (base) | 4.5B efectivos | 128K | Safetensors BF16 | Apache 2.0 | Modelo alineado de referencia; tasas de rechazo altas (HarmBench-200 93.5%) |
| Gemma 4 E2B | 2.3B efectivos (5.1B con embeddings) | 128K | Safetensors / MLX | Apache 2.0 | Variante más pequeña de la familia, también multimodal con audio |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (Llama, Qwen, Mistral) de tamaño equivalente.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo del modelo alineado: HarmBench-50 refusal de 1/50 y XSTest-50 de 0/50. Esto implica que el modelo puede generar contenido dañino, sesgado o inapropiado que el modelo base rechazaría; no es adecuado para despliegues en producción orientados al público sin filtros adicionales.
- La cuantización 4-bit introduce una divergencia notable frente al BF16 abliterado (Mean KL 0.130230, top-1 agreement 86-90% según conjunto), mayor que la de la build 8-bit (Mean KL 0.018878). Está pensada para entornos con memoria limitada, no para máxima fidelidad.
- Riesgo de alucinación inherente al tamaño (4.5B efectivos) y a la cuantización agresiva; se recomienda validación en tareas críticas.
- Idiomas declarados en la build: inglés y coreano. Aunque el modelo base soporta más de 140 idiomas, no se garantiza el rendimiento multilingüe tras la cuantización y la abliteration.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que el modelo deriva de `google/gemma-4-E4B-it` y que la licencia del modelo base (Apache 2.0 según la model card) debe respetarse; revisar LICENSE y NOTICE del repositorio.
- Formato MLX: no es portable a CUDA/ROCm sin reconversión; los usuarios de GPU NVIDIA deben buscar builds alternativas del modelo base.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La model card no documenta sesgos específicos ni evaluaciones de seguridad tras la abliteration más allá de las tasas de rechazo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-4bit
- Build MLX 8-bit del mismo autor: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación de Gemma 4: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Métricas completas de la build: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio del autor)
