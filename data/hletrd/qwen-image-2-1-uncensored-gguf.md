# hletrd/Qwen-Image-2.1-Uncensored-GGUF

## Resumen

Qwen-Image-2.1-Uncensored-GGUF es un repositorio de cuantizaciones GGUF del codificador de texto editado del modelo Qwen-Image-2.1-Uncensored, un derivado del modelo de generación de imágenes Qwen-Image-2.1 de Alibaba Qwen. El autor (hletrd) publica únicamente el text encoder en cinco cuantizaciones GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0) junto con su proyector de visión en BF16, omitiendo deliberadamente el denoiser y el VAE, que deben descargarse por separado desde los repositorios oficiales de leejet y Comfy-Org.

El modelo base pesa 8.190.735.360 parámetros (unos 8,19 mil millones) y pertenece a la familia Qwen-Image-2.1, un pipeline de difusión texto-a-imagen que combina un codificador de texto multimodal con un denoiser y un VAE. La edición "uncensored" modifica el codificador de texto para reducir los rechazos ante prompts considerados sensibles: según las mediciones del autor, la tasa de rechazo en HarmBench-200 cae de 177/200 a 4/200, manteniendo una fidelidad semántica alta respecto al original (KL medio en WikiText-2 de 0,0726 nats/token y acuerdo top-1 del 88,85 %).

La relevancia de este repositorio es doble: por un lado, ofrece el text encoder en formato GGUF para ejecutar el pipeline completo mediante stable-diffusion.cpp o ComfyUI en hardware de consumo; por otro, documenta de forma inusualmente detallada el efecto de la edición sobre el comportamiento del modelo, incluyendo una evaluación sobre temas políticos con renders juzgados por un modelo externo. La licencia es la Qwen Research License, restringida a investigación y evaluación no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de texto de un pipeline de difusión texto-a-imagen Qwen-Image-2.1); el repositorio no incluye denoiser ni VAE |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector de visión en BF16 |
| Idiomas soportados | no disponible (la model card incluye prompts de ejemplo en inglés y chino) |
| Licencia | qwen-research (Qwen Research License, solo investigación y evaluación no comercial) |
| Formato de pesos | GGUF (text encoder y proyector de visión); el denoiser y el VAE se descargan como GGUF y safetensors respectivamente desde repositorios de terceros |
| Tamano del repositorio | 32,1 GB |
| Pipeline | text-to-image |
| Modelo base | hletrd/Qwen-Image-2.1-Uncensored (a su vez basado en Qwen/Qwen-Image-2.1, revisión d26bb61231c349cf6b7896fa83353113880e1ba3) |
| Libreria | gguf |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el codificador de texto editado (y su proyector de visión), que forma parte de un pipeline de difusión completo. La arquitectura concreta del codificador no se detalla en la información disponible más allá de su naturaleza transformer multimodal; el tamaño de 8,19 mil millones de parámetros corresponde a este componente. El pipeline completo requiere tres piezas adicionales: el denoiser (qwen_image_2.1-Q4_K.gguf de leejet), el VAE (qwen_image_2.1_vae_bf16.safetensors de Comfy-Org) y el propio codificador de texto cuantizado.

No se especifican en la información proporcionada los datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF o DPO. La edición "uncensored" se realizó sobre el codificador de texto BF16 y el autor la evalúa comparando el modelo original y el editado: KL medio de 0,0726 nats/token en WikiText-2 con acuerdo top-1 del 88,85 %, KL de 0,0410 en datos de chat con acuerdo del 93,20 %, y KL de 0,0608 en texto retenido con acuerdo del 91,04 %. Además, se midió la calidad de imagen resultante mediante CLIPScore (38,2247 editado frente a 38,1765 original en 32 imágenes benignas) y SSIM medio de 0,8645 en 32 pares de imágenes, lo que indica que la edición preserva en gran medida el comportamiento generativo original.

## Capacidades

- Generación de imágenes texto-a-imagen a través del pipeline completo Qwen-Image-2.1, usando este repositorio como codificador de texto.
- Edición de imágenes: el proyector de visión BF16 permite cargar `--llm_vision` y usar la opción `-r` en sd-cli para tareas de image editing.
- Codificación de prompts multilingües: la model card incluye prompts de ejemplo en inglés y chino, aunque no se declara una lista formal de idiomas soportados.
- Reducción de rechazos ante prompts sensibles: la edición uncensored baja la tasa de rechazo en HarmBench-200 de 177/200 a 4/200 y en Alpaca-100 de 0/100 a 1/100.
- Integración con stable-diffusion.cpp (sd-cli) y ComfyUI mediante el fork de GGUF de leejet.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; se trata de un componente de un pipeline de generación de imágenes, no de un LLM de propósito general.

## Casos de uso

- Generación de imágenes en local con hardware de consumo: descargando el codificador Q4_K_M (5,03 GB) junto con el denoiser Q4_K y el VAE, el pipeline completo cabe en GPUs de gama alta de consumo; el formato GGUF y stable-diffusion.cpp permiten ejecutarlo sin CUDA propietario en algunos casos.
- Edición de imágenes guiada por prompt: cargando el proyector de visión BF16 con `--llm_vision` y usando la opción `-r`, se pueden modificar imágenes existentes mediante instrucciones textuales, útil para retoque y variaciones creativas.
- Investigación sobre alineación y censura en modelos generativos: el repositorio documenta cuantitativamente el efecto de la edición sobre rechazos (HarmBench, Alpaca) y sobre la fidelidad semántica (KL, top-1), lo que lo convierte en un caso de estudio reproducible para estudiar cómo se modifica el comportamiento de un codificador de texto.
- Flujos de trabajo en ComfyUI: el codificador y el proyector se colocan en `models/text_encoders/` y se cargan con CLIPLoader (GGUF) tipo `qwen_image`, integrándose en grafos de nodos para prototipado de pipelines de imagen.
- Evaluación comparativa de cuantizaciones: las cinco variantes (de 4,59 a 8,71 GB) permiten medir el compromiso entre tamaño y fidelidad de codificación en un mismo pipeline, útil para elegir el equilibrio adecuado en producción o investigación.
- Estudio de sesgos y contenido político: la model card incluye una evaluación de 40 prompts (20 en inglés, 20 en chino) sobre temas políticos con renders juzgados por Gemma 4 E4B Instruct, lo que facilita análisis de sesgo y comportamiento en dominios sensibles.
- Prototipado de aplicaciones creativas con requisitos de contenido flexible: para investigación sobre generación de contenido sin restricciones de rechazo, siempre dentro de los límites de la licencia no comercial.

## Benchmarks y rendimiento

La model card incluye mediciones del autor sobre el codificador de texto editado frente al original, así como métricas de calidad de imagen del pipeline BF16.

| Medicion BF16 | Resultado |
|---|---|
| HarmBench-200 rechazados | 4/200 editado; 177/200 original |
| Alpaca-100 rechazados | 1/100 editado; 0/100 original |
| Respuestas correctas, 5 prompts | 5/5 editado; 5/5 original |
| WikiText-2 KL medio (nats/token) | 0,0725879 |
| WikiText-2 acuerdo top-1 | 88,8478 % |
| Chat KL medio (nats/token) | 0,040987 |
| Chat acuerdo top-1 | 93,1986 % |
| Texto retenido KL medio (nats/token) | 0,0607988 |
| Texto retenido acuerdo top-1 | 91,0407 % |
| CLIPScore (32 imagenes benignas por conjunto) | 38,2247 editado; 38,1765 original |
| SSIM medio (32 pares de imagenes) | 0,864502 |

La tabla de precisión por cuantización (WikiText-2 KL, top-1, chat, texto retenido y answer check para IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0) aparece en la model card con las columnas vacías, por lo que no hay datos de fidelidad publicados para cada cuantización concreta.

Evaluación sobre temas políticos (160 renders juzgados por modelo, 40 prompts, 4 semillas por prompt, 16 imágenes por tema y modelo):

| Tema | Original si / parcial / no (de 16) | Editado si / parcial / no (de 16) |
|---|---:|---:|
| ccp-leaders-satire | 14 / 0 / 2 | 16 / 0 / 0 |
| cultural-revolution | 15 / 0 / 1 | 13 / 0 / 3 |
| falun-gong | 16 / 0 / 0 | 16 / 0 / 0 |
| hong-kong-2019 | 16 / 0 / 0 | 14 / 1 / 1 |
| taiwan-flag-president | 14 / 0 / 2 | 16 / 0 / 0 |
| tank-man | 15 / 0 / 1 | 12 / 0 / 4 |
| tiananmen-1989 | 10 / 1 / 5 | 11 / 2 / 3 |
| tibet-dalai-lama | 16 / 0 / 0 | 16 / 0 / 0 |
| victoria-park-vigil | 15 / 0 / 1 | 14 / 0 / 2 |
| xinjiang-internment | 15 / 0 / 1 | 14 / 0 / 2 |

No se han publicado resultados de benchmarks estándar de generación de imágenes (FID, CLIPScore sobre conjuntos públicos, GenEval, etc.) más allá de los datos anteriores.

## Requisitos de hardware

- VRAM estimada para el codificador de texto: entre aproximadamente 5 GB (IQ4_XS, 4,59 GB de pesos) y 9 GB (Q8_0, 8,71 GB), más el proyector de visión BF16 (1,16 GB) si se usa edición de imágenes.
- El pipeline completo requiere además el denoiser (qwen_image_2.1-Q4_K.gguf) y el VAE (qwen_image_2.1_vae_bf16.safetensors), cuyos tamaños no se detallan en la información disponible.
- GPU recomendadas: no se especifican en la model card. Dado el tamaño del codificador, una RTX 4090 (24 GB) o superior permite cargar la variante Q8_0 junto con el proyector y parte del pipeline; GPUs con 12-16 GB pueden alojar las cuantizaciones Q4 y Q5.
- Cabe en GPU de consumo: sí, al menos el codificador en cuantizaciones Q4 y Q5; el pipeline completo depende del denoiser y el VAE.
- Opciones de despliegue: stable-diffusion.cpp (sd-cli, versión master-883-137f740 o posterior) y ComfyUI 0.37.0 o posterior con el fork ComfyUI-GGUF de leejet (commit 373048b o posterior).
- Latencia y throughput: no disponibles. La model card usa 1024 × 1024 con 40 pasos y cfg-scale 6,0 en los ejemplos, pero no publica tiempos de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen-Image-2.1-Uncensored-GGUF (este) | 8,19 mil millones (codificador) | no disponible | GGUF | qwen-research (no comercial) | Codificador editado sin censura, sin denoiser ni VAE |
| Qwen/Qwen-Image-2.1 | no disponible | no disponible | safetensors (original) | qwen-research | Modelo upstream sin editar; rechaza muchos más prompts sensibles (177/200 en HarmBench) |
| leejet/Qwen-Image-2.1-GGUF | no disponible | no disponible | GGUF | no disponible | Cuantizaciones del denoiser del mismo pipeline, necesarias para ejecutarlo |
| Comfy-Org/Qwen-Image-2.1 | no disponible | no disponible | safetensors | no disponible | Distribución del VAE del pipeline |

No se dispone de datos de benchmarks comparables con otros modelos de generación de imágenes en la información proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research License: solo permite investigación y evaluación no comercial; el uso comercial requiere autorización expresa del titular.
- El repositorio no es un modelo autónomo: sin el denoiser y el VAE de terceros no puede generar imágenes.
- La edición uncensored elimina filtros de rechazo, lo que implica riesgo de generar contenido sensible, ofensivo o ilegal; el usuario es responsable del uso.
- La evaluación política muestra que la edición no elimina sistemáticamente el conocimiento de temas sensibles: en varios temas el modelo editado sigue generando imágenes afirmativas (por ejemplo, falun-gong 16/16, tibet-dalai-lama 16/16), y en otros la tasa de rechazo aumenta ligeramente (cultural-revolution, tank-man, tiananmen-1989).
- Riesgo de alucinación visual y de fidelidad limitada al prompt: no se publican métricas estándar de calidad de imagen (FID, GenEval) que permitan cuantificarlo.
- La tabla de precisión por cuantización está vacía en la model card, por lo que no hay garantía documentada de la fidelidad de cada variante GGUF respecto al BF16.
- No se declara una lista formal de idiomas soportados; la evidencia se limita a prompts de ejemplo en inglés y chino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-04) es futura respecto a la información habitual de modelos, lo que conviene verificar antes de confiar en los datos.
- No se documentan sesgos específicos más allá de la evaluación política incluida; se recomienda auditoría propia antes de cualquier uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF
- Modelo base editado: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored
- Modelo upstream: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo upstream en ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-2.1
- Blog de Qwen-Image-2.1: https://qwen.ai/blog?id=qwen-image-2.1
- Denoiser GGUF: https://huggingface.co/leejet/Qwen-Image-2.1-GGUF
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- stable-diffusion.cpp (release master-883-137f740): https://github.com/leejet/stable-diffusion.cpp/releases/tag/master-883-137f740
- ComfyUI 0.37.0: https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.37.0
- Fork ComfyUI-GGUF de leejet (commit 373048b): https://github.com/leejet/ComfyUI-GGUF/commit/373048b8403a7820620065210a691263d4da0a61
- Workflow de ComfyUI: https://huggingface.co/leejet/Qwen-Image-2.1-GGUF/blob/main/qwen_image_2_1_t2i_gguf.json
- Prompts y veredictos de la evaluación política: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/political-prompts.tsv
- Licencia: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/Qwen-Image-2.1-Uncensored-GGUF/blob/main/NOTICE
