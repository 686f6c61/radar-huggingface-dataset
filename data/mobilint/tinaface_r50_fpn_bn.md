# mobilint/TinaFace_R50_FPN_BN

## Resumen

TinaFace_R50_FPN_BN es un modelo de deteccion de rostros publicado por mobilint, derivado del proyecto vedadet de Media-Smart. Se trata de una implementacion del detector TinaFace con backbone ResNet-50 y cuello FPN con normalizacion por lotes, distribuida en formato ONNX y compilada para el runtime propietario MXQv7 de mobilint, orientado a sus aceleradores Aries-RB. El modelo resuelve la tarea de deteccion de caras en imagenes, incluyendo escenarios dificiles como caras pequenas, ocluidas o con variaciones de pose e iluminacion.

La relevancia de esta ficha es limitada pero concreta: no es un modelo generativo de proposito general, sino un detector especializado empaquetado para despliegue en hardware de mobilint. Su interes practico reside en que incluye una verificacion de release reproducible con metricas sobre WIDER FACE (hard AP 0.77903 sobre 3226 muestras) y un paquete MXQ listo para ejecutarse en los modos `single`, `multi`, `global4` y `global8` del runtime.

El repositorio ocupa aproximadamente 0.1 GB, el artefacto principal pesa 71411317 bytes y se publica bajo licencia Apache 2.0. No se dispone de informacion sobre idiomas, parametros totales ni datos de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinaFace con backbone ResNet-50 y FPN con BatchNorm (R50_FPN_BN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, deteccion de objetos) |
| Tipos de cuantizacion | no disponible (artefacto compilado en MXQv7; no se detallan niveles de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y MXQv7 (paquete compilado para runtime mobilint) |
| Tamano del artefacto | 71411317 bytes (SHA-256 d5455189b62dbe6428f0d66573b84a7d7796bfa45c7b2aa5f51a2543e0bf9909) |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Pipeline | object-detection (face-detection) |

## Arquitectura y entrenamiento

TinaFace es un detector de rostros de una sola etapa basado en un backbone ResNet-50 con cuello Feature Pyramid Network y normalizacion por lotes. La variante R50_FPN_BN corresponde a la configuracion estandar del repositorio vedadet de Media-Smart, que implementa el detector TinaFace original. La arquitectura combina caracteristicas multi-escala del FPN para detectar rostros de distintos tamanos, lo que explica su buen comportamiento en el subconjunto hard de WIDER FACE, donde predominan caras pequenas y ocluidas.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si se aplicaron tecnicas de ajuste fino adicionales. La model card indica unicamente la fuente original (vedadet) y que el paquete `aries-rb/` contiene el MXQ generado por la verificacion de release 1.5.1 con toolchain `2ce0bc8a4676`. La innovacion tecnica destacable no esta en el algoritmo sino en el empaquetado: el modelo se compila a MXQv7 con soporte para cuatro modos de ejecucion en el acelerador Aries-RB, y se reporta una retencion de precision del 99.947% respecto al modelo de referencia en la metrica hard AP.

## Capacidades

- Deteccion de rostros en imagenes, incluyendo caras pequenas, ocluidas y con pose variable.
- Salida de cajas delimitadoras con puntuacion de confianza por rostro detectado.
- Ejecucion en cuatro modos de runtime: `single`, `multi`, `global4` y `global8`, orientados a distintos esquemas de paralelizacion o lotes en el acelerador Aries-RB.
- Inferencia compilada para hardware mobilint mediante el formato MXQv7.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es exclusivamente un detector de objetos de una clase (rostro).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Control de acceso y verificacion de identidad en kioscos: el modelo detecta y localiza rostros en la imagen capturada antes de pasar el recorte a un modulo de reconocimiento facial, aprovechando su AP de 0.779 en el subconjunto hard de WIDER FACE para no perder caras en condiciones de iluminacion adversa.
- Analisis de aforo y conteo de personas en comercios: integrado en un pipeline de vision por camara, el detector localiza todas las caras del fotograma y un contador posterior estima ocupacion; los modos `multi` y `global4`/`global8` permiten procesar varios flujos o lotes en el acelerador Aries-RB.
- Anonimizacion automatica de rostros en videos y fotos: el detector genera las cajas necesarias para aplicar desenfoque o pixelado antes de publicar material audiovisual, cumpliendo requisitos de privacidad.
- Moderacion de contenido en plataformas UGC: deteccion de rostros para marcar imagenes que requieren revision humana o para aplicar politicas de exposicion de menores.
- Preprocesado para reconocimiento facial en sistemas de recursos humanos o control horario: el detector aísla cada rostro y lo recorta para alimentar un modelo de embeddings, reduciendo falsos positivos del reconocedor.
- Fotografia computacional en dispositivos edge: enfoque automatico, encuadre y deteccion de parpadeos o caras en el visor de camara, ejecutando el modelo compilado en hardware mobilint de bajo consumo.
- Analitica retail: medicion de trafico peatonal y tiempo de permanencia frente a escaparates mediante deteccion de rostros en secuencias de video, con inferencia en el propio dispositivo para evitar enviar imagenes a la nube.

## Benchmarks y rendimiento

La model card reporta una unica metrica de evaluacion sobre el conjunto de validacion de WIDER FACE (3226 muestras, protocolo `widerface/widerface-hard-ap@1`):

| Metrica | Valor |
|---|---|
| WIDER FACE hard AP | 0.77903 |
| Muestras evaluadas | 3226 |
| Retencion de hard AP tras compilacion | 99.947% |
| Release check | 1.5.1, run 20261205T091501Z-e6f2ecad |
| Toolchain | 2ce0bc8a4676 |

No se han publicado resultados de benchmarks adicionales (easy AP, medium AP, latencia o throughput) en la informacion disponible. Tampoco se ofrecen comparaciones numericas con otros detectores en la model card.

## Requisitos de hardware

- El modelo esta compilado en formato MXQv7 para el acelerador Aries-RB de mobilint; no se distribuye una version generica para GPU de proposito general en la informacion disponible.
- VRAM estimada: no disponible. El artefacto MXQ ocupa 71411317 bytes (aproximadamente 68 MB), por lo que el requisito de memoria del acelerador es reducido, pero no se detalla el consumo exacto en runtime.
- GPU recomendadas: no disponible para GPU convencionales. El despliegue previsto es sobre hardware Aries-RB de mobilint.
- Cabe en GPU consumer: no se puede confirmar; el formato MXQv7 no es ejecutable directamente en CUDA sin el runtime de mobilint. Existe un artefacto ONNX en el repositorio que podria ejecutarse en ONNX Runtime sobre CPU o GPU, pero no se detallan requisitos ni rendimiento para ese camino.
- Opciones de despliegue: runtime mobilint con soporte MXQv7 (modos `single`, `multi`, `global4`, `global8`); ONNX Runtime como alternativa para el artefacto ONNX, sin datos de rendimiento publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinaFace_R50_FPN_BN (este) | no disponible | no aplica | WIDER FACE hard AP 0.77903 | Apache 2.0 | Hugging Face (mobilint) y GitHub mblt-model-arxiv |
| TinaFace original (vedadet) | no disponible | no aplica | no disponible en esta ficha | no disponible | GitHub Media-Smart/vedadet |
| RetinaFace (R50) | no disponible | no aplica | no disponible en esta ficha | no disponible | Repositorios publicos |
| SCRFD | no disponible | no aplica | no disponible en esta ficha | no disponible | Repositorios publicos |

La comparativa se limita a senalar alternativas de la misma categoria (detectores de rostros de una etapa con backbone ResNet); no se dispone de cifras verificadas de los modelos alternativos en la informacion proporcionada, por lo que no se comparan numericamente.

## Limitaciones y advertencias

- El modelo esta empaquetado para el runtime propietario MXQv7 y el acelerador Aries-RB; su uso fuera de ese ecosistema requiere recurrir al artefacto ONNX, cuyo rendimiento no esta documentado.
- No se publican datos sobre sesgos: el comportamiento en distintos grupos demograficos, tonos de piel o condiciones de iluminacion no esta caracterizado en la model card.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, especialmente en el subconjunto hard donde el AP es 0.779.
- No se especifican limitaciones de resolucion de entrada, rango de tamanos de rostro soportados ni preprocesado requerido.
- La licencia Apache 2.0 permite uso comercial, pero el runtime de mobilint y el hardware Aries-RB pueden tener sus propias condiciones que no se detallan aqui.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos; conviene verificar la vigencia del toolchain y del formato MXQv7 antes de integrarlo en produccion.
- No hay informacion sobre el numero de descargas ni likes, lo que sugiere un uso comunitario muy limitado y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/TinaFace_R50_FPN_BN
- Repositorio de modelos mobilint (arxiv folder): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/face_detection/TinaFace_R50_FPN_BN
- Fuente original vedadet: https://github.com/Media-Smart/vedadet
