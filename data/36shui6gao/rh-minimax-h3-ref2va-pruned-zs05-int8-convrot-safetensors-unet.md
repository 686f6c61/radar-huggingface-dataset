# 36shui6gao/rh-minimax-h3-ref2va-pruned-zs05-int8-convrot.safetensors-unet

## Resumen

`rh-minimax-h3-ref2va-pruned-zs05-int8-convrot.safetensors-unet` es un archivo de pesos UNET para generacion de video a partir de texto (text-to-video) publicado por el usuario 36shui6gao en Hugging Face, derivado del modelo MiniMax-H3 y distribuido a traves de la plataforma RunningHub. El archivo esta pensado para cargarse en ComfyUI o en los servicios de RunningHub, no como un modelo autocontenido con tokenizer y scheduler propios.

El nombre del archivo indica una variante podada (pruned), cuantizada a int8 con una tecnica etiquetada como convrot, y con un parametro zs05 que no se documenta en la model card. El repositorio ocupa 21,0 GB y contiene un unico archivo de pesos de aproximadamente 19999 MiB. La informacion publicada es muy escasa: no se detallan parametros, contexto, dataset de entrenamiento, licencia explicita ni resultados de benchmarks, por lo que la mayoria de especificaciones figuran como no disponibles.

Su relevancia es acotada: se trata de un artefacto de despliegue practico para pipelines de generacion de video en ComfyUI, util para quien ya trabaje con el ecosistema MiniMax-H3 y necesite una version cuantizada a int8 que reduzca el consumo de memoria respecto a los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNET para difusion text-to-video (derivada de MiniMax-H3); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; no se documenta la resolucion ni la duracion de video) |
| Tipos de cuantizacion | int8 (según el nombre del archivo); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a la licencia del proyecto original o upstream) |
| Formato de pesos | safetensors (archivo `minimax_h3_ref2va_pruned_zs05_int8_convrot_B.safetensors`, ~19999 MiB) |

## Arquitectura y entrenamiento

El artefacto es un UNET de difusion para text-to-video, segun la etiqueta `pipeline_tag: text-to-video` y el tipo declarado en la model card. El nombre indica que procede de MiniMax-H3, que ha sido podado (pruned), cuantizado a int8 y transformado con una tecnica denominada convrot, probablemente orientada a la rotacion de canales o pesos para mejorar la precision de la cuantizacion. El sufijo `ref2va` sugiere una variante de referencia a video/audio, aunque no se documenta su significado exacto.

No se publica informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas. Tampoco se especifica si el UNET se acompana de un VAE, un text encoder o un scheduler, ni que versiones de ComfyUI o de los nodos de MiniMax-H3 son necesarias para cargarlo. La model card se limita a indicar que los pesos se pueden cargar en RunningHub y que el modelo esta finetuneado desde minimax-h3.

## Capacidades

- Generacion de video a partir de texto (text-to-video) mediante un pipeline de difusion basado en UNET.
- Integracion con ComfyUI como nodo de carga de UNET, segun las etiquetas del repositorio.
- Ejecucion en la plataforma RunningHub y a traves de su API, segun los enlaces de la model card.
- Cuantizacion int8 orientada a reducir el uso de memoria frente a los pesos originales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, ya que no es un modelo de lenguaje.
- Cobertura multilingue de prompts: no disponible.

## Casos de uso

- Generacion de clips de video en ComfyUI: cargar el archivo safetensors como UNET en un flujo text-to-video de MiniMax-H3 y reducir el consumo de VRAM gracias a la cuantizacion int8, lo que facilita ejecutar el pipeline en GPUs con menos memoria que las requeridas por los pesos completos.
- Prototipado de anuncios y piezas cortas: usar el modelo para producir borradores de video a partir de prompts de texto en un entorno local con ComfyUI antes de pasar a una version de mayor calidad o a un servicio en la nube.
- Automatizacion via API de RunningHub: invocar el modelo alojado en RunningHub desde un backend para generar videos bajo demanda sin gestionar la infraestructura de GPU.
- Creacion de contenido para redes sociales: generar variaciones de clips cortos a partir de descripciones textuales, aprovechando la poda y la cuantizacion para iterar rapidamente en equipos de escritorio.
- Evaluacion comparativa de cuantizaciones: emplear esta variante int8 junto con los pesos originales de MiniMax-H3 para medir la perdida de calidad frente al ahorro de memoria en un mismo flujo de ComfyUI.
- Integracion en pipelines de postproduccion: encadenar la salida del UNET con nodos de interpolacion, escalado o edicion de video dentro de ComfyUI para construir flujos reproducibles y versionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de video, FVD, CLIP score ni comparaciones cuantitativas con los pesos originales de MiniMax-H3.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa aproximadamente 19999 MiB (~19,5 GiB), por lo que se necesita al menos esa cantidad solo para cargar el UNET, mas la memoria adicional del VAE, el text encoder y las activaciones durante la difusion. No se dispone de una cifra oficial de VRAM total.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del archivo, GPUs con 24 GB o mas (por ejemplo, RTX 3090, RTX 4090, A6000, A100, H100) son las candidatas razonables, aunque no hay confirmacion del autor.
- Compatibilidad con GPU de consumo: no confirmada; con 19,5 GiB de pesos, las GPUs de 16 GB o menos no podrian cargar el UNET completo sin tecnicas adicionales de offloading.
- Opciones de despliegue: ComfyUI (etiqueta del repositorio) y RunningHub / RunningHub API (segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un UNET de difusion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-minimax-h3-ref2va-pruned-zs05-int8-convrot (este) | UNET text-to-video, int8 | no disponible | no disponible | no disponible | Hugging Face, ComfyUI, RunningHub |
| MiniMax-H3 (pesos originales) | Modelo text-to-video base | no disponible | no disponible | no disponible | Referenciado como upstream en la model card |
| MiniMax-H3-x-Z-Image-native (joeygambino) | Variante derivada de MiniMax-H3 | no disponible | no disponible | no disponible | Hugging Face (enlace en la model card) |

No se dispone de datos suficientes para comparar parametros, contexto, rendimiento ni licencia con alternativas de la misma categoria; las filas de MiniMax-H3 y de la variante de joeygambino se incluyen solo como referencia de los enlaces presentes en la model card.

## Limitaciones y advertencias

- La model card no especifica licencia propia; remite a la licencia del proyecto original o upstream, por lo que el uso comercial queda sujeto a las condiciones de MiniMax-H3, que no se detallan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de validacion por parte de la comunidad.
- No se documentan los detalles de la poda, la cuantizacion int8 ni el parametro zs05, por lo que se desconoce la perdida de calidad frente a los pesos originales.
- No se indica que componentes adicionales (VAE, text encoder, scheduler) ni que version de ComfyUI o de nodos son necesarios, lo que puede provocar errores de carga.
- El archivo es un UNET aislado, no un modelo completo: no puede ejecutarse por si solo sin el resto del pipeline de MiniMax-H3.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas de los prompts ni limitaciones de duracion o resolucion del video generado.
- El nombre del archivo sugiere una variante experimental (pruned, int8, convrot, zs05) sin documentacion tecnica que respalde su comportamiento en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/36shui6gao/rh-minimax-h3-ref2va-pruned-zs05-int8-convrot.safetensors-unet
- Modelo original en RunningHub: https://www.runninghub.cn/model/public/2091775380674924546
- Pagina del autor en RunningHub: https://www.runninghub.cn/user-center/1819214514410942465
- RunningHub: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API de RunningHub: https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API de RunningHub (china): https://www.runninghub.cn/runninghub-api-doc-cn/
- Variante MiniMax-H3-x-Z-Image-native referenciada: https://huggingface.co/joeygambino/MiniMax-H3-x-Z-Image-native/tree/main
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
- Llamada a la API de RunningHub: https://www.runninghub.ai/call-api?utm_source=huggingface&utm_medium=badge&utm_campaign=api_promotion&utm_content=rh-2091775380674924546
