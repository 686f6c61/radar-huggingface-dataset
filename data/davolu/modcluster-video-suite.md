# davolu/modcluster-video-suite

## Resumen

ModCluster Video Suite v1 es un conjunto de cuatro modelos especialistas para edicion de video desarrollado por el usuario davolu y publicado en Hugging Face bajo licencia Apache 2.0. A diferencia de la mayoria de soluciones actuales, no emplea arquitecturas Transformer: son modelos ligeros de tipo CNN y TCN (redes convolucionales temporales dilatadas) disenados para ejecutarse en CPU y exportados a ONNX en cuantizacion int8. El paquete cubre cuatro tareas concretas de postproduccion: deteccion de cortes de escena, eliminacion de silencios en audio, matting de fondo (separacion de persona y fondo) y recorte inteligente a formato vertical 9:16.

El interes del proyecto reside en su enfoque "CPU-first": los cuatro modelos pesan entre 0,99 MB y 5,37 MB en int8, con un pico de memoria RSS de entre 170 MB y 606 MB, lo que permite procesar video a velocidades muy superiores al tiempo real en hardware modesto sin necesidad de GPU. El modelo de deteccion de cortes procesa 18.600 fotogramas por segundo en una ventana de 512 fotogramas, y el de silencios procesa 5 minutos de audio en 0,39 segundos. Es una alternativa practica a pipelines basados en modelos grandes para tareas acotadas y bien definidas.

La suite se publico el 13 de diciembre de 2026 y se actualizo al dia siguiente. El repositorio de Hugging Face ocupa 0,0 GB (los pesos se alojan en un repositorio separado, segun indica la model card) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de 4 modelos no-Transformer: CNN por fotograma + TCN dilatada (scene cut); TCN 1D dilatada de 12 bloques sobre log-mel (silence trimmer); MobileNetV3-Large + U-Net con refinado a resolucion completa (matting); MobileNetV3-Large + FPN-lite con heatmap de cabeza (vertical crop) |
| Parametros totales | 1,18M (scene cut); 0,82M (silence trimmer); 3,35M (matting); 0,89M (vertical crop) |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible (modelos de ventana fija: 512 fotogramas en scene cut; ~2,5 s de campo receptivo en silence trimmer) |
| Tipos de cuantizacion | int8 ONNX (principal); fp32 tambien disponible para matting y vertical crop |
| Idiomas soportados | No disponible (modelos multimodales de video/audio, no de texto) |
| Licencia | Apache 2.0 (con caveats sobre datos de entrenamiento de terceros) |
| Formato de pesos | ONNX (int8 y fp32) |

## Arquitectura y entrenamiento

Cada uno de los cuatro modelos resuelve una tarea distinta con una arquitectura propia y ligera. El detector de cortes de escena combina caracteristicas por fotograma extraidas por una CNN diminuta (48x27), caracteristicas de disposicion de color y de similitud entre vecinos, que alimentan una TCN dilatada de 1,18M parametros. El eliminador de silencios usa espectrogramas log-mel de 64 bandas como entrada a una TCN 1D dilatada de 12 bloques con un campo receptivo de aproximadamente 2,5 segundos. El modelo de matting emplea un encoder MobileNetV3-Large inicializado con ImageNet, un decoder U-Net con conexiones skip a escalas /2 a /32 y un refinado a resolucion completa. El recorte vertical usa MobileNetV3-Large con un FPN-lite que predice un heatmap de cabeza de sujeto a stride 8 sobre entradas de 320x176, con suavizado en tiempo de ejecucion mediante zona muerta, media movil exponencial y limite de velocidad.

El entrenamiento se realizo en la plataforma Modal y los cuatro modelos se cuantizaron a int8 ONNX y se evaluaron en CPU. Los datos de entrenamiento provienen de fuentes publicas: para cortes de escena, el dataset it-just-works/shot-boundary-detection (91.039 clips de entrenamiento y 30.000 de test, con transiciones graduales submuestreadas a 1/3); para silencios, LibriSpeech train-clean-100 y MUSAN; para matting, P3M-10K (9.421 retratos con caras difuminadas); y para recorte vertical, COCO 2017 con 60.664 imagenes de personas. No se menciona uso de RLHF ni DPO, al no tratarse de modelos generativos de lenguaje.

## Capacidades

- Deteccion de cortes de escena y transiciones (duras y graduales) en video, con etiquetado por ventana de 512 fotogramas.
- Eliminacion de silencios y deteccion de actividad de voz (VAD) sobre audio, con precision de frontera de 10 ms en mediana.
- Matting de fondo de personas: segmentacion alfa a resolucion original con metricas SAD, MSE, MAD e IoU.
- Recorte inteligente a formato vertical 9:16 centrado en la cabeza del sujeto principal.
- Ejecucion en CPU con cuantizacion int8 y bajo consumo de memoria.
- Procesamiento por lotes y en streaming por ventanas (scene cut y silence trimmer).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agentes ni soporte multilingue de texto.

## Casos de uso

- Edicion automatica de video para creadores: el detector de cortes identifica cambios de plano en material grabado para generar una linea de tiempo inicial en un editor, procesando 60 segundos de video a 25 fps en 0,11 segundos en CPU.
- Eliminacion de silencios en podcast y entrevistas: el silence trimmer detecta pausas de 0,5 segundos o mas con F1 de 0,8825 y error mediano de frontera de 10 ms, permitiendo recortar muletillas y tiempos muertos en 5 minutos de audio en 0,39 segundos.
- Generacion de fondos virtuales y videollamadas: el modelo de matting separa a la persona del fondo a 43,5 FPS en 512x288 o 32,6 FPS en 384x512, suficiente para reemplazo de fondo en tiempo real en CPU.
- Adaptacion de contenido horizontal a vertical para redes sociales: el recorte inteligente encuadra al sujeto principal en 9:16 con el 76,1% de las cabezas dentro de la ventana en imagenes COCO, evitando recortes manuales en lotes grandes de video.
- Preprocesado en pipelines de edicion masiva: los cuatro modelos pueden encadenarse (corte de escenas, limpieza de audio, matting y reencuadre) en un servidor sin GPU, con picos de memoria de 170 a 606 MB.
- Moderacion y analisis de video en entornos con recursos limitados: la deteccion de fronteras de escena y la VAD permiten indexar contenido y localizar segmentos relevantes en archivos largos sin infraestructura de GPU.
- Prototipado de herramientas de edicion en navegador o dispositivos de borde: al ser ONNX int8 de menos de 6 MB por modelo, pueden integrarse en aplicaciones locales o en el cliente.

## Benchmarks y rendimiento

| Modelo | Metrica | int8 ONNX (CPU) | fp32 referencia | Baseline |
|---|---|---|---|---|
| video-scene-cut-detector | Precision en test oficial (30.000 clips) | 0,9877 | 0,9879 | No ejecutado |
| video-scene-cut-detector | F1 de corte duro / gradual | 0,9936 / 0,9916 | No disponible | No ejecutado |
| video-scene-cut-detector | Precision en ClipShots test (2.545) | 0,945 | No disponible | No ejecutado |
| video-scene-cut-detector | Precision en AutoShot videos (118) | 0,848 | No disponible | No ejecutado |
| video-silence-trimmer | Precision por fotograma | 0,9463 | 0,9462 | VAD por energia: 0,849 |
| video-silence-trimmer | F1 de pausa >= 0,5 s | 0,8825 | No disponible | 0,675 |
| video-bg-matting | SAD en P3M-500-NP | 16,39 | 14,49 | int8 all-op: 154,6 |
| video-bg-matting | IoU en P3M-500-NP | 0,9785 | 0,9813 | int8 all-op: 0,793 |
| video-smart-vertical-crop | Cabeza dentro de ventana 9:16 | 0,761 | 0,774 | Recorte centrado: 0,501 |
| video-smart-vertical-crop | IoU frente a oraculo | 0,689 | 0,704 | Recorte centrado: 0,383 |

Rendimiento en CPU (4 hilos): scene cut a 18.600 fotogramas/s; silence trimmer a ~760x tiempo real; matting a 43,5 FPS en 512x288 y 32,6 FPS en 384x512; vertical crop a 285 fotogramas/s en lotes de 16 y 140 fotogramas/s en un hilo.

## Requisitos de hardware

- VRAM: no aplica; los modelos estan disenados para CPU. En GPU se puede ejecutar la version fp32, pero no se han publicado cifras de VRAM.
- GPU recomendadas: no disponibles; el diseno es CPU-first.
- Cabe en cualquier CPU consumer moderna con 4 hilos; los picos de memoria RSS son de 170 MB (matting), 228 MB (scene cut), 285 MB (vertical crop) y 606 MB (silence trimmer en un clip de 5 minutos).
- Opciones de despliegue: ONNX Runtime en CPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son modelos de lenguaje).
- Latencia y throughput: scene cut 60 s de video a 25 fps en 0,11 s; silence trimmer 60 s de audio en 0,067 s; matting 43,5 FPS a 512x288; vertical crop 285 fotogramas/s en lotes de 16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModCluster Video Suite (scene cut) | 1,18M | 512 fotogramas | Acc 0,945 en ClipShots test | Apache 2.0 (datos con caveats) | Hugging Face |
| ModCluster Video Suite (silence trimmer) | 0,82M | ~2,5 s | F1 pausa 0,8825 | Apache 2.0 | Hugging Face |
| ModCluster Video Suite (matting) | 3,35M | Resolucion original | SAD 16,39 en P3M-500-NP | Apache 2.0 (datos con caveats) | Hugging Face |
| ModCluster Video Suite (vertical crop) | 0,89M | 320x176 | Cabeza en ventana 0,761 | Apache 2.0 | Hugging Face |
| AutoShot (referencia SBD) | No disponible | No disponible | No directamente comparable (metrica distinta) | No disponible | Publicado |
| Baseline VAD por energia | No aplica | No aplica | F1 pausa 0,675 | No aplica | Implementacion propia |

No se dispone de comparativas con otros modelos de matting o recorte inteligente en la informacion proporcionada.

## Limitaciones y advertencias

- El detector de cortes de escena obtiene su 0,988 de precision en un test donde el 72% son transiciones sinteticas de Pexels; en material real la precision baja a 0,85-0,96. Las etiquetas son por ventana, no F1 con tolerancia como en TRECVID/ClipShots, por lo que no es comparable directamente con la literatura SBD.
- El detector de cortes genera falsos positivos con contenido parpadeante o estroboscopico (9,4% en ese subconjunto).
- El silence trimmer se evaluo con pistas sinteticas (voz concatenada con huecos insertados y ruido), no con anotacion humana; los hablantes de test se usaron tambien en la seleccion del checkpoint y del umbral del baseline.
- El modelo de matting int8 es ligeramente peor que fp32 (SAD 16,4 frente a 14,5); el checkpoint se selecciono sobre las primeras 100 imagenes de P3M-500-NP, que forman parte del test reportado.
- El recorte vertical encuadra a la persona mas grande, no al hablante activo; en planos con varias personas puede seleccionar al sujeto equivocado (error mediano del 1,7% del ancho, media del 10,8%).
- Licencias de datos: aunque el modelo es Apache 2.0, los datos subyacentes (ClipShots, AutoShot, Pexels, P3M) tienen terminos propios que deben revisarse antes de uso comercial.
- No hay soporte de texto, razonamiento ni tool calling; no es un modelo de proposito general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davolu/modcluster-video-suite
- Dataset de cortes de escena: https://huggingface.co/datasets/it-just-works/shot-boundary-detection
- P3M (repositorio original): https://github.com/JizhiziLi/P3M
- Informe completo de benchmarks: BENCHMARKS.md (referenciado en la model card, no enlazado directamente)
- Pesos: repositorio Hugging Face davolu/modcluster-video-suite (segun indica la model card)
