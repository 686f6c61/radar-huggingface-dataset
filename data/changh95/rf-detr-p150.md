# changh95/rf-detr-p150

## Resumen

RF-DETR-p150 es un paquete de despliegue del modelo RF-DETR-Base (RF-DETR-B) de Roboflow, un detector de objetos en tiempo real basado en transformer con 29,0 millones de parametros, entrenado sobre el conjunto COCO. El paquete lo publica el usuario changh95 y no modifica los pesos originales: lo que anade es la infraestructura para ejecutar el modelo sobre aceleradores Tenstorrent p150 mediante ttnn y tt-metal, con un servidor HTTP propio que expone el endpoint `/predict`.

El modelo resuelve deteccion de objetos en imagenes estaticas para las 80 categorias de COCO. Recibe una imagen PNG o JPEG, la reescala a 560x560 y devuelve cajas etiquetadas y puntuadas en las coordenadas de píxel de la imagen original. Su interes actual reside en que demuestra el port a hardware Tenstorrent de un detector transformer de ultima generacion, con latencias de inferencia del orden de 3 ms por imagen en el dispositivo.

La ficha describe tanto el modelo subyacente (arquitectura, entrenamiento y capacidades de RF-DETR-B) como el empaquetado especifico para p150, que condiciona fuertemente los requisitos de hardware, el formato de despliegue y el tipo de API disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection transformer (DETR) con backbone DINOv2-S/14, atencion ventaneada, proyector C2f, seleccion de queries en dos etapas y decodificador de 3 capas con atencion deformable y 300 object queries |
| Parametros totales | 29,0 M (RF-DETR-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 560x560 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las etiquetas son las 80 clases de COCO en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos originales de `Roboflow/rf-detr-base` en el commit `7b95b089`; el paquete se distribuye como imagen Docker con manifiesto de tt-model-manager 0.1.0 (schema 5.1) |

## Arquitectura y entrenamiento

RF-DETR-B es un detector tipo DETR que combina un backbone DINOv2-S/14 con atencion ventaneada, un proyector C2f que adapta las caracteristicas del backbone, un mecanismo de seleccion de queries en dos etapas y un decodificador de 3 capas con atencion deformable sobre 300 object queries. La imagen de entrada se deforma a 560x560 y el modelo emite, para cada query, logits sobre las clases y una caja normalizada en formato cx, cy, w, h. La salida final se filtra por umbral de confianza (sigmoide del mejor logit de clase) y se ordena por puntuacion.

El entrenamiento se realizo sobre COCO, segun indica la model card original referenciada. El paquete de changh95 no reentrena ni modifica los pesos: el commit `7b95b089` de `Roboflow/rf-detr-base` se descarga en tiempo de despliegue y se ejecuta mediante kernels compilados para el dispositivo p150. La innovacion tecnica del paquete es de infraestructura: port del grafo a ttnn/tt-metal, servidor HTTP con preprocesado en CPU del host (decodificacion, redimensionado y normalizacion) e inferencia en el acelerador, con tiempos desglosados por etapa en cada respuesta.

## Capacidades

- Deteccion de objetos en imagenes estaticas para las 80 categorias de COCO, una imagen por peticion.
- Salida con etiqueta, `label_id` de COCO, puntuacion y caja en píxeles de la imagen original, ademas de la caja normalizada cx, cy, w, h.
- Umbral de confianza configurable (`threshold`, 0 a 1, por defecto 0,5) y limite de detecciones (`max_detections`, 1 a 300, por defecto 100).
- Opcion `return_raw` para obtener los logits [300][91] y las cajas normalizadas [300][4] de todas las queries, util para postprocesado propio.
- Entrada de hasta 8192 px por lado y 32 MB, con soporte de prefijo `data:image/...;base64,`.
- Endpoints de estado `GET /health` y `GET /info`; `GET /v1/models` es un stub, no una API de chat compatible con OpenAI.
- API Python equivalente (`rf_detr.RFDETRBase`) descrita en `code/PYTHON.md`, con ejemplo en `examples/quickstart.py`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni conversacion multi-turno.

## Casos de uso

- Etiquetado offline de colecciones de imagenes: el modelo procesa una imagen por peticion y devuelve cajas en coordenadas originales, lo que permite generar preanotaciones para revision humana en pipelines de anotacion.
- Prototipado de sistemas de vision en produccion sobre hardware Tenstorrent: el servidor HTTP con latencias desglosadas por etapa facilita medir el coste real de preprocesado, inferencia y postprocesado antes de escalar.
- Analisis de imagenes en entornos de investigacion: la opcion `return_raw` expone los logits y cajas de las 300 queries, lo que permite estudiar calibracion, solapamiento de queries y comportamiento del umbral.
- Deteccion en aplicaciones de vigilancia o monitorizacion con categorias COCO (personas, vehiculos, animales, mobiliario): el modelo cubre las 80 clases estandar y devuelve puntuaciones para filtrar falsos positivos.
- Clasificacion y localizacion en herramientas de accesibilidad o analisis de documentos fotografiados, aprovechando la entrada de hasta 8192 px por lado para preservar detalle en imagenes de alta resolucion.
- Benchmarking de aceleradores: comparar el rendimiento de p150 frente a GPU en un detector transformer pequeno y bien definido, con tiempos medidos por el propio servidor en cada respuesta.
- Integracion en servicios internos mediante el endpoint `/predict` con payload JSON base64, sin dependencia de APIs propietarias ni de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye medidas de latencia del servidor para la imagen de demostracion (640x480): decodificacion 13,46 ms, preprocesado 3,94 ms, inferencia 3,28 ms, postprocesado 0,34 ms y total 21,03 ms. No se aportan cifras de mAP ni comparaciones con otros detectores.

## Requisitos de hardware

- Acelerador Tenstorrent p150 obligatorio (mesh `P150`); el paquete no esta pensado para GPU ni CPU.
- VRAM estimada: no aplica; el modelo se ejecuta en la memoria del dispositivo Tenstorrent. El repositorio ocupa 11,2 GB, aunque los pesos se descargan aparte en el arranque.
- GPU recomendadas: no disponible; no se soportan GPU en este paquete.
- No cabe en GPU de consumo porque no se distribuye para CUDA; para ese caso habria que usar el repositorio original `roboflow/rf-detr`.
- Despliegue mediante `tt serve changh95/rf-detr-p150` (Tenstorrent CLI, instalable con `uv tool install tenstorrent`) o `tt-model serve changh95/rf-detr-p150`; requiere Docker y compila kernels en el primer arranque, lo que tarda varios minutos.
- Servidor HTTP en el puerto 20000 (o el siguiente libre); la API Python requiere una build local de ttnn sobre el commit de tt-metal indicado en Provenance con el parche `patches/tt-metal-8b98410.local.patch`.
- Latencia observada en la demo: 21,03 ms totales por imagen, de los cuales 3,28 ms corresponden a inferencia en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Hardware | API |
|---|---|---|---|---|---|
| RF-DETR-p150 (este paquete) | 29,0 M | 560x560 | Apache 2.0 | Tenstorrent p150 | HTTP propio `/predict` |
| Roboflow/rf-detr-base (original) | 29,0 M | 560x560 | Apache 2.0 | GPU/CPU | Python (PyTorch) |
| DETR clasico (ResNet-50) | ~41 M | variable | Apache 2.0 | GPU/CPU | Python (PyTorch) |
| YOLOv8n | ~3,2 M | 640x640 | AGPL-3.0 | GPU/CPU | Python, ONNX, CLI |

Los datos de DETR clasico y YOLOv8n son de referencia general y no provienen de la informacion proporcionada; no se dispone de comparaciones de precision entre ellos y RF-DETR en esta ficha. La diferencia principal del paquete p150 frente al original es el backend de ejecucion y la interfaz HTTP, no el modelo.

## Limitaciones y advertencias

- Solo detecta las 80 categorias de COCO; cualquier objeto fuera de ese vocabulario no se etiquetara correctamente.
- Entrada de una sola imagen por peticion; no hay procesamiento por lotes ni video en la API descrita.
- El preprocesado (decodificacion, redimensionado y normalizacion) se ejecuta en CPU del host, por lo que el rendimiento depende tambien del host y no solo del acelerador.
- La imagen se deforma a 560x560 sin mantener la relacion de aspecto, lo que puede degradar la deteccion en imagenes muy alargadas.
- Requiere hardware Tenstorrent p150; no es desplegable en GPU de consumo ni en entornos cloud convencionales sin ese acelerador.
- El primer arranque compila kernels y tarda varios minutos; el servidor devuelve 503 mientras esta arrancando.
- No es una API compatible con OpenAI: `GET /v1/models` es un stub y el payload de `/predict` es propio del modelo.
- Riesgo de alucinacion en el sentido de detecciones falsas con puntuaciones altas en imagenes fuera de dominio; el umbral por defecto de 0,5 no esta calibrado para todos los escenarios.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base y de las dependencias de tt-metal/ttnn, que conviene revisar por separado.
- No se han publicado evaluaciones de sesgo ni de robustez para este paquete; la model card remite a la del modelo original para detalles de entrenamiento y evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/rf-detr-p150
- Modelo base: https://huggingface.co/Roboflow/rf-detr-base
- Paper: https://arxiv.org/abs/2511.09554
- Codigo original: https://github.com/roboflow/rf-detr
- Port a Tenstorrent: https://github.com/changh95/tt-RF-DETR
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- API Python: `code/PYTHON.md` dentro del repositorio
- Ejemplo: `examples/quickstart.py` dentro del repositorio
- Parche tt-metal: `patches/tt-metal-8b98410.local.patch` dentro del repositorio
