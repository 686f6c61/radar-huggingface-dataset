# Meet-Jain-0170/JalDrishti

## Resumen

JalDrishti es una plataforma de vision por computador subacuatica de extremo a extremo publicada por el usuario Meet-Jain-0170 en Hugging Face. El sistema restaura imagenes submarinas afectadas por dominantes de color y turbidez —indicadores tipicos de la atenuacion de la luz en el agua— y extrae informacion maritima en tiempo real combinando varios modelos: una U-Net con backbone ResNet34 para restauracion, un detector hibrido YOLOv8 para fauna marina y buceadores, MiDaS para estimacion de profundidad monocula y un motor de optica del agua basado en Dark Channel Prior.

El repositorio se presenta como un proyecto de plataforma (API Flask, consola web, perfiles de ejecucion y despliegue en contenedor) mas que como un unico modelo con pesos publicados en el propio repositorio. La model card indica que los pesos preentrenados se alojan en un dataset del mismo autor (`best_model.pth`) y que se descargan en tiempo de ejecucion si se configura la variable `MODEL_URL`.

Es relevante ahora porque aborda un nicho poco cubierto por los modelos generalistas: el procesado de imagen subacuatica con analisis cuantitativo de calidad del agua y puntuacion de amenaza, todo bajo licencia MIT y con despliegue pensado para espacios gratuitos con 16 GB de RAM en CPU. El repositorio aparece sin descargas ni likes y sin pesos incluidos en el propio repo (tamano 0.0 GB), lo que conviene tener en cuenta al evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal de vision: U-Net con backbone ResNet34 (restauracion), YOLOv8 hibrido (deteccion), MiDaS_small (profundidad monocula), Dark Channel Prior y heuristicas OpenCV (optica del agua) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el tag `onnx` sugiere exportacion a ONNX, pero la model card no detalla cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `best_model.pth` (PyTorch), alojado en el dataset `Meet-Jain-0170/JalDrishti`; tag `onnx` |

## Arquitectura y entrenamiento

JalDrishti no es una unica red neuronal sino un pipeline de cuatro modulos coordinados por una API Flask con Gunicorn. El modulo de restauracion emplea una U-Net con backbone ResNet34 entrenada con transfer learning, a la que se anaden tecnicas clasicas: balance de blancos adaptativo, CLAHE, supresion de retrodispersion (backscatter) y contraste dependiente de la profundidad. El modulo de deteccion combina un YOLOv8 personalizado para fauna marina con un detector COCO para buceadores, con postprocesado sensible a la escena y una puntuacion de amenaza calibrada de 0 a 100 con niveles verde, amarillo y rojo. La profundidad se estima con `MiDaS_small`, con una heuristica de respaldo para entornos sin conexion o con poca RAM. Por ultimo, el motor de optica del agua calcula turbidez mediante Dark Channel Prior, visibilidad por contraste de bloques y atenuacion de canales RGB, y clasifica el entorno en categorias como agua superficial clara, costa moderada, alta turbidez, mar profundo o fondo marino.

La model card no especifica numero de tokens ni composicion del dataset de entrenamiento, tampoco si se aplico RLHF o DPO (no aplica, al no tratarse de un modelo generativo de lenguaje). Como innovacion practica, el proyecto ofrece perfiles de ejecucion (`lite`, `balanced`, `full`) que ajustan resolucion y conjunto de detectores al presupuesto de recursos: `lite` usa un solo YOLO a 640 px y un limite de mejora de 960 px; `balanced` usa Marine + Diver a 960 px; `full` usa el conjunto completo en GPU local a 1280 px. Tambien incluye tres escenas de demostracion integradas y un script de un solo comando o `docker compose` para reproducir el entorno.

## Capacidades

- Restauracion de imagenes submarinas a resolucion completa en PNG, con comparativa clasica OpenCV y metricas PSNR, SSIM, UIQM, UCIQE y EPS.
- Deteccion de objetos marinos (fauna marina y buceadores) con barras de confianza por clase y puntuacion de amenaza calibrada de 0 a 100 con recomendaciones para el operador.
- Estimacion de profundidad monocula y segmentacion en zonas cercana, media y lejana.
- Analisis de optica ambiental: rango de visibilidad en metros, indice y nivel de turbidez, clasificacion del entorno.
- Seguimiento de video (tag `video-tracking`; la model card no detalla el metodo).
- Exportacion e integracion via ONNX (tag `onnx`).
- API HTTP con endpoints `POST /api/enhance`, `POST /api/detect`, `POST /api/depth`, `POST /api/analyze-water` y sonda `GET /api/health`.
- Consola web con comparador antes/despues, telemetria, procesado por lotes y galeria.
- Tres escenas de demostracion integradas (`Subsea Survey Divers`, `Reef Barracuda`, `Blue Grotto Cavern`).
- No se declaran capacidades de texto, razonamiento simbolico, tool calling, agentes ni audio.

## Casos de uso

- Monitorizacion de arrecifes y fauna marina: el detector YOLOv8 personalizado identifica especies y buceadores y genera una puntuacion de amenaza, util para vigilancia de areas protegidas o estudios de biodiversidad.
- Inspeccion de infraestructura subacuatica (tuberias, cascos, pilotes): la restauracion U-Net y el analisis de turbidez permiten evaluar visibilidad y calidad de imagen antes de revisiones manuales.
- Seguridad de buceadores: la deteccion de buceadores con YOLOv8 COCO y la segmentacion por zonas de profundidad de MiDaS ayudan a estimar su posicion relativa y detectar situaciones de riesgo.
- Analisis de calidad del agua: el motor Dark Channel Prior calcula visibilidad en metros y clasifica el entorno, lo que sirve para informes oceanograficos o estudios de turbidez costera.
- Procesado por lotes de archivos de camaras submarinas: la API permite enviar imagenes a `/api/enhance` y `/api/analyze-water` de forma automatizada para catalogar material de campo.
- Demostraciones y portafolio en web o LinkedIn: las tres escenas integradas y la consola web permiten probar el pipeline completo sin subir fichero, con despliegue en un Space de Hugging Face de 16 GB de RAM en CPU.
- Seguimiento de video en misiones de reconocimiento (segun el tag `video-tracking`; sin detalle de metodo en la informacion disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona metricas de calidad de imagen calculadas en tiempo de ejecucion (PSNR, SSIM, UIQM, UCIQE y EPS), pero no aporta valores numericos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM: no disponible de forma explicita. Los perfiles apuntan a un rango amplio: `lite` esta pensado para nubes de baja RAM (un solo YOLO a 640 px, mejora limitada a 960 px); `balanced` usa Marine + Diver a 960 px; `full` usa el conjunto completo en GPU local a 1280 px.
- GPU recomendadas: no disponible. `full` requiere GPU local; `balanced` y `lite` pueden ejecutarse en CPU.
- Cabe en GPU de consumo: previsiblemente si para `lite` y `balanced`, dado que el proyecto declara compatibilidad con Hugging Face Spaces de 16 GB de RAM en CPU; no se indican modelos concretos como RTX 4090.
- Opciones de despliegue: `docker compose`, script local (`scripts/run.ps1`, `scripts/run.sh`), servidor Flask con Gunicorn, Hugging Face Spaces (Docker), Render (blueprint `render.yaml`), Railway, Fly.io y Cloud Run, respetando la variable `$PORT`.
- Variables de entorno relevantes: `PORT`, `JALDRISHTI_PROFILE`, `MODEL_PATH`, `MODEL_URL` y `ENABLE_MIDAS` (desactivable para usar profundidad heuristica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JalDrishti | Restauracion y analisis de imagen subacuatica | no disponible | no aplica | MIT | Pesos en dataset `Meet-Jain-0170/JalDrishti`; repo de codigo en GitHub |
| U-Net clasica (Caffe) | Segmentacion de imagen | no disponible | no aplica | BSD | Pesos y codigo publicos |
| Global Underwater Image Restoration (basados en Dark Channel Prior) | Restauracion de imagen submarina | no disponible | no aplica | variable segun implementacion | Implementaciones publicas de investigacion |
| YOLOv8 (Ultralytics) | Deteccion de objetos | disponible por variante | no aplica | AGPL-3.0 (variantes abiertas) | Pesos y repositorio publicos de Ultralytics |
| MiDaS_small | Profundidad monocula | no disponible | no aplica | MIT | Pesos publicos en repositorios de Intel ISL |

La comparativa es aproximada: la model card de JalDrishti no publica parametros ni resultados de rendimiento, por lo que no se pueden ofrecer numeros lado a lado. En la misma categoria de pipeline de restauracion subacuatica, las alternativas suelen ser implementaciones academicas de Dark Channel Prior o redes tipo U-Net publicadas por separado; JalDrishti las empaqueta junto con deteccion, profundidad y una API web.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card. Al usar YOLOv8 COCO para buceadores y un detector marino personalizado sin detalle del dataset, el rendimiento en especies o condiciones no vistas en el entrenamiento puede degradarse.
- Riesgo de alucinacion: aplicable a la deteccion de objetos y a la puntuacion de amenaza, que es un calculo calibrado por reglas y no una salida verificada; las confidencias deben revisarse antes de tomar decisiones operativas.
- Limitaciones de contexto o idioma: no aplica en idioma; la profundidad con `MiDaS_small` es monocula y relativa, no metrica, y se pierde precision en escenas turbias o con poca luz.
- Licencia MIT: permite uso comercial y modificacion con atribucion. Las dependencias de YOLOv8 estan sujetas a la licencia de Ultralytics (AGPL-3.0 en las variantes abiertas), por lo que el conjunto de dependencias puede imponer restricciones adicionales si se redistribuye como servicio.
- Repositorio sin peso: el repo de Hugging Face mide 0.0 GB y los pesos no estan incluidos; hay que descargar `best_model.pth` del dataset o configurar `MODEL_URL`. Sin ello, la restauracion no funciona.
- Proyecto sin traccion publica: 0 descargas y 0 likes, creado y actualizado el 25 de diciembre de 2026, sin historial ni mantenimiento demostrado; no hay benchmarks ni evaluacion independiente.
- Dependencias pesadas (PyTorch, YOLOv8, OpenCV) no aptas para entornos serverless con limite de 250 MB; la consola esta pensada para contenedores.
- Las etiquetas de destino no incluyen modelos de lenguaje; no debe usarse para generacion de texto ni tareas fuera de vision subacuatica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Meet-Jain-0170/JalDrishti
- Dataset con pesos `best_model.pth`: https://huggingface.co/datasets/Meet-Jain-0170/JalDrishti
- Repositorio de codigo: https://github.com/[usuario]/JalDrishti (la model card deja `<your-username>` sin completar; no disponible la URL real)
- Crear un Space: https://huggingface.co/new-space
- Render: https://render.com
- Ultralytics (YOLOv8): https://github.com/ultralytics/ultralytics
- MiDaS: https://github.com/isl-org/MiDaS
