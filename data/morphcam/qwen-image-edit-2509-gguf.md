# morphcam/Qwen-Image-Edit-2509-GGUF

## Resumen

Qwen-Image-Edit-2509-GGUF es la conversion al formato GGUF del modelo Qwen-Image-Edit-2509, publicado por el usuario morphcam en Hugging Face. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un modelo de difusion para edicion de imagenes (pipeline image-to-image) que acepta instrucciones en lenguaje natural e imagenes de entrada para producir imagenes editadas. Esta version GGUF esta pensada para su uso en ComfyUI mediante el nodo personalizado ComfyUI-GGUF, lo que permite ejecutar el modelo en hardware de consumo con cuantizaciones de menor precision.

El repositorio contiene los pesos cuantizados del modelo principal (UNet) en formato GGUF, asi como el proyector multimodal (mmproj) del codificador de texto Qwen2.5-VL-7B y el VAE en safetensors. El modelo cuenta con aproximadamente 20.430 millones de parametros en el modelo principal y un tamano de repositorio de 13,1 GB. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta publicacion radica en que facilita el despliegue local del modelo de edicion de imagenes de Qwen en flujos de trabajo de ComfyUI, reduciendo los requisitos de VRAM frente a los pesos originales en BF16 y permitiendo su uso en GPUs de consumo. Al ser una conversion directa, no introduce cambios arquitectonicos, sino que se limita a la cuantizacion de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (UNet) para edicion de imagenes, con codificador de texto Qwen2.5-VL-7B y VAE Qwen-Image |
| Parametros totales | 20.430.401.088 (modelo principal, dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones Q2_K, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_S, Q4_K_M (actualizadas el 18 de octubre de 2025); el resto de niveles no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal y mmproj); safetensors (VAE) |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-Edit-2509 es un modelo de difusion para edicion de imagenes que combina un UNet con un codificador de texto multimodal Qwen2.5-VL-7B y un VAE propio de Qwen-Image. El pipeline es image-to-image: recibe una o varias imagenes de entrada junto con una instruccion textual y genera una imagen editada. El codificador de texto procesa tanto el texto como las imagenes de referencia, lo que permite ediciones guiadas por contenido visual.

Esta publicacion concreta es una conversion directa a GGUF del modelo original, sin reentrenamiento ni ajuste fino. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base, por lo que estos datos se consideran no disponibles. La innovacion principal de esta version es la cuantizacion GGUF, que reduce el peso del modelo y permite su ejecucion en ComfyUI con el nodo ComfyUI-GGUF.

## Capacidades

- Edicion de imagenes guiada por instrucciones en lenguaje natural (image-to-image).
- Procesamiento conjunto de texto e imagenes de referencia mediante el codificador Qwen2.5-VL-7B.
- Soporte de ediciones multi-imagen de entrada (segun el diseno del modelo base).
- Generacion de imagenes editadas con el VAE de Qwen-Image.
- Soporte multilingue limitado a ingles y chino.
- Integracion en flujos de ComfyUI mediante el nodo ComfyUI-GGUF.
- No se dispone de informacion sobre tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Edicion fotografica asistida por texto: el modelo permite modificar una imagen existente mediante instrucciones en lenguaje natural, lo que resulta util para retoque rapido en flujos de diseno grafico.
- Creacion de variaciones de producto: a partir de una imagen base de un producto, se pueden generar variaciones de color, fondo o estilo usando el pipeline image-to-image, adecuado para catalogos de e-commerce.
- Prototipado en ComfyUI: al estar en formato GGUF e integrarse con ComfyUI-GGUF, permite construir flujos de trabajo de edicion de imagenes en local sin depender de servicios en la nube.
- Generacion de material visual para marketing: edicion de imagenes promocionales con instrucciones textuales para adaptar campanas a distintos formatos o estilos.
- Restauracion y mejora de imagenes: el modelo puede aplicarse a tareas de edicion que impliquen correccion o transformacion de contenido visual, aunque su enfoque principal es la edicion guiada.
- Investigacion en modelos de difusion: al ser una conversion GGUF de un modelo de referencia, sirve para experimentar con cuantizaciones y comparar calidad frente a los pesos originales en entornos de investigacion.
- Despliegue en hardware de consumo: la cuantizacion permite ejecutar el modelo en GPUs con VRAM limitada dentro de ComfyUI, facilitando pruebas locales sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 13,1 GB, por lo que las cuantizaciones bajas (Q2_K, Q3_K) pueden caber en GPUs de 8-12 GB, mientras que las altas (Q4_K_M) requieren mas VRAM. Estas estimaciones son orientativas y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable en cuantizaciones bajas, pero no confirmado en la informacion disponible.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-GGUF (city96); otros entornos no disponibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Al ser una conversion cuantizada, puede haber perdida de calidad respecto a los pesos originales en BF16, especialmente en cuantizaciones bajas.
- Los idiomas soportados se limitan a ingles y chino, lo que puede afectar a instrucciones en castellano.
- No se dispone de informacion sobre sesgos del modelo base ni sobre riesgos de alucinacion en la edicion de imagenes.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar los terminos del modelo base Qwen/Qwen-Image-Edit-2509.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validacion comunitaria.
- La fecha de creacion indicada (2026-12-09) es futura respecto a la informacion de actualizacion del 18 de octubre de 2025, lo que conviene verificar.
- El uso esta orientado a ComfyUI mediante un nodo personalizado, lo que anade una dependencia externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/morphcam/Qwen-Image-Edit-2509-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2509
- Nodo ComfyUI-GGUF: https://github.com/city96/ComfyUI-GGUF
- Codificadores de texto ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/tree/main/split_files/text_encoders
- GGUF del codificador de texto: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF/tree/main
