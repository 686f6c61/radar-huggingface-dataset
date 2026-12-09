# 5hadytru/so101_bench_InternW0-Delta

## Resumen

SO-101 Bench: InternW0-Δ full fine-tune es un modelo de accion mundial (world-action model) para control robotico, publicado por el usuario 5hadytru como parte del proyecto SO-101 Bench, un banco de pruebas de manipulacion espacial accesible. Se trata de un ajuste fino completo del checkpoint base InternRobotics/InternW0-Delta-Base sobre el conjunto de datos de teleoperacion simulado `so101_bench_sim`, compuesto por 3.629 episodios y 1.996.120 fotogramas capturados con camaras cenital y de muneca.

El modelo combina un experto de video derivado de Wan2.2-TI2V-5B con un experto de accion de 1.200 millones de parametros y un VLM RynnBrain1.1-2B, lo que da lugar a una arquitectura multimodal orientada a la prediccion de acciones roboticas a partir de observaciones visuales. Genera trozos de 32 acciones a 30 Hz expresadas como objetivos articulares absolutos de 6 dimensiones en unidades LeRobot, de los cuales se ejecutan 16 por cada replanificacion.

Su relevancia radica en que acompana a un paper (arXiv:2610.36420) y a un banco de evaluacion abierto para el robot SO-101, un brazo de bajo coste, y demuestra que es posible ajustar un modelo de accion mundial de gran tamano en hardware asequible (4x A100-80GB durante 36 horas). El checkpoint oficial alcanza 20/39 (51,3%) en el conjunto de validacion, mientras que el checkpoint del paso 16.000 logra 22/39 (56,4%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model: experto de video (Wan2.2-TI2V-5B) + experto de accion (1.2B) + VLM (RynnBrain1.1-2B) |
| Parametros totales | no disponible (componentes: ~5B video + 1.2B accion + ~2B VLM) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Memoria de acondicionamiento por fotogramas: primer fotograma del episodio + fotograma 32 pasos atras; no se especifica ventana en tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de terminos en la informacion disponible) |
| Formato de pesos | model.pt (PyTorch), config.yaml (Hydra), dataset_stats.json |

## Arquitectura y entrenamiento

El modelo sigue un diseno de world-action model con tres componentes: un experto de video basado en Wan2.2-TI2V-5B, un experto de accion de 1.200 millones de parametros y un VLM RynnBrain1.1-2B que aporta comprension visual-lenguaje. La entrada visual se compone de las camaras cenital y de muneca, dispuestas sobre un lienzo de 384x256 (192x256 cada una), junto con una memoria de acondicionamiento formada por el primer fotograma del episodio y el fotograma situado 32 pasos atras. La salida son objetivos articulares absolutos de 6 dimensiones en unidades LeRobot, emitidos en trozos de 32 acciones a 30 Hz con ejecucion de 16 acciones por replanificacion.

El ajuste fino es completo (full fine-tune) sobre el checkpoint InternRobotics/InternW0-Delta-Base, usando el conjunto `5hadytru/so101_bench_sim` con 3.629 episodios y 1.996.120 fotogramas. El entrenamiento duro 36 horas en 4x A100-80GB con batch global de 128, optimizador AdamW con tasa de aprendizaje 5e-5 y decaimiento coseno, durante aproximadamente 1,17 epocas. El repositorio incluye el checkpoint oficial en el paso 18.200 y una alternativa seleccionada por validacion en el paso 16.000, ademas de la configuracion Hydra resuelta y las estadisticas de normalizacion.

## Capacidades

- Prediccion de acciones roboticas: genera trayectorias de 6 articulaciones como objetivos absolutos en unidades LeRobot.
- Control visual motor: procesa simultaneamente imagenes de camara cenital y de muneca.
- Memoria temporal: utiliza el primer fotograma del episodio y un fotograma 32 pasos atras como acondicionamiento.
- Ejecucion por trozos: produce 32 acciones a 30 Hz y ejecuta 16 por replanificacion, permitiendo control reactivo.
- Modelado de mundo: el experto de video aporta representaciones de dinamica visual para la prediccion de acciones.
- Manipulacion espacial: disenado especificamente para tareas de manipulacion del robot SO-101.
- No se documentan capacidades de tool calling, agentes multi-paso, dialogo multilingue ni modos de razonamiento explicito.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo se usa como politica de control en el banco SO-101 Bench, recibiendo observaciones visuales y emitiendo objetivos articulares para tareas de manipulacion espacial.
- Investigacion en world-action models: sirve como referencia reproducible para estudiar el ajuste fino completo de modelos de accion mundial sobre datos de teleoperacion a escala moderada.
- Evaluacion comparativa de politicas: al estar ligado a un banco de validacion de 39 episodios, permite comparar variantes de checkpoint y recetas de entrenamiento con una metrica comun.
- Transferencia a robot de bajo coste: el SO-101 es un brazo asequible, por lo que el modelo facilita experimentos de robotica en laboratorios con presupuesto limitado.
- Generacion de datos sinteticos de trayectorias: las predicciones de trozos de acciones pueden emplearse para aumentar conjuntos de teleoperacion simulada.
- Desarrollo de servidores de inferencia robotica: el repositorio incluye `scripts/internw0_server.py`, util para desplegar el modelo como servicio de control.
- Docencia y prototipado: el flujo completo (dataset, receta, configuracion y servidor) permite montar practicas de aprendizaje por imitacion en robotica.

## Benchmarks y rendimiento

| Checkpoint | Conjunto de validacion | Resultado |
|---|---|---|
| Paso 18.200 (oficial) | SO-101 Bench val (39 episodios) | 20/39 (51,3%) |
| Paso 16.000 (mejor validado) | SO-101 Bench val (39 episodios) | 22/39 (56,4%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: 4x A100-80GB durante 36 horas con batch global de 128 y aproximadamente 1,17 epocas.
- VRAM estimada para inferencia: no disponible; el repositorio pesa 24,8 GB, lo que da una referencia del orden de magnitud de los pesos.
- GPU recomendadas: A100-80GB o H100 para inferencia sin cuantizar; no se documentan opciones en GPU de consumo.
- GPU de consumo: no se confirma que quepa en tarjetas consumer; el tamano del repo (24,8 GB) sugiere que seria necesario cuantizar o usar varias GPU.
- Opciones de despliegue: servidor propio incluido en el repositorio (`scripts/internw0_server.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; se especifica control a 30 Hz con ejecucion de 16 acciones por replanificacion, pero sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 Bench InternW0-Δ (este) | ~5B video + 1.2B accion + ~2B VLM | Primer fotograma + fotograma 32 pasos atras | 20/39 (51,3%) oficial; 22/39 (56,4%) paso 16.000 | other | Hugging Face, 21 descargas |
| InternRobotics/InternW0-Delta-Base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras politicas para SO-101 Bench | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especifico de simulacion: entrenado sobre teleoperacion simulada del SO-101 Bench, por lo que el rendimiento en robot real no esta validado.
- Rendimiento moderado: la tasa de exito en validacion es del 51,3% (checkpoint oficial), insuficiente para despliegues autonomos sin supervision.
- Dependencia del checkpoint: el mejor checkpoint por validacion (paso 16.000) no es el oficial, lo que exige decidir cual usar segun el objetivo.
- Sesgos: no documentados; al entrenarse con un unico conjunto simulado, puede heredar sesgos de distribucion de las tareas y condiciones de iluminacion del simulador.
- Alucinacion: no aplica en el sentido textual, pero las predicciones de accion pueden ser fisicamente invalidas fuera de la distribucion de entrenamiento.
- Idiomas: no se documenta soporte linguistico; el componente VLM no se evalua para tareas de lenguaje en esta ficha.
- Licencia: marcada como "other" sin terminos detallados, por lo que el uso comercial requiere verificar la licencia del modelo base y del proyecto.
- Contexto temporal limitado: la memoria se reduce al primer fotograma y a un fotograma 32 pasos atras, lo que puede limitar tareas de horizonte largo.
- Hardware: el entrenamiento requiere 4x A100-80GB, lo que restringe la reproducibilidad a laboratorios con recursos considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/5hadytru/so101_bench_InternW0-Delta
- Paper: https://huggingface.co/papers/2610.36420
- Pagina del proyecto: https://so101-bench.github.io/
- Codigo: https://github.com/5hadytru/so101_bench
- Modelo base: https://huggingface.co/InternRobotics/InternW0-Delta-Base
- Conjunto de datos: https://huggingface.co/5hadytru/so101_bench_sim
