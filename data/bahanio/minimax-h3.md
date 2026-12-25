# bahanio/MiniMax-H3

## Resumen

MiniMax H3 es un sistema generativo omni-modal desarrollado por MiniMax AI que unifica la comprensión y generación de vídeo con audio estéreo nativo. A diferencia de los modelos de difusión de vídeo convencionales, H3 se ha diseñado desde la fase de preentrenamiento para manejar contextos multimodales compuestos por texto, imágenes, vídeo y audio, lo que le permite seguir instrucciones multimodales complejas con alta fidelidad. Genera clips de entre 4 y 15 segundos a 24 FPS, con audio estéreo a 32 kHz y resoluciones que por defecto fijan el lado corto en 768 píxeles, escalables a 2K mediante el módulo H3-Regenerate-2K.

El sistema completo se compone de tres módulos: H3-Context-IR, un subsistema dedicado a interpretar y refinar las instrucciones multimodales de entrada y convertirlas en una representación intermedia; H3-Base, el generador principal que produce vídeo y audio a 768p; y H3-Regenerate-2K, que reinyecta el resultado de 768p junto con el contexto original para regenerar a 2K. Existen dos variantes de H3-Base: FL2VA (modo primer y último fotograma, con hasta dos imágenes de entrada) y Ref2VA (modo de referencia omni-modal, con hasta 9 imágenes, 3 clips de vídeo y 3 clips de audio, con un máximo de 12 archivos combinados).

La relevancia actual de H3 radica en su capacidad de generar audio y vídeo sincronizados de forma nativa, incluyendo diálogo hablado estable en 11 idiomas, lo que lo posiciona como una alternativa open-weight a sistemas propietarios de generación de vídeo con audio. El repositorio ocupa 353,9 GB y se distribuye bajo la MiniMax H3 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema generativo omni-modal con tres modulos (H3-Context-IR, H3-Base, H3-Regenerate-2K); detalles de la arquitectura interna no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sv, en, fr, de, es, nl (etiquetas del repo); dialogo hablado estable en 11 idiomas: arabe, chino, ingles, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (libreria diffusers) |

Especificaciones de salida del sistema:

| Categoria | Especificacion |
|---|---|
| Duracion de salida | 4-15 segundos |
| Relacion de aspecto | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 y otras |
| Resolucion de salida | Lado corto a 768 px por defecto; 2K mediante H3-Regenerate-2K |
| Frecuencia de fotogramas | 24 FPS |
| Audio de salida | 32 kHz estereo |

## Arquitectura y entrenamiento

MiniMax H3 es un sistema generativo omni-modal disenado para la generalizacion de tareas: segun la model card, ya posee amplias capacidades de comprension y generacion de contextos multimodales en la fase de preentrenamiento, lo que le permite seguir instrucciones multimodales complejas. La arquitectura se organiza en tres modulos con responsabilidades separadas. H3-Context-IR interpreta y refina las instrucciones multimodales de entrada y las convierte en una representacion intermedia (Context Intermediate Representation) que H3 puede procesar; la model card senala que este modulo es critico para la calidad del resultado final y recomienda integrarlo en el pipeline o construir un sistema propio de procesamiento de contexto siguiendo la guia de prompting. H3-Base genera audio y video a partir de esa representacion a 768p. H3-Regenerate-2K reinyecta el resultado de 768p junto con el contexto original en H3 para regenerar a 2K, aprovechando tanto la capacidad generativa del modelo como la informacion contextual.

Las variantes de H3-Base son FL2VA (primer y ultimo fotograma: sin imagen para texto-a-video, una imagen para primer o ultimo fotograma, dos imagenes para primer y ultimo fotograma) y Ref2VA (referencia omni-modal: hasta 9 imagenes, hasta 3 clips de video de 2-15 s cada uno con duracion total maxima de 15 s, hasta 3 clips de audio de 2-15 s con total maximo de 15 s, y un maximo de 12 archivos combinados entre todos los tipos). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video), imagen (image-to-video), imagen y texto (image-text-to-video), video (video-to-video), texto y audio (text-to-audio-video), imagen y audio (image-to-audio-video), imagen, texto y audio (image-text-to-audio-video), video y audio (video-to-audio-video), audio (audio-to-audio-video) y referencia multimodal (reference-to-audio-video).
- Generacion de audio estereo nativo sincronizado con el video a 32 kHz.
- Dialogo hablado en 11 idiomas con soporte estable: arabe, chino, ingles, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol.
- Comprension de contextos multimodales compuestos por texto, imagenes, video y audio.
- Modo primer y ultimo fotograma (FL2VA) con cero, una o dos imagenes de entrada.
- Modo de referencia omni-modal (Ref2VA) con hasta 12 archivos combinados de imagen, video y audio.
- Generacion a resolucion 2K mediante el modulo H3-Regenerate-2K.
- Control de relacion de aspecto (21:9, 16:9, 4:3, 1:1, 3:4, 9:16 y otras).
- Duraciones de salida de 4 a 15 segundos a 24 FPS.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Publicidad y marketing de producto: generar clips de 4-15 segundos con audio sincronizado a partir de una imagen de producto y un guion de texto, usando el modo FL2VA con una imagen de primer fotograma y el modo Ref2VA para mantener coherencia de marca con hasta 9 imagenes de referencia.
- Doblaje y localizacion de video: aprovechar el dialogo hablado en 11 idiomas para regenerar el audio de un clip manteniendo el video de entrada mediante el modo video-to-audio-video, util para adaptar contenido a mercados hispanohablantes, franceses o alemanes.
- Creacion de contenido para redes sociales en formato vertical: generar clips 9:16 de hasta 15 segundos con audio nativo, adecuados para plataformas de video corto, partiendo de texto o de una imagen de referencia.
- Prototipado rapido de escenas cinematograficas: usar el modo primer y ultimo fotograma (dos imagenes) para interpolar una transicion completa con audio generado, reduciendo el coste de previsualizacion en produccion audiovisual.
- Generacion de video a partir de referencias de estilo: en el modo Ref2VA, combinar hasta 3 clips de video y 3 clips de audio de 2-15 segundos como referencias para generar una nueva pieza coherente en estilo visual y sonoro.
- Efectos de audio sobre video existente: el modo audio-to-audio-video permite transformar el audio de un clip manteniendo el video, util para limpieza, reemplazo de musica o generacion de efectos de sonido sincronizados.
- Escalado a 2K para masterizacion: generar primero a 768p con H3-Base y reinyectar el resultado con el contexto original en H3-Regenerate-2K para obtener una version 2K lista para pantallas de alta resolucion.
- Asistentes creativos multimodales: integrar H3-Context-IR en un pipeline propio para interpretar instrucciones complejas del usuario (texto, imagenes, video, audio) y convertirlas en la representacion intermedia que alimenta la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 353,9 GB en safetensors, por lo que el almacenamiento necesario para los pesos completos es de al menos 354 GB.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repo (353,9 GB) sugiere requisitos de memoria muy elevados para cargar los pesos en precision completa, pero no se especifica la cuantizacion ni el consumo real.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el volumen de pesos hace improbable la ejecucion en GPU consumer sin cuantizacion, pero no hay datos confirmados.
- Opciones de despliegue: la libreria declarada es minimax-h3 y el modelo esta etiquetado con diffusers; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Existe una API oficial (platform.minimax.io y platform.minimaxi.com) y aplicaciones web y de escritorio (hailuoai.video, hub.minimax.io) como alternativas al despliegue local.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros de MiniMax H3 en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con modelos alternativos de generacion de video con audio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax H3 | no disponible | no disponible | no disponible | MiniMax H3 Community License | Pesos en Hugging Face (353,9 GB), API y apps |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se documenta; en generacion de video y audio, el riesgo se manifiesta como contenido visual o sonoro incoherente con la instruccion, pero no hay evaluaciones publicadas.
- Duracion maxima de salida limitada a 15 segundos, lo que restringe escenas largas sin ensamblaje posterior.
- La resolucion por defecto es 768p en el lado corto; el 2K requiere el modulo H3-Regenerate-2K y una segunda pasada de generacion.
- La model card advierte de que H3-Context-IR es critico para la calidad del resultado final y recomienda integrarlo en el pipeline o construir un sistema propio de procesamiento de contexto siguiendo la guia de prompting; omitirlo puede degradar la fidelidad a las instrucciones.
- El modo Ref2VA impone limites estrictos: hasta 9 imagenes, 3 clips de video y 3 clips de audio, cada clip de 2-15 segundos con duracion total maxima de 15 segundos, y un maximo de 12 archivos combinados.
- Restricciones de licencia: la MiniMax H3 Community License Agreement es una licencia "other" distinta de las licencias open source estandar; deben revisarse sus terminos antes de cualquier uso comercial.
- El soporte de idiomas del repositorio (sv, en, fr, de, es, nl) no coincide exactamente con los 11 idiomas de dialogo hablado estable de la model card; el sueco aparece en las etiquetas del repo pero no en la lista de dialogo estable.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que el repositorio de terceros bahanio/MiniMax-H3 es una copia o espejo sin validacion comunitaria; el repositorio oficial es MiniMaxAI/MiniMax-H3.
- No se dispone de informacion sobre requisitos de hardware, latencia ni throughput para planificar un despliegue en produccion.

## Enlaces

- Repositorio en Hugging Face (copia de terceros): https://huggingface.co/bahanio/MiniMax-H3
- Repositorio oficial en Hugging Face: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- GitHub oficial: https://github.com/MiniMax-AI/MiniMax-H3
- Skills para escritura de prompts: https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills
- Lista comunitaria H3: https://minimaxai-ecosystem.static.hf.space/index.html#/video
- API global: https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- API China: https://platform.minimaxi.com/docs/api-reference/video-generation-v2-create
- App web global: https://hailuoai.video/tools/minimax-h3
- App web China: https://hailuoai.com/
- App de escritorio global: https://hub.minimax.io/
- App de escritorio China: https://hub.minimaxi.com/
- Web oficial de MiniMax: https://www.minimax.io
- ModelScope: https://modelscope.cn/organization/minimax
- Discord: https://discord.com/invite/dbMxutw7tP
- Contacto WeChat: https://platform.minimaxi.com/docs/faq/contact-us
