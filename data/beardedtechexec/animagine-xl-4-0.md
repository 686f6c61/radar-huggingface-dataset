# beardedTechExec/animagine-xl-4.0

## Resumen

Animagine XL 4.0 (estilizado como Anim4gine) es un modelo de difusion texto-a-imagen especializado en estetica anime, desarrollado por Cagliostro Research Lab. Se construye como un fine-tuning completo de Stable Diffusion XL 1.0 sobre un dataset de aproximadamente 8,4 millones de imagenes anime diversas, con un corte de conocimiento fijado el 7 de enero de 2025 y unas 2650 horas de GPU de entrenamiento. Esta ficha corresponde a la copia publicada por el usuario beardedTechExec en Hugging Face, que replica el modelo original bajo la licencia CreativeML Open RAIL++-M.

La arquitectura subyacente es la de SDXL: un UNet de difusion con dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG), un VAE y un modulo de refinamiento opcional. El modelo suma 2.567.463.684 parametros en formato safetensors y ocupa 20,8 GB en el repositorio. Trabaja exclusivamente en ingles y esta pensado para generacion de ilustraciones, personajes y escenas anime con control fino mediante prompts basados en etiquetas.

Su relevancia actual radica en que la serie Animagine se ha consolidado como una de las referencias comunitarias para generacion anime en SDXL, y la version 4.0 introduce mejoras de estabilidad, anatomia y saturacion de color respecto a ediciones anteriores, ademas de una variante "Opt" publicada el 13 de febrero de 2025 con un dataset adicional de refinamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet de difusion latente + VAE + doble text encoder CLIP) |
| Parametros totales | 2.567.463.684 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen); ventana de prompt limitada por los text encoders CLIP de SDXL |
| Tipos de cuantizacion | FP16 (pesos publicados en FP16); cuantizaciones comunitarias GGUF/FP8 no documentadas en la informacion disponible |
| Idiomas soportados | en (ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

Animagine XL 4.0 emplea la arquitectura SDXL completa: un UNet de difusion latente con atencion cruzada hacia dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG), un VAE para codificar y decodificar imagenes en el espacio latente y el modulo de refinamiento de SDXL. El modelo parte de los pesos de `stabilityai/stable-diffusion-xl-base-1.0` y se reentrena como fine-tuning completo, no como LoRA ni DreamBooth, lo que explica el tamano del repositorio (20,8 GB) y la cantidad de parametros.

El entrenamiento utilizo un dataset de aproximadamente 8,4 millones de imagenes anime de diversas fuentes, con corte de conocimiento el 7 de enero de 2025, y consumio alrededor de 2650 horas de GPU. Se empleo la metodologia de "tag ordering" para el entrenamiento de identidad y estilo, que consiste en estructurar las leyendas en un orden fijo (sujeto, nombre de personaje, serie de origen, rating, resto de etiquetas y finalmente etiquetas de calidad). La variante Opt, publicada el 13 de febrero de 2025, anade un dataset extra de refinamiento orientado a estabilidad, precision anatomica, reduccion de ruido y artefactos, correccion de baja saturacion y mejora de fidelidad de color.

## Capacidades

- Generacion de imagenes anime texto-a-imagen con control fino mediante prompts basados en etiquetas.
- Reproduccion de personajes concretos y series de origen cuando se especifican en el prompt con el formato recomendado.
- Control de composicion, encuadre y pose mediante etiquetas (por ejemplo, `upper body`, `looking at viewer`, `outdoors`, `night`).
- Soporte de prompt negativo para suprimir artefactos, texto, marcas de agua y anatomia incorrecta.
- Resoluciones nativas de SDXL con soporte de relaciones de aspecto no cuadradas (por ejemplo, 832x1216).
- Integracion con `diffusers` mediante `StableDiffusionXLPipeline` y el pipeline `lpw_stable_diffusion_xl` para prompts largos y ponderados.
- Compatible con ComfyUI, Stable Diffusion WebUI y Hugging Face Spaces.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.

## Casos de uso

- Ilustracion de personajes para proyectos de ficcion: el modelo permite fijar nombre de personaje y serie en el prompt para mantener consistencia visual entre ilustraciones de un mismo elenco, gracias al entrenamiento con tag ordering.
- Generacion de arte conceptual para videojuegos y novelas visuales: con resoluciones 832x1216 y CFG 5 se obtienen bocetos de personajes y escenas listos para retoque, reduciendo el tiempo de iteracion frente a un flujo manual.
- Creacion de avatares y retratos anime: el encuadre `upper body` o `portrait` combinado con etiquetas de iluminacion (`outdoors`, `night`) produce retratos consistentes para perfiles y comunidades.
- Produccion de fan art y contenido para redes: la estructura de prompt recomendada y las etiquetas de calidad (`masterpiece, high score, great score, absurdres`) permiten obtener resultados publicables con pocos pasos de inferencia (28).
- Prototipado rapido de estilos visuales: la variante Opt, con mejor saturacion y color, sirve para explorar paletas y direcciones artisticas antes de encargar arte final.
- Integracion en pipelines de generacion por lotes: al ser compatible con `diffusers` y ComfyUI, puede orquestarse desde scripts Python para producir catalogos de imagenes con semillas y prompts controlados.
- Educacion y demostraciones de difusion: el modelo sirve como ejemplo practico de fine-tuning de SDXL y de uso de pipelines de difusion en entornos docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8-10 GB para el pipeline SDXL completo; con optimizaciones de atencion eficiente y offloading puede reducirse a 6-8 GB.
- GPU recomendadas: NVIDIA A100 o H100 para generacion por lotes a alta resolucion; RTX 4090 (24 GB) para inferencia comoda en FP16; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion u offloading, en GPUs de 8 GB como RTX 3070 o RTX 4060 Ti.
- Opciones de despliegue: `diffusers` (StableDiffusionXLPipeline y lpw_stable_diffusion_xl), ComfyUI, AUTOMATIC1111 Stable Diffusion WebUI, Hugging Face Spaces y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU, los pasos de muestreo (recomendado 28) y la resolucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animagine XL 4.0 (este) | 2.567.463.684 | SDXL, hasta 1024x1024 nativo, soporta 832x1216 | Anime, fine-tuning completo de SDXL 1.0 | CreativeML Open RAIL++-M | Hugging Face, diffusers, ComfyUI, WebUI |
| Stable Diffusion XL 1.0 (base) | no disponible en la informacion | SDXL, 1024x1024 nativo | Proposito general | CreativeML Open RAIL++-M | Hugging Face, diffusers |
| Animagine XL 3.x (serie previa) | no disponible en la informacion | SDXL | Anime | CreativeML Open RAIL++-M | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento cuantitativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo entiende prompts en ingles; el rendimiento con otros idiomas no esta garantizado.
- Riesgo de alucinacion visual: puede generar anatomia incorrecta (manos, dedos, extremidades) pese al prompt negativo recomendado.
- Sesgo hacia la estetica anime y hacia personajes y series presentes en el dataset de entrenamiento; puede fallar con estilos realistas o temas fuera de distribucion.
- El corte de conocimiento es el 7 de enero de 2025, por lo que personajes o series posteriores no estaran representados.
- La licencia CreativeML Open RAIL++-M incluye restricciones de uso: prohibe usos daninos descritos en el anexo de la licencia y exige atribucion; revisar antes de uso comercial.
- El repositorio publicado por beardedTechExec tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria de esta copia concreta; se recomienda verificar la integridad de los pesos frente al repositorio original de Cagliostro Research Lab.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento textual.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/beardedTechExec/animagine-xl-4.0
- Repositorio original de Cagliostro Research Lab: https://huggingface.co/cagliostrolab/animagine-xl-4.0
- Coleccion de la serie Animagine XL: https://huggingface.co/collections/Linaqruf/animagine-xl-669888c0add5adaf09754aca
- Modelo base Stable Diffusion XL 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0/blob/main/LICENSE.md
- Space de demostracion: https://huggingface.co/spaces/cagliostrolab/animagine-xl-4.0
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Stable Diffusion WebUI: https://github.com/AUTOMATIC1111/stable-diffusion-webui
- GitHub de Cagliostro Research Lab: https://github.com/cagliostrolab
