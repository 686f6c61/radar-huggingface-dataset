# Dongkkka/k1_sonic_wbwam_pico_20K

## Resumen

WB-WAM PICO para K1 SONIC en el paso 20.000 es un checkpoint intermedio de un modelo de robotica desarrollado por el usuario Dongkkka, derivado por ajuste fino (finetune) del modelo base WB-WAM/WB-WAM-Pretrain-Midtrain. El modelo resuelve el problema de la generacion de acciones motoras para el robot humanoide ROBOTIS K1 en el simulador MuJoCo, concretamente en tareas de manipulacion de cajas (box handling). Se trata de un modelo de politica visomotora que combina percepcion RGB de la camara de cabeza con propiocepcion medida para predecir ventanas de accion de 32 pasos.

El modelo se construye sobre la familia WB-WAM, que integra emparejamiento de flujo (flow matching) sobre video y acciones, junto con una perdida de cinematica directa (forward kinematics). El checkpoint presentado corresponde al paso de optimizacion 20.000 de un post-entrenamiento sobre 90 episodios de simulacion del K1, lo que lo situa como un artefacto de investigacion intermedio mas que como un modelo listo para produccion. Su relevancia radica en que documenta el proceso de adaptacion de un modelo fundacional de robotica a una plataforma concreta (K1) y a un controlador especifico (SONIC).

El repositorio ocupa 12,0 GB y contiene los pesos en formato PyTorch (`.pt`), la configuracion resuelta, las estadisticas de normalizacion del split de entrenamiento y sumas de verificacion SHA256. La licencia es Apache 2.0. No se dispone de informacion sobre idiomas soportados ni sobre resultados de exito en tareas en bucle cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WB-WAM (world model con flow matching de video y acciones, perdida de cinematica directa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en `.pt`, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), mas `config.yaml`, `dataset_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo pertenece a la familia WB-WAM, un world model de robotica que emplea emparejamiento de flujo (flow matching) tanto sobre video como sobre acciones, complementado con una perdida de cinematica directa. El checkpoint parte de los pesos del PICO mid-training `midtrain/step_020560.pt` de la release upstream fijada y se post-entrena durante 20.000 pasos de optimizacion sobre 90 episodios de simulacion del robot ROBOTIS K1 en MuJoCo. La supervision cubre 29 canales de referencia articular mas las tasas de roll, pitch y yaw de la raiz, en el espacio de referencia formato G1 que utiliza el controlador K1 SONIC.

La entrada combina RGB de la camara de cabeza con propiocepcion medida. La salida es una ventana de accion de 32 pasos. Durante el entrenamiento se usaron palmas fijas en simulacion y los canales de dedos se enmascararon. La normalizacion y el layout de acciones quedan registrados en los metadatos incluidos (`dataset_stats.json` y `config.yaml`). En el paso 20.000, el script de entrenamiento registro una perdida de validacion de 0,0638 y un MSE de accion enmascarada de 0,0012 sobre una unica muestra reservada; se trata de metricas a nivel de muestra, no de exito en tarea.

## Capacidades

- Prediccion de acciones motoras para el robot humanoide ROBOTIS K1 en simulacion MuJoCo, con ventana de 32 pasos.
- Percepcion visomotora: consume RGB de camara de cabeza y propiocepcion medida.
- Control de 29 canales de referencia articular mas tasas de roll, pitch y yaw de la raiz en espacio de referencia G1.
- Manipulacion de cajas (box handling) como tarea objetivo del ajuste fino.
- Integracion con el controlador K1 SONIC y su mapeo de acciones especifico.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- Capacidades multilingues: no aplicable (modelo de robotica).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del pipeline visomotor descrito.

## Casos de uso

- Investigacion en aprendizaje por imitacion para humanoides: el checkpoint sirve como punto de partida reproducible para estudiar la adaptacion de un world model fundacional a una plataforma concreta (K1) mediante ajuste fino supervisado en simulacion.
- Evaluacion de world models con flow matching: permite analizar como se comporta la perdida de cinematica directa y el emparejamiento de flujo de video y acciones en una tarea de manipulacion de cajas con 90 episodios.
- Desarrollo de controladores en MuJoCo: se puede cargar junto al controlador K1 SONIC para probar politicas visomotoras en bucle abierto y comparar contra el checkpoint base de mid-training.
- Generacion de datos sinteticos de trayectorias: las ventanas de 32 pasos predichas pueden usarse para augmentar datasets de simulacion antes de un posterior ajuste fino o de un despliegue en hardware.
- Benchmarking de pipelines de robotica: al incluir configuracion resuelta, estadisticas de normalizacion y sumas SHA256, es util como referencia para validar la reproducibilidad de pipelines de entrenamiento WB-WAM.
- Estudio de generalizacion sim-a-real: aunque el exito en robot real no se ha medido, el checkpoint permite disenar experimentos controlados para evaluar la transferencia del espacio de acciones G1-format al K1 fisico.
- Docencia y prototipado en robotica: su licencia Apache 2.0 y su tamano manejable (12 GB) lo hacen adecuado para laboratorios que quieran experimentar con world models de robotica sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que se trata de un modelo de robotica y no de lenguaje. Las unicas metricas reportadas por el autor son de entrenamiento:

| Metrica | Valor | Contexto |
|---|---|---|
| Perdida de validacion | 0,0638 | Paso 20.000, una muestra reservada |
| MSE de accion enmascarada | 0,0012 | Paso 20.000, una muestra reservada |
| Exito en tarea en bucle cerrado | no medido | Segun el autor |
| Rendimiento en robot real | no medido | Segun el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 12,0 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos en precision completa, mas la memoria del VAE Wan y del codificador de texto (o embeddings precalculados).
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del checkpoint, se requiere una GPU con al menos 16-24 GB de VRAM para carga completa, aunque no se confirma.
- Cabe en GPU de consumo: no confirmado; probablemente en RTX 4090 (24 GB) si se carga en precision reducida, pero no hay dato oficial.
- Opciones de despliegue: el autor indica usar la factoria de modelos y el cargador de checkpoints upstream de WB-WAM, junto con el VAE Wan y el codificador de texto o embeddings compatibles. Tambien se requiere el controlador K1 SONIC y el mapeo de acciones para un rollout en simulacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se puede mencionar como referencia el modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dongkkka/k1_sonic_wbwam_pico_20K | no disponible | no disponible | Apache 2.0 | Hugging Face (15 descargas) |
| WB-WAM/WB-WAM-Pretrain-Midtrain (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de robotica comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 20.000 de un post-entrenamiento; no es un modelo final ni validado en tarea.
- Metricas de validacion calculadas sobre una unica muestra reservada, por lo que no son representativas del rendimiento global.
- El exito en tarea en bucle cerrado y el rendimiento en robot real no se han medido.
- Entrenado exclusivamente en simulacion MuJoCo con 90 episodios; riesgo elevado de brecha sim-a-real.
- Palmas fijas y canales de dedos enmascarados durante el entrenamiento: no se espera control fino de la mano.
- Dependencia estricta del controlador K1 SONIC, del mapeo de acciones y del espacio de referencia G1-format; no es portable directamente a otras plataformas sin reentrenamiento.
- Requiere el VAE Wan y el codificador de texto (o embeddings precalculados) del upstream, lo que anade dependencias y complejidad de despliegue.
- No se reportan sesgos, pero al ser un modelo de robotica no aplican las categorias habituales de sesgo linguistico; si aplican sesgos de distribucion de datos de simulacion.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion en robot real desaconseja su uso en produccion sin evaluacion adicional.
- No hay informacion sobre idiomas, cuantizaciones ni optimizaciones de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dongkkka/k1_sonic_wbwam_pico_20K
- Pesos upstream (WB-WAM Pretrain-Midtrain): https://huggingface.co/WB-WAM/WB-WAM-Pretrain-Midtrain/tree/01b66d7c83d9d14d9db09522f288305a89f12b15/midtrain
- Codigo WB-WAM: https://github.com/WB-WaM/WB-WAM-Official/tree/6a9bf12d6c36d42ec66ee2aa7235ea2058175c40
- Paper: https://arxiv.org/abs/2609.34199
