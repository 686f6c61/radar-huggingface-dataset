# HARUKI398/ShiftingSky

## Resumen

Shifting Sky XL Merge es un checkpoint fusionado de Stable Diffusion XL (SDXL) basado en la familia Illustrious, orientado a la generación de ilustraciones de estilo anime. Lo desarrolla el usuario HARUKI398 y se distribuye en Hugging Face bajo el identificador HARUKI398/ShiftingSky. El modelo resuelve el problema de generar escenas anime versátiles con una estética coherente y, sobre todo, con una alta capacidad de integrar múltiples LoRA de estilo y personaje de forma natural.

El repositorio incluye cuatro versiones del checkpoint (v1.0, v1.2, v1.5 y v1.7), cada una con ajustes progresivos en calidad de imagen, adherencia al prompt y equilibrio en la fusión de LoRA. La versión más reciente, v1.7, refina el balance de la fusión de v1.5 para reducir el aspecto excesivamente pulido y mejorar la diversidad facial cuando se combinan varios LoRA.

Es relevante ahora porque los modelos Illustrious/SDXL siguen siendo la base dominante para pipelines de generación de imagen anime en herramientas como ComfyUI, y este checkpoint apuesta específicamente por flujos de trabajo con múltiples LoRA, un caso de uso habitual en producción creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (SDXL), base Illustrious |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo text-to-image, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | fair-ai-public-license-1.0-sd (FAIPL-1.0-SD) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un checkpoint fusionado (merge) de SDXL sobre una base Illustrious, una variante de SDXL ajustada para ilustración anime. No se trata de un entrenamiento desde cero ni de un fine-tuning documentado con un dataset propio: el autor describe el resultado como una fusión de pesos cuyo comportamiento con LoRA se descubrió durante las pruebas de generación posteriores, no como un objetivo de diseño inicial.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de RLHF o DPO, ya que el modelo es de generación de imagen y la model card no documenta el proceso de entrenamiento de la base Illustrious. La innovación destacable es la capacidad observada de integrar no solo el estilo visual de los LoRA aplicados, sino también su atmósfera y sensación de mundo, organizando los elementos en composiciones cohesionadas con calidad gráfica. Las versiones v1.2, v1.5 y v1.7 ajustan progresivamente el equilibrio entre respuesta a LoRA y fusión natural de múltiples LoRA.

## Capacidades

- Generación de texto a imagen (text-to-image) de ilustraciones anime.
- Representación de una amplia variedad de escenas y sujetos con estilos adaptados a su estado de ánimo y características.
- Adaptabilidad a LoRA: integra estilos visuales, atmósferas y mood de los LoRA aplicados.
- Fusión de múltiples LoRA: combina dos LoRA de estilo y uno de personaje, y en pruebas con tres o más LoRA mantiene cohesión visual.
- Composición estilizada con calidad gráfica y coherencia entre personajes y fondos.
- Mejora de adherencia al prompt en v1.7 respecto a versiones anteriores.
- Diversidad facial mejorada en v1.7 al combinar distintos LoRA de estilo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües textuales, al ser un modelo de difusión para imagen.

## Casos de uso

- Ilustración anime con múltiples LoRA de estilo: el modelo permite combinar dos LoRA de estilo y uno de personaje manteniendo las cualidades individuales de cada uno y la cohesión visual, algo útil para estudios que quieren variar estéticas sin perder identidad de personaje.
- Producción de fondos y escenas para proyectos creativos: la capacidad de representar escenas variadas con estilos adaptados al mood permite generar fondos coherentes con la ambientación de una historia o juego.
- Pipelines en ComfyUI o Comfy Cloud: el autor documenta pruebas en Comfy Cloud, por lo que el modelo encaja en flujos nodales con carga de LoRA y ajuste de fuerza.
- Generación de personajes con identidad consistente: al combinar LoRA de personaje con LoRA de estilo, se preservan los rasgos reconocibles del personaje mientras se aplica una estética concreta.
- Exploración de estilos para artistas y diseñadores: la respuesta a LoRA permite probar rápidamente variaciones de color, linework y renderizado sobre una misma composición.
- Generación standalone sin LoRA: aunque no es su punto fuerte, v1.2 y posteriores producen resultados utilizables sin LoRA añadido, útil para prototipado rápido.
- Iteración de versiones para ajustar el equilibrio estético: disponer de v1.0, v1.2, v1.5 y v1.7 permite elegir la versión según se priorice naturalidad de fusión (v1.0) o calidad y respuesta a LoRA (v1.2/v1.5/v1.7).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta observaciones cualitativas de sus propias pruebas de generación, sin métricas cuantitativas (FID, CLIP score, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al ser un checkpoint SDXL, el tamaño del repo es de 27,8 GB, lo que incluye las cuatro versiones; cada checkpoint individual en safetensors de SDXL suele requerir del orden de 6-8 GB de VRAM en fp16, aunque este dato no está documentado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: no se documentan explícitamente; el autor menciona pruebas en Comfy Cloud, y el formato safetensors es compatible con herramientas habituales de difusión como ComfyUI o Automatic1111, aunque esto no está confirmado en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shifting Sky XL Merge | SDXL / Illustrious | no disponible | no disponible | solo observaciones cualitativas | FAIPL-1.0-SD | Hugging Face (HARUKI398/ShiftingSky) |
| Otros checkpoints Illustrious | SDXL / Illustrious | no disponible | no disponible | no disponible | variable | no disponible |
| SDXL base | SDXL | no disponible | no disponible | benchmarks públicos de SDXL | CreativeML OpenRAIL++-M | Hugging Face (stabilityai) |

No se dispone de datos comparativos cuantitativos con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que las observaciones sobre calidad y fusión de LoRA son cualitativas y no garantizan mejoras en todos los LoRA, prompts o ajustes de generación.
- La salida standalone sin LoRA no es el punto fuerte del modelo; se recomienda el uso con LoRA.
- En v1.2 se observó un renderizado algo más rígido y una fusión menos fluida que en v1.0 al combinar dos LoRA de estilo y uno de personaje; es un compromiso entre naturalidad y distinción de estilos.
- En v1.5 se observó una tendencia a rostros similares entre distintos LoRA de estilo, mitigada en v1.7.
- Riesgo de sesgos y alucinaciones visuales: no documentado en la información disponible.
- Restricciones de licencia: FAIPL-1.0-SD (Fair AI Public License 1.0 SD); es necesario revisar el texto completo de la licencia para uso comercial, ya que no se detallan aquí sus términos.
- El repositorio ocupa 27,8 GB al incluir cuatro versiones; conviene descargar solo el checkpoint necesario.
- No se documentan idiomas soportados ni requisitos de hardware en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/HARUKI398/ShiftingSky
- Licencia FAIPL-1.0-SD: https://huggingface.co/HARUKI398/ShiftingSky/blob/main/faipl-1.0-sd.txt
