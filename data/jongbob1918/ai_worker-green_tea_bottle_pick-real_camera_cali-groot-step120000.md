# jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-groot-step120000

## Resumen

El modelo `jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-groot-step120000` es un ajuste fino (fine-tuning) del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario jongbob1918 en Hugging Face. Está especializado en una única tarea de manipulación robótica: recoger una botella de té verde con un brazo robótico, entrenado sobre 557 episodios simulados con éxito (141.581 fotogramas a 15 FPS) del dataset `jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali`.

Con 3.144 millones de parámetros totales, el modelo combina backbones de visión y lenguaje congelados con un proyector entrenable y un modelo de difusión para la generación de acciones. Los parámetros de cámara y la apariencia se ajustaron contra imágenes de referencia de cámara real, pero los datos de entrenamiento son exclusivamente simulados, no grabaciones reales de robot. El checkpoint se guardó en el paso 120.000 de optimización y, según el autor, aún no ha sido evaluado ni en el robot físico ni en un nuevo rollout de simulación.

Es relevante como ejemplo de flujo de trabajo de fine-tuning de modelos fundacionales de robótica para tareas concretas, y por su enfoque en la calibración de cámara y el preprocesado por vista (letterbox, recorte aleatorio del 0,95 y variación de color durante el entrenamiento; recorte central por vista sin variación de color en inferencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (modelo fundacional de robótica NVIDIA GR00T N1.7; backbones de visión y lenguaje congelados + proyector + modelo de difusión) |
| Parametros totales | 3.144.016.000 (~3,14 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, BF16 durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiqueta `license: other`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,5 GB |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Datos de entrenamiento | 557 episodios simulados con éxito, 141.581 fotogramas, 15 FPS |
| Entradas | cam_left_head, cam_left_wrist, cam_right_wrist |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robótica que integra backbones de visión y lenguaje (congelados durante el ajuste) con un proyector entrenable y un modelo de difusión que genera las acciones del robot. El entrenamiento se realizó con tamaño de lote 8 en precisión BF16, durante 120.000 pasos de optimizador (el autor indica que la ejecución local continúa hasta 150.000 pasos, con checkpoints en 100.000, 120.000 y 150.000).

Los datos provienen de 557 episodios simulados con éxito del dataset `ai_worker-green_tea_bottle_pick-real_camera_cali`, con 141.581 fotogramas a 15 FPS. Los parámetros de cámara y la apariencia se ajustaron contra imágenes de referencia de cámara real, aunque se trata de datos simulados y no de grabaciones reales. La orientación (yaw) de la botella es fija y los datasets antiguos Task655/Task656 no se mezclaron. El preprocesado incluye letterbox corregido por cámara, recorte aleatorio del 0,95 y variación de color durante el entrenamiento, y recorte central por vista sin variación de color en inferencia. El dataset ya incluye la rotación fija de la muñeca. El código fuente corresponde a NVIDIA 83485ee4 con configuración de robot Cyclo (instantánea de espacio de trabajo 49f6d31).

## Capacidades

- Generación de acciones robóticas para una tarea concreta de agarre y recogida de una botella de té verde.
- Procesamiento de tres vistas de cámara simultáneas: `cam_left_head`, `cam_left_wrist` y `cam_right_wrist`.
- Acondicionamiento por parámetros de cámara calibrados (letterbox y recorte por vista).
- Ajuste de apariencia a imágenes de cámara real mediante calibración de dominio.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modo de razonamiento extendido; es un modelo específico de política robótica.

## Casos de uso

- Recogida de botellas en entorno simulado: el modelo genera las acciones del brazo para agarrar una botella de té verde con orientación fija, entrenado sobre 557 episodios simulados con éxito, lo que lo hace adecuado para validar pipelines de manipulación antes de transferir a hardware real.
- Evaluación de transferencia sim-a-real: al haberse calibrado los parámetros de cámara y la apariencia contra imágenes reales, sirve como banco de pruebas para medir la brecha entre simulación y realidad en tareas de agarre.
- Integración en un stack de robótica con configuración Cyclo: el checkpoint incluye pesos de inferencia y metadatos de normalización y procesador, por lo que puede cargarse en el pipeline de NVIDIA GR00T con la configuración de robot Cyclo (instantánea 49f6d31).
- Generación de datos sintéticos de manipulación: los episodios simulados de 141.581 fotogramas a 15 FPS pueden reutilizarse para entrenar o evaluar políticas de agarre con yaw fijo.
- Investigación en preprocesado de visión para robótica: el modelo documenta un esquema concreto de letterbox por cámara, recorte aleatorio del 0,95 y variación de color en entrenamiento frente a recorte central sin variación en inferencia, útil como referencia reproducible.
- Base para fine-tuning de tareas relacionadas: al partir de GR00T-N1.7-3B con backbones congelados y proyector y difusión entrenables, puede servir de punto de partida para otras tareas de agarre con orientación fija.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el checkpoint aún no ha sido evaluado en el robot físico ni en un nuevo rollout de simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 9,5 GB en safetensors y el entrenamiento se realizó en BF16, lo que orienta a un requisito de al menos ~6-7 GB solo para pesos en BF16, más memoria para el procesador de Cosmos-Reason2-2B y las tres vistas de cámara.
- GPU recomendadas: no disponible; el autor no especifica hardware de entrenamiento ni de inferencia.
- Cabe en GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: no disponible; el modelo requiere los assets del procesador de Cosmos-Reason2-2B y la configuración de robot Cyclo, y no se documentan servidores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-groot-step120000 | 3,14 B | no disponible | Política robótica de agarre (botella de té verde) | nvidia-open-model-license | Hugging Face, 0 descargas, 0 likes |
| nvidia/GR00T-N1.7-3B (modelo base) | ~3 B | no disponible | Modelo fundacional de robótica generalista | nvidia-open-model-license | Hugging Face (modelo base oficial) |
| Otros fine-tunings de GR00T N1.7 | no disponible | no disponible | Tareas robóticas específicas | nvidia-open-model-license | no disponible |

El modelo base NVIDIA GR00T-N1.7-3B es la alternativa directa: mismo tamaño (~3 B) y misma licencia, pero generalista frente a la especialización en una única tarea de agarre con orientación fija. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos simulados (557 episodios, 141.581 fotogramas); no incluye grabaciones reales de robot, por lo que el rendimiento en hardware físico es incierto.
- El checkpoint no ha sido evaluado ni en el robot físico ni en un nuevo rollout de simulación, según el propio autor.
- La orientación (yaw) de la botella es fija: el modelo no generaliza a orientaciones arbitrarias del objeto.
- Requiere preservar `inference_preprocessing.yaml` y los ajustes del procesador guardados; un preprocesado incorrecto (letterbox, recorte por vista) degradará la inferencia.
- Depende de assets del procesador de Cosmos-Reason2-2B, que deben obtenerse por separado.
- El estado del optimizador no se incluye en el repositorio (permanece local), lo que limita la reanudación del entrenamiento.
- Licencia nvidia-open-model-license con etiqueta `license: other`: deben revisarse las restricciones de uso comercial y redistribución en el archivo LICENSE incluido.
- Sesgos conocidos, riesgo de alucinación en el sentido de generación de texto y limitaciones de idioma: no aplican o no están documentados, al ser un modelo de política robótica sin capacidades de lenguaje.
- Riesgo de sobreajuste a la apariencia calibrada contra imágenes de cámara real concretas; cambios de iluminación o de cámara pueden afectar al rendimiento.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-groot-step120000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali
- Licencia NVIDIA Open Model License: incluida en el repositorio (archivo LICENSE)
