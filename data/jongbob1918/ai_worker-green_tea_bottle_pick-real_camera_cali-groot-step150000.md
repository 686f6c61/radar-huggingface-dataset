# jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-groot-step150000

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario jongbob1918, orientado a una tarea muy concreta: la recogida de una botella de te verde en un entorno simulado con camaras calibradas frente a fotografias reales. Se trata de un checkpoint de la iteracion 150.000 de entrenamiento, derivado de un dataset propio de 557 episodios (141.581 fotogramas a 15 FPS) con datos de simulacion.

El modelo pertenece a la familia Gr00tN1d7 y se distribuye en formato safetensors con un total de 3.144.016.000 parametros, un tamano de repositorio de 9,5 GB y licencia nvidia-open-model-license. La relevancia practica es limitada fuera de su dominio: es un artefacto de investigacion reproducible para evaluar politicas de manipulacion robotica en simulacion, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (modelo de robotica de NVIDIA, base GR00T-N1.7-3B) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B y se ha ajustado por transferencia (finetune) sobre un dataset de simulacion de 557 episodios con 141.581 fotogramas a 15 FPS. Durante el entrenamiento se congelaron los backbones visual y de lenguaje, y solo se ajustaron el proyector y el modelo de difusion. El entrenamiento se realizo en BF16 con tamano de batch 8 y un objetivo de 150.000 pasos de optimizador, con checkpoints en 100.000, 120.000 y 150.000; este export corresponde al ultimo.

Las entradas son tres camaras: cam_left_head, cam_left_wrist y cam_right_wrist. El preprocesado incluye letterbox corregido por camara, recorte aleatorio fraccional de 0,95 y color jitter durante el entrenamiento; en inferencia se aplica un recorte central por vista sin color jitter. Las imagenes de muneca ya incorporan su rotacion fija. La etiqueta "real_camera_cali" indica que las camaras y la apariencia de simulacion se ajustaron contra fotografias reales de referencia, aunque los datos de entrenamiento siguen siendo grabaciones de simulacion. El guinado (yaw) de la botella se fijo en el nuevo dataset.

## Capacidades

- Generacion de trayectorias de manipulacion robotica para la tarea especifica de recoger una botella de te verde.
- Procesamiento multimodal de tres vistas de camara (cabeza izquierda y dos munecas).
- Control de politica de accion condicionada por observaciones visuales y configuracion de modalidad del robot.
- Soporte de inferencia sincrona con ventana de 30 segundos segun la evaluacion reportada.
- No se documentan capacidades de lenguaje natural, tool calling, agentes, razonamiento multi-paso ni multilingueismo.

## Casos de uso

- Evaluacion de politicas de recogida en simulacion: el checkpoint sirve para medir tasas de exito de agarre y elevacion en un banco de pruebas reproducible con 40 posiciones y 2 repeticiones.
- Investigacion en transferencia sim-a-real: al calibrar camaras y apariencia contra fotografias reales, permite estudiar la brecha entre simulacion y realidad antes de desplegar en hardware.
- Comparacion de checkpoints: los checkpoints 100.000, 120.000 y 150.000 permiten analizar la evolucion del rendimiento con el numero de pasos de optimizador.
- Reproduccion de experimentos: la inclusion de pesos, procesador, estadisticas de normalizacion, mapeo de embodiment y configuracion de entrenamiento facilita replicar el ajuste fino.
- Desarrollo de pipelines de robotica con GR00T: sirve como ejemplo de configuracion de modalidades y preprocesado por camara para integrarse en un stack de control robotico.
- Docencia y formacion: util como caso practico de fine-tuning de un modelo fundacional de robotica con backbones congelados.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Camaras originales (simulacion, 150.000 pasos) | 17/80 exitos |
| Camaras ajustadas (simulacion, 150.000 pasos) | 56/80 exitos |

La evaluacion se realizo en simulacion con iluminacion ajustada, 40 posiciones x 2 repeticiones, inferencia sincrona de 30 segundos y exito definido como elevar al menos 0,005 m durante 0,5 segundos. No mide exito de retorno a posicion inicial. El checkpoint de 100.000 pasos no se evaluo por separado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.144.016.000 parametros en BF16 el peso ronda los 6,3 GB, por lo que se requiere al menos una GPU con 8-12 GB de VRAM para cargar pesos y buffers de inferencia.
- GPU recomendadas: no disponible; por tamano, GPUs de gama alta como A100, H100 o RTX 4090 son adecuadas, aunque no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12 GB o mas, aunque no esta confirmado en la documentacion.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI); el modelo usa el stack de NVIDIA GR00T y requiere los assets del tokenizer/procesador de Cosmos-Reason2-2B.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GR00T-N1.7-3B finetune) | 3.144.016.000 | no disponible | 56/80 con camaras ajustadas | nvidia-open-model-license | Hugging Face |
| nvidia/GR00T-N1.7-3B (base) | no disponible | no disponible | no disponible | nvidia-open-model-license | Hugging Face |
| Otros finetunes de GR00T | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo cubre la tarea de recoger una botella de te verde en simulacion; no generaliza a otras tareas sin reentrenamiento.
- Datos de entrenamiento exclusivamente de simulacion, aunque calibrados contra fotografias reales; el rendimiento en robot real no esta medido.
- El guinado de la botella se fijo en el dataset, lo que limita la variabilidad de orientacion aprendida.
- La evaluacion no mide el exito de retorno a posicion inicial.
- Requiere los assets del tokenizer/procesador de Cosmos-Reason2-2B, no incluidos en el repositorio.
- Los identificadores de dataset portables en training_config.yaml deben sustituirse por rutas locales descargadas.
- Licencia nvidia-open-model-license: revisar restricciones de uso comercial antes de produccion.
- Riesgo de sobreajuste al entorno simulado y a la configuracion de camaras especifica.
- Cero descargas y cero likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali-groot-step150000
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset: https://huggingface.co/datasets/jongbob1918/ai_worker-green_tea_bottle_pick-real_camera_cali
