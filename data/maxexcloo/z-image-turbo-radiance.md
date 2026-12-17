# maxexcloo/z-image-turbo-radiance

## Resumen

`maxexcloo/z-image-turbo-radiance` es una conversión del modelo de difusión texto-a-imagen `Tongyi-MAI/Z-Image-Turbo` a un contenedor `.rad`, el formato nativo del runtime Radiance, orientado a servidores que exponen el endpoint `/v1/images/generations` compatible con la API de imágenes de OpenAI. El autor de la conversión es el usuario de Hugging Face `maxexcloo`, y el trabajo consiste exclusivamente en el empaquetado y la cuantización, no en un reentrenamiento: no hay fine-tuning ni pesos nuevos, sino una transformación del checkpoint original de Diffusers (revisión `f332072`).

El artefacto principal es un único fichero de 10 758 984 192 bytes (aproximadamente 10,8 GB) con cuantización IQ8R, generado con la herramienta `rad-convert` y la receta `data/recipes/z-image-turbo-iq8r.recipe`. El modelo base es un modelo de difusión de generación de imágenes de Tongyi-MAI, con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del original.

Su relevancia es de nicho pero práctica: permite desplegar Z-Image-Turbo en un servidor Radiance sin pasar por Diffusers ni por el pipeline de PyTorch, reduciendo el peso del checkpoint y ofreciendo una API HTTP de generación de imágenes. Al tratarse de una conversión con cero descargas y cero likes en el momento de redactar esta ficha, debe considerarse un artefacto recién publicado y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (base: Tongyi-MAI/Z-Image-Turbo); arquitectura interna del backbone no disponible |
| Parametros totales | No disponible (el repo ocupa 10,8 GB en cuantizacion IQ8R) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; el condicionamiento textual depende del codificador de texto del pipeline original, no especificado) |
| Tipos de cuantizacion | IQ8R (cuantizacion de 8 bits del formato Radiance) |
| Idiomas soportados | No disponible (prompts de texto; el model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance); fichero `z-image-turbo-iq8r.rad` de 10 758 984 192 bytes |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada. Por los metadatos se sabe que `Tongyi-MAI/Z-Image-Turbo` es un modelo de difusion para generacion de imagenes a partir de texto, distribuido originalmente en formato Diffusers (revision `f332072`), y que esta ficha corresponde a una conversion de ese checkpoint a un contenedor Radiance cuantizado en IQ8R.

El proceso de conversion se realizo con `rad-convert` y la receta `data/recipes/z-image-turbo-iq8r.recipe`. El autor indica que dos conversiones adicionales con Radiance 2.10.0 produjeron ficheros identicos byte a byte salvo por la fecha de compilacion y la ruta de origen en la cabecera, lo que sugiere un proceso determinista y reproducible. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de ajuste.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (pipeline `text-to-image`).
- Servicio mediante API HTTP en el endpoint `/v1/images/generations`, compatible con la interfaz de imagenes de OpenAI.
- Ejecucion en el runtime Radiance, sin dependencia del pipeline de Diffusers en tiempo de inferencia.
- No se documentan capacidades de edicion de imagen, inpainting, outpainting, control de estructura (ControlNet), vision, audio ni tool calling.
- No se documentan modos de razonamiento ni etiquetas think.
- El soporte multilingue de los prompts no esta declarado en el model card.

## Casos de uso

- Servicio interno de generacion de imagenes via API compatible con OpenAI: el contenedor `.rad` se carga en Radiance y se expone `/v1/images/generations`, de modo que clientes que ya hablan el protocolo de OpenAI pueden generar imagenes sin cambios en su codigo.
- Prototipado de aplicaciones de imagen sin stack PyTorch: al no requerir Diffusers ni el grafo de ejecucion de PyTorch, el despliegue se simplifica en entornos donde solo se quiere un binario y un fichero de pesos.
- Generacion de ilustraciones y assets para interfaces: el modelo recibe prompts de texto y devuelve imagenes, adecuado para generar variantes de iconos, fondos o ilustraciones en pipelines de diseno.
- Creacion de contenido para marketing y redes sociales: generacion por lotes de imagenes a partir de plantillas de prompt, con la ventaja de una licencia Apache 2.0 que permite uso comercial.
- Evaluacion comparativa de cuantizaciones: al existir una receta IQ8R concreta y un hash SHA-256 publicado, sirve como referencia reproducible para medir la perdida de calidad frente al checkpoint original en FP16/BF16.
- Despliegue en infraestructura con GPU de gama media: un checkpoint de 10,8 GB en 8 bits cabe en GPUs de 16 GB o superiores, lo que permite servir generacion de imagenes en hardware mas economico que el requerido por el modelo sin cuantizar.
- Reproduccion de builds en entornos aislados: el autor documenta que dos conversiones adicionales coincidieron byte a byte, lo que facilita verificar la integridad del artefacto en despliegues regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye metricas de calidad de imagen (FID, CLIP score, etc.), ni comparativas con el checkpoint original sin cuantizar, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El fichero de pesos ocupa 10,8 GB en IQ8R, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, mas el espacio de activaciones y del codificador de texto del pipeline.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del checkpoint, GPUs con 16 GB o mas de VRAM (por ejemplo, RTX 4080/4090, A10, L4) son el minimo razonable; GPUs de 24 GB o mas (RTX 3090/4090, A5000, L40S) ofrecen margen para resoluciones mayores.
- Cabe en GPU de consumo: previsiblemente si, en modelos con 16 GB o mas de VRAM, aunque no hay confirmacion del autor.
- Opciones de despliegue: runtime Radiance (unico soportado por el formato `.rad`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `maxexcloo/z-image-turbo-radiance` | No disponible (10,8 GB en IQ8R) | No disponible | Apache 2.0 | `.rad` (Radiance) | Hugging Face, 0 descargas |
| `Tongyi-MAI/Z-Image-Turbo` (original) | No disponible | No disponible | Apache 2.0 | Diffusers | Hugging Face |
| Otras conversiones Radiance de modelos de difusion | No disponible | No disponible | Variable | `.rad` | No disponible |

La comparativa relevante es frente al checkpoint original: misma licencia y mismas capacidades declaradas, con la diferencia del formato (`.rad` frente a Diffusers) y de la cuantizacion IQ8R, que reduce el peso pero puede introducir perdida de calidad no medida. No se dispone de datos para comparar con otros modelos de difusion de la misma categoria.

## Limitaciones y advertencias

- Es una conversion, no un modelo nuevo: cualquier sesgo, limitacion o riesgo de alucinacion visual del modelo base `Tongyi-MAI/Z-Image-Turbo` se hereda integramente.
- La cuantizacion IQ8R puede degradar la fidelidad de las imagenes generadas respecto al checkpoint original; no se han publicado metricas que cuantifiquen esa perdida.
- El artefacto tiene 0 descargas y 0 likes, sin validacion de la comunidad; no hay evidencia independiente de que la conversion funcione correctamente en produccion.
- Dependencia exclusiva del runtime Radiance: no es portable a Diffusers, ComfyUI ni a otros servidores de inferencia sin reconvertir.
- No se documentan idiomas soportados para los prompts ni el codificador de texto utilizado, lo que impide garantizar el comportamiento con prompts en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la conversion no concede derechos adicionales y remite a los terminos del modelo original.
- No hay informacion sobre resolucion de salida soportada, numero de pasos de muestreo ni parametros recomendados; el ajuste de estos valores queda a cargo del usuario.
- El SHA-256 publicado permite verificar la integridad del fichero, pero no hay firmas ni atestaciones de procedencia mas alla del propio repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maxexcloo/z-image-turbo-radiance
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
