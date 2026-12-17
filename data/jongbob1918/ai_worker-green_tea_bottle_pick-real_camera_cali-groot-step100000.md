# jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-groot-step100000

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (fine-tuning) del modelo de robotica NVIDIA GR00T-N1.7-3B, entrenado por el usuario jongbob1918 para una tarea concreta de manipulacion: recoger una botella de te verde. El modelo parte de la base nvidia/GR00T-N1.7-3B (3.144 millones de parametros) y se ha especializado sobre un conjunto de datos propio de 557 episodios (141.581 fotogramas a 15 FPS) capturados en simulacion con camaras calibradas frente a fotografias reales.

La relevancia de este tipo de checkpoints es practica: demuestra el flujo de trabajo de ajuste fino de modelos de politica robotica (vision-lenguaje-accion) sobre tareas de pick-and-place en entornos simulados, con preprocesado de imagen por vista, congelacion de los backbones visual y de lenguaje y entrenamiento exclusivo del proyector y del modelo de difusion. El checkpoint exportado corresponde al paso 100.000 de un objetivo de 150.000.

Se trata de un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, orientado a reproducir una tarea especifica en simulacion y no a un uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de robotica basado en GR00T-N1.7 (vision-lenguaje-accion); proyector y modelo de difusion ajustados, backbones visual y de lenguaje congelados |
| Parametros totales | 3.144.016.000 (3,14 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en BF16) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,5 GB |
| Modelo base | nvidia/GR00T-N1.7-3B |
| Pipeline | robotics |
| Dataset de entrenamiento | jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali |

## Arquitectura y entrenamiento

El modelo se basa en GR00T-N1.7, la familia de modelos de robotica de NVIDIA con arquitectura vision-lenguaje-accion. En este ajuste fino se congelan los backbones visual y de lenguaje y se entrenan unicamente el proyector y el modelo de difusion que genera las acciones. El entrenamiento se realizo en BF16 con tamano de lote 8, sobre 557 episodios y 141.581 fotogramas a 15 FPS del conjunto "current camera-fit" (solo camara actual). La etiqueta `real_camera_cali` indica que las camaras y la apariencia de simulacion se ajustaron contra fotografias reales de referencia; los datos de entrenamiento son grabaciones de simulacion y el yaw de la botella quedo fijado en el nuevo dataset.

El preprocesado de imagen es especifico por camara: se aplica letterbox corregido por camara, un recorte aleatorio fraccional de 0,95 y color jitter durante el entrenamiento, y un recorte central por vista sin color jitter en inferencia. Las imagenes de las camaras de muneca ya incluyen su rotacion fija. El modelo espera tres entradas visuales: `cam_left_head`, `cam_left_wrist` y `cam_right_wrist`. Se requiere el tokenizador y los assets del procesador de Cosmos-Reason2-2B, ademas de mantener `inference_preprocessing.yaml` junto al checkpoint y usar los ajustes guardados del procesador. El snapshot de origen es workspace 49f6d31 / NVIDIA 83485ee4.

## Capacidades

- Generacion de acciones de robot para una tarea concreta de manipulacion (recoger una botella de te verde) a partir de observaciones visuales de tres camaras.
- Politica visomotora de tipo vision-lenguaje-accion condicionada por imagenes de camara de cabeza y de ambas munecas.
- Inferencia en simulacion con camaras calibradas y apariencia ajustada a referencias reales.
- Uso de configuracion de modalidad de robot suministrada (embodiment mapping incluido en el repositorio).
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes o multilingue; el modelo esta especializado en control robotico.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Recogida de objetos en simulacion: el modelo ejecuta la tarea de pick de una botella de te verde en el entorno simulado para el que fue entrenado, con las tres vistas de camara configuradas.
- Evaluacion de pipelines de ajuste fino de GR00T: sirve como referencia reproducible de un fine-tuning con backbones congelados y entrenamiento de proyector y difusion.
- Pruebas de calibracion de camaras sinteticas: permite comparar el rendimiento con camaras originales frente a camaras ajustadas (17/80 frente a 56/80 exitos en la evaluacion a 150.000 pasos).
- Investigacion en vision-lenguaje-accion: util como punto de partida para estudiar el efecto de la calibracion de camaras y el preprocesado por vista en tareas de manipulacion.
- Generacion de datos sinteticos de politica: el checkpoint puede emplearse para generar trayectorias en simulacion y analizar su transferibilidad.
- Docencia y prototipado en robotica: ejemplo practico de despliegue de un modelo de robotica con configuracion de modalidad y estadisticas de normalizacion incluidas.

## Benchmarks y rendimiento

La model card reporta una evaluacion A/B de camaras en simulacion a 150.000 pasos (no al checkpoint 100.000 exportado, que no fue evaluado por separado):

| Configuracion | Exitos | Total |
|---|---|---|
| Camaras originales | 17 | 80 |
| Camaras ajustadas (fitted) | 56 | 80 |

Condiciones: misma iluminacion ajustada, 40 posiciones x 2 repeticiones, inferencia sincrona de 30 segundos, exito definido como elevar al menos 0,005 m durante 0,5 s. No mide exito de retorno a posicion inicial. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 9,5 GB en safetensors (BF16), por lo que se requiere al menos ese orden de memoria para cargar los pesos, mas el tokenizador y procesador de Cosmos-Reason2-2B.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano (3,14 B en BF16) encaja en GPUs de datacenter (A100, H100) y previsiblemente en GPUs consumer de gama alta con suficiente VRAM, aunque no se documenta.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); el pipeline es `robotics` y requiere la configuracion de modalidad de robot y `inference_preprocessing.yaml` incluidos en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T-N1.7-3B fine-tune) | 3,14 B | no disponible | 56/80 con camaras ajustadas (a 150k pasos) | nvidia-open-model-license | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B (base) | 3,14 B | no disponible | no disponible | nvidia-open-model-license | Hugging Face |
| Otras alternativas de robotica VLA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una unica tarea (recoger una botella de te verde) y en un entorno simulado concreto; no es un modelo generalista.
- El yaw de la botella quedo fijado en el dataset de entrenamiento, lo que limita la generalizacion a orientaciones distintas.
- El checkpoint exportado (100.000 pasos) no fue evaluado por separado; los resultados reportados corresponden al paso 150.000.
- La evaluacion no mide exito de retorno a posicion inicial.
- Requiere assets externos (tokenizador y procesador de Cosmos-Reason2-2B) y el archivo `inference_preprocessing.yaml` junto al checkpoint.
- Los identificadores portables del dataset en `training_config.yaml` deben sustituirse por rutas locales descargadas.
- Riesgo de sobreajuste a la iluminacion y apariencia ajustadas; el rendimiento con camaras originales fue notablemente inferior (17/80).
- Licencia nvidia-open-model-license: revisar sus terminos antes de uso comercial.
- No se documentan sesgos, idiomas soportados ni riesgo de alucinacion en el sentido de modelos de lenguaje, al tratarse de un modelo de accion robotica.

## Enlaces

- Hugging Face: https://huggingface.co/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-groot-step100000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset: https://huggingface.co/datasets/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali
