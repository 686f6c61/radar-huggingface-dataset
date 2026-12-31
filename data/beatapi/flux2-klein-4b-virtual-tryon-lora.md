# beatapi/flux2-klein-4b-virtual-tryon-lora

## Resumen

`flux2-klein-4b-virtual-tryon-lora` es un adaptador LoRA de bajo rango (rango 32, 88,15 MB en BF16 Abierto) desarrollado por BeatAPI sobre el modelo base `black-forest-labs/FLUX.2-klein-4B`, un modelo de difusion de 4.000 millones de parametros especializado en edicion de imagen. El LoRA resuelve una tarea concreta: el virtual try-on de catalogo, es decir, vestir a un sujeto de cuerpo completo con prendas objetivo (superior e inferior) preservando identidad, pose, iluminacion de estudio y fondo.

El repositorio incluye los pesos `tryon-klein-4b.safetensors` verificados con SHA-256 y un flujo de trabajo de ComfyUI (`workflow_comfyui.json`) que conecta el nodo `LoraLoaderModelOnly` al subgrafo oficial de edicion de FLUX.2 Klein 4B con orden estricto de tres referencias (persona, prenda superior, prenda inferior). Es relevante ahora porque empaqueta un pipeline listo para produccion de catalogos de moda con 4 pasos de inferencia en la variante destilada, lo que permite volumen alto sin reentrenar.

El activo se publica con licencia Apache-2.0 y tamano de repositorio de 0,1 GB, con 0 descargas y 0 likes en el momento de la consulta. La model card indica que los pesos originales del paso 2000 proceden de `xocialize/tryon-FLUX.2-klein-4B-lora` y han sido reempaquetados por BeatAPI con verificacion SHA-256 y flujo de trabajo de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion FLUX.2 Klein 4B, pipeline image-to-image |
| Parametros totales | No disponible para el adaptador; el modelo base FLUX.2-klein-4B tiene 4B de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | Pesos publicados en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (el prompt de texto del flujo de trabajo esta en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`tryon-klein-4b.safetensors`, 88,15 MB, 160 tensores, rango 32, BF16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con 160 tensores y 88,15 MB en BF16 sobre el modelo base FLUX.2 Klein 4B de Black Forest Labs, un modelo de difusion de 4.000 millones de parametros orientado a edicion de imagen con multiples referencias. El LoRA se aplica mediante un nodo `LoraLoaderModelOnly` dentro del subgrafo oficial de edicion de FLUX.2 Klein 4B en ComfyUI, por lo que no sustituye al modelo base sino que modula su comportamiento para la tarea de virtual try-on.

La model card no detalla el dataset de entrenamiento, el numero de pasos ni si se emplearon tecnicas de RLHF/DPO, dado que se trata de un modelo de difusion. Si documenta que los pesos originales corresponden al paso 2000 de `xocialize/tryon-FLUX.2-klein-4B-lora` y que BeatAPI los ha reempaquetado con verificacion SHA-256. El activador es la etiqueta `TRYON`, que debe ir al inicio del prompt. Las recomendaciones de inferencia son: fuerza de LoRA 0,9-1,0 (1,0 da costuras y caida de tejido mas nitidas) y orden estricto de entradas 1) persona sin prenda de referencia, 2) prenda superior, 3) prenda inferior; para vestidos de una pieza se pasa la misma imagen en los slots superior e inferior.

## Capacidades

- Edicion de imagen image-to-image para virtual try-on de cuerpo completo, sustituyendo la prenda del sujeto por las prendas de referencia.
- Preservacion de identidad del sujeto, pose, iluminacion de estudio y fondo en el resultado.
- Soporte de edicion con multiples referencias (persona, prenda superior y prenda inferior) con un orden de entrada estricto.
- Activacion mediante la etiqueta `TRYON` como prefijo del prompt.
- Inferencia en 4 pasos con guidance 1,0 en la variante destilada de 4B, o 28 pasos con guidance 3,5 en la variante base de 4B.
- Compatibilidad con ComfyUI mediante el flujo de trabajo incluido y con la libreria `diffusers`.
- Sin documentacion de soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues del prompt, al ser un modelo de generacion de imagen.

## Casos de uso

- Catalogos de moda de alto volumen: el LoRA permite generar imagenes de catalogo con 4 pasos en la variante destilada y fuerza de LoRA 1,0, lo que reduce el coste por imagen y hace viable procesar miles de referencias de SKU sin reentrenar.
- Pruebas virtuales en tienda en linea: el comprador sube una foto de cuerpo completo y las referencias de prenda superior e inferior; el modelo devuelve una imagen con la prenda puesta manteniendo la identidad y la iluminacion del original.
- Lookbooks y campanas con un mismo modelo: al preservar la identidad del sujeto, permite vestir a un modelo de marca con distintas combinaciones de prendas y mantener coherencia visual entre paginas.
- Composicion de prendas de una pieza: para vestidos, se pasa la misma referencia en los slots superior e inferior, tal y como indica la model card, lo que simplifica la gestion de SKU de una sola pieza.
- Integracion en pipelines de ComfyUI: el flujo `workflow_comfyui.json` incluido integra el nodo `LoraLoaderModelOnly` en el subgrafo de edicion de FLUX.2 Klein 4B, por lo que los equipos de produccion pueden incorporarlo a flujos ya existentes sin escribir grafos nuevos.
- Edicion de fotos de producto con prenda superpuesta: el LoRA permite sustituir la ropa de una foto existente por una referencia de producto conservando la pose y el fondo de estudio, util para fichas de ecommerce.
- Prototipado de colecciones antes de produccion: los disenadores pueden validar visualmente como cae una prenda sobre un cuerpo real sin fabricar muestras fisicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La model card no incluye requisitos de VRAM ni GPU recomendadas; el tamano del adaptador es de 88,15 MB, pero la carga completa requiere el modelo base FLUX.2 Klein 4B.
- Al tratarse de un modelo base de 4.000 millones de parametros en difusion, se recomienda GPU con memoria suficiente para el modelo base; no hay cifras concretas en la documentacion disponible.
- No se documenta si cabe en GPU de consumo ni cuales; no disponible.
- Opciones de despliegue documentadas: ComfyUI con `workflow_comfyui.json` incluido, la libreria `diffusers` y la API en la nube de BeatAPI (FLUX 3.1 Image API y Nano Banana 3 API) para entornos sin GPU local.
- Latencia y throughput: no se documentan cifras, solo el numero de pasos recomendado (4 pasos en la variante destilada, 28 en la base) y la nota de que la configuracion rapida es adecuada para pipelines de catalogo de alto volumen.
- El tamano del repositorio es de 0,1 GB, lo que sugiere que el adaptador es ligero y que la mayor parte del coste de inferencia recae en el modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `beatapi/flux2-klein-4b-virtual-tryon-lora` | LoRA sobre FLUX.2 Klein 4B | No disponible (base 4B) | No aplica | Sin benchmarks publicados | Apache-2.0 | Hugging Face y flujo ComfyUI incluido |
| `xocialize/tryon-FLUX.2-klein-4B-lora` | LoRA original del paso 2000 | No disponible | No aplica | Sin benchmarks publicados | No disponible en la informacion | Repositorio citado como origen de los pesos |
| `black-forest-labs/FLUX.2-klein-4B` | Modelo base de difusion | 4B | No aplica | Sin datos en la informacion | No disponible en la informacion | Referenciado como modelo base |

No se dispone de datos de benchmarks ni de otros modelos comparables de virtual try-on en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al ser un modelo de imagen de moda es previsible que reproduzca sesgos de genero, talla y diversidad corporal en los resultados; no hay analisis publicado.
- Riesgo de alucinacion en detalles de la prenda: no hay garantia de que la textura, costuras o color de la prenda generada correspondan exactamente a la referencia; la model card recomienda fuerza de LoRA 1,0 para costuras y caida de tejido mas nitidas, no para fidelidad verificada.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; los prompts de ejemplo estan en ingles y la etiqueta `TRYON` es obligatoria como prefijo.
- El orden de entrada de las referencias es estricto (persona, superior, inferior); un orden incorrecto puede degradar el resultado y no es un requisito trivial de recordar en produccion.
- Requiere enmascarar o recortar la ropa original en la primera imagen; la propia model card lo indica como paso necesario.
- Restricciones de licencia para uso comercial: el adaptador se publica con Apache-2.0, pero la licencia del modelo base FLUX.2 Klein 4B no se detalla en la informacion y debe verificarse antes de uso comercial.
- Cualquier caveat importante para produccion: el repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada; se recomienda evaluar la fidelidad de prendas antes de integrarlo en un catalogo real.
- La variante de la que derivan los pesos corresponde al paso 2000 del LoRA original, sin datos de convergencia ni evaluacion cualitativa publicados en el repo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beatapi/flux2-klein-4b-virtual-tryon-lora
- Modelo base: `black-forest-labs/FLUX.2-klein-4B`
- LoRA original citado: `xocialize/tryon-FLUX.2-klein-4B-lora`
- BeatAPI FLUX 3.1 Image API: https://beatapi.io/flux-3-1-image-api
- BeatAPI Nano Banana 3 API: https://beatapi.io/nano-banana-3-api
- Panel de claves API de BeatAPI: https://beatapi.io/dashboard/apikeys
- Flujo de trabajo de ComfyUI incluido en el repositorio: `workflow_comfyui.json`
- Pesos verificados: `tryon-klein-4b.safetensors` (SHA-256 prefijo `e251c836b479...`)
