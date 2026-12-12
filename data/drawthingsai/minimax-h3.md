# drawthingsai/MiniMax-H3

## Resumen

MiniMax H3 es un sistema generativo omni-modal desarrollado por MiniMax (la empresa detrás de Hailuo AI) que unifica la comprensión de contextos multimodales compuestos por texto, imagen, vídeo y audio, y genera vídeo con audio estéreo nativo. El sistema produce clips de 4 a 15 segundos a 24 FPS, con resolución de lado corto de 768 píxeles por defecto y hasta 2K mediante el módulo H3-Regenerate-2K. La arquitectura completa se compone de tres módulos: H3-Context-IR (comprensión y refinado de instrucciones multimodales), H3-Base (generación de audio y vídeo) y H3-Regenerate-2K (remuestreo a alta resolución).

El repositorio `drawthingsai/MiniMax-H3` es una réplica (mirror) del modelo oficial publicado por MiniMax, orientada a su integración en el ecosistema Draw Things. El pipeline declarado es image-text-to-video y la librería de referencia es `minimax-h3`, con compatibilidad con diffusers. El tamaño del repositorio es de 375 GB, lo que refleja el peso de los pesos del modelo y sus variantes.

La relevancia de H3 radica en la generación sincronizada de vídeo y audio estéreo en un único sistema, con soporte estable de diálogo en 11 idiomas y modos de entrada que abarcan desde texto e imagen hasta referencias multimodales mixtas (hasta 9 imágenes, 3 clips de vídeo y 3 clips de audio). La licencia es la MiniMax-H3 Community License Agreement, no una licencia de código abierto estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema omni-modal con tres modulos (H3-Context-IR, H3-Base, H3-Regenerate-2K); detalles de red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Dialogo estable en 11 idiomas: arabe, chino, ingles, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol; otros idiomas con soporte variable |
| Licencia | MiniMax-H3 Community License Agreement |
| Formato de pesos | no disponible (repositorio de 375 GB; libreria `minimax-h3`, compatible con diffusers) |

Especificaciones de salida:

| Parametro | Valor |
|---|---|
| Duracion de salida | 4-15 segundos |
| Resolucion de salida | Lado corto 768 px por defecto; 2K con H3-Regenerate-2K |
| Frecuencia de fotogramas | 24 FPS |
| Audio de salida | Estereo a 32 kHz |
| Relaciones de aspecto | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 y otras |

## Arquitectura y entrenamiento

MiniMax H3 se presenta como un sistema generativo de proposito general orientado a la generalizacion de tareas. El diseno separa explicitamente la comprension de instrucciones de la generacion: H3-Context-IR procesa y refina contextos multimodales complejos y los convierte en una Representacion Intermedia de Contexto que H3-Base consume para generar audio y video a 768p. Posteriormente, H3-Regenerate-2K reinyecta el resultado de 768p junto con el contexto original para regenerar la salida a 2K, aprovechando tanto la capacidad generativa del modelo como la informacion del contexto de entrada.

Segun la model card, H3 adquiere capacidades amplias de comprension y generacion multimodal ya en la fase de preentrenamiento, lo que le permite seguir instrucciones multimodales complejas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La documentacion recomienda encarecidamente incorporar H3-Context-IR en el pipeline de generacion o construir un sistema propio de procesamiento de contexto siguiendo la guia de prompting, lo que indica que la calidad de salida depende criticamente de esta etapa.

Variantes y modos de entrada:

| Variante | Modo de entrada | Especificaciones |
|---|---|---|
| H3-Base-FL2VA | Primer y ultimo fotograma | Cero imagenes (texto a video), una imagen (primer o ultimo fotograma) o dos imagenes (primer y ultimo fotograma) |
| H3-Base-Ref2VA | Referencia omni-modal | Hasta 9 imagenes; hasta 3 clips de video de 2-15 s (total <= 15 s); hasta 3 clips de audio de 2-15 s (total <= 15 s); maximo 12 archivos combinados |

## Capacidades

- Generacion de video a partir de texto, imagen, video y audio, con modos dedicados de texto a video, imagen a video, primer y ultimo fotograma, y referencia omni-modal.
- Generacion nativa de audio sincronizado con el video, en estereo a 32 kHz, incluyendo dialogo hablado.
- Dialogo estable en 11 idiomas (arabe, chino, ingles, frances, aleman, italiano, japones, coreano, portugues, ruso y espanol).
- Comprension de contextos multimodales mixtos con hasta 12 archivos de entrada combinando imagenes, video y audio.
- Generacion a multiples relaciones de aspecto (21:9, 16:9, 4:3, 1:1, 3:4, 9:16 y otras).
- Generacion en dos etapas con refinado a 2K mediante H3-Regenerate-2K.
- Procesamiento de instrucciones complejas mediante H3-Context-IR.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni razonamiento agentico multi-paso.

## Casos de uso

- Produccion de spots publicitarios cortos: el modelo genera clips de 4 a 15 segundos con audio estéreo nativo y relaciones de aspecto como 16:9 o 9:16, adecuadas para television y redes sociales, partiendo de un guion textual o de un fotograma de referencia.
- Doblaje y localizacion de video: con soporte estable de dialogo en 11 idiomas, se puede generar una version de un clip con dialogo en espanol, frances o japones, manteniendo la sincronizacion audio-video en una sola pasada.
- Creacion de contenido para redes sociales verticales: el modo texto a video con relacion 9:16 y duracion de hasta 15 segundos encaja en formatos de reels y shorts sin reencuadre posterior.
- Animacion de ilustraciones y fotografia: el modo de primer y ultimo fotograma permite interpolar movimiento entre dos imagenes proporcionadas, util para animar storyboards o material grafico existente.
- Prototipado de escenas con referencia visual: el modo Ref2VA admite hasta 9 imagenes y 3 clips de video de referencia, lo que permite fijar estilo, personajes o continuidad de vestuario en una misma generacion.
- Generacion de video con locucion integrada: al producir audio estereo sincronizado, el modelo evita el paso separado de sintesis de voz y alineacion, simplificando pipelines de formacion o marketing interno.
- Refinado a alta resolucion para exhibicion: el flujo H3-Base a 768p seguido de H3-Regenerate-2K permite obtener salidas de 2K con detalle adicional reutilizando el contexto original, adecuado para pantallas grandes o impresion de fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 375 GB, lo que sugiere pesos de gran tamano y necesidad de aceleradores con memoria alta, pero no se especifican requisitos oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen del repositorio, es previsible que requiera GPUs de centro de datos (A100, H100) o configuraciones multi-GPU, aunque este dato no esta confirmado.
- Compatibilidad con GPU de consumo: no disponible. No se confirma que quepa en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: la model card menciona la libreria `minimax-h3`, compatibilidad con diffusers, una API oficial (platform.minimax.io y platform.minimaxi.com) y aplicaciones web y de escritorio (hailuoai.video, hub.minimax.io). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros de MiniMax H3 en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable con modelos de generacion de video similares. Los datos disponibles solo permiten comparar caracteristicas cualitativas:

| Modelo | Duracion de salida | Audio nativo | Idiomas de dialogo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax H3 | 4-15 s | Si, estereo 32 kHz | 11 estables | MiniMax-H3 Community License | Pesos en HF, API, apps |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es la MiniMax-H3 Community License Agreement, no una licencia de codigo abierto estandar; es necesario revisar sus terminos antes de cualquier uso comercial.
- La duracion maxima de salida esta limitada a 15 segundos, lo que restringe su uso a clips cortos y no a video de formato largo.
- La resolucion por defecto es de lado corto 768 px; el 2K requiere una segunda etapa (H3-Regenerate-2K) con el coste computacional adicional correspondiente.
- La calidad de salida depende criticamente de H3-Context-IR; la propia documentacion advierte que omitirlo o sustituirlo por un procesamiento deficiente degrada el resultado.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El repositorio de 375 GB implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- El soporte de idiomas adicionales a los 11 principales es variable y no esta cuantificado.
- No se dispone de informacion sobre requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Repositorio en Hugging Face (mirror): https://huggingface.co/drawthingsai/MiniMax-H3
- Repositorio oficial en Hugging Face: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Repositorio GitHub: https://github.com/MiniMax-AI/MiniMax-H3
- Skills de prompting: https://github.com/MiniMax-AI/MiniMax-H3/tree/main/skills
- API global: https://platform.minimax.io/docs/api-reference/video-generation-v2-create
- API China: https://platform.minimaxi.com/docs/api-reference/video-generation-v2-create
- WebApp global: https://hailuoai.video/tools/minimax-h3
- WebApp China: https://hailuoai.com/
- App de escritorio global: https://hub.minimax.io/
- App de escritorio China: https://hub.minimaxi.com/
- Web oficial: https://www.minimax.io
- ModelScope: https://modelscope.cn/organization/minimax
- Discord: https://discord.com/invite/dbMxutw7tP
