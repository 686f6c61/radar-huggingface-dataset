# AI-KSK/ksk-video-128-comfyui-workflows

## Resumen

Este repositorio, `AI-KSK/ksk-video-128-comfyui-workflows`, no contiene un modelo de inteligencia artificial en sentido estricto, sino la documentacion escrita del episodio 128 de la serie AI-KSK, titulado "LongCat-Image-Edit tested: an 8B editing model that holds up on removal and restyle". Se trata de un registro de acompanamiento (notas, enlaces y fotogramas fijos) de un tutorial en video sobre un flujo de trabajo de edicion de imagen y video construido con ComfyUI y nodos personalizados de terceros.

El autor, AI-KSK, no entrena modelos ni redistribuye pesos: el repositorio solo publica la documentacion del episodio. El modelo realmente evaluado en el episodio es LongCat-Image-Edit, un modelo de edicion de imagen de 8.000 millones de parametros, pero sus pesos no forman parte de este repositorio. La relevancia de esta publicacion es, por tanto, documental: sirve como guia reproducible (con sus limitaciones) para quien quiera reconstruir el pipeline mostrado en el video.

No se dispone de datos de arquitectura, contexto, cuantizacion ni formato de pesos del modelo evaluado en la informacion proporcionada, ya que el repositorio no incluye ni describe tecnicamente esos artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no es un modelo; el modelo evaluado en el episodio es LongCat-Image-Edit) |
| Parametros totales | no disponible (se menciona un modelo de edicion de 8B en el titulo del episodio, sin detalle tecnico) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas declarados en los metadatos del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio no redistribuye pesos ni grafos ComfyUI) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado. Segun la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI que AI-KSK no entrena ni redistribuye. El contenido del repositorio se limita a `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por maquina con enlaces al video, al articulo complementario en DEV y a la serie).

El unico dato tecnico relevante es que el modelo sujeto del episodio, LongCat-Image-Edit, se presenta como un modelo de edicion de imagen de 8B que "aguanta" en tareas de eliminacion de objetos y reestilizado. No se proporcionan detalles sobre su arquitectura interna, datos de entrenamiento, tokens vistos ni tecnicas de alineacion (RLHF/DPO). Tampoco se documenta ningun metodo de decodificacion especulativa, atencion lineal ni innovacion equivalente.

## Capacidades

- El repositorio no implementa capacidades de inferencia: no hay grafo ejecutable, ni pesos, ni script de ejecucion.
- Documenta un flujo de trabajo de edicion de imagen y video en ComfyUI basado en el modelo LongCat-Image-Edit (8B), segun el titulo del episodio.
- Segun el titulo, el episodio evalua dos tareas concretas del modelo: eliminacion de elementos (removal) y reestilizado (restyle).
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- El contenido esta en ingles y chino, segun los metadatos de idioma del repositorio.
- Incluye enlaces a un tutorial en video (Bilibili y YouTube) y a un articulo complementario en DEV.to.

## Casos de uso

- Reproduccion de tutoriales de ComfyUI: un desarrollador puede seguir el video y el articulo complementario para reconstruir el pipeline de edicion de imagen mostrado en el episodio 128, ajustando rutas de modelos y versiones de nodos.
- Evaluacion de LongCat-Image-Edit en tareas de eliminacion de objetos: las notas del episodio sirven como referencia de los ajustes y puntos de fallo observados por el autor al probar el modelo de 8B en esa tarea.
- Evaluacion de LongCat-Image-Edit en reestilizado de imagenes: el registro documenta que el modelo "aguanta" en restyle, lo que puede orientar a quien compare modelos de edicion de imagen de tamano similar.
- Referencia de compatibilidad de versiones: la model card advierte explicitamente de que la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta distinto, lo que resulta util como aviso para equipos que mantengan pipelines de ComfyUI.
- Documentacion de fallos y limites: el repositorio conserva los puntos donde el flujo dejo de funcionar en lugar de presentar una demo limpia, lo que sirve como lista de comprobacion previa para otros usuarios.
- Punto de entrada a recursos externos: los enlaces a Bilibili, YouTube y DEV.to permiten a un equipo localizar el material audiovisual y escrito completo del episodio sin buscar por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se publica ningun benchmark de tiempo de reloj y que el rendimiento depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se publican cifras en el repositorio.
- GPU recomendadas: no disponible. La model card solo indica que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y el offload.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el episodio utiliza ComfyUI con nodos personalizados de terceros; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card descarta explicitamente publicar un numero sin los parametros de ejecucion asociados.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no incluye datos tecnicos del modelo evaluado (LongCat-Image-Edit) que permitan una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene ningun grafo ComfyUI ejecutable: no se puede ejecutar ni comparar por diff con una instalacion local.
- No se redistribuyen pesos de modelos: todo lo mostrado en el video depende de checkpoints y nodos de terceros bajo sus propios terminos.
- La model card advierte de que todo lo mostrado en el walkthrough depende del hardware y de las versiones de software, y que la deriva de versiones es la causa por defecto de comportamientos distintos al reconstruir.
- Las direcciones de video, disco y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- El repositorio contiene un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; conviene tenerlo en cuenta al evaluar la independencia del material.
- No hay datos de sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo evaluado, porque el repositorio no documenta el modelo en si.
- La licencia Apache-2.0 se aplica a los contenidos del repositorio (notas y fotogramas fijos) segun la seccion de licencia y procedencia; los modelos y herramientas discutidos son lanzamientos de terceros con sus propios terminos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-128-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1aV2CBxEbN/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=OH7SPSn791U
- Articulo complementario en DEV.to: https://dev.to/ai-ksk/longcat-image-edit-tested-an-8b-editing-model-that-holds-up-on-removal-and-restyle-1hfl
- Plataforma de API 88API (enlace de afiliado declarado): https://88api.ai/sign-up?aff=usx3
