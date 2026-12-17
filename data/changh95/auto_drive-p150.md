# changh95/auto_drive-p150

## Resumen

`auto_drive-p150` es un paquete de despliegue del modelo AutoDrive de la Autoware Foundation, publicado por el usuario `changh95`, que ejecuta el grafo ONNX original sobre una única tarjeta Tenstorrent Blackhole p150. AutoDrive es un modelo temporal de 10,6 millones de parámetros que, a partir de dos fotogramas consecutivos de una cámara frontal (t-1 y t), predice la distancia normalizada al objeto más cercano en la trayectoria (CIPO), la curvatura de la carretera y la probabilidad de que exista un CIPO. Forma parte de VisionPilot, el stack ADAS camera-only de la Autoware Foundation, y no tiene nodo propio en Autoware.

El interés de esta publicación no reside en el modelo en sí, sino en el empaquetado: es un ejemplo de cómo llevar un modelo de robótica pequeño y ya entrenado (derivado de `autowarefoundation/auto_drive`, entrenado con el Zenseact Open Dataset y un recorte central de 50 grados) a hardware acelerador no convencional mediante `tt-model-manager` y el runtime `tt-model`, exponiendo un servidor HTTP propio en el puerto 20000. El repositorio ocupa 5,8 GB e incluye los pesos fp32 sin modificar, el código del servidor y material de demostración.

Es relevante ahora porque muestra el patrón emergente de distribuir modelos de percepción para ADAS como contenedores listos para ejecutar sobre aceleradores específicos (en este caso, la malla `P150` de Tenstorrent), con una API HTTP propia en lugar de una API compatible con OpenAI, lo que simplifica la integración en pipelines de robótica y vehículos autónomos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal temporal de visión: backbone compartido sobre dos fotogramas consecutivos (t-1, t), cabeza de fusión y MLP de predicción |
| Parametros totales | 10,6 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de dos imágenes de 1024x512 píxeles) |
| Tipos de cuantizacion | No disponible; el paquete ejecuta el grafo ONNX fp32 con activaciones bf16 y acumulación fp32 en p150 |
| Idiomas soportados | No disponible (modelo de percepción visual, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX fp32 (empaquetado como contenedor `tt-model` con caché de kernels) |

## Arquitectura y entrenamiento

AutoDrive es una red de percepción temporal para conducción asistida. Procesa un par de fotogramas frontales consecutivos (t-1 y t) mediante un backbone compartido, una cabeza de fusión que combina ambas representaciones y un MLP final que produce tres salidas: `dist_normalized` (distancia normalizada al CIPO), `curvature_raw` (curvatura de la carretera) y `flag_logit` (logit de presencia de CIPO). La distancia en metros se obtiene como `150 * (1 - dist_normalized)` y la curvatura en 1/m como `0.21 * curvature_raw`, según las fórmulas documentadas en el paquete.

El modelo se entrenó con el Zenseact Open Dataset aplicando un recorte central de 50 grados de la cámara. La etiqueta de curvatura corresponde al ángulo de volante del conductor a través de un modelo de bicicleta. El paquete no modifica los pesos: ejecuta el mismo grafo ONNX fp32 que carga VisionPilot, pero sobre un único acelerador Tenstorrent Blackhole p150 con activaciones bf16 y acumulación fp32, capturando una traza por fotograma. No se documentan en la información disponible detalles sobre número de tokens, composición del dataset ni uso de RLHF o DPO (no aplica a un modelo de percepción).

## Capacidades

- Predicción de distancia al objeto más cercano en la trayectoria (CIPO) a partir de dos fotogramas consecutivos.
- Estimación de curvatura de la carretera (salida `curvature_raw` y `curvature_per_m`).
- Clasificación de presencia de CIPO mediante logit y probabilidad sigmoide (`flag_logit`, `flag_prob`).
- Procesamiento temporal: cada inferencia usa el par de fotogramas (t-1, t).
- Servidor HTTP propio con endpoints `POST /predict`, `GET /health`, `GET /info` y `GET /v1/models` (stub).
- Soporte opcional de homografía (`homography`, 9 números) para transformar fotogramas crudos a la resolución warped de 1024x512.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni capacidades multilingües: es un modelo de percepción visual especializado.

## Casos de uso

- Prototipado de ADAS camera-only: el modelo permite obtener distancia al vehículo u obstáculo precedente y curvatura de carretera a partir de una sola cámara frontal, sin necesidad de lidar ni radar, integrándose en un pipeline de investigación junto a Autoware.
- Procesamiento offline de grabaciones de conducción: al exponer un servidor HTTP en el puerto 20000, se pueden enviar pares de fotogramas de drives grabados y almacenar las predicciones para análisis posterior de comportamiento o validación de algoritmos.
- Demostraciones en vivo junto a Autoware: el paquete está pensado para ejecutarse en una p150 y alimentar visualizaciones de curvatura y distancia al CIPO, como se muestra en la demo con escenas de KITScenes Multimodal a 10 Hz.
- Validación de hardware Tenstorrent: sirve como caso de referencia para evaluar el rendimiento de la p150 en cargas de visión temporal y comparar la salida frame a frame con la ejecución fp32 en CPU (el paquete documenta que la p150 coincide con la CPU en la tabla de acuerdo).
- Investigación en percepción monocámara: el modelo de 10,6 M de parámetros es lo bastante pequeño para experimentar con variantes de recorte, homografías o preprocesado sin requerir grandes recursos de entrenamiento.
- Integración en pipelines de robótica con API HTTP: al no ser una API compatible con OpenAI, encaja en arquitecturas donde un orquestador envía pares de imágenes y recibe distancias, curvaturas y probabilidades en JSON, por ejemplo en un bucle de control a 10 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card incluye una comprobación de acuerdo sobre 12 escenas de KITScenes (4.210 fotogramas) que compara la curvatura predicha con la conducida según poses registradas: en carreteras rectas las salidas se mantienen cerca de la conducida (por encima de 0,01 1/m en el 2,2 % de 2.540 fotogramas rectos), mientras que en giros de intersección con radio inferior a 50 m la dirección conducida coincide solo en el 66 % de 637 fotogramas. No se proporcionan métricas estándar como MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM/accelerator: requiere una tarjeta Tenstorrent Blackhole p150 (malla `P150`). No se documenta el consumo de memoria del dispositivo.
- GPU recomendadas: no aplica; el paquete está empaquetado específicamente para p150. La ejecución en CPU es posible con el ONNX fp32 original (la model card menciona que la red fp32 en CPU produce las mismas salidas que la p150 frame a frame).
- Cabe en consumer GPU: no disponible; no se documenta soporte para GPUs de consumo.
- Opciones de despliegue: `tt serve changh95/auto_drive-p150` (requiere Tenstorrent CLI, Docker y hardware p150) o `tt-model serve changh95/auto_drive-p150`. El servidor escucha en el puerto 20000 (o el siguiente libre).
- Latencia y throughput: no se documentan cifras concretas. La model card indica que el primer arranque con caché de kernels vacía compila los kernels (aproximadamente un minuto según la sección de prerrequisitos, varios minutos según la sección de quickstart) y que los arranques posteriores están listos en unos segundos. La demo se ejecuta a 10 Hz sobre vídeo de 1280x720.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (percepción ADAS monocámara temporal) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El modelo sigue carriles marcados y se entrenó con carreteras de EE. UU. y China (AutoSteer) o con la flota ZOD (AutoDrive); en giros de intersección con radio inferior a 50 m solo coincide con la dirección conducida en el 66 % de los fotogramas evaluados.
- La curvatura se etiqueta a partir del volante del conductor mediante un modelo de bicicleta, por lo que hereda los sesgos de ese etiquetado.
- No es un modelo de lenguaje: no tiene capacidades de chat, razonamiento, tool calling ni multilingües.
- El servidor expone una API HTTP propia, no compatible con OpenAI; los clientes deben adaptarse al esquema de petición y respuesta documentado.
- Requiere hardware Tenstorrent p150 específico; no se documenta soporte para GPUs convencionales en este paquete.
- El primer arranque compila kernels y puede tardar varios minutos; la caché de kernels debe estar disponible para arranques rápidos.
- La licencia Apache 2.0 permite uso comercial, pero el material de demostración usa KITScenes Multimodal bajo CC BY-NC 4.0 con los términos de KITScenes, lo que restringe su uso a fines no comerciales.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones erróneas en escenarios fuera de distribución (carreteras no vistas, condiciones de iluminación adversas, giros cerrados).
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/changh95/auto_drive-p150
- Repositorio upstream AutoDrive: https://github.com/autowarefoundation/auto_drive
- Repositorio VisionPilot: https://github.com/autowarefoundation/vision_pilot
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- KITScenes Multimodal: https://kitscenes.com
- Demo en vídeo (MP4): https://huggingface.co/changh95/auto_drive-p150/resolve/main/media/auto_drive_p150_kitscenes_demo.mp4
- Póster de la demo: https://huggingface.co/changh95/auto_drive-p150/resolve/main/media/auto_drive_p150_kitscenes_demo.jpg
