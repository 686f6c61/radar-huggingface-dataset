# anatolicvs/pi05-r2s-tidybot-tabletop-lora

## Resumen

`anatolicvs/pi05-r2s-tidybot-tabletop-lora` es un checkpoint de vision-language-action (VLA) obtenido mediante ajuste fino con LoRA del modelo base `pi05_base` de openpi (Physical Intelligence). El modelo controla un robot TidyBot —base movil, brazo Kinova Gen3 y pinza Robotiq 2F-85— en una escena de sobremesa simulada en MuJoCo con la tarea "put the tea tin in the goal area". El repositorio publica cuatro semillas de entrenamiento independientes (10.000 pasos cada una), cada una como checkpoint openpi completo con pesos y estadisticas de normalizacion.

El modelo se construye sobre la arquitectura pi0.5, que combina un backbone de lenguaje/vision Gemma 2B con un "action expert" que genera chunks de acciones de 10 pasos. El ajuste LoRA se aplica con rango 16 sobre Gemma 2B y rango 32 sobre el action expert, con batch 32 y tasa de aprendizaje pico de 5e-5 con decaimiento coseno. Los datos de entrenamiento son 390 episodios exitosos de un experto scriptado en la misma escena.

Su relevancia es metodologica: documenta un flujo real2sim2real reproducible (codigo, configuracion, lanzador Slurm y resultados de rollout por semilla) para evaluar la variabilidad entre semillas de un VLA ajustado con LoRA en robotica simulada. No es un modelo de proposito general ni ha sido validado en un robot fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5): backbone Gemma 2B + action expert, con LoRA (rango 16 en Gemma 2B, rango 32 en el action expert) |
| Parametros totales | No disponible (el checkpoint completo ocupa 6,3 GB por semilla; el numero de parametros no se indica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en el formato de openpi) |
| Idiomas soportados | No disponible (modelo de robotica; no se documenta soporte linguistico) |
| Licencia | Gemma Terms of Use (derivado de Gemma/PaliGemma); codigo openpi bajo Apache-2.0 |
| Formato de pesos | Checkpoint openpi (`params/` y `assets/` con estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi, un VLA que empareja un modelo de vision-lenguaje Gemma 2B con un modulo "action expert" que predice acciones en chunks de 10 pasos. El ajuste fino se realiza exclusivamente con LoRA: rango 16 sobre las capas de Gemma 2B y rango 32 sobre el action expert, lo que permite adaptar el modelo a una tarea concreta sin reentrenar el backbone completo.

El entrenamiento usa 390 episodios exitosos generados por un experto scriptado en la escena MuJoCo de sobremesa del TidyBot (dataset `anatolicvs/r2s-tidybot-tabletop-demos`). Se ejecutaron cuatro semillas independientes de 10.000 pasos cada una, con batch 32, tasa de aprendizaje pico de 5e-5 con decaimiento coseno y chunk de acciones de 10 pasos. El repositorio incluye el codigo (`real2sim2real/policy`), la configuracion `pi05_r2s_tidybot_lora`, el lanzador Slurm `slurms/r2s_pi05.sh` y los ficheros de resultado de rollout por semilla (31,4-31,6 KB cada uno) sobre estados iniciales no vistos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de acciones de robot en chunks de 10 pasos a partir de observaciones de dos camaras y del estado del robot.
- Control de una tarea especifica de manipulacion de sobremesa: colocar la lata de te en la zona objetivo.
- Percepcion visual integrada mediante el backbone Gemma 2B (procesamiento de imagenes de camara junto con el estado).
- Inferencia servida mediante el servidor de politicas de openpi (`python -m real2sim2real.policy.openpi_r2s serve`).
- Evaluacion reproducible por semilla sobre estados iniciales retenidos mediante `real2sim2real/policy/rollout.py`.
- No se documenta soporte de tool calling, agentes multi-paso, capacidades multilingues, modo de razonamiento explicito ni modalidades de audio.

## Casos de uso

- Evaluacion de variabilidad entre semillas en VLA: los cuatro checkpoints permiten medir la dispersion de rendimiento de un mismo ajuste LoRA con distinta inicializacion, usando los ficheros de `results/` como referencia.
- Reproduccion de experimentos real2sim2real: el repositorio incluye codigo, configuracion y lanzador Slurm, de modo que un grupo puede replicar el pipeline completo en su propio cluster.
- Punto de partida para ajuste fino en nuevas tareas de sobremesa: al ser un LoRA sobre `pi05_base`, sirve como inicializacion para tareas similares con el mismo robot y layout de camaras.
- Estudio de la transferencia simulacion-real: el modelo esta entrenado en MuJoCo con objetos del dataset R2S2R; sirve como linea base antes de intentar el despliegue fisico.
- Benchmark interno de politicas de manipulacion: permite comparar variantes de arquitectura o de datos contra una linea base documentada con 390 episodios y 10.000 pasos.
- Docencia e investigacion en robotica: el flujo completo (dataset, config, servidor, rollout) es un ejemplo autocontenido de ajuste LoRA de un VLA con presupuesto de computo acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros de resultado de rollout por semilla (`results/pi05_tidybot_main_seed0.json` a `seed3.json`) sobre estados iniciales retenidos, pero sus cifras no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint completo ocupa 6,3 GB en disco (16 ficheros), por lo que la inferencia en precision nativa requiere al menos esa huella mas el estado de ejecucion del servidor openpi.
- GPU recomendadas: no disponibles en la documentacion; el entrenamiento se ejecuto en un cluster con Slurm (job 26318537), sin especificar el modelo de GPU.
- Cabe en GPU de consumo: no confirmado; el tamano del checkpoint (6,3 GB por semilla) es compatible con GPUs de 16-24 GB, pero no se documenta una prueba.
- Opciones de despliegue: servidor de politicas de openpi (`real2sim2real.policy.openpi_r2s serve`) junto con el entorno MuJoCo de la escena. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/pi05-r2s-tidybot-tabletop-lora` | No disponible (checkpoint de 6,3 GB por semilla) | No disponible | Resultados de rollout por semilla en `results/`, cifras no publicadas en la model card | Gemma Terms of Use | Hugging Face, 4 semillas |
| `pi05_base` (openpi, Physical Intelligence) | No disponible en la informacion | No disponible | No disponible en la informacion | Gemma Terms of Use | Repositorio openpi |
| Otros VLA de robotica (p. ej. RT-2, OpenVLA) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion |

La comparativa con alternativas concretas no puede completarse con los datos proporcionados; la unica referencia directa es el checkpoint base `pi05_base` del que deriva.

## Limitaciones y advertencias

- Solo simulacion: la politica nunca se ha ejecutado en un robot fisico.
- Requiere exactamente las mismas dos camaras, el mismo layout de estado y la misma normalizacion que la escena de entrenamiento; cualquier cambio invalida el modelo.
- Tarea unica y muy acotada ("put the tea tin in the goal area"); no generaliza a otras tareas sin reentrenamiento.
- Licencia Gemma Terms of Use: el uso esta sujeto a las restricciones de la seccion 3.2, incluida la Gemma Prohibited Use Policy, y estas restricciones deben transmitirse a terceros que reciban los pesos.
- Los pesos son un derivado de Gemma/PaliGemma; el aviso legal y la copia de la licencia (`LICENSE_GEMMA.txt`, `NOTICE`) forman parte del repositorio.
- El estado del optimizador no se incluye, por lo que no es posible reanudar el entrenamiento desde estos checkpoints.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de accion y no de texto libre, el riesgo relevante es de acciones incorrectas fuera de la distribucion de entrenamiento.
- Los objetos 3D del dataset R2S2R estan bajo CC BY 4.0 y requieren atribucion al InSpatio Team; el modelo TidyBot de MuJoCo Menagerie esta bajo BSD-3-Clause.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/pi05-r2s-tidybot-tabletop-lora
- Dataset de demostraciones: https://huggingface.co/datasets/anatolicvs/r2s-tidybot-tabletop-demos
- Codigo (real2sim2real/policy): https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real/policy
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Dataset R2S2R (InSpatio Team): https://huggingface.co/datasets/inspatio/R2S2R
- MuJoCo Menagerie: https://github.com/google-deepmind/mujoco_menagerie
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
