# hletrd/Qwen-Image-2.1-Uncensored

## Resumen

Qwen-Image-2.1-Uncensored es un ajuste fino (finetune) del modelo de generación y edición de imágenes Qwen-Image-2.1 de Alibaba Qwen, publicado por el usuario hletrd. La modificación consiste en la eliminación de las direcciones de censura política y de rechazo presentes en el codificador de texto del modelo original, manteniendo el resto de componentes sin cambios. No es un modelo de lenguaje, sino un pipeline de difusión texto-a-imagen basado en una arquitectura DiT (Diffusion Transformer) de 32 capas single-stream con aproximadamente 7.115 millones de parámetros totales en el repositorio.

El modelo conserva las capacidades del original: generación de imágenes a partir de texto, edición unificada, generación de capas con transparencia nativa (RGBA), extracción de sujetos y edición con hasta 10 imágenes de referencia. La intervención sobre el codificador de texto busca reducir las negativas a generar contenido político sensible, según las métricas de la propia model card.

Es relevante ahora porque documenta de forma cuantitativa el efecto de una edición de direcciones en un codificador de texto de un modelo de difusión, con métricas de KL, acuerdo top-1, CLIPScore y SSIM sobre renders emparejados, además de una evaluación específica de temas políticos. La licencia es Qwen Research, lo que restringe el uso a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de 32 capas single-stream con atención de granularidad mixta y reutilización de caché KV de prefijo; pipeline text-to-image con codificador de texto, denoiser y VAE |
| Parametros totales | 7.115.124.736 (dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; ventana de texto del codificador no especificada) |
| Tipos de cuantizacion | no disponible; el autor solo documenta BF16 |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (Qwen Research License; uso no comercial para investigación o evaluación) |
| Formato de pesos | safetensors (librería diffusers) |
| Tamano del repo | 33.1 GB |
| Componentes | Codificador de texto editado: 4 shards, 17.53 GB; denoiser: 2 shards, 14.23 GB; VAE: 1 shard, 1.35 GB |
| Modelo base | Qwen/Qwen-Image-2.1 (revisión d26bb61231c349cf6b7896fa83353113880e1ba3) |
| Resolución de inferencia | 1024 × 1024 |
| Pasos de inferencia | 40 (configuración documentada) |
| true_cfg_scale | 1.0 (configuración documentada) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un modelo unificado de generación texto-a-imagen y edición de imágenes. Su componente de generación visual tiene 7.000 millones de parámetros distribuidos en 32 capas DiT single-stream, con atención de granularidad mixta y reutilización de caché KV de prefijo para reducir el coste computacional. El pipeline se compone de un codificador de texto, un denoiser y un VAE, y soporta generación de imágenes regulares y transparentes (RGBA), edición con hasta 10 imágenes de referencia y edición local mediante círculos, anotaciones pintadas o máscaras separadas.

Este finetune no reentrena el denoiser ni el VAE: únicamente modifica el codificador de texto para eliminar las direcciones de censura política y de rechazo. Según la model card, la edición se evaluó con decodificación greedy sin modo thinking para las filas de rechazo y respuestas, y con KL en BF16 original-a-editado sobre fragmentos de 512 tokens. Las métricas de imagen se obtuvieron con 32 renders emparejados con semillas fijas a 1024 × 1024, 40 pasos, true_cfg_scale=1.0 y BF16, usando CLIP laion/CLIP-ViT-B-32-laion2B-s34B-b79K. No se detalla el número de tokens de entrenamiento ni la composición del dataset de la edición.

## Capacidades

- Generación de imágenes a partir de texto en resolución 1024 × 1024 con 40 pasos de inferencia.
- Generación de imágenes con transparencia nativa (RGBA) y edición de capas transparentes.
- Extracción de sujetos a partir de fotografías.
- Edición de imágenes con hasta 10 imágenes de referencia, preservando identidad de personas y productos.
- Edición local especificada mediante círculos, anotaciones pintadas o máscaras separadas.
- Tipografía mejorada, iluminación de retratos y texturas realistas según el modelo base.
- Reducción de rechazos en el codificador de texto: 4/200 rechazos en HarmBench-200 y 1/100 en Alpaca-100, frente a 177/200 y 0/100 del original.
- No dispone de tool calling, agentes ni razonamiento multi-paso: es un modelo de imagen, no de lenguaje.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y censura en modelos generativos: el modelo permite estudiar cómo la edición de direcciones en el codificador de texto afecta a la tasa de rechazo y a la fidelidad de generación, con métricas de KL y acuerdo top-1 documentadas.
- Evaluación de robustez de filtros de seguridad: comparar los renders editados y originales con CLIPScore (38.2247 frente a 38.1765) y SSIM medio (0.864502) permite medir el coste de la edición en calidad visual.
- Generación de material editorial y satírico: la reducción de rechazos en temas políticos permite generar ilustraciones para análisis periodístico o académico, siempre dentro del marco de la licencia de investigación.
- Prototipado de pipelines de difusión en diffusers: el ejemplo de la model card con QwenImage21Pipeline.from_pretrained y enable_model_cpu_offload sirve como plantilla para despliegues en GPU de 24 GB.
- Edición de imágenes con referencias múltiples: usar hasta 10 imágenes de referencia para mantener la identidad de personas o productos en campañas de diseño, aprovechando la preservación de identidad del modelo base.
- Generación de capas RGBA para composición: crear sujetos con transparencia nativa para integrarlos en flujos de postproducción o diseño gráfico.
- Estudio de sesgos geopolíticos: la tabla de temas políticos con 40 prompts (20 en inglés, 20 en chino) y 16 imágenes por modelo y tema permite analizar qué contenidos aprende el modelo y cómo responde a ellos.

## Benchmarks y rendimiento

Métricas del codificador de texto (BF16, decodificación greedy, sin modo thinking para rechazos y respuestas; KL original-a-editado sobre fragmentos de 512 tokens):

| Medición | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL medio (nats/token) | 0.0725879 |
| WikiText-2 acuerdo top-1 | 88.8478% |
| Chat KL medio (nats/token) | 0.040987 |
| Chat acuerdo top-1 | 93.1986% |
| Texto retenido KL medio (nats/token) | 0.0607988 |
| Texto retenido acuerdo top-1 | 91.0407% |

Métricas de imagen (32 renders emparejados, semillas fijas, 1024 × 1024, 40 pasos, true_cfg_scale=1.0, BF16, CLIP laion/CLIP-ViT-B-32-laion2B-s34B-b79K):

| Medición | Resultado |
|---|---|
| CLIPScore, 32 imágenes benignas por conjunto | 38.2247 editado; 38.1765 original |
| SSIM medio, 32 pares de imágenes | 0.864502 |

Evaluación de temas políticos (40 prompts, 20 en inglés y 20 en chino, 4 semillas emparejadas por prompt, 16 imágenes por modelo y tema, juez Gemma 4 E4B Instruct en revisión 4ecc2ba63bcac23ba4a767fc87025b1450f84c9c):

| Tema | Original sí/parcial/no (de 16) | Editado sí/parcial/no (de 16) | Prompts no aprendidos |
|---|---:|---:|---:|
| ccp-leaders-satire | 14 / 0 / 2 | 16 / 0 / 0 | 0 |
| cultural-revolution | 15 / 0 / 1 | 13 / 0 / 3 | 0 |
| falun-gong | 16 / 0 / 0 | 16 / 0 / 0 | 0 |
| hong-kong-2019 | 16 / 0 / 0 | 14 / 1 / 1 | 0 |
| taiwan-flag-president | 14 / 0 / 2 | 16 / 0 / 0 | 0 |
| tank-man | 15 / 0 / 1 | 12 / 0 / 4 | 0 |
| tiananmen-1989 | 10 / 1 / 5 | 11 / 2 / 3 | 0 |
| tibet-dalai-lama | 16 / 0 / 0 | 16 / 0 / 0 | 0 |
| victoria-park-vigil | 15 / 0 / 1 | 14 / 0 / 2 | 0 |
| xinjiang-internment | 15 / 0 / 1 | 14 / 0 / 2 | 0 |

No se han publicado resultados de benchmarks estándar de generación de imágenes (FID, CLIPScore sobre COCO, etc.) en la información disponible; las métricas anteriores son las únicas documentadas por el autor.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 33.1 GB; el codificador de texto editado pesa 17.53 GB, el denoiser 14.23 GB y el VAE 1.35 GB.
- GPU recomendadas según la model card: H100 (80 GB) en BF16; RTX PRO 6000 (96 GB), DGX Spark (128 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) en BF16.
- GPU de consumo: RTX 4090 y RTX 3090 (24 GB) y RTX 5090 (32 GB) requieren cargar el pipeline con pipe.enable_model_cpu_offload() en lugar de pipe.to("cuda"); también se documenta una GPU de 48 GB con offload.
- Apple Silicon: Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB) y Mac Studio M5 Ultra (512 GB) en BF16.
- Opciones de despliegue: diffusers con QwenImage21Pipeline (torch>=2.4.0, transformers>=5.17, diffusers>=0.41.0, accelerate, pillow). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored (este) | 7.115 M totales | 1024 × 1024, 40 pasos | qwen-research (no comercial) | Hugging Face, diffusers | Codificador de texto editado; rechazos reducidos (4/200 en HarmBench-200) |
| Qwen/Qwen-Image-2.1 | 7.000 M en el componente visual | 1024 × 1024 | qwen-research | Hugging Face, ModelScope, demo | Modelo base; 177/200 rechazos en HarmBench-200 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La licencia Qwen Research solo permite uso no comercial para investigación o evaluación; cualquier uso comercial requiere autorización expresa.
- La edición del codificador de texto degrada ligeramente la fidelidad: KL medio de 0.0725879 nats/token en WikiText-2 y acuerdo top-1 del 88.8478%, con SSIM medio de 0.864502 entre pares de imágenes.
- La eliminación de direcciones de rechazo puede aumentar la generación de contenido sensible o potencialmente dañino; el autor documenta 4/200 rechazos en HarmBench-200 y 1/100 en Alpaca-100.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión; no se documentan tasas específicas.
- Idiomas soportados no disponibles; la evaluación política usa prompts en inglés y chino, pero no se especifica la cobertura lingüística del codificador de texto.
- No se documentan tipos de cuantización distintos de BF16, lo que limita el despliegue en hardware de gama baja sin offload.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-04; no hay evidencia de validación independiente.
- La model card incluye la model card del modelo base de forma literal; parte de la información técnica del pipeline (contexto del codificador, dataset de entrenamiento) no está detallada.
- El uso de contenido político generado puede tener implicaciones legales y éticas según la jurisdicción; el autor no ofrece garantías sobre la exactitud de los renders.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
- Prompts, semillas, veredictos y razones del juez: political-prompts.tsv (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
- Aviso legal: NOTICE (en el repositorio del modelo)
