# 5hadytru/so101_bench_G0.5_full_fine_tune

## Resumen

so101_bench_G0.5_full_fine_tune es un modelo de vision-lenguaje-accion (VLA) orientado a manipulacion robotica, publicado por el usuario 5hadytru como entrada oficial del modelo G0.5 en el benchmark SO-101 Bench: Accessible Spatial Manipulation. Se trata de un fine-tuning completo (todos los parametros) del modelo base g05-base de OpenGalaxea/G05 sobre el conjunto de entrenamiento simulado so101_bench_sim, generado en Isaac Lab con domain randomization. El checkpoint publicado corresponde al paso 25.600, el ultimo de la ejecucion.

El modelo resuelve el problema de control policial visual para un brazo robotico SO-101 de 6 articulaciones: dado un par de camaras (overhead y wrist) y el estado de las articulaciones, predice secuencias de acciones en chunks de 32 pasos. Su relevancia radica en que proporciona una referencia reproducible y con presupuesto de computo equiparable (36 h en 4x A100-80GB) para comparar metodos VLA en tareas de manipulacion espacial accesible, y en que demuestra que un fine-tuning completo sobre un VLA preentrenado converge rapidamente en el regimen simulado.

La ficha tecnica disponible no detalla el numero de parametros totales ni la longitud de contexto en tokens del backbone, por lo que esos datos se marcan como no disponibles. El repositorio ocupa 7,3 GB y los pesos se distribuyen como un state dict de PyTorch (`model_state_dict.pt`), no en safetensors ni GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en G0.5, con ActionCodec autorregresivo y cabeza de flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (memoria visual de 6 frames por camara, 1 s de separacion) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bf16; no se documentan pesos cuantizados) |
| Idiomas soportados | no disponible (modelo orientado a acciones roboticas, no a texto libre) |
| Licencia | G0.5 Community License (no comercial + licencia de patentes limitada) |
| Formato de pesos | PyTorch state dict (`checkpoints/model_state_dict.pt`) |
| Entradas | 2 camaras 640x480 (`overhead` -> slot exterior, `wrist` -> slot wrist_right), estado de 6 articulaciones |
| Salidas | Chunks de 32 acciones, 6 articulaciones en unidades LeRobot |
| Paso de checkpoint | 25.600 (final de la ejecucion) |
| Tamano del repositorio | 7,3 GB |

## Arquitectura y entrenamiento

El modelo parte de g05-base de OpenGalaxea/G05 (commit e312be8) y aplica un fine-tuning completo de todos los parametros. La receta combina un ActionCodec autorregresivo que tokeniza las acciones con una cabeza de flow matching, siguiendo el codigo OpenGalaxea/GalaxeaVLA (commit 89f2322) con las configuraciones de datos y tarea de SO-101 Bench, derivadas de la receta `so100` del repositorio con el dataset mapeado explicitamente. El entrenamiento uso AdamW con LR 8e-5, betas (0.9, 0.95), weight decay 0.01, 1.000 pasos de warmup, chunks de accion de 32 pasos, batch global de 128 (16 por GPU x 4 GPUs x 2 de acumulacion), AdamW de 8 bits y vision activation checkpointing.

Los datos provienen de so101_bench_sim (revision 3423375, formato LeRobot v3.0): 3.629 episodios y 1.996.120 frames a 30 fps, simulados en Isaac Lab con domain randomization. Las camaras se mapean a los slots de G0.5 (`overhead` a exterior, `wrist` a wrist_right, omitiendo wrist_left como en la receta SO-100). El estado y las acciones son 6 articulaciones normalizadas q01/q99 con estadisticas en `dataset_stats.json`, y la memoria visual usa 6 frames por camara separados 1 s, coincidiendo con el preentrenamiento de g05-base. La ejecucion duro 25.600 pasos (3,28 M muestras, aproximadamente 1,6 epocas de frames) en 4x A100-SXM4-80GB durante unas 34 h, dentro del presupuesto de 36 h de SO-101 Bench.

## Capacidades

- Generacion de acciones roboticas para un brazo SO-101 de 6 articulaciones a partir de observaciones visuales y de estado.
- Control visomotor con dos camaras (vista cenital y muneca) y memoria visual de 6 frames por camara.
- Ejecucion autorregresiva con replanificacion cada 15 pasos.
- Generalizacion a objetos vistos, objetos no vistos de clases vistas y clases no vistas, segun el conjunto de validacion.
- Robustez parcial a fondos aleatorizados y colores de robot aleatorizados (aproximadamente la mitad de los episodios de validacion).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, dialogo multilingue, vision general, audio ni modo thinking.

## Casos de uso

- Evaluacion reproducible de metodos VLA: el checkpoint sirve como entrada de referencia G0.5 en SO-101 Bench, permitiendo comparar nuevas recetas bajo el mismo presupuesto de computo de 36 h y el mismo protocolo de validacion de 39 episodios.
- Investigacion en manipulacion espacial accesible: util para estudiar generalizacion a objetos y clases no vistas en un entorno simulado con domain randomization, usando los splits seen/unseen del conjunto `real_gr00t_val_v2`.
- Desarrollo de politicas para robot de bajo coste SO-101: el modelo produce acciones de 6 articulaciones en unidades LeRobot directamente consumibles por el stack LeRobot, lo que facilita prototipos en laboratorios con hardware economico.
- Estudio de memoria visual en VLA: al fijar 6 frames por camara con 1 s de separacion, permite analizar el impacto de la memoria temporal en tareas de manipulacion con oclusiones.
- Servido local para experimentos: el servidor `scripts/g05_server.py` con modo autorregresivo y replanificacion cada 15 pasos permite desplegar el modelo en una RTX 3090 con aproximadamente 0,6 s por chunk en bf16 y atencion SDPA.
- Base para fine-tuning posterior: al ser un fine-tuning completo sobre g05-base, puede reutilizarse como inicializacion para nuevas tareas simuladas o para transferencia a configuraciones de camara y robot similares.
- Analisis de curvas de entrenamiento: los checkpoints intermedios (2k a 24k) documentados en la model card permiten estudiar la estabilidad del aprendizaje en regimen simulado.

## Benchmarks y rendimiento

Validacion en SO-101 Bench sim sobre 39 episodios de `real_gr00t_val_v2` (13 por split: objetos vistos, objetos no vistos de clases vistas y clases no vistas), en modo autorregresivo con replanificacion cada 15 pasos y memoria de 6 frames.

| Paso | 2k | 4k | 6k | 8k | 10k | 12k | 14k | 16k | 18k | 20k | 22k | 24k | 25,6k |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Exitos / 39 | 19 | 22 | 22 | 23 | 21 | 19 | 22 | 18 | 23 | 18 | 19 | 19 | 21 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de esta tabla de validacion. No hay datos de MMLU, HumanEval, GSM8K ni de comparacion numerica con otros VLA en la model card.

## Requisitos de hardware

- Entrenamiento: 4x A100-SXM4-80GB, batch global 128 con AdamW de 8 bits y vision activation checkpointing, aproximadamente 34 h para 25.600 pasos.
- Inferencia: la model card reporta aproximadamente 0,6 s por chunk en una RTX 3090 en bf16 con atencion SDPA.
- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de pesos ocupa 7,3 GB, por lo que un checkpoint en bf16 requiere del orden de esa cifra mas overhead de activaciones y memoria visual.
- GPU consumer: cabe en RTX 3090 segun la medicion del autor; no se documentan pruebas en GPUs de menor VRAM.
- Despliegue: servidor propio `scripts/g05_server.py` del repositorio GalaxeaVLA, con `--mode ar --replan_steps 15`; evaluacion con `scripts/molmoact2_eval.py`.
- Opciones tipo vLLM, llama.cpp, Ollama o TGI: no disponibles; el modelo no es un LLM de texto y se sirve con el stack especifico de GalaxeaVLA.
- Throughput: no disponible mas alla de la latencia por chunk en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SO-101 Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_bench_G0.5_full_fine_tune | no disponible | memoria visual 6 frames/camara | 21/39 exitos en el paso final | G0.5 Community (no comercial) | Hugging Face |
| OpenGalaxea/G05 (g05-base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros entries de SO-101 Bench | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | mencionados en el paper, sin datos aqui |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa se limita al resultado de validacion de este checkpoint.

## Limitaciones y advertencias

- Licencia no comercial: es una obra derivada de G0.5 bajo la G0.5 Community License Agreement (non-commercial + limited patent license); el uso comercial requiere licencia aparte.
- El modelo no esta respaldado por Galaxea; la denominacion G0.5 se usa solo para describir la base.
- Entrenado exclusivamente en simulacion (Isaac Lab) con el conjunto so101_bench_sim; no se documenta validacion en robot real.
- Rendimiento plano durante el entrenamiento: entre 18 y 23 exitos de 39 en todos los checkpoints, con 21 en el paso final; el checkpoint oficial es el ultimo, no el pico de validacion.
- El conjunto de validacion tiene solo 39 episodios, lo que limita la significacion estadistica de las diferencias entre checkpoints.
- No se documentan sesgos sociales, pero al ser un modelo visomotor puede heredar sesgos de los datos simulados y de la apariencia de los objetos y fondos de entrenamiento.
- Riesgo de fallo en escenarios fuera de distribucion: objetos, iluminacion, camaras o robots distintos de los simulados pueden degradar el exito.
- Dependencia de un stack concreto: requiere GalaxeaVLA, configuraciones de tarea SO-101 Bench y mapeo explicito de camaras y articulaciones.
- Idiomas soportados no disponibles; no es un modelo de dialogo ni de generacion de texto libre.
- No se documentan cuantizaciones oficiales ni formatos alternativos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/5hadytru/so101_bench_G0.5_full_fine_tune
- Modelo base: https://huggingface.co/OpenGalaxea/G05
- Dataset de entrenamiento: https://huggingface.co/datasets/5hadytru/so101_bench_sim
- Paper SO-101 Bench: https://huggingface.co/papers/2610.36420
- Pagina del proyecto SO-101 Bench: https://so101-bench.github.io/
- Codigo SO-101 Bench: https://github.com/5hadytru/so101_bench
- Codigo GalaxeaVLA: https://github.com/OpenGalaxea/GalaxeaVLA
- Pagina del proyecto G0.5: https://opengalaxea.github.io/G05/
- Licencia G0.5: https://huggingface.co/5hadytru/so101_bench_G0.5_full_fine_tune/blob/main/LICENSE-G0.5
