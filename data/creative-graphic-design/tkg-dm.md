# creative-graphic-design/tkg-dm

## Resumen
TKG-DM (Training-free Chroma Key Content Generation Diffusion Model), presentado en CVPR 2025, es un metodo de generacion de imagenes texto-a-imagen que produce objetos sobre un fondo verde plano, apto para recorte croma. Lo desarrollan Ryugo Morita, Stanislav Frolov, Brian Bernhard Moser, Takahiro Shirakawa, Ko Watanabe, Andreas Dengel y Jinjia Zhou, y lo distribuye la organizacion creative-graphic-design en Hugging Face bajo licencia Apache-2.0.

No es un modelo con pesos propios: modifica el ruido inicial de los modelos de difusion base empujando hacia el verde las regiones cercanas a los bordes y dejando el centro intacto, de modo que el objeto se genera en el centro sobre un fondo croma. Funciona sobre Stable Diffusion 1.5 (512x512) y Stable Diffusion XL (1024x1024).

Su relevancia practica es que elimina la necesidad de entrenamiento o ajuste fino para obtener salidas listas para composicion grafica: el objeto generado puede recortarse con cualquier herramienta de croma y reutilizarse en carteles, banners o collages.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Metodo de condicionamiento de ruido sobre modelos de difusion (Stable Diffusion 1.5 y SDXL); no introduce pesos nuevos |
| Parametros totales | No disponible (depende del checkpoint base; el paquete no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (prompts de texto; no se especifica limite de tokens) |
| Tipos de cuantizacion | No disponible especificamente; hereda los formatos del checkpoint base (float16 en los ejemplos) |
| Idiomas soportados | Ingles (prompts) |
| Licencia | Apache-2.0 para el paquete; los modelos base conservan sus propias licencias |
| Formato de pesos | No contiene pesos; el codigo se distribuye como paquete Python con pipelines de diffusers |

## Arquitectura y entrenamiento
TKG-DM no entrena ningun modelo: actua sobre el ruido inicial del proceso de difusion. Empuja el ruido de las regiones perifericas hacia tonos verdes y mantiene el centro sin modificar, de forma que el objeto generado aparece centrado sobre un fondo croma. La intensidad de esa modificacion es fija para cada modelo base: 0,07 para Stable Diffusion 1.5 y 0,11 para SDXL. El articulo indica 0,07 para ambos, pero el codigo original de SDXL usa 0,11 y el paquete sigue el codigo.

Proporciona dos pipelines de diffusers: `TKGStableDiffusionPipeline` para SD 1.5 (512x512) y `TKGStableDiffusionXLPipeline` para SDXL (1024x1024). Ambos funcionan unicamente con el planificador DDIM. No hay pesos liberados para TKG-DM, ya que el metodo reutiliza los checkpoints base sin alterarlos. El paquete tambien puede cargarse desde el Hub.

## Capacidades
- Generacion de imagenes texto-a-imagen de objetos individuales (productos, frutas, personajes) sobre fondo verde croma.
- Salida en RGB estandar, lista para eliminacion de fondo posterior con herramientas de croma-key.
- Integracion con dos checkpoints base: Stable Diffusion 1.5 (512x512) y SDXL (1024x1024).
- Uso de prompt negativo para excluir elementos indeseados (por ejemplo, "background").
- Proceso sin entrenamiento ni ajuste fino adicional.
- Reproducibilidad mediante semillas manuales (`torch.Generator`).
- Capacidades de tool calling, agentes, razonamiento, vision o audio: no disponibles; es un modelo de generacion de imagenes.

## Casos de uso
- Generacion de recortes para diseno grafico: el modelo produce un objeto centrado sobre fondo verde que se recorta con croma y se coloca en carteles, banners o collages.
- Catalogo de productos ecommerce: generar imagenes base de productos (por ejemplo, una fruta o un articulo) con fondo uniforme para composicion rapida sobre fondos de marca.
- Prototipado de composiciones publicitarias: iterar objetos aislados en 1024x1024 con SDXL y reutilizarlos en varias piezas graficas.
- Creacion de assets para videojuegos o animacion: producir personajes u objetos sobre croma que se componen sobre otros entornos en postproduccion.
- Automatizacion de plantillas graficas: integrar los pipelines en un flujo de diseno que aplique croma-key automatico y monte el objeto sobre fondos predefinidos.
- Generacion de material educativo o ilustrativo: crear objetos aislados (por ejemplo, alimentos o utensilios) para diagramas y fichas didacticas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion. Depende del checkpoint base; los ejemplos usan `torch.float16` en CUDA.
- GPU recomendadas: no especificadas. Los modelos base (SD 1.5 y SDXL) usan CUDA; el ejemplo se ejecuta en dispositivo "cuda".
- Encaje en GPU de consumo: no disponible en la informacion.
- Opciones de despliegue: libres de diffusers (pipelines `TKGStableDiffusionPipeline` y `TKGStableDiffusionXLPipeline`), carga del pipeline desde el Hub. Se requiere el planificador `DDIMScheduler`.
- Latencia y throughput: no disponibles; el ejemplo usa 50 pasos de inferencia y `guidance_scale=7.5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TKG-DM | Sin pesos propios (depende de SD 1.5 o SDXL) | No disponible | Entrenamiento cero; no hay benchmarks publicados | Apache-2.0 (paquete) | Hugging Face y GitHub |
| Stable Diffusion 1.5 | No disponible | No disponible | No disponible | Licencia del modelo base | Hugging Face |
| Stable Diffusion XL | No disponible | No disponible | No disponible | Licencia del modelo base | Hugging Face |

## Limitaciones y advertencias
- El fondo no esta garantizado como un verde uniforme; algunas imagenes pueden requerir limpieza manual.
- El fondo siempre es verde: los pipelines no permiten elegir otro color.
- La salida es una imagen RGB normal; la eliminacion del fondo es un paso separado con una herramienta de croma-key.
- Los resultados heredan los sesgos y limitaciones del modelo base (Stable Diffusion 1.5 o SDXL).
- Los prompts funcionan en ingles.
- La licencia Apache-2.0 aplica al paquete; los modelos base conservan sus propias licencias, que deben respetarse para uso comercial.
- El repositorio original de los autores no declara licencia y ningun codigo de dicho repositorio se incluye en este paquete.
- Los pipelines solo funcionan con el planificador DDIM; otros planificadores no son compatibles.
- Se recomienda revisar los bordes del objeto antes del recorte y listar en el prompt negativo elementos no deseados, incluido "background".

## Enlaces
- Hugging Face: https://huggingface.co/creative-graphic-design/tkg-dm
- Paper (arXiv:2411.15580): https://arxiv.org/abs/2411.15580
- Repositorio de los autores: https://github.com/ryugo417/TKG-DM
- Paquete de instalacion: https://github.com/creative-graphic-design/design-generators/archive/079a46b87fa5a437eda5b000925ee2a24711b7c7.zip#subdirectory=models/tkg-dm
- Documentacion de diffusers: https://huggingface.co/docs/diffusers/index
- Base SD 1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Base SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
