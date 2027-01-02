# hanzoai/zen-image-ssd

## Resumen

Zen Image SSD (repositorio `hanzoai/zen-image-ssd`) es un modelo de generación de texto a imagen de la clase SDXL, destilado para inferencia más rápida. Lo publica Hanzo AI (San Francisco) dentro de su línea Zen LM, en colaboración con Zoo Labs Foundation, y es un reempaquetado "Hanzo Edition" del modelo canónico `zenlm/zen-image-ssd`, a su vez derivado mediante fine-tuning de `segmind/SSD-1B`.

Se distribuye con la librería `diffusers` y el pipeline `StableDiffusionXLPipeline`, con dos codificadores de texto CLIP. El repositorio registra 1.331.334.404 parámetros totales y un tamaño de 17,9 GB, con pesos en safetensors. La licencia es Apache 2.0.

Su relevancia práctica es la de un generador SDXL de coste reducido: parte de una destilación de SDXL orientada a velocidad, con soporte en inglés y compatible con endpoints y despliegue vía `diffusers`. No se ha entrenado ningún peso desde cero: todas las atribuciones corresponden a Segmind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión tipo SDXL destilado (dual CLIP text encoder), pipeline `StableDiffusionXLPipeline` |
| Parametros totales | 1.331.334.404 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo de difusión; prompt de texto) |
| Tipos de cuantizacion | no disponible (la model card solo muestra carga en `torch.float16`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `diffusers`); tamaño del repo 17,9 GB |

| Parametro | Valor |
|---|---|
| Modelo base | `segmind/SSD-1B` (vía `zenlm/zen-image-ssd`) |
| Relación con el base | fine-tune |
| Pipeline tag | text-to-image |
| Compatibilidad con endpoints | sí (`endpoints_compatible`) |
| Región | us |

## Arquitectura y entrenamiento

Zen Image SSD es un modelo de difusión de la familia SDXL, en concreto una destilación de SDXL denominada SSD-1B, desarrollada por Segmind. Emplea dos codificadores de texto CLIP, como corresponde al pipeline `StableDiffusionXLPipeline`, y se carga mediante `diffusers` en precisión `float16`. El recuento de parámetros totales en el Hub es de 1.331.334.404.

No hubo entrenamiento desde cero por parte de Zen LM ni de Hanzo AI: la model card indica explícitamente que el repositorio reempaqueta SSD-1B y que todos los derechos y atribuciones del modelo subyacente pertenecen a los autores originales (Segmind), bajo Apache 2.0. No se documentan en la información disponible detalles sobre número de tokens de imagen, composición del dataset, pasos de destilación, ni si hubo RLHF/DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia destilación que da nombre al modelo.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) mediante difusión.
- Inferencia acelerada por destilación: el modelo está orientado a "fast" en la propia model card.
- Compatible con `StableDiffusionXLPipeline` de `diffusers`, incluida carga en `torch.float16` sobre CUDA.
- Compatibilidad declarada con endpoints (`endpoints_compatible`), apto para despliegue como servicio.
- Soportado únicamente en inglés (`en`) según los metadatos.
- No se documentan capacidades de edición de imagen, inpainting, upscaling, tool calling, agentes ni modo de razonamiento.
- No se documentan capacidades multimodales de entrada (imagen a imagen, audio o vídeo).

## Casos de uso

- Generación de ilustraciones y fondos para webs y aplicaciones: carga del pipeline en `float16` y generación de imágenes a partir de prompts en inglés, con coste de inferencia menor que un SDXL completo gracias a la destilación.
- Prototipado rápido de maquetas visuales: creación de conceptos de packaging, portadas o banners en iteraciones cortas antes de una producción final con otro modelo o con retoque humano.
- Generación de activos para campañas de marketing: producción en lote de variantes visuales de un mismo prompt para test A/B, aprovechando la velocidad del modelo destilado.
- Pipeline de contenido para aplicaciones internas: integración con la API de Hanzo (`api.hanzo.ai`) o despliegue mediante `diffusers` en un servicio propio para generar imágenes de forma programática.
- Generación sintética de imágenes de relleno para demos y entornos de desarrollo, reduciendo dependencias de bancos de imágenes con licencias restringidas.
- Creación de iconografía y elementos visuales de bajo detalle estético (ilustraciones planas, escenas genéricas), donde el nivel de fidelidad de un SDXL destilado es suficiente y se prioriza el throughput.
- Evaluación comparativa de modelos de difusión: como línea base de un SDXL de ~1,3 mil millones de parámetros con licencia permisiva para benchmarking interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del Hugging Face y la model card no incluyen métricas de calidad de imagen (FID, CLIP score, aesthetic score) ni comparativas frente a SDXL, SD 1.5 u otros modelos destilados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el `float16` del pipeline `StableDiffusionXLPipeline` con ~1,33 mil millones de parámetros implica una huella del orden de varios gigabytes, aunque la model card no da cifras exactas.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo de carga usa `to("cuda")` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; no se indica si cabe en tarjetas de gama media o alta de consumo.
- Opciones de despliegue documentadas: `diffusers` (`StableDiffusionXLPipeline`), con soporte declarado de endpoints (`endpoints_compatible`) y servicios de Hanzo (`api.hanzo.ai`, `hanzo-engine`).
- Frameworks alternativos (vLLM, llama.cpp, Ollama, TGI): no aplican o no están documentados para un modelo de difusión.
- Latencia y throughput: no disponibles; la model card solo indica que está destilado "para inferencia más rápida", sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen Image SSD (`hanzoai/zen-image-ssd`) | 1.331.334.404 | difusión SDXL, prompt en inglés | Apache 2.0 | Hub, `diffusers` | Reempaquetado de SSD-1B |
| SSD-1B (`segmind/SSD-1B`) | no disponible en la ficha | difusión SDXL destilada | Apache 2.0 | Hub, `diffusers` | Modelo original del que deriva |
| Zen Image (`zenlm/zen-image`) | no disponible | text-to-image | no disponible | Hub | Referenciado en la model card |
| Zen Image Fast (`zenlm/zen-image-fast`) | no disponible | text-to-image | no disponible | Hub | Referenciado en la model card |

No se dispone de datos de benchmarks ni de specs detalladas de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; un modelo de difusión entrenado con datos web puede reproducir sesgos de género, etnia y estereotipos visuales.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de generar imágenes incoherentes o con anatomía o texto defectuosos, típico de SDXL destilados.
- Limitaciones de idioma: soporte declarado únicamente en inglés (`en`); los prompts en castellano pueden degradar la calidad.
- Sin métricas de calidad publicadas: no hay FID, CLIP score ni comparativas, por lo que el rendimiento real frente a SDXL no está verificado.
- Licencia comercial: Apache 2.0 permite uso comercial, pero con obligación de atribución a Segmind (SSD-1B) y cumplimiento del NOTICE incluido en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de soporte activo.
- El modelo es un reempaquetado, no un entrenamiento nuevo: las mejoras o correcciones respecto a SSD-1B no están documentadas.
- No se especifican requisitos de VRAM ni guías de despliegue en producción más allá del ejemplo básico.
- Los enlaces de la model card apuntan a sitios de terceros (Hanzo AI, Zen LM, Zoo Labs) cuyo contenido no está verificado en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen-image-ssd
- Modelo base del repositorio: https://huggingface.co/zenlm/zen-image-ssd
- Modelo original SSD-1B: https://huggingface.co/segmind/SSD-1B
- Zen Image: https://huggingface.co/zenlm/zen-image
- Zen Image Fast: https://huggingface.co/zenlm/zen-image-fast
- Colección Zen Image: https://huggingface.co/collections/zenlm/zen-3-image-text-to-image
- Zen LM: https://zenlm.io
- Documentación: https://docs.zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
