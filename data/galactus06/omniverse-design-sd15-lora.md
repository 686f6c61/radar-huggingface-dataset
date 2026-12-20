# GALACTUS06/omniverse-design-sd15-lora

## Resumen

OMNIVERSE Design Studio es un conjunto de adaptadores LoRA para Stable Diffusion 1.5 orientados a la generacion de imagenes conceptuales de arquitectura y joyeria. Lo desarrolla OMNIVERSE Labs y se publica bajo el identificador GALACTUS06/omniverse-design-sd15-lora en Hugging Face. El paquete incluye tres adaptadores Safetensors: uno de arquitectura (trigger `omniarch`), uno de joyeria (trigger `omniring`) y uno de estilo compartido entre escalas (trigger `omnilab`).

La propuesta es un LoRA de rango 16 entrenado con Diffusers 0.35.2 sobre Stable Diffusion 1.5, con tamanos de salida recomendados de 512 x 512 y ajustes de muestreo concretos (24 pasos, CFG 6.5, sampler DPM++ 2M Karras, fuerza LoRA 0.85). No es un modelo base nuevo, sino un adaptador ligero que se carga sobre el checkpoint original de SD 1.5 y anade un estilo visual especifico de diseno.

Es relevante porque permite reproducir un lenguaje visual de estudio de diseno (fachadas plegadas, anillos y brazaletes de metal plegado, dibujo a mano con lapices de color) sin reentrenar un modelo completo, y porque el autor ofrece notebooks, guia para principiantes, una Space de demostracion y adaptadores equivalentes para SD 2.1 y SD3. La distribucion es no comercial y de investigacion y docencia, con las imagenes de entrenamiento sin publicar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre Stable Diffusion 1.5 (U-Net + VAE + text encoder CLIP) |
| Parametros totales | no disponible (el repo figura con 0.0 GB; el LoRA es un adaptador ligero sobre el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (SD 1.5 usa prompts de hasta 77 tokens por bloque; la model card indica que SD 1.5, SD 2.1 y SD3 leen descripciones largas por secciones y que SD3 ofrece T5 hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la cuantizacion dependera del pipeline de SD 1.5) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (compatible con Kohya y Diffusers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado con Diffusers 0.35.2 sobre Stable Diffusion 1.5. Los pesos son compatibles con Kohya y Diffusers y se cargan mediante `load_lora_weights` en un pipeline `StableDiffusionPipeline`. Se publican tres ficheros safetensors con sus hashes SHA-256: `omniverse-architecture-sd15.safetensors` (trigger `omniarch`), `omniverse-jewelry-sd15.safetensors` (trigger `omniring`) y `omniverse-shared-style-sd15.safetensors` (trigger `omnilab`).

Los datos de entrenamiento proceden del archivo interno de diseno de OMNIVERSE Labs. Las leyendas y los triggers se redactaron para esta publicacion, pero las fotografias y dibujos originales no se publican. La model card no detalla el numero de imagenes, el numero de pasos de entrenamiento ni si hubo tecnicas adicionales como DPO o RLHF; esos datos no estan disponibles. La innovacion practica del paquete es la separacion en tres adaptadores con triggers propios, lo que permite combinar un estilo de dominio (arquitectura o joyeria) con un estilo transversal (`omnilab`) y controlar la intensidad del efecto con la fuerza LoRA.

## Capacidades

- Generacion de imagenes text-to-image a partir de descripciones en lenguaje natural sobre Stable Diffusion 1.5.
- Estilo de arquitectura conceptual: fachadas plegadas, pabellones y dibujos arquitectonicos con el trigger `omniarch`.
- Estilo de joyeria: anillos y brazaletes de metal plegado con el trigger `omniring`.
- Estilo transversal compartido entre escalas con el trigger `omnilab`, aplicable a ilustraciones de diseno a mano alzada.
- Control de intensidad del adaptador mediante la fuerza LoRA (valor recomendado 0.85; 0 desactiva el efecto).
- Compatibilidad con prompts negativos recomendados (`text, lettering, watermark, logo, low resolution`).
- Ajustes de inferencia documentados: 512 x 512, 24 pasos, CFG 6.5, sampler DPM++ 2M Karras.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision de entrada, audio ni capacidades de agente: es un adaptador de difusion para generacion de imagenes.

## Casos de uso

- Moodboards de arquitectura: generar variaciones rapidas de fachadas y pabellones con `omniarch` para explorar direcciones formales antes de modelar en CAD o BIM, aprovechando que el LoRA fija un lenguaje de paneles plegados y huecos triangulares.
- Diseno de producto de joyeria: producir imagenes de concepto de anillos y brazaletes con `omniring` para presentar propuestas a clientes o para alimentar un brief de fabricacion, con vistas de tres cuartos y fondos neutros.
- Ilustracion editorial y de diseno: usar `omnilab` para obtener dibujos a mano alzada sobre papel envejecido con tramas de grafito y lapices de color, utiles para articulos, portadas o presentaciones.
- Prototipado de estilo de marca: fijar un estilo visual coherente entre disciplinas (arquitectura, joyeria, ilustracion) con el adaptador compartido y aplicarlo a campanas o catalogos.
- Educacion y docencia: el autor publica una guia para principiantes y notebooks de Colab y Kaggle; el modelo sirve para ensenar tecnicas de LoRA, triggers y ajuste de fuerza del adaptador en un pipeline de Diffusers.
- Investigacion sobre adaptadores: comparar el mismo estilo en SD 1.5, SD 2.1 y SD3 mediante los modelos companeros publicados por el autor, para estudiar como cambia la fidelidad del estilo entre versiones del modelo base.
- Generacion local en estaciones de trabajo: al ser un LoRA ligero sobre SD 1.5, puede ejecutarse en equipos con GPU de consumo para iterar rapidamente en diseno conceptual sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Al ejecutarse sobre Stable Diffusion 1.5 en fp16 a 512 x 512, el requisito es el del modelo base mas el adaptador LoRA, que anade muy poca memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor indica que se puede ejecutar en Colab y Kaggle eligiendo GPU, y ofrece una variante local para Windows, macOS y Linux.
- GPU de consumo: el modelo base SD 1.5 a 512 x 512 es apto para GPU de consumo; la model card no especifica modelos concretos.
- Opciones de despliegue: Diffusers (`StableDiffusionPipeline` con `load_lora_weights`), notebooks de Colab y Kaggle incluidos en el repo, Space de demostracion en Hugging Face y el proyecto local `omniverse-design-studio-local`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMNIVERSE Design Studio SD 1.5 LoRA | LoRA rank 16 | Stable Diffusion 1.5 | 512 x 512 recomendado; prompts por secciones | CreativeML Open RAIL-M | Hugging Face, Space, notebooks |
| OMNIVERSE Design Studio SD 2.1 LoRA | LoRA | Stable Diffusion 2.1 | no disponible | no disponible en la informacion | Hugging Face (modelo companero) |
| OMNIVERSE Design Studio SD3 LoRA | LoRA | Stable Diffusion 3 | T5 hasta 512 tokens segun la model card | no disponible en la informacion | Hugging Face (modelo companero) |
| Stable Diffusion 1.5 (base) | Modelo completo | — | 512 x 512; prompts de 77 tokens por bloque | CreativeML Open RAIL-M | Hugging Face |

La comparativa con otros LoRA de arquitectura o joyeria de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CreativeML Open RAIL-M: es una licencia de uso abierto con restricciones basadas en el uso (Attachment A). El autor la describe como distribucion no comercial, de investigacion y docencia, por lo que conviene revisar las condiciones antes de cualquier uso comercial.
- Prohibiciones explicitas de la licencia: no generar contenido ilegal, no explotar a menores y no crear deepfakes enganosos sin divulgacion.
- Las imagenes de entrenamiento no se publican, lo que impide auditar la composicion del dataset y evaluar sesgos de representacion.
- Riesgo de alucinacion visual y de artefactos propios de SD 1.5 a 512 x 512, especialmente en detalles finos de joyeria y en textos o logotipos, que el prompt negativo intenta mitigar.
- El estilo esta ligado a los triggers (`omniarch`, `omniring`, `omnilab`); sin ellos o con fuerza LoRA distinta de la recomendada (0.85) el resultado puede degradarse o no aparecer.
- La longitud de prompt efectiva depende de SD 1.5 (77 tokens por bloque); las descripciones largas se procesan por secciones segun la model card.
- No hay datos publicados de benchmarks, latencia ni requisitos de VRAM medidos, por lo que las cifras de rendimiento en produccion deben validarse localmente.
- El repo figura con un tamano de 0.0 GB y 442 descargas y 0 likes en el momento de la consulta; la adopcion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Guia para principiantes (ingles): https://huggingface.co/GALACTUS06/omniverse-design-sd15-lora/blob/main/BEGINNER_GUIDE_EN.md
- Notebook de Colab y Kaggle: ./OMNIVERSE_Design_Studio.ipynb (en el repositorio del modelo)
- Proyecto local: https://huggingface.co/GALACTUS06/omniverse-design-studio-local
- Space de demostracion: https://huggingface.co/spaces/GALACTUS06/omniverse-design-studio
- Modelo companero SD 2.1: https://huggingface.co/GALACTUS06/omniverse-design-sd21-lora
- Modelo companero SD3: https://huggingface.co/GALACTUS06/omniverse-design-sd3-lora
- Licencia: licenses/Stable-Diffusion-OpenRAIL-M.txt (en el repositorio del modelo)
