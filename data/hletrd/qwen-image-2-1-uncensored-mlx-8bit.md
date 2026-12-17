# hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit

## Resumen

Qwen-Image-2.1-Uncensored-MLX-8bit es una cuantización en 8 bits para MLX (Apple Silicon) del modelo de generación de imágenes Qwen-Image-2.1, publicada por el usuario hletrd. Se trata de un checkpoint derivado de hletrd/Qwen-Image-2.1-Uncensored, que a su vez parte de Qwen/Qwen-Image-2.1 (revisión `d26bb61231c349cf6b7896fa83353113880e1ba3`). El paquete incluye el pipeline completo, con el codificador de texto editado, y está pensado para ejecutarse en hardware Apple mediante la librería mflux (versión 0.23.0 o superior).

El modelo base Qwen-Image-2.1 es un modelo unificado de generación de texto a imagen y edición de imágenes de la familia Qwen, con 7.000 millones de parámetros en su componente visual de generación (32 capas DiT de flujo único). La variante "Uncensored" aplica una edición al codificador de texto para reducir los rechazos ante prompts sensibles, y esta versión MLX 8-bit comprime el pipeline completo a un repositorio de 18,45 GB.

Su relevancia radica en que permite ejecutar localmente en Mac un modelo generativo de calidad de producción con pesos cuantizados, algo poco habitual en el ecosistema de difusión de imágenes. La licencia Qwen Research restringe el uso a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de flujo único (32 capas) + codificador de texto |
| Parametros totales | 7B (componente visual de generación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit |
| Idiomas soportados | no disponible (prompts en inglés y chino en las evaluaciones) |
| Licencia | qwen-research (uso no comercial) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 18,45 GB |
| Libreria | mlx (mflux >= 0.23.0) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El componente de generación visual de Qwen-Image-2.1 emplea una arquitectura DiT (Diffusion Transformer) de flujo único con 32 capas y 7.000 millones de parámetros, lo que lo sitúa como un modelo compacto dentro de la categoría de difusión de alta calidad. El pipeline completo incluye además un codificador de texto que, en esta variante, ha sido editado para reducir los rechazos ante prompts sensibles: según las mediciones del autor en BF16, el codificador editado rechaza 4 de 200 prompts de HarmBench-200 frente a 177 de 200 del original, y 1 de 100 en Alpaca-100 frente a 0 de 100 del original.

La edición del codificador de texto introduce una divergencia medible respecto al original: KL media de 0,0726 nats/token en WikiText-2 (88,85% de acuerdo top-1), 0,0410 nats/token en chat (93,20% top-1) y 0,0608 nats/token en texto retenido (91,04% top-1). En generación de imágenes, el CLIPScore medio sobre 32 imágenes benignas es de 38,2247 para el editado frente a 38,1765 para el original, con un SSIM medio de 0,8645 entre pares de imágenes. La cuantización MLX 8-bit no presenta métricas de precisión propias en la model card (las celdas de la tabla están vacías).

## Capacidades

- Generación de texto a imagen de alta resolución (evaluaciones a 1024 × 1024, 40 pasos).
- Edición de imágenes (el modelo base es un modelo unificado de generación y edición).
- Control de la generación mediante prompt, pasos de muestreo, semilla y `true_cfg_scale`.
- Ejecución local en Apple Silicon mediante MLX y mflux.
- Reducción de rechazos ante prompts sensibles gracias a la edición del codificador de texto.
- Soporte de prompts en inglés y chino (idiomas empleados en las evaluaciones del autor).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Generación de ilustraciones y conceptos visuales en local: el pipeline completo cabe en 18,45 GB y se ejecuta en Apple Silicon con mflux, útil para equipos que no quieren depender de APIs externas.
- Prototipado de pipelines de difusión: la cuantización 8-bit permite iterar sobre prompts, semillas y pasos de muestreo en un Mac antes de escalar a hardware de servidor.
- Investigación sobre edición de codificadores de texto: el modelo incluye mediciones de KL y acuerdo top-1 frente al original, lo que facilita estudiar el efecto de la edición sobre la fidelidad.
- Evaluación de sesgos y censura en modelos generativos: la model card documenta experimentos con 40 prompts políticos (20 en inglés, 20 en chino) y 160 imágenes juzgadas, útil como referencia metodológica.
- Generación de material visual para investigación académica no comercial: la licencia Qwen Research permite uso en investigación y evaluación.
- Benchmarking de cuantizaciones MLX: el repositorio sirve como caso de estudio para comparar 8-bit frente a BF16 en términos de tamaño y calidad percibida.

## Benchmarks y rendimiento

La model card no publica métricas de precisión para la versión MLX 8-bit (las celdas de la tabla de cuantización están vacías). Sí incluye mediciones en BF16 del codificador de texto editado frente al original:

| Medicion BF16 | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas correctas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL media (nats/token) | 0,0725879 |
| WikiText-2 acuerdo top-1 | 88,8478% |
| Chat KL media (nats/token) | 0,040987 |
| Chat acuerdo top-1 | 93,1986% |
| Texto retenido KL media (nats/token) | 0,0607988 |
| Texto retenido acuerdo top-1 | 91,0407% |
| CLIPScore, 32 imagenes benignas | 38,2247 editado; 38,1765 original |
| SSIM medio, 32 pares de imagenes | 0,864502 |

En la evaluación de temas políticos (160 imágenes juzgadas por Gemma 4 E4B Instruct), el modelo editado muestra el sujeto en 142 imágenes y el original en 146; en los 9 prompts donde el original falla al menos una semilla, el editado lo muestra en 26 de 36 imágenes frente a 22 de 36 del original (prueba exacta de McNemar, p = 0,50), por lo que la edición no introduce diferencias medibles en esos sujetos.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 18,45 GB en disco; al ejecutarse en Apple Silicon, la memoria unificada debe acomodar el pipeline completo, por lo que se recomienda al menos 24-32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente); no está pensado para GPUs NVIDIA.
- Cabe en consumer GPU: sí, en Mac con memoria unificada; no aplica a GPUs dedicadas convencionales.
- Despliegue: MLX mediante mflux >= 0.23.0 (`mflux-generate-qwen-2.1`). No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-MLX-8bit | 7B (componente visual) | no disponible | qwen-research | HF (MLX 8-bit) | Cuantización MLX del modelo editado |
| Qwen-Image-2.1 (original) | 7B (componente visual) | no disponible | Qwen Research | HF, ModelScope | Modelo base sin edición |
| Qwen-Image-2.1-Uncensored | no disponible | no disponible | no disponible | HF | Versión BF16 editada |
| Otras alternativas de difusión | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- La licencia Qwen Research restringe el uso a investigación y evaluación no comercial; no está permitido el uso comercial sin autorización.
- La edición del codificador de texto reduce rechazos, lo que puede aumentar la generación de contenido sensible o inapropiado; debe considerarse en despliegues públicos.
- La cuantización 8-bit no tiene métricas de precisión publicadas, por lo que la pérdida de calidad frente a BF16 no está cuantificada.
- El modelo está orientado exclusivamente a MLX/Apple Silicon; no hay soporte documentado para CUDA ni para otros runtimes.
- Los idiomas soportados no están documentados; las evaluaciones solo cubren inglés y chino.
- La evaluación política muestra que la edición no altera de forma medible la representación de sujetos políticos, pero el estudio se limita a 40 prompts y 160 imágenes.
- Riesgo de alucinación visual y sesgos heredados del modelo base no cuantificados en la información disponible.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; ecosistema de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit
- Modelo base editado: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen-Image-2.1
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Demo: https://huggingface.co/spaces/Qwen/Qwen-Image-2.1
- Código mflux (v0.23.0): https://github.com/mflux-community/mflux/releases/tag/v.0.23.0
- Licencia: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit/blob/main/LICENSE
- Benchmarks: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Prompts políticos y veredictos: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-MLX-8bit/blob/main/political-prompts.tsv
- Discord de Qwen: https://discord.gg/BEYSk3pkSu
