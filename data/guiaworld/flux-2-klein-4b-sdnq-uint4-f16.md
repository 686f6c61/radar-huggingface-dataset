# GuiAworld/FLUX.2-klein-4B-SDNQ-uint4-f16

## Resumen

FLUX.2 [klein] 4B es un modelo de difusion de tipo rectified flow transformer desarrollado por Black Forest Labs, disenado para generar imagenes a partir de texto y para edicion de imagenes con multiples referencias. Con aproximadamente 4.000 millones de parametros (2.969.796.096 pesos en los metadatos del Hub), unifica generacion y edicion en una unica arquitectura compacta y destaca por su velocidad: la familia [klein] es la mas rapida de FLUX.2, con inferencia de extremo a extremo en menos de un segundo en configuraciones optimizadas.

El checkpoint aqui documentado, `GuiAworld/FLUX.2-klein-4B-SDNQ-uint4-f16`, es una cuantizacion de 4 bits (uint4 con escala f16) del modelo base, publicada por el usuario GuiAworld en formato safetensors de archivo unico para `diffusers`. La cuantizacion reduce el tamano del repositorio a 6,4 GB, lo que facilita su despliegue en GPU de consumo. Es relevante ahora porque combina pesos abiertos bajo licencia Apache 2.0 con requisitos de VRAM moderados (~13 GB para el modelo base), lo que permite desarrollo local, despliegue en el borde y uso comercial sin restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rectified flow transformer (modelo de difusion) |
| Parametros totales | 2.969.796.096 (~4B, segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | SDNQ uint4 con escala f16 (este checkpoint); el modelo base se distribuye en bfloat16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo unico, diffusion-single-file) |

## Arquitectura y entrenamiento

FLUX.2 [klein] 4B es un rectified flow transformer de aproximadamente 4.000 millones de parametros que unifica generacion texto-a-imagen y edicion imagen-a-imagen con multiples referencias en un mismo modelo. La model card indica que la familia [klein] esta destilada para permitir generacion en menos de un segundo, con valores de `num_inference_steps` tan bajos como 4 y `guidance_scale` de 1.0 en el ejemplo de uso con `Flux2KleinPipeline`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta que Black Forest Labs aplico mitigaciones previas al entrenamiento (filtrado de contenido NSFW y CSAM, con colaboracion del IWF) y posteriores al entrenamiento (fine-tuning dirigido contra ataques texto-a-imagen e imagen-a-imagen). El checkpoint de GuiAworld aplica cuantizacion SDNQ a 4 bits (uint4) sobre el modelo base, manteniendo escalas en f16.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con prompts en ingles.
- Edicion de imagenes (image-to-image) y edicion con multiples imagenes de referencia.
- Generacion rapida: la model card cita inferencia de extremo a extremo en menos de un segundo en configuraciones optimizadas, con tan solo 4 pasos de muestreo en el ejemplo oficial.
- Renderizado de texto dentro de la imagen, aunque la propia model card advierte de que puede ser inexacto o sufrir distorsiones.
- Integracion con `diffusers` mediante `Flux2KleinPipeline`, con ComfyUI y con la API de BFL.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de generacion de imagen, no un modelo de lenguaje.

## Casos de uso

- Generacion de imagenes para prototipado de producto: con 4 pasos de inferencia y ~13 GB de VRAM, el modelo permite iterar disenos en local sobre una RTX 3090 o 4070 sin depender de servicios en la nube.
- Edicion de imagenes con multiples referencias: el soporte multi-referencia permite mantener la coherencia de un personaje o producto a partir de varias imagenes de entrada, util en flujos de diseno grafico y marketing.
- Herramientas creativas interactivas: la latencia sub-segundo lo hace adecuado para interfaces donde el usuario ajusta el prompt y ve el resultado casi en tiempo real.
- Despliegue en el borde: al caber en GPU de consumo y estar bajo Apache 2.0, puede embeberse en aplicaciones de escritorio o equipos locales con requisitos de privacidad.
- Pipelines de aumento de datos sinteticos: la generacion rapida permite producir lotes de imagenes de entrenamiento para otros modelos de vision.
- Integracion en ComfyUI para flujos de trabajo artisticos: la disponibilidad en ComfyUI y Diffusers facilita su inclusion en grafos de nodos existentes.
- Uso comercial sin restricciones de licencia: Apache 2.0 permite redistribucion y modificacion, siempre que se respeten las prohibiciones de uso recogidas en la model card (contenido ilegal, CSAM, NCII, desinformacion, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~13 GB para el modelo base en bfloat16, segun la model card. Este checkpoint cuantizado a uint4 ocupa 6,4 GB en disco, por lo que la VRAM necesaria en inferencia sera previsiblemente menor, aunque no se proporciona una cifra concreta.
- GPU recomendadas: NVIDIA RTX 3090 y RTX 4070 o superiores, segun la model card.
- Cabe en GPU de consumo: si, en RTX 3090/4070 y superiores.
- Opciones de despliegue: `diffusers` (`Flux2KleinPipeline`), ComfyUI y la API de BFL. El ejemplo oficial usa `enable_model_cpu_offload()` para reducir el uso de VRAM.
- Latencia y throughput: la model card afirma inferencia de extremo a extremo en menos de un segundo en configuraciones optimizadas; no se detallan cifras de throughput ni el hardware exacto de esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| FLUX.2 [klein] 4B (este checkpoint, uint4) | ~4B (2,97B en metadatos) | No disponible; ejemplo a 1024x1024 | Apache 2.0 | Hugging Face, ComfyUI, Diffusers, API BFL |
| FLUX.2 [klein] 4B (base, bfloat16) | ~4B | No disponible; ejemplo a 1024x1024 | Apache 2.0 | Hugging Face (`black-forest-labs/FLUX.2-klein-4B`), ComfyUI, Diffusers, API BFL |
| Otros modelos de la familia FLUX.2 | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de otros modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo no esta disenado para proporcionar informacion factual.
- El texto renderizado en las imagenes puede ser inexacto o sufrir distorsiones.
- Como modelo estadistico, puede reproducir o amplificar sesgos presentes en los datos de entrenamiento.
- Puede no seguir fielmente el prompt; el seguimiento depende en gran medida del estilo de redaccion del prompt.
- Solo soporta ingles como idioma.
- La licencia Apache 2.0 permite uso comercial, pero la model card enumera usos fuera de alcance: contenido ilegal, explotacion de menores, desinformacion, informacion personal identificable danina, acoso, imagenes intimas no consentidas y decisiones automatizadas de alto riesgo.
- Este checkpoint concreto es una cuantizacion de terceros (GuiAworld) a uint4; no se documentan evaluaciones de calidad frente al modelo base en bfloat16, por lo que puede haber degradacion no cuantificada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/GuiAworld/FLUX.2-klein-4B-SDNQ-uint4-f16
- Modelo base en Hugging Face: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Blog de Black Forest Labs: https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence
- Repositorio GitHub de FLUX.2: https://github.com/black-forest-labs/flux2
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Diffusers: https://github.com/huggingface/diffusers
- API de BFL: https://bfl.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Internet Watch Foundation (mencionada en la model card): https://www.iwf.org.uk/
