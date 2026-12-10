# Blaize-AI/Dehazeformers_ResideIN

## Resumen

Dehazeformers_ResideIN es una version optimizada del modelo Dehazeformer-s, una red de transformers de vision disenada para la eliminacion de niebla en imagenes individuales (single image dehazing). El modelo original fue desarrollado por IDKiro (Yuda Song, Zhuqing He, Hui Qian y Xin Du) y publicado bajo licencia MIT; esta variante concreta ha sido adaptada por Blaize-AI para su ejecucion sobre aceleradores de IA Blaize Xplorer mediante el SDK Picasso.

El modelo no es un modelo de lenguaje: es un modelo de vision por computador especializado en una tarea de restauracion de imagen. Toma una imagen con niebla como entrada y devuelve una version despejada de la misma. Ha sido entrenado sobre el conjunto de datos RESIDE-IN (REalistic Single Image DEhazing, subconjunto Indoor Training Set), un benchmark de referencia en la literatura de dehazing.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue en hardware de borde (edge AI), no de un modelo generalista. El repositorio contiene un unico archivo en formato propietario `.bm` para el acelerador GSP de Blaize, con resolucion de entrada fija de 256x256 y cuantizacion AMP. El tamano del repositorio es de 0.0 GB y no registra descargas ni interacciones en Hugging Face en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (Dehazeformer-s) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | AMP (mezcla de INT8 y BF16); la model card menciona tambien INT8 y BF16 como metodos disponibles en la familia |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | `.bm` (formato propietario del Blaize Picasso SDK) |

## Arquitectura y entrenamiento

Dehazeformer-s es un transformer de vision especificamente disenado para la tarea de single image dehazing. La arquitectura original incorpora mecanismos de atencion adaptados a la restauracion de imagen, si bien la model card de esta variante no detalla la composicion exacta de bloques, el numero de capas ni la dimension de los embeddings. El modelo original esta implementado en PyTorch y su codigo fuente esta disponible en el repositorio de GitHub de IDKiro.

El entrenamiento se realizo sobre el subconjunto Indoor Training Set (ITS) del dataset RESIDE-Standard, un conjunto de referencia ampliamente utilizado en la literatura de dehazing. La model card no especifica el numero de imagenes de entrenamiento, el numero de pasos, la funcion de perdida ni si se aplicaron tecnicas de aumento de datos. La variante publicada por Blaize ha sido optimizada a nivel de hardware para el acelerador GSP, con un unico artefacto compilado para resolucion de entrada de 256x256 y cuantizacion AMP, que combina INT8 y BF16 para equilibrar precision y velocidad de inferencia.

## Capacidades

- Eliminacion de niebla en imagenes individuales (single image dehazing).
- Restauracion de imagen con resolucion de entrada fija de 256x256 pixeles.
- Inferencia optimizada para hardware de borde mediante el acelerador Blaize GSP.
- Ejecucion con cuantizacion AMP, que combina precision INT8 y BF16.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no procesa lenguaje).
- No dispone de modo thinking, vision general, audio ni otras capacidades mas alla del dehazing.

## Casos de uso

- Vigilancia y videovigilancia en exterior: el modelo puede preprocesar fotogramas capturados por camaras IP en condiciones de niebla para mejorar la visibilidad antes de pasarlos a un pipeline de deteccion de objetos o reconocimiento, ejecutandose en el propio dispositivo de borde gracias al acelerador GSP.
- Vision para vehiculos y ADAS: en sistemas de asistencia a la conduccion que operan en entornos con niebla, el modelo puede limpiar la imagen de la camara frontal antes de alimentar los modulos de deteccion de carriles o peatones, con latencia reducida al ejecutarse en hardware dedicado.
- Drones y robotica de exterior: en misiones de inspeccion de infraestructuras o agricultura de precision donde la niebla degrada las imagenes, el modelo puede aplicarse como etapa de preprocesado en el propio dron para mejorar la calidad de las capturas antes de transmitirlas o analizarlas.
- Fotografia computacional y postprocesado: integracion en aplicaciones de edicion fotografica que necesiten eliminar niebla de imagenes de 256x256, por ejemplo en flujos automatizados de mejora de imagenes para catalogos o archivos.
- Monitorizacion medioambiental: procesamiento de imagenes de camaras fijas en entornos montanosos o costeros con niebla frecuente, donde el modelo puede ejecutarse en un dispositivo de borde alimentado por energia solar y enviar solo las imagenes ya despejadas.
- Preprocesado para pipelines de vision artificial en industria: en plantas o almacenes con atmosferas con vaho o particulas, el modelo puede limpiar las imagenes de camaras de inspeccion antes de pasarlas a un modelo de segmentacion o control de calidad, aprovechando la eficiencia energetica del GSP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo no se ejecuta en GPU convencional, sino en el acelerador Blaize Xplorer.
- GPU recomendadas: no aplica; el artefacto `.bm` esta compilado exclusivamente para el acelerador Blaize GSP.
- Compatibilidad con GPU de consumo: no. El formato `.bm` es propietario del SDK Picasso y no es cargable en CUDA, ROCm ni Metal.
- Opciones de despliegue: Blaize Picasso SDK sobre acelerador Blaize Xplorer; inspeccion mediante `blaize-modeltool info`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dehazeformers_ResideIN (esta ficha) | no disponible | 256x256 | Dehazing | MIT | Solo acelerador Blaize GSP |
| Dehazeformer-s original (IDKiro) | no disponible | variable | Dehazing | MIT | PyTorch, GitHub |
| Otros modelos de dehazing (p. ej. FFA-Net, AECR-Net) | no disponible | variable | Dehazing | variable | PyTorch, GitHub |

La comparativa se limita a senalar la existencia de alternativas de la misma familia de tareas; no se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa rigurosa. El modelo original de IDKiro es la referencia directa y la unica alternativa con la misma licencia y linaje confirmados en la informacion disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en dehazing; no sirve para otras tareas de vision ni para procesamiento de lenguaje.
- Resolucion de entrada fija de 256x256; imagenes de mayor tamano requeriran redimensionado o parcheado, con posible perdida de detalle.
- El artefacto esta compilado para el acelerador Blaize GSP y no es ejecutable en GPU convencional ni en CPU sin el SDK Picasso.
- No se han publicado metricas de calidad (PSNR, SSIM) ni benchmarks en la informacion disponible, por lo que no es posible evaluar su rendimiento objetivo.
- Al estar entrenado sobre RESIDE-IN (interiores), su generalizacion a escenas exteriores o a otros tipos de degradacion atmosferica no esta documentada.
- La model card no detalla sesgos conocidos ni riesgos de alucinacion; al ser un modelo de restauracion de imagen, el riesgo principal es la introduccion de artefactos o la alteracion de contenido no presente en la escena original.
- La licencia MIT del modelo original se mantiene, pero Blaize declara que el contenido es de terceros y no ofrece garantias de no infraccion de derechos de propiedad intelectual; el usuario asume todos los riesgos.
- El repositorio no registra descargas ni interacciones, lo que sugiere una validacion comunitaria practicamente nula.
- No se especifican limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/Blaize-AI/Dehazeformers_ResideIN
- Repositorio original DehazeFormer: https://github.com/IDKiro/DehazeFormer
- Dataset RESIDE: https://github.com/Boyiliee/RESIDE-dataset-link
- Blaize: https://www.blaize.com
