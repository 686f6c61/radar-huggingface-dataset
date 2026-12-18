# keochansothea/FLUX.2-klein-4B

## Resumen

FLUX.2 [klein] 4B es un modelo de difusion de tipo rectified flow transformer de 4.000 millones de parametros desarrollado por Black Forest Labs (BFL), disenado para generacion de imagenes a partir de texto y edicion de imagenes con multiples referencias en una unica arquitectura compacta. Forma parte de la familia FLUX.2 [klein], presentada como la mas rapida de la compania, con inferencia de extremo a extremo en menos de un segundo en configuraciones optimizadas.

El modelo unifica generacion y edicion, y esta pensado para cargas de trabajo interactivas, despliegues en produccion y aplicaciones sensibles a la latencia. Su principal reclamo es ejecutarse en hardware de consumo: aproximadamente 13 GB de VRAM, lo que lo hace viable en GPU como la RTX 3090 o la RTX 4070.

Se distribuye con pesos abiertos bajo licencia Apache 2.0, lo que permite uso comercial. Esta disponible a traves de Diffusers (`Flux2KleinPipeline`), ComfyUI y la API de BFL. El repositorio de Hugging Face listado corresponde a una copia subida por el usuario `keochansothea` del checkpoint original de `black-forest-labs/FLUX.2-klein-4B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified flow transformer (difusion) |
| Parametros totales | 3.875.544.576 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file de difusion) |

## Arquitectura y entrenamiento

FLUX.2 [klein] 4B es un rectified flow transformer de aproximadamente 4.000 millones de parametros que unifica generacion texto-a-imagen e imagen-a-imagen con edicion multi-referencia en un solo modelo. La model card lo describe como un modelo destilado orientado a generacion sub-segundo, con un ejemplo de inferencia de 4 pasos (`num_inference_steps=4`) y `guidance_scale=1.0`, lo que indica un regimen de muestreo muy reducido tipico de destilacion.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que BFL aplico mitigaciones de pre-entrenamiento (filtrado de contenido NSFW y CSAM, con colaboracion del IWF) y de post-entrenamiento (fine-tuning dirigido contra abusos en ataques texto-a-imagen e imagen-a-imagen).

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image).
- Edicion de imagenes (image-to-image) con soporte de multiples referencias.
- Generacion y edicion unificadas en un unico modelo compacto.
- Inferencia de baja latencia: la model card afirma generacion sub-segundo en configuraciones optimizadas.
- Renderizado de texto en imagen, aunque la propia model card advierte de que puede ser inexacto o distorsionado.
- Soporte en Diffusers mediante `Flux2KleinPipeline`, en ComfyUI y via API de BFL.
- No se documentan capacidades de tool calling, agentes, vision de entrada mas alla de la edicion de imagen, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes interactiva en local: con ~13 GB de VRAM y 4 pasos de muestreo, el modelo permite iterar prompts en tiempo casi real sobre una RTX 3090/4070, adecuado para prototipado de diseno y exploracion creativa.
- Edicion de imagenes con multiples referencias: el soporte multi-reference permite combinar varias imagenes de entrada para tareas como cambio de estilo, composicion de productos o retoque guiado, integrable en herramientas de diseno.
- Despliegue en produccion con requisitos de latencia estricta: la generacion sub-segundo y la licencia Apache 2.0 lo hacen apto para servicios de generacion de imagenes bajo demanda con uso comercial.
- Integracion en pipelines de Diffusers: el modelo se carga con `Flux2KleinPipeline.from_pretrained(...)` y permite `enable_model_cpu_offload()` para reducir el consumo de VRAM en entornos con memoria limitada.
- Flujos en ComfyUI: al estar soportado en ComfyUI, encaja en pipelines nodales de generacion y edicion para artistas tecnicos y equipos de postproduccion.
- Desarrollo en el borde (edge) y entornos de consumo: su tamano compacto facilita ejecucion en estaciones de trabajo con GPU de gama alta de consumo, sin depender de infraestructura en la nube.
- Generacion de variaciones de producto o marketing: a partir de una imagen de referencia y un prompt, se pueden producir variantes controladas para catalogos y campanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13 GB segun la model card.
- GPU recomendadas por el autor: NVIDIA RTX 3090 y RTX 4070 o superiores.
- Cabe en GPU de consumo: si, en RTX 3090/4070 y modelos superiores.
- Opciones de despliegue: Diffusers (`Flux2KleinPipeline`), ComfyUI, API de BFL; el ejemplo oficial usa `torch.bfloat16` y `enable_model_cpu_offload()` para ahorrar VRAM.
- Latencia y throughput: la model card afirma inferencia de extremo a extremo en menos de un segundo en configuraciones optimizadas; no se detallan cifras de throughput ni condiciones de medicion.
- Tamano del repositorio en el Hub: 23,7 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no esta pensado ni es capaz de proporcionar informacion factual.
- El texto renderizado en las imagenes puede ser inexacto o sufrir distorsion.
- Como modelo estadistico, puede representar o amplificar sesgos presentes en los datos de entrenamiento.
- Puede fallar al generar resultados que coincidan con los prompts; el seguimiento de instrucciones depende en gran medida del estilo del prompt.
- Solo se declara soporte de idioma ingles (`en`).
- Usos fuera de alcance prohibidos por la model card: violacion de leyes, explotacion de menores, contenido enganoso o fraudulento, informacion personal identificable para causar dano, acoso, imagenes intimas no consentidas o pornografia ilegal, y toma de decisiones totalmente automatizada en aplicaciones de alto riesgo.
- La model card aclara que nada de lo anterior modifica o restringe la licencia Apache 2.0 bajo la que se publica el modelo.
- El repositorio listado es una copia de terceros (`keochansothea`) con 0 descargas y 0 likes; para uso en produccion conviene verificar el checkpoint oficial `black-forest-labs/FLUX.2-klein-4B`.

## Enlaces

- Repositorio en Hugging Face (copia de terceros): https://huggingface.co/keochansothea/FLUX.2-klein-4B
- Checkpoint oficial referenciado en la model card: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Blog de BFL: https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence
- Repositorio GitHub de FLUX.2: https://github.com/black-forest-labs/flux2
- Diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- API de BFL: https://bfl.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- IWF (colaborador en filtrado de CSAM): https://www.iwf.org.uk/
