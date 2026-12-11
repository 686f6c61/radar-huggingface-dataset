# lk3-5opb48xb/Krea-2

## Resumen

Krea 2 es un modelo de generacion de imagenes texto-a-imagen desarrollado por Krea, distribuido en este repositorio como un empaquetado de archivos individuales (single-file) optimizado para su uso directo en ComfyUI. Se trata de un repositorio de reempaquetado: el modelo original y sus variantes viven en los repositorios `krea/Krea-2-Raw` y `krea/Krea-2-Turbo`, y este espacio agrupa los pesos en multiples formatos de cuantizacion junto con el text encoder y el VAE necesarios para ejecutarlo.

La relevancia de este repositorio radica en que proporciona, en un unico lugar, todas las piezas que un usuario de ComfyUI necesita: los pesos del modelo en bf16, fp8, int8, mxfp8 y nvfp4, el text encoder basado en Qwen3-VL 4B, el VAE de Qwen Image y una coleccion de diez LoRAs de estilo con sus palabras de activacion documentadas. Esto reduce la friccion de despliegue para quienes trabajan con flujos de generacion de imagen en local.

El modelo se ofrece en dos variantes funcionales: Raw, orientada a la generacion base, y Turbo, una version destilada o acelerada pensada para inferencia con menos pasos. La informacion disponible no detalla la arquitectura interna del difusor, el numero de parametros ni la longitud de contexto del text encoder, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo de difusion texto-a-imagen (detalle interno no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp8, fp8_scaled, int8_convrot, mxfp8, nvfp4 |
| Idiomas soportados | no disponible |
| Licencia | krea-2-community-license |
| Formato de pesos | safetensors (single-file para ComfyUI) |
| Text encoder | Qwen3-VL 4B (bf16 y fp8_scaled) |
| VAE | Qwen Image VAE |
| Variantes | Krea-2-Raw y Krea-2-Turbo |
| Tamano del repositorio | 164,3 GB |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del difusor (tipo de backbone, numero de parametros, mecanismo de atencion ni estrategia de entrenamiento). Lo que si se deduce del empaquetado es que el pipeline emplea un text encoder Qwen3-VL 4B, lo que sugiere un condicionamiento textual multimodal con capacidad de procesar tanto texto como imagenes de referencia, y un VAE heredado de Qwen Image para la codificacion y decodificacion del espacio latente.

La existencia de dos variantes (Raw y Turbo) apunta a un modelo base entrenado para generacion de alta calidad y una version Turbo optimizada para inferencia rapida, presumiblemente mediante destilacion por pasos. El repositorio incluye ademas un LoRA especifico de Turbo (`krea2_turbo_lora_rank_64_bf16.safetensors`), lo que indica que el ajuste Turbo puede aplicarse como modulo adicional sobre el modelo base. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Variante Turbo para generacion con menor numero de pasos de inferencia.
- Referencia de estilo por imagen: el workflow `krea2_turbo_int8_image_style_reference` permite condicionar la generacion a partir de una imagen de referencia, apoyandose en el text encoder Qwen3-VL.
- Aplicacion de estilos mediante LoRAs dedicados: darkbrush, dotmatrix, kidsdrawing, neondrip, rainywindow, retroanime, softwatercolor, sunsetblur y vintagetarot, cada uno con su palabra de activacion y fuerza recomendada de 1.0.
- Soporte de cuantizaciones de baja precision (int8, fp8, mxfp8, nvfp4) para despliegue en hardware con memoria limitada.
- Integracion nativa con ComfyUI mediante archivos single-file y plantillas de workflow oficiales.
- No se documentan capacidades de tool calling, agentes, audio ni edicion de imagen mas alla de la referencia de estilo.

## Casos de uso

- Generacion de ilustraciones para articulos y blogs: el usuario describe la escena en el prompt y obtiene una imagen en ComfyUI; la variante Turbo reduce el tiempo de iteracion para explorar variantes de composicion.
- Creacion de assets para videojuegos indie: los LoRAs de estilo (retroanime, vintagetarot, dotmatrix) permiten generar conjuntos coherentes de sprites, fondos o ilustraciones manteniendo una direccion artistica uniforme con una sola palabra de activacion.
- Prototipado de conceptos de producto: con la variante Raw y cuantizacion bf16 se obtienen imagenes de mayor fidelidad para presentaciones, mientras que la variante fp8 sirve para iteraciones rapidas en equipos con menos VRAM.
- Transferencia de estilo sobre referencias: el workflow de image style reference permite tomar una imagen existente y generar nuevas composiciones que conserven su paleta y textura, util para campanas de marketing con identidad visual fija.
- Generacion de material editorial tematico: los LoRAs softwatercolor o rainywindow producen ilustraciones con acabados pictoricos concretos para portadas, separadores o contenido de redes sociales.
- Despliegue local en estaciones de trabajo: la disponibilidad de pesos int8, mxfp8 y nvfp4 permite ejecutar el modelo en GPUs de consumo con memoria ajustada, integrandolo en un flujo ComfyUI sin dependencia de servicios en la nube.
- Exploracion artistica y educacion: la coleccion de LoRAs con palabras de activacion documentadas facilita demostrar en talleres como el ajuste fino de bajo rango modifica el estilo de salida de un modelo de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 164,3 GB e incluye todas las variantes; el peso individual de cada archivo no se detalla. Como referencia orientativa, un text encoder Qwen3-VL 4B en bf16 ronda los 8 GB y en fp8_scaled aproximadamente la mitad, mientras que el VAE de Qwen Image suele ser de decenas o pocos cientos de megabytes.
- GPU recomendadas: no disponible en la informacion. La presencia de cuantizaciones nvfp4 y mxfp8 sugiere soporte para GPUs de generacion reciente con esos formatos; las variantes fp8 e int8 amplian la compatibilidad a tarjetas con menos memoria.
- Cabe en GPU de consumo: no confirmado. La existencia de formatos int8 y nvfp4 apunta a que el modelo esta pensado para ejecutarse en GPUs de consumo, pero no se especifica el minimo de VRAM.
- Opciones de despliegue: ComfyUI (soporte nativo mediante archivos single-file y plantillas oficiales). No se documentan otros runners como vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- Repositorio de reempaquetado: los pesos originales provienen de `krea/Krea-2-Raw` y `krea/Krea-2-Turbo`; conviene verificar la model card original para detalles de arquitectura y entrenamiento.
- Licencia `krea-2-community-license`: es una licencia de tipo "other" con nombre propio; es imprescindible leer el PDF enlazado antes de cualquier uso comercial, ya que puede imponer restricciones de atribucion, uso o redistribucion.
- No se documentan sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir contenido incoherente, anatomia incorrecta o texto ilegible en las imagenes; no hay datos publicados sobre su tasa de fallo.
- Idiomas soportados no especificados: aunque el text encoder Qwen3-VL es multilingue, no se confirma el rendimiento del condicionamiento en castellano ni en otros idiomas distintos del ingles.
- El tamano del repositorio (164,3 GB) exige espacio de almacenamiento considerable; descargar solo la variante y cuantizacion necesarias.
- Las palabras de activacion de los LoRAs estan en ingles y deben usarse literalmente para que el ajuste se aplique.
- No se dispone de informacion sobre resoluciones de salida soportadas, numero de pasos recomendado para cada variante ni limites de longitud de prompt.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lk3-5opb48xb/Krea-2
- Modelo original Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo original Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Licencia: https://huggingface.co/krea/Krea-2-Turbo/blob/main/LICENSE.pdf
- LoRA darkbrush: https://huggingface.co/krea/Krea-2-LoRA-darkbrush
- LoRA dotmatrix: https://huggingface.co/krea/Krea-2-LoRA-dotmatrix
- LoRA kidsdrawing: https://huggingface.co/krea/Krea-2-LoRA-kidsdrawing
- LoRA neondrip: https://huggingface.co/krea/Krea-2-LoRA-neondrip
- LoRA rainywindow: https://huggingface.co/krea/Krea-2-LoRA-rainywindow
- LoRA retroanime: https://huggingface.co/krea/Krea-2-LoRA-retroanime
- LoRA softwatercolor: https://huggingface.co/krea/Krea-2-LoRA-softwatercolor
- LoRA sunsetblur: https://huggingface.co/krea/Krea-2-LoRA-sunsetblur
- LoRA vintagetarot: https://huggingface.co/krea/Krea-2-LoRA-vintagetarot
- LoRA style reference (ostris): https://huggingface.co/ostris/krea2_turbo_style_reference
- Workflow texto a imagen: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_krea2_turbo_t2i.json
- Workflow referencia de estilo: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_krea2_turbo_int8_image_style_reference.json
- Workflow texto a imagen int8: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_krea2_turbo_t2i_int8.json
