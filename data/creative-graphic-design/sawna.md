# creative-graphic-design/sawna

## Resumen

SAWNA (Space-Aware Noise Adjustment, presentado en SIGGRAPH Posters 2025) es un metodo de generacion de imagenes texto-a-imagen que reserva areas vacias o limpias dentro de la imagen generada para insertar posteriormente titulos, logos o etiquetas de producto. Lo desarrollan Ryugo Morita, Sho Kuno, Ryunosuke Tanaka, Rongzhi Li, Hoang Dai Dinh e Issey Sukeda, y lo comparte la organizacion creative-graphic-design en Hugging Face bajo licencia Apache-2.0.

Tecnicamente no es un modelo con pesos propios: es una modificacion del ruido inicial (el latent de partida) de Stable Diffusion que, dentro de las cajas indicadas por el usuario, sesga el ruido para que el modelo tienda a dejar esas zonas planas, con bordes difuminados para que la zona limpia se funda con el resto de la imagen. No requiere entrenamiento ni checkpoints adicionales, y funciona sobre Stable Diffusion 1.5 (512x512), Stable Diffusion 2.1 (768x768) y SDXL (1024x1024) mediante pipelines de diffusers.

Su relevancia practica esta en el diseno grafico automatizado: permite generar fondos para posters, banners o anuncios sabiendo de antemano donde ira el texto, evitando el retoque manual posterior. La pagina del Hub es "code-only": no contiene pesos y requiere instalar el paquete desde el repositorio de GitHub de los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo propio: ajuste del ruido inicial (noise latente) sobre pipelines de difusion Stable Diffusion 1.5, 2.1 y XL (SDXL) |
| Parametros totales | No disponible (no hay pesos propios; depende del modelo base: SD 1.5, SD 2.1 o SDXL) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; la condicion es el prompt de texto mas las cajas de reserva) |
| Tipos de cuantizacion | No disponible explicitamente; el ejemplo de la model card usa torch.float16 |
| Idiomas soportados | Ingles (prompts) |
| Licencia | Apache-2.0 (los modelos base conservan sus propias licencias) |
| Formato de pesos | No se publican pesos; el paquete se instala desde GitHub y usa los pesos del modelo base en el formato nativo de diffusers (safetensors) |

Modelos base soportados:

| Modelo base | Hub ID | Clase de pipeline | Tamano por defecto |
|---|---|---|---|
| Stable Diffusion 1.5 | stable-diffusion-v1-5/stable-diffusion-v1-5 | SAWNAStableDiffusionPipeline | 512 x 512 |
| Stable Diffusion 2.1 | sd2-community/stable-diffusion-2-1 | SAWNAStableDiffusionPipeline | 768 x 768 |
| SDXL | stabilityai/stable-diffusion-xl-base-1.0 | SAWNAStableDiffusionXLPipeline | 1024 x 1024 |

## Arquitectura y entrenamiento

SAWNA modifica el punto de partida del proceso de difusion: en lugar de partir de ruido aleatorio uniforme, altera el ruido inicial dentro de las cajas que el usuario marca para mantener limpias, de modo que el modelo tiende a generar zonas planas en esas regiones. Los bordes de cada caja se difuminan (blur) para que el area reservada se integre de forma natural con el resto de la imagen. A partir de ahi, la generacion sigue el procedimiento habitual de Stable Diffusion.

No hay entrenamiento ni datos de entrenamiento asociados: el metodo no usa datasets ni aprendizaje por refuerzo y se aplica directamente sobre los checkpoints publicos de SD 1.5, SD 2.1 y SDXL sin modificar sus pesos ("Released weights: None"). La implementacion se distribuye como paquete de Python (`sawna`) que depende de otro paquete del mismo repositorio (`tkg-dm`), instalable mediante pip desde el repositorio design-generators de los autores.

## Capacidades

- Generacion de imagenes texto-a-imagen con reserva de zonas vacias: acepta una o varias cajas (boxes) que se mantienen limpias para insertar texto, logos o etiquetas.
- Integracion con diffusers mediante las clases `SAWNAStableDiffusionPipeline` y `SAWNAStableDiffusionXLPipeline`.
- Compatibilidad con tres modelos base: SD 1.5 (512x512), SD 2.1 (768x768) y SDXL (1024x1024).
- Sin entrenamiento: funciona como un plugin sobre los checkpoints base, sin checkpoints propios.
- Prompts en ingles.
- No dibuja texto: la colocacion del texto o logo se hace posteriormente en una herramienta de diseno.
- No controla donde aparece el sujeto principal; solo desincentiva que el modelo rellene las cajas.

## Casos de uso

- Generacion de posters con titulo: el modelo reserva una caja en la parte superior o central para que el disenador inserte el titular después, gracias a que el ruido inicial se adapta para dejar esa zona plana.
- Banners publicitarios y anuncios: se reserva un area para el logo o el claim del producto y se genera el fondo con SAWNA para luego superponer la marca en la herramienta de diseno.
- Fondos para portadas de redes sociales: genera imagenes con espacio libre para textos y etiquetas sin necesidad de retoque manual ni inpainting posterior.
- Prototipado rapido de diseno grafico: los equipos de diseno pueden iterar sobre composiciones con huecos reservados usando SDXL a 1024x1024, y probar distintos seeds o posiciones de caja hasta obtener una zona limpia adecuada.
- Generacion de material para etiquetas de producto: reserva el area donde ira la etiqueta o el nombre del producto en mockups y empaques digitales.
- Automatizacion de pipelines de diseno: integrado con diffusers, el pipeline SAWNA puede formar parte de scripts que generen lotes de fondos con multiples cajas de reserva para un catalogo de piezas graficas.
- Exploracion academica en control de difusion: como metodo sin entrenamiento que modifica el ruido latente, sirve de base para investigar tecnicas de condicionamiento espacial ligero en modelos de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, etc.) ni comparaciones numericas con otros metodos.

## Requisitos de hardware

- Los requisitos dependen del modelo base utilizado, ya que SAWNA no anade pesos propios.
- VRAM estimada: no disponible de forma explicita en la documentacion; en la practica sera la del modelo base seleccionado (el ejemplo oficial usa `torch.float16` en GPU CUDA con SD 1.5).
- GPU recomendadas: no disponibles en la documentacion; el ejemplo oficial ejecuta en `"cuda"`.
- Cabeza en GPU de consumo: no confirmado en la informacion disponible; depende del modelo base (SD 1.5, SD 2.1 o SDXL).
- Despliegue: mediante Python con `diffusers` y el paquete `sawna` instalado desde GitHub (junto con `tkg-dm`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles. Cada inferencia usa el pipeline de difusion del modelo base, sin coste adicional de entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos propios | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SAWNA | Ajuste de ruido inicial sobre SD | No (code-only) | SD 1.5, 2.1, SDXL | 512x512, 768x768, 1024x1024 segun base | Apache-2.0 (metodo); modelos base con sus licencias | Paquete en GitHub y pagina en Hugging Face |
| Inpainting nativo de SD / SDXL | Inpaint con mascara | Si (checkpoints inpaint) | SD 1.5 / SDXL | 512x512 / 1024x1024 | Licencias de los modelos base | Checkpoints publicos del ecosistema diffusers |
| Dreamlike (base del demo de los autores) | Modelo base SD-like | Si | SD 1.5-like | No disponible | No disponible | Demo en Hugging Face Spaces |

No se dispone de comparativas numericas de rendimiento entre SAWNA y estas alternativas.

## Limitaciones y advertencias

- La caja es una sugerencia, no un limite duro: partes del sujeto pueden entrar en ella, ya que solo se modifica el ruido inicial.
- Los resultados heredan los sesgos y limitaciones del modelo base elegido (SD 1.5, SD 2.1 o SDXL).
- No dibuja texto ni controla la posicion del sujeto principal; solo desincentiva que el modelo rellene las cajas.
- Es necesario revisar la zona reservada antes de anadir texto; si queda demasiado ocupada, hay que probar otro seed o cambiar la caja.
- La pagina de Hugging Face no contiene pesos: hay que instalar el paquete desde GitHub (con la dependencia `tkg-dm`) para poder usarlo.
- Los modelos base conservan sus propias licencias, que pueden restringir el uso comercial aunque SAWNA sea Apache-2.0.
- Solo soporta prompts en ingles.
- El modelo Dreamlike que aparece en el demo de los autores no ha sido probado con este pipeline, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/sawna
- Paper (DOI): https://doi.org/10.1145/3721250.3743023
- Demo de los autores en Hugging Face Spaces: https://huggingface.co/spaces/EQUES/Space-Aware_Text-to-Image_Generation
- Repositorio de codigo (design-generators, subdirectorio models/sawna): https://github.com/creative-graphic-design/design-generators/tree/main/models/sawna
- Registro de la presentacion en SIGGRAPH 2025: https://s2025schedule.siggraph.org/index.html?post_type=page&p=14&id=pos_281&sess=sess439.html
- Documentacion de diffusers: https://huggingface.co/docs/diffusers/index
- Stable Diffusion 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Stable Diffusion 2.1: https://huggingface.co/sd2-community/stable-diffusion-2-1
- SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
