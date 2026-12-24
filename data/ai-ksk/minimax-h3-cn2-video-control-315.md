# AI-KSK/minimax-h3-cn2-video-control-315

## Resumen

AI-KSK/minimax-h3-cn2-video-control-315 no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK dentro de su serie episodica. Contiene cinco grafos exportados que suman 457 nodos y que orquestan el modelo de referencia a video MiniMax H3 junto con sus VAE de video y audio, un upscaler latente 3D, ControlNet Union 2.0 y un VLM auxiliar basado en Qwen 3 VL de 32B. El objetivo es reproducir tareas de generacion y control de video: video a partir de imagen o video de referencia, lip sync guiado por audio, repintado con mascara y control de estructura mediante ControlNet.

El repositorio no redistribuye los pesos de MiniMax H3 ni de los modelos auxiliares; solo incluye los JSON de los grafos, notas y cinco imagenes de portada extraidas de ejecuciones reales. La utilidad para desarrolladores e investigadores es disponer de una configuracion concreta, con las conexiones y los parametros tal como se ejecutaron (incluidas las ramas que fallaron), para reproducir o adaptar un pipeline de video generativo en ComfyUI sin empezar desde cero.

El tamano del repositorio es de 0,0 GB, lo que confirma que contiene exclusivamente ficheros de definicion de grafo y material grafico ligero. La licencia declarada del repositorio es Apache-2.0, mientras que los modelos referenciados son de terceros y se rigen por sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflows de ComfyUI sobre MiniMax H3 (referencia a video), VAE de video y audio y ControlNet Union 2.0 |
| Parametros totales | No disponible (los modelos referenciados no se redistribuyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referenciados en los grafos: bf16, fp16, fp32, int8, nvfp4_awq y esquemas hibr为dos denominados hybrid_scheme_a_25-49 y hybrid_fl2va_ref2va_b25-49-int8 |
| Idiomas soportados | Ingles (en) y chino (zh), segun los tags del repositorio; los grafos y las notas estan en chino e ingles |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); modelos de terceros bajo sus propios terminos |
| Formato de pesos | No aplica al repositorio; los grafos referencian ficheros .safetensors de terceros |

## Arquitectura y entrenamiento

El repositorio no contiene arquitectura de red neuronal propia: los grafos estan construidos sobre MiniMax H3 en su variante de referencia a video, un modelo de generacion de video de terceros. La composicion de nodos de los grafos parseados incluye 42 MarkdownNote, 35 ComfySwitchNode, 31 LoadImage, 22 PrimitiveInt, 16 VAELoader y 16 MiniMaxH3VDNModelComposerT8Advanced, lo que indica un diseno con multiples ramas de modelo encadenadas, conmutadas y condicionadas por entradas de imagen, video y audio.

Los pesos referenciados por nombre de fichero incluyen un VAE de audio en fp32, un VAE de video en fp16, un upscaler latente 3D fp16, dos ControlNet Union 2.0 en int8, varias variantes del modelo principal en bf16, int8 con convrot y esquemas hibridos, y un VLM auxiliar Qwen 3 VL 32B en cuantizacion nvfp4 AWQ. No hay datos de entrenamiento, numero de tokens, dataset, RLHF o DPO porque AI-KSK no entrena ni redistribuye estos modelos; su aportacion es el cableado, los parametros y el registro de los fallos observados.

## Capacidades

- Generacion de video a partir de una o varias imagenes fijas (image-to-video) y a partir de video de referencia (reference-to-video) mediante MiniMax H3.
- Lip sync guiado por audio: sincronizacion de labios para avatares digitales usando un VAE de audio y una pista de audio como entrada.
- Repintado con mascara (masked repaint) para modificar regiones concretas de un video sin regenerarlo completo.
- Control de estructura con ControlNet Union 2.0, en versiones pruned int8 y union generica.
- Etapa dedicada de upscale y restauracion mediante un upscaler latente 3D en fp16.
- Conmutacion de ramas de modelo mediante ComfySwitchNode, con 35 nodos de este tipo, para adaptar la ruta segun la tarea.
- Pipeline de 12 pasos con salida VDN configurado en los grafos, con salida de imagenes PNG en ComfyUI.
- Entradas heterogeneas: varias imagenes fijas, video fuente y pista de audio.
- Reproduccion de ejecuciones mediante semilla configurable.

## Casos de uso

- Avatares digitales con lip sync: el grafo de 44 nodos (Audio-driven digital human, VDN 12 pasos) toma una imagen fija y una pista de audio y genera video con sincronizacion labial, adecuado para presentadores o personajes virtuales sin infraestructura de moto propia.
- Edicion local de video: el grafo de 184 nodos, dedicado a ControlNet y Union con repintado local, permite sustituir objetos o fondos en regiones concretas mediante mascara sin regenerar el plano completo.
- Control estructurado de planos: con ControlNet Union 2.0 y el grafo de 120 nodos se puede condicionar la generacion de video a la estructura de una imagen o video de referencia, util para storyboards y prevision de planos.
- Pipeline combinado de control y audio: el grafo de 66 nodos integra ControlNet Union 2.0, repintado y avatar con audio, para planos donde se necesita simultaneamente estructura, mascara y sincronizacion labial.
- Restauracion y reescalado de video generado: el uso de minimax_h3_latent_upscaler_3d_fp16 permite incorporar una etapa de upscale 3D tras generar, para salida de mayor resolucion antes de exportar.
- Reproduccion y diagnostico de pipelines: investigadores pueden inspeccionar y comparar los cinco grafos tal como se ejecutaron, con 457 nodos documentados, para estudiar que ramas fallaron y que configuraciones de cuantizacion funcionan.
- Ejecucion en la nube sin montar entorno propio: las copias de RunningHub enlazadas permiten lanzar los mismos grafos desde navegador, util para pruebas puntuales o demostraciones.
- Integracion en produccion de contenido: los JSON se pueden versionar y adaptar para automatizar generacion de clips en ComfyUI, condicionando la ruta segun la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica ninguna medicion de tiempo de reloj y que el rendimiento depende de GPU, resolucion, pasos y ajustes de offload, por lo que cualquier cifra sin esos parametros seria engañosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no publica cifras y las variantes cuantizadas referenciadas (int8, fp16, fp32, nvfp4 AWQ) implican requisitos distintos por etapa.
- GPU recomendadas: no disponible en la informacion del autor; el uso de un VLM auxiliar Qwen 3 VL de 32B en nvfp4 AWQ, un ControlNet int8 y VAE fp32 y fp16 sugiere GPU de rango alto, pero no hay modelos concretos confirmados.
- Cabe en GPU consumer: no disponible como dato del repositorio; depende de la cuantizacion elegida por etapa.
- Opciones de despliegue: ComfyUI con una build reciente como entorno principal, junto con ComfyUI-VideoHelperSuite, nodos nativos LTX-2 de ComfyUI, ComfyUI-Easy-Use y ComfyMath o nodos de extraccion JSON. Tambien hay copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; el autor declara que una cifra sin GPU, resolucion, pasos y offload carece de sentido.

## Comparativa con modelos similares

| Aspecto | AI-KSK/minimax-h3-cn2-video-control-315 | Repositorios de workflows ComfyUI genericos | Modelo MiniMax H3 base |
|---|---|---|---|
| Naturaleza | Repositorio de grafos para ComfyUI | Repositorios de grafos sueltos | Modelo de generacion de video de terceros |
| Parametros | No disponible (no contiene pesos) | No aplica | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento | Sin benchmarks publicados | Sin benchmarks publicados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 para grafos y notas | Variable | Terminos del autor del modelo base |
| Disponibilidad | Publico en Hugging Face, con copias en RunningHub y ModelScope | Variable | Referenciado por nombre de fichero, no redistribuido |

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin descargar por separado los diez ficheros de modelos referenciados, los grafos no se ejecutan.
- Los grafos resuelven los pesos por nombre de fichero exacto; renombrar los modelos o moverlos de carpeta rompe los loaders, de forma silenciosa o ruidosa segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Los grafos estan tal como se ejecutaron, incluidas las ramas que fallaron, por lo que hay nodos y conexiones redundantes (42 MarkdownNote y 35 ComfySwitchNode) que no forman proyectos independientes.
- Componer la cadena de dependencias exige ComfyUI reciente, ComfyUI-VideoHelperSuite, nodos nativos LTX-2, ComfyUI-Easy-Use y ComfyMath o nodos de extraccion JSON; una falta de cualquiera impide cargar el grafo.
- La licencia Apache-2.0 cubre solo los grafos y notas de AI-KSK; los modelos referenciados son de terceros y sus terminos de uso comercial no se detallan en la informacion proporcionada.
- No hay cifras de latencia, throughput ni benchmarks que permitan estimar coste de produccion.
- La salida documentada son imagenes PNG generadas en ComfyUI, no clips de video codificados directamente; la exportacion a video requiere los nodos de VideoHelperSuite.
- Los idiomas declarados son ingles y chino; no hay soporte documentado para castellano ni para otros idiomas en los prompts o notas.
- El repositorio enlaza un bundle de Quark drive y una plataforma de API con enlace de afiliado; conviene verificar la procedencia de artefactos externos antes de usarlos en entornos gestionados.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/minimax-h3-cn2-video-control-315
- ModelScope (espejo de workflows): https://modelscope.cn/models/Sunjian520/minimax-h3-cn2-video-control-315
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1SEJm6PE22/
- Tutorial en YouTube: https://www.youtube.com/watch?v=WdAaPq2Xa0I
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2106627537043550210?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2108263577818849282?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2108575214790520833?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2108578106922590210?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2108578118234632193?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2108578130255503362?inviteCode=rh-v1111
- Bundle en Quark drive: https://pan.quark.cn/s/9ec095b95838
