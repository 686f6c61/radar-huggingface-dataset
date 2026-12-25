# juvlet/eye-1.1

## Resumen

Eye 1.1v (portrait) es un LoRA de retrato fotorrealista para Stable Diffusion 1.5, publicado por el usuario juvlet en Hugging Face. No es un modelo de lenguaje ni un modelo de difusion completo, sino un adaptador de bajo rango (rank 16) que se carga sobre los pesos de stable-diffusion-v1-5 para sesgar la generacion hacia retratos de personas con encuadre y aspecto fotografico.

El LoRA se entrena con 1.000 retratos de 2048 px procedentes del dataset Nanopocket-ai/FFHQ-2048, filtrados y recortados a 512 px, con leyendas generadas por BLIP de 5 a 15 palabras prefijadas con la palabra de activacion `stockpix photo`. La escala recomendada de aplicacion es 0.5 y el metodo de entrenamiento fue LoRA con learning rate 1e-4 y batch 8 sobre 2x T4 en DDP.

Su relevancia es acotada: se trata de un adaptador experimental, con 0 descargas y 0 likes en el momento de la consulta, repo de 0.0 GB (los pesos no parecen estar subidos) y una model card con marcadores de plantilla sin rellenar (recuentos de imagenes conservadas, numero de partes entrenadas, paso final y validation loss). Ademas, la licencia restringe el uso a ambito no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre Stable Diffusion 1.5 (UNet de difusion latente) |
| Parametros totales | no disponible (adaptador LoRA; no se indica el numero de parametros entrenados) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de prompt limitada por el text encoder de SD 1.5, 77 tokens) |
| Tipos de cuantizacion | no disponible (los LoRA se aplican en fp16/fp32 sobre el modelo base; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | no comercial: CC BY-NC-SA 4.0 derivada de los datos de entrenamiento, mas las restricciones CreativeML OpenRAIL-M del modelo base |
| Formato de pesos | no disponible (repo de 0.0 GB; se espera formato de pesos LoRA compatible con diffusers, sin confirmar) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 insertado en el UNet de Stable Diffusion 1.5. El entrenamiento uso el dataset Nanopocket-ai/FFHQ-2048, con 1.000 retratos a 2048 px que, tras filtrado, se recortaron a 512 px. El filtrado elimino imagenes de menos de 512 px y las borrosas, ademas de las marcadas por CLIP con marcas de agua, texto, multitudes, dibujos animados o caras distorsionadas. El numero exacto de imagenes conservadas figura como marcador sin rellenar (`[KEPT_COUNT]`) en la model card.

Las leyendas se generaron con BLIP, con una longitud de 5 a 15 palabras y el prefijo de activacion `stockpix photo`. El entrenamiento se hizo con learning rate 1e-4 y batch 8 distribuido en 2x T4 mediante DDP. La model card indica que se entrenaron varias partes a 30 minutos cada una y deja sin rellenar el numero de partes (`[N]`), el paso final (`[STEP]`) y la perdida de validacion (`[VAL_LOSS]`). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un adaptador de difusion.

## Capacidades

- Generacion de imagenes fotorrealistas de retrato en el espacio 512 px caracteristico de Stable Diffusion 1.5.
- Control de estilo y encuadre mediante la palabra de activacion `stockpix photo` y la escala del LoRA (0.5 recomendada).
- Aplicacion sobre checkpoints derivados de Stable Diffusion 1.5 que carguen LoRA con la API de diffusers.
- Enrutamiento a retratos de una sola persona si se usa el prompt negativo sugerido (`deformed, distorted, blurry, watermark, text, logo, multiple people`).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: no es un modelo conversacional.
- No dispone de capacidades multilingues documentadas ni de modos especiales (vision de entrada, audio, modo thinking).
- Generacion de imagenes fuera del dominio de retrato: no es su objetivo y no hay evidencia de que lo haga bien.

## Casos de uso

- Generacion de avatares de prueba para entornos de desarrollo: aplicar el LoRA con escala 0.5 sobre SD 1.5 permite obtener retratos 512x512 de aspecto natural para maquetas de interfaz, siempre que el uso sea interno y no comercial.
- Prototipado de storyboards para proyectos personales: el sesgo hacia encuadres de retrato y luz natural reduce iteraciones frente a usar SD 1.5 sin adaptador.
- Investigacion sobre adaptadores LoRA: el repo sirve como referencia de un pipeline completo (filtrado con CLIP, leyendas con BLIP, entrenamiento con DDP en 2x T4 y hparam concretos: rank 16, lr 1e-4, batch 8).
- Experimentos de composicion de LoRA: cargar este adaptador junto con otros LoRA de estilo sobre el mismo checkpoint base para estudiar interferencias entre factores de escala.
- Evaluacion de sesgos en generacion de rostros: el dataset de origen (FFHQ) permite analizar la distribucion demografica de las salidas y compararla con el modelo base sin adaptador.
- Docencia sobre difusion latente: usar el ejemplo de codigo de la model card (load_lora_weights, cross_attention_kwargs con scale 0.5 y negative_prompt) como caso practico de aplicacion de adaptadores en diffusers.
- Banco de pruebas de filtros de contenido: generar retratos y validar clasificadores de marcas de agua, texto o deformidades, que fueron precisamente los criterios de filtrado aplicados al dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; un LoRA sobre Stable Diffusion 1.5 se ejecuta junto al modelo base (alrededor de 4 GB en fp16 para SD 1.5, sin datos proporcionados por el autor).
- GPU recomendadas: no indicadas por el autor. El entrenamiento se realizo en 2x T4 en DDP, lo que da una referencia de que el coste de entrenamiento cabe en tarjetas de 16 GB.
- Cabe en GPU de consumo: no confirmado en la informacion disponible, pero SD 1.5 con LoRA es compatible con tarjetas de 8 GB en fp16 segun el ecosistema habitual de diffusers.
- Opciones de despliegue: la model card solo muestra carga con la API de diffusers (`pipe.load_lora_weights`) sobre un pipeline de Stable Diffusion 1.5. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eye 1.1 (juvlet/eye-1.1) | LoRA rank 16 de retrato | stable-diffusion-v1-5 | 1.000 retratos de FFHQ-2048 filtrados | No comercial (CC BY-NC-SA 4.0 + OpenRAIL-M) | Repo en Hugging Face con 0.0 GB y 0 descargas |
| Stable Diffusion 1.5 original | Modelo de difusion completo | no aplica | no disponible en la informacion | CreativeML OpenRAIL-M | https://huggingface.co/CompVis/stable-diffusion-v1-5 |
| Otros LoRA de retrato para SD 1.5 | LoRA | stable-diffusion-v1-5 | no disponible | variable | no disponible en la informacion |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: los datos de entrenamiento son CC BY-NC-SA 4.0, por lo que se exige atribucion, compartir modificaciones bajo la misma licencia y no usar el adaptador con fines comerciales.
- Se heredan las restricciones de CreativeML OpenRAIL-M del modelo base, que deben propagarse a cualquier uso derivado.
- El conjunto de entrenamiento es pequeno (1.000 imagenes), por lo que el adaptador puede repetir poses e iluminaciones frecuentes.
- Las imagenes originales se remasterizaron con una herramienta de mejora de rostros: algunas salidas pueden verse mas suavizadas que una fotografia real.
- El LoRA se entreno con imagenes de personas reales: no debe usarse para identificar ni suplantar a nadie, y conviene revisar las salidas antes de compartirlas.
- Rostros y manos pueden aparecer distorsionados en algunas generaciones.
- Hereda las limitaciones de Stable Diffusion 1.5: texto poco fiable en las imagenes y sesgos de los datos de preentrenamiento del modelo base.
- Marcadores sin rellenar en la model card (imagenes conservadas tras filtrado, numero de partes entrenadas, paso final, loss de validacion) y presencia de texto de plantilla en las secciones de fortalezas y debilidades, lo que reduce la fiabilidad de la documentacion.
- El repositorio muestra un tamano de 0.0 GB y 0 descargas: los pesos del LoRA no parecen estar disponibles, solo la model card.
- El ejemplo de codigo carga `juvlet/Eye-SD15-Clean-Model`, un identificador distinto del repo actual (`juvlet/eye-1.1`), lo que puede provocar errores de carga.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento con prompts en castellano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/juvlet/eye-1.1
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanopocket-ai/FFHQ-2048
- Licencia del modelo base (CreativeML OpenRAIL-M): https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Modelo base referenciado: stable-diffusion-v1-5
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
