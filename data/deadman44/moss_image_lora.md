# deadman44/MOSS_Image_LoRA

## Resumen

MOSS_Image_LoRA es una colección de adaptadores LoRA publicados por el usuario deadman44 sobre el modelo de difusión texto-a-imagen MOSS-Image. El repositorio no contiene un modelo base completo, sino una serie de LoRAs experimentales (myjk, myjy, myjs, mylow, myjc) entrenadas para modificar el estilo de generación de rostros del modelo subyacente, alejándolo del aspecto "cara de IA" con maquillaje pulido y acercándolo a una estética de fotografía amateur. El tamaño del repositorio (2,2 GB) corresponde principalmente a los pesos de los adaptadores y a las imágenes de muestra.

El modelo base sobre el que se aplican estas LoRAs es MOSS-Image, un modelo de difusión texto-a-imagen distribuido por Comfy-Org en formato safetensors cuantizado a int8, con un text encoder basado en Qwen3.5 de 9B y un VAE derivado de Flux2. La relevancia de esta ficha es acotada: se trata de un artefacto de la comunidad, con cero descargas registradas en el momento de la consulta, orientado a un nicho muy concreto (retratos de estilo japonés contemporáneo) y sin documentación técnica formal.

La información disponible es escasa y proviene casi exclusivamente de la model card del autor, que está redactada en inglés y contiene principalmente instrucciones de uso en ComfyUI, prompts de ejemplo y enlaces de descarga. No se publican detalles sobre el dataset de entrenamiento, hiperparámetros, número de pasos o métricas de evaluación. Todo dato no presente en esa información se marca en esta ficha como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión texto-a-imagen MOSS-Image |
| Parámetros totales | no disponible (el adaptador se distribuye como safetensors; el modelo base no se incluye) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | El modelo base recomendado se distribuye en int8 (moss_image_sft_int8_convrot.safetensors); las LoRAs se distribuyen en safetensors sin cuantización indicada |
| Idiomas soportados | en (inglés) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA); el modelo base en safetensors int8 |

## Arquitectura y entrenamiento

La arquitectura del adaptador es la propia de una LoRA: matrices de bajo rango insertadas en las capas del modelo base de difusión, que en este caso es MOSS-Image. La model card describe el flujo de trabajo recomendado en ComfyUI con tres componentes: el modelo de difusión `moss_image_sft_int8_convrot.safetensors`, el text encoder `qwen3.5_9b_int8_convrot.safetensors` y el VAE `flux2-vae.safetensors`. También se recomienda una LoRA adicional de destilación (DMD) de 8 pasos, `lodestones/MOSS-Image-SFT-8-steps-dmd`, para acelerar la inferencia.

No se dispone de información sobre el dataset de entrenamiento de las LoRAs: no se indica el número de imágenes, su procedencia, si hubo filtrado, ni los hiperparámetros (rank, alpha, learning rate, pasos). La model card menciona que el objetivo es corregir el sesgo estético del modelo base hacia rostros "de IA" con maquillaje completo, y que el resultado buscado es una estética de fotografía amateur, deliberadamente borrosa o trepidante en algunos casos. No se documentan innovaciones técnicas adicionales más allá del uso de la LoRA DMD de 8 pasos para reducir el coste de muestreo.

## Capacidades

- Generación de imágenes texto-a-imagen mediante el modelo base MOSS-Image, con las LoRAs aplicadas como modificación de estilo.
- Modificación del aspecto de rostros: las LoRAs myjk, myjy, myjs, myjc y mylow están orientadas a retratos de estilo japonés (JK, jy, js, jc) con estética de fotografía amateur.
- Control de estilo fotográfico mediante prompts descriptivos: la model card incluye ejemplos con indicaciones de cámara de smartphone, grano ISO, iluminación natural difusa y colores desaturados.
- Soporte de flujos de trabajo en ComfyUI, con dos workflows JSON publicados (uno estándar y otro para la variante kijai).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking, al tratarse de un modelo de generación de imágenes.
- Capacidad multilingüe: solo inglés según la model card; no hay evidencia de soporte de prompts en otros idiomas.

## Casos de uso

- Retratos de estilo japonés para proyectos creativos: aplicar la LoRA myjk sobre MOSS-Image con prompts que describan vestuario, iluminación y encuadre permite obtener imágenes con estética de fotografía amateur japonesa, útil para ilustración editorial o contenido de ficción.
- Generación de imágenes de referencia para diseño de personajes: la combinación de la LoRA con prompts detallados de vestuario (kimono, uniforme escolar) y localizaciones (tatami, dormitorio) sirve para explorar variaciones de un personaje antes de producirlo con otros medios.
- Pruebas de estilismo fotográfico: los prompts de ejemplo incluyen especificaciones de cámara, grano y balance de color, lo que permite usar el modelo para simular distintas condiciones de captura sin salir de ComfyUI.
- Integración en pipelines de ComfyUI: los workflows JSON publicados permiten incorporar la LoRA a un grafo existente y automatizar la generación por lotes desde scripts o desde la API de ComfyUI.
- Investigación sobre sesgos estéticos en modelos de difusión: comparar las salidas con y sin la LoRA permite estudiar cómo un adaptador de bajo rango desplaza la distribución de rostros generados hacia una estética menos "pulida".
- Prototipado rápido de conceptos visuales: gracias a la LoRA DMD de 8 pasos recomendada, se pueden generar borradores con pocos pasos de muestreo antes de invertir en una generación de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio de la LoRA ocupa 2,2 GB, pero el coste real de inferencia lo determina el modelo base MOSS-Image, no el adaptador.
- El modelo base recomendado se distribuye en int8 (`moss_image_sft_int8_convrot.safetensors`) junto con un text encoder Qwen3.5 de 9B en int8; no se especifica la VRAM total necesaria.
- No se indican GPU recomendadas ni cifras de VRAM en la model card; no disponible.
- No se confirma que el conjunto quepa en GPU de consumo; el tamaño del text encoder de 9B en int8 sugiere requisitos superiores a los de modelos de difusión ligeros, pero no hay dato oficial.
- Opciones de despliegue documentadas: ComfyUI, con los workflows `Moss-Image_T2I.json` y `Moss-Image_T2I_kijai.json` (este último marcado como recomendado).
- No se publican cifras de latencia ni throughput; la única referencia de rendimiento es la recomendación de usar la LoRA DMD de 8 pasos para reducir el número de pasos de muestreo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base MOSS-Image que permitan una comparación rigurosa con otras familias de difusión texto-a-imagen. Como referencia cualitativa, el ecosistema de LoRAs sobre modelos de difusión (por ejemplo, adaptadores sobre Flux o SDXL) comparte el mismo enfoque de bajo rango, pero no se dispone de métricas para contrastar.

## Limitaciones y advertencias

- Documentación mínima: la model card no incluye dataset, hiperparámetros ni evaluación; la reproducibilidad del entrenamiento no está garantizada.
- Estado experimental: la propia model card marca la LoRA myjk como "still in the experimental stage".
- Sesgo estético deliberado: las LoRAs fuerzan un estilo concreto de rostro y fotografía; no son adaptadores neutros y pueden degradar la diversidad de salidas del modelo base.
- Contenido sensible: los prompts de ejemplo incluyen referencias a personas de 16-18 años y descripciones de vestuario y posturas; el uso en producción debe revisarse contra las políticas de contenido aplicables y la legislación sobre imágenes de menores.
- Idioma: solo se documenta inglés; los prompts en castellano no están soportados oficialmente.
- Licencia: Apache 2.0 permite uso comercial del adaptador, pero el modelo base MOSS-Image y el text encoder Qwen3.5 tienen sus propias licencias, que deben verificarse por separado antes de un despliegue comercial.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar anatomías incorrectas, texto ilegible o incoherencias en escenas complejas; la estética "borrosa" buscada puede agravar estos defectos.
- Sin métricas de calidad: no hay FID, CLIP score ni evaluaciones humanas publicadas, por lo que no se puede cuantificar la mejora frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/deadman44/MOSS_Image_LoRA
- Descarga LoRA myjk beta01: https://huggingface.co/deadman44/MOSS_Image_LoRA/resolve/main/lora_MOSS_myjk_beta01.safetensors
- Workflow ComfyUI estándar: https://huggingface.co/deadman44/MOSS_Image_LoRA/raw/main/workflows/Moss-Image_T2I.json
- Workflow ComfyUI kijai (recomendado): https://huggingface.co/deadman44/MOSS_Image_LoRA/raw/main/workflows/Moss-Image_T2I_kijai.json
- Modelo base MOSS-Image (Comfy-Org): https://huggingface.co/Comfy-Org/MOSS-Image/tree/main/diffusion_models
- Text encoder Qwen3.5 9B int8: https://huggingface.co/Comfy-Org/MOSS-Image/tree/main/text_encoders
- VAE Flux2: https://huggingface.co/Comfy-Org/MOSS-Image/tree/main/vae
- LoRA DMD de 8 pasos: https://huggingface.co/lodestones/MOSS-Image-SFT-8-steps-dmd
