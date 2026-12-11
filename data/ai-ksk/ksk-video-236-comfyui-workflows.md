# AI-KSK/ksk-video-236-comfyui-workflows

## Resumen

AI-KSK/ksk-video-236-comfyui-workflows no es un modelo de pesos en el sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI orientados a la generacion de video con LTX 2.3. El autor, AI-KSK, publica tres grafos JSON que implementan una tecnica de referencia multi-imagen: fondo, personaje y objeto se introducen como entradas separadas, indexadas de 0 a 3 con peso 1, y un mecanismo denominado Prompt Relay controla en que momento de la secuencia entra cada elemento en plano.

El repositorio acompana a un episodio de video divulgativo (publicado en Bilibili y YouTube) y su valor practico esta en documentar la edicion exacta de pesos e indices que convierte un grafo de primer/ultimo fotograma en un grafo de referencia, ademas de los ajustes avanzados de Prompt Relay y los checkpoints, LoRA y tamanos de latente parseados del JSON. No contiene pesos de modelo: el tamano del repo es de 0.0 GB y no se declara pipeline.

Es relevante ahora porque LTX 2.3 esta atrayendo flujos de referencia multi-imagen para produccion de video corto, y estos grafos ofrecen una receta reproducible (con recuentos de nodos concretos: 86, 88 y 107) para quien quiera replicar el efecto sin partir de cero. La informacion disponible no incluye especificaciones de arquitectura del modelo subyacente, por lo que los apartados tecnicos se limitan a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de workflows para LTX 2.3, no un modelo de pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | JSON de grafos ComfyUI (no se distribuyen pesos; el repo no contiene ficheros de modelo) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: el repositorio no entrena ni distribuye un modelo. Lo que contiene son tres grafos de ComfyUI para LTX 2.3. El primero es una referencia de 3 imagenes con 86 nodos; el segundo, una referencia de 4 imagenes con 88 nodos; el tercero, una referencia de 4 imagenes con audio drive, de 107 nodos. La tecnica central consiste en introducir imagenes de referencia indexadas de 0 a 3 con peso 1 y usar Prompt Relay para temporizar la aparicion de cada elemento (fondo, personaje, objeto) a lo largo del clip.

La model card indica que los grafos incluyen la edicion exacta de peso e indice que transforma un grafo de primer/ultimo fotograma en un grafo de referencia, los ajustes avanzados de Prompt Relay y sus efectos, y los checkpoints, intensidades de LoRA y tamanos de latente tal como se parsean del JSON. No se aportan datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO), porque no hay modelo entrenado en este repositorio.

## Capacidades

- Generacion de video condicionada por multiples imagenes de referencia (3 o 4 entradas) mediante LTX 2.3 en ComfyUI.
- Separacion de elementos en la referencia: fondo, personaje y objeto como entradas independientes indexadas 0-3 con peso 1.
- Control temporal de la entrada de cada elemento en plano mediante Prompt Relay, con ajustes avanzados documentados.
- Conversion de grafos de primer/ultimo fotograma en grafos de referencia mediante una edicion concreta de peso e indice.
- Variante con audio drive (107 nodos) para sincronizar la generacion con locucion o audio de entrada.
- Recorte de fotogramas de inicio y fin incluido en el grafo para mitigar la repeticion de las imagenes de entrada en los primeros fotogramas.
- Idioma de la documentacion: ingles.

## Casos de uso

- Produccion de videoclips cortos con personaje recurrente: se usa el grafo de 4 imagenes para fijar fondo, personaje y objeto por separado y controlar con Prompt Relay cuando entra cada uno en plano, manteniendo coherencia entre tomas.
- Storyboarding rapido de anuncios: el grafo de 3 imagenes permite iterar sobre una composicion con dos referencias visuales y un fondo, util para presentar variantes a un cliente antes de producir.
- Contenido con locucion sincronizada: el grafo de audio drive (107 nodos) sirve para generar un plano cuyo sujeto habla, con la salvedad de que solo es aconsejable cuando la persona que habla es el sujeto del plano.
- Replicacion de tutoriales: quien siga el episodio en video puede cargar los JSON directamente y reproducir paso a paso la edicion de pesos e indices descrita.
- Integracion en pipelines de ComfyUI existentes: los grafos se pueden importar y adaptar a checkpoints y LoRA propios, ya que la model card documenta las intensidades y tamanos de latente parseados.
- Experimentacion con temporizacion de elementos: Prompt Relay permite estudiar como varia la fidelidad de la referencia al añadir entradas, un caso util para investigacion aplicada sobre condicionamiento multi-imagen.
- Publicacion en plataformas gestionadas: los mismos flujos estan disponibles en RunningHub (3 variantes) y en Civitai para quien prefiera ejecutar sin montar infraestructura local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende del checkpoint de LTX 2.3, las LoRA y los tamanos de latente empleados, que la model card menciona pero no cuantifica en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI como entorno principal; los flujos tambien se ofrecen alojados en RunningHub y en Civitai.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros repositorios de workflows de referencia multi-imagen para LTX 2.3 con los que establecer una comparacion con datos.

## Limitaciones y advertencias

- La similitud con las referencias disminuye a medida que se añaden imagenes: el autor afirma que no colapsa, pero es mediblemente mas laxa que el condicionamiento con una sola imagen.
- Los primeros fotogramas suelen repetir las imagenes de entrada; por eso el grafo incluye recorte de inicio y fin.
- El modo de referencia multiple con audio solo es aconsejable cuando la persona que habla es el sujeto del plano.
- La licencia es "other": no se detallan los terminos, por lo que el uso comercial requiere revisar las condiciones del autor y de LTX 2.3 por separado.
- El repositorio no contiene pesos: no es posible ejecutarlo de forma autonoma sin disponer de LTX 2.3, los checkpoints y las LoRA referenciados en los JSON.
- La documentacion esta solo en ingles.
- La model card incluye enlaces de afiliado y de invitacion (88API, RunningHub) que pueden generar un beneficio de referido al autor; conviene tenerlo en cuenta al evaluar las recomendaciones de plataformas.
- No se aportan datos de sesgos, alucinacion ni evaluaciones de calidad objetivas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-236-comfyui-workflows
- Video tutorial en YouTube: https://www.youtube.com/watch?v=4Obats2LZMY
- Video original en Bilibili: https://www.bilibili.com/video/BV1DERQBeEm1
- Workflow 4-image reference en RunningHub: https://www.runninghub.ai/post/2072999003639554048?inviteCode=rh-v1111
- Workflow 3-image reference en RunningHub: https://www.runninghub.ai/post/2072999002293182464?inviteCode=rh-v1111
- Workflow 4-image reference con audio drive en RunningHub: https://www.runninghub.ai/post/2072998994915401728?inviteCode=rh-v1111
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-236-comfyui-workflows
- Workflow en Civitai: https://civitai.com/models/2615415
- Recursos del creador en Quark: https://pan.quark.cn/s/20c6f6f8d87b
