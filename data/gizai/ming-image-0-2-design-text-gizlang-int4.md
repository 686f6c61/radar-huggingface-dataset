# gizai/Ming-Image-0.2-Design-Text-Gizlang-INT4

## Resumen

Ming-Image-0.2-Design-Text-Gizlang-INT4 es una version cuantizada a INT4 del codificador de condicionamiento multimodal (encoder de texto y vision) del modelo de generacion y edicion de imagenes inclusionAI/Ming-Image-0.2-Design, publicado por el usuario gizai en Hugging Face. El encoder original en BF16 ocupa entre 33 y 39 GB (bloques `mllm/`, `connector/` y `mlp/`), lo que impide ejecutarlo en GPUs de consumo; esta conversion lo reduce a 11,58 GB en la rama `int4` y 19,23 GB en la rama `int8`, con un layout de safetensors pre-dividido por capas pensado para streaming capa a capa.

La pieza clave es el formato Vok: safetensors con nombres `model-00..19.safetensors` y `connector-00..27.safetensors` que el runtime `vok >= 0.4.6` carga de forma incremental, permitiendo arrancar el encoder en大约 3 segundos sobre una GPU de 8 GB de VRAM. Incluye los expertos enrutados del transformer MoE BailingMoE cuantizados, los bloques del conector multimodal y el vision tower Qwen2.5-VL de 1,4 GB.

Es relevante porque demuestra una via practica de democratizar pipelines de generacion de imagenes de gran tamano (modelo upstream tipo BailingMoE + Qwen2.5-VL) en hardware de consumo, a costa de no poder cargarse con `transformers`, `diffusers`, `vLLM`, `llama.cpp` ni `ComfyUI`, y de requerir el runtime especifico de Vok.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (BailingMoE, expertos enrutados) + conector multimodal + vision tower Qwen2.5-VL (1,4 GB) |
| Parametros totales | No disponible (el repo ocupa 27,3 GB; el encoder BF16 upstream entre 33 y 39 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (routed experts + connector + vision tower a 1,4 GB), INT8 (routed experts + connector + vision tower a 1,4 GB) |
| Idiomas soportados | Ingles, chino, coreano, japones, multilingue |
| Licencia | MIT |
| Formato de pesos | Safetensors con layout Vok pre-dividido por capas (`model-00..19.safetensors`, `connector-00..27.safetensors`); 52 archivos por rama |
| Tamano de la rama `int4` | 11,58 GB (10,78 GiB) |
| Tamano de la rama `int8` | 19,23 GB (17,91 GiB) |
| Modelo base | inclusionAI/Ming-Image-0.2-Design |
| Pipeline | feature-extraction |
| Runtime minimo | `vok >= 0.4.6` (`@vok/llm` + `@vok/ai-media`, Apache-2.0) |

## Arquitectura y entrenamiento

El modelo es el codificador de condicionamiento multimodal (text encoder + perceptual) del pipeline Ming-Image 0.2 Design. Su nucleo es un transformer MoE de la familia BailingMoE con expertos enrutados (`routed experts`) que en el repo original se distribuyen entre `mllm/`, `connector/` y `mlp/`. A eso se anade un conector multimodal que proyecta representaciones del LLM hacia el espacio del modelo de difusion, y un vision tower Qwen2.5-VL de 1,4 GB para dar soporte a las referencias visuales de edicion de imagen.

Esta publicacion concreta no es un entrenamiento nuevo: es una cuantizacion del encoder upstream BF16. Aplica cuantizacion INT4 o INT8 a los bloques de expertos enrutados y al conector, mantiene el vision tower Qwen2.5-VL en 1,4 GB y reorganiza los pesos en un layout de safetensors dividido por capas para permitir streaming con page-locked memory en el runtime Vok. No hay informacion disponible sobre datos de entrenamiento, tokens vistos, composicion del dataset, ni sobre si hubo RLHF o DPO en el modelo upstream.

## Capacidades

- Codificacion de prompts de texto multilingues (ingles, chino, coreano, japones y multilingue general) para condicionar el modelo de difusion Ming-Image 0.2 Design.
- Codificacion de imagenes de referencia mediante el vision tower Qwen2.5-VL de 1,4 GB, habilitando edicion de imagen con hasta 4 imagenes `--ref` (conservando el aspect ratio de la primera referencia).
- Generacion de imagenes de texto a imagen en el pipeline downstream, incluyendo tipografia y fondos transparentes con canal alfa nativo.
- Edicion multi-referencia: combinacion de un producto y una paleta de colores, con etiquetas de texto anadidas.
- Cacheado SHA-256 de embeddings visuales en RAM del host entre ediciones repetidas.
- Streaming capa a capa para arranque rapido (~3 s en frio en GPU NVIDIA con Linux CUDA).
- No es un LLM de chat autonomo; no soporta tool calling ni razonamiento multi-paso por si mismo (esa funcionalidad recae en el pipeline que lo consume).

## Casos de uso

- Generacion de posters y material de diseno tipografico: el encoder codifica prompts con texto literal ("VOK 2026") y lo entrega al pipeline de difusion para producir composiciones 1024x1024 con fondos transparentes alfa, algo que el encoder BF16 original solo podria hacer en GPUs de 40+ GB.
- Edicion de producto con referencias visuales: con `--ref product.png --ref palette.png` el vision tower extrae caracteristicas del producto y de la paleta, y el conector las inyecta al modelo para recolocar el producto en una escena nueva respetando los colores.
- Prototipado rapido en equipos pequenos con una RTX 4090 o incluso una GPU consumer de 8 GB: la rama `int4` con streaming permite arrancar el encoder en torno a 3 s y mantener la sesion viva para multiples generaciones en una misma workstation.
- Sistemas de edicion iterativa con caching: el cacheo SHA-256 de embeddings visuales en RAM del host acelera las ediciones repetidas sobre las mismas referencias, util en herramientas de diseno interactivo donde el usuario itera sobre un mismo producto.
- Despliegue en servidor compartido (`vok serve --text ... --port 8091`): un unico servidor de condicionamiento atiende a varios clientes `vok image`, separando la parte cara (encoder) de la parte de difusion, que se descarga y ejecuta aparte.
- Investigacion sobre cuantizacion de codificadores multimodales: el repo permite comparar `int4` (11,58 GB) frente a `int8` (19,23 GB) en calidad de tipografia y similitud de embeddings frente al BF16 original, aunque esas metricas aun no estan publicadas.
- Generacion de imagenes con soporte multilingue (zh, ko, ja, en): util para estudios de diseno con clientes en mercados asiaticos que necesitan prompts nativos en esos idiomas sin pasar por traduccion intermedia.

## Benchmarks y rendimiento

Solo se han publicado metricas de arranque y caching en la model card:

| Metrica | Hardware | Resultado | Notas |
|---|---|---|---|
| Arranque en frio del encoder (`int4` / `int8`) | GPU NVIDIA 8 GB+ (Linux CUDA) | ~3 s | Streaming capa a capa con page-locked memory; evita descargar 33 GB en bruto y cuantizar en dispositivo |
| Cacheo de referencias en multi-edicion | Mismo | Cache SHA-256 | Los embeddings visuales se cachean en RAM del host entre ediciones repetidas |

La latencia por prompt y el tiempo end-to-end de generacion en 12 pasos a 1024x1024 no estan tabulados en la model card. Tampoco se ha publicado comparativa cuantitativa INT4 vs INT8 frente al encoder BF16 upstream (precision de tipografia, similitud coseno de embeddings, PSNR de salida).

## Requisitos de hardware

- VRAM minima: 8 GB+ para la rama `int4` con streaming capa a capa; 16-24 GB+ de VRAM o RAM del host para la rama `int8`.
- RAM del host: al menos 16 GB recomendados para `int4` (la model card indica "16 GB+ RAM" para page-locked layer streaming); proporcionalmente mas para `int8`.
- GPU verificadas: NVIDIA Blackwell (RTX 5090) y Ada (RTX 4090, RTX 4080 SUPER, RTX 4070 Ti SUPER, RTX 4060 Laptop).
- GPU en preview / parcial: Hopper, Ampere, Turing, AMD ROCm/HIP, Apple Metal, multi-GPU y fallback a CPU.
- GPU no soportadas: Intel Arc, Vulkan.
- Cabe en consumer GPU: si, en GPUs de 8 GB o mas con la rama `int4` (por ejemplo RTX 4060 Laptop con 8 GB, RTX 4070 Ti SUPER con 16 GB, RTX 4090 con 24 GB), siempre que se use el runtime Vok con streaming.
- Opciones de despliegue: exclusivamente runtime Vok `>= 0.4.6` (comando `vok serve --text ming-image-0.2-design=./ming-te-int4 --port 8091`). No es directamente cargable con `ComfyUI`, `diffusers`, `transformers`, `vLLM` ni `llama.cpp`. El runtime se instala con `curl -fsSL https://vok.sh/install | sh -s -- --profile ai` en Linux x86-64/ARM64 y macOS, y con `install.ps1` en Windows x64.
- Sistemas operativos: Linux x86-64 (glibc 2.27+) verificado end-to-end; Linux ARM64 aarch64, Alpine/musl, macOS Apple Silicon, macOS Intel y Windows x64 en preview; Windows ARM64 sin soporte nativo.
- Latencia y throughput: arranque en frio ~3 s; latencia por prompt y throughput end-to-end no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Text-Gizlang-INT4 (este) | No disponible (repo 27,3 GB; rama int4 11,58 GB) | No disponible | Encoder de condicionamiento multimodal cuantizado INT4 | MIT | Hugging Face (gizai), requiere runtime Vok |
| inclusionAI/Ming-Image-0.2-Design (upstream) | No disponible (encoder BF16 ~33-39 GB) | No disponible | Modelo completo de generacion y edicion con encoder BF16 | No disponible | Hugging Face (inclusionAI) |
| vok-sh/Ming-Image-0.2-Design-Text-Vok | No disponible (ramas int4 11,58 GB e int8 19,23 GB) | No disponible | Mismo encoder en formato Vok (repo original del formato) | MIT | Hugging Face (vok-sh) |
| Qwen2.5-VL (vision tower embebido) | 1,4 GB de pesos en este repo | No disponible | Vision tower para codificacion de imagenes de referencia | No disponible | Empaquetado dentro del encoder |

La diferencia principal frente al upstream es el tamano: 11,58 GB en `int4` frente a 33-39 GB en BF16, con un arranque en frio de ~3 s en GPUs de 8 GB. Frente a vok-sh/Ming-Image-0.2-Design-Text-Vok, esta version parece ser una publicacion espejo o reconversion con el identificador de gizai y nombre de rama `gizlang`; los tamanos y el layout coinciden, aunque no hay informacion que confirme el origen exacto de la reorganizacion.

## Limitaciones y advertencias

- Es un encoder de condicionamiento, no un LLM de chat: no debe usarse como asistente autonomo ni para generacion de texto general.
- No es directamente utilizable con herramientas estandar del ecosistema (ComfyUI, diffusers, transformers, vLLM, llama.cpp); depende completamente del runtime Vok `>= 0.4.6`.
- Los pesos de difusion downstream no estan incluidos en este repo y deben descargarse aparte al ejecutar `vok image`.
- No hay evaluacion publicada de calidad INT4 frente a INT8 o BF16 (tipografia, similitud de embeddings, PSNR de salida): la eleccion entre ramas debe hacerse con cautela y validacion propia.
- La cuantizacion INT4 de expertos enrutados puede degradar la precision en prompts con tipografia compleja o matices semanticos; no hay datos que cuantifiquen el impacto.
- Riesgo de alucinacion en la interpretacion de prompts o imagenes de referencia, heredado del modelo base; el encoder no dispone de mecanismos propios de verificacion.
- Compatibilidad de plataformas limitada: solo Linux x86-64 esta verificado end-to-end; el resto de plataformas son preview o no soportadas.
- Descargas y likes nulos en Hugging Face en el momento de la consulta: no hay evidencia de comunidad que valide la quality del repo.
- Aunque la licencia de los pesos es MIT, el runtime `@vok/llm` y `@vok/ai-media` tiene licencia Apache-2.0: revisar terminos de cada componente antes de uso comercial.
- El modelo upstream Ming-Image-0.2-Design no tiene informacion publica sobre datos de entrenamiento o sesgos, por lo que no se pueden enumerar sesgos conocidos concretos; asumir los riesgos generales de modelos generativos multilingues.
- Requiere page-locked memory en RAM del host para el streaming: en equipos con poca RAM o sistemas operativos restrictivos puede fallar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-Gizlang-INT4
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Repo original del formato Vok (referenciado en la model card): https://huggingface.co/vok-sh/Ming-Image-0.2-Design-Text-Vok
- Rama `int4` del repo Vok: https://huggingface.co/vok-sh/Ming-Image-0.2-Design-Text-Vok/tree/int4
- Rama `int8` del repo Vok: https://huggingface.co/vok-sh/Ming-Image-0.2-Design-Text-Vok/tree/int8
- Instalador Vok: https://vok.sh/install
- Instalador Vok para Windows: https://vok.sh/install.ps1
- Paquetes Vok: https://vok.sh/packages
- Releases de Vok en GitHub: https://github.com/vok-sh/vok/releases/latest
- Licencia MIT del repo: https://huggingface.co/gizai/Ming-Image-0.2-Design-Text-Gizlang-INT4/blob/main/LICENSE
