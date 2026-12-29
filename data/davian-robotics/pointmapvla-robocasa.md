# DAVIAN-Robotics/PointmapVLA-RoboCasa

## Resumen

PointmapVLA-RoboCasa es un modelo de vision-lenguaje-accion (VLA) desarrollado por DAVIAN-Robotics, consistente en un fine-tuning del modelo fundacional PointmapVLA sobre las 24 tareas de cocina del benchmark RoboCasa, con demostraciones generadas mediante MimicGen (nivel 300). El modelo combina un backbone Qwen3.5-4B con un codificador de pointmaps metricos (la torre de vision recibe nubes de puntos XYZ en el marco de la base del robot y suma sus caracteristicas patch a patch a los tokens RGB) y un experto de acciones DiT de 32 capas con flow matching por capas.

El checkpoint tiene 6,08 mil millones de parametros en bf16 (unos 11 GB en safetensors) y predice secuencias de 16 acciones de 15 dimensiones a partir de tres vistas de camara (izquierda, derecha y muneca), una instruccion en lenguaje natural y un estado de 18 dimensiones. Es relevante porque publica el resultado de RoboCasa del articulo asociado: 78,2 +/- 0,9 % de tasa de exito en las 24 tareas, con receta de entrenamiento, dataset y entorno de evaluacion completamente abiertos bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone Qwen3.5-4B (VLM) + codificador de pointmaps + experto de acciones DiT de 32 capas con flow matching por capas |
| Parametros totales | 6,08 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (checkpoint publicado); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT para codigo y pesos de esta release (derivados de Qwen3.5-4B, Apache 2.0; ver `NOTICE`) |
| Formato de pesos | safetensors (3 shards, ~11 GB, bf16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PointmapVLA: un backbone Qwen3.5-4B de vision-lenguaje al que se anade un codificador de pointmaps (copia de la torre de vision alimentada con pointmaps metricos XYZ en el marco de la base del robot, cuyas caracteristicas se suman a los tokens RGB a nivel de patch) y un experto de acciones DiT de 32 capas con flow matching por capas, que ejecuta 4 pasos de Euler en inferencia. La salida es un chunk de 16 acciones RoboCasa de 15 dimensiones (posicion del efector final 3, rotacion r6 6, pinza 1, movimiento de base 4 y modo de control 1); la entrada incluye un estado de 18 dimensiones (posicion de base 3, cuaternion de base 4, posicion del efector final 3, rotacion r6 6 y pinza 2), del que se extrae un ancla de efector final de 11 dimensiones que se pasa al experto de acciones.

Se inicializa desde `DAVIAN-Robotics/PointmapVLA-Pretrained` (preentrenamiento en dos etapas sobre 76,3 M de fotogramas de robot y 10,7 M de muestras de VQA espacial 3D) y se ajusta durante 20.000 pasos de optimizador con batch global 128 (4 GPU x 32), AdamW, schedule coseno con 1.000 pasos de calentamiento, tasas de aprendizaje de 1e-5 (backbone y codificador de pointmaps) y 1e-4 (experto de acciones y proyecciones), DeepSpeed ZeRO-2 y bf16. Los datos son 7.200 episodios y 2,08 M de fotogramas con tres camaras de los datasets `robocasa-MG_300-r6` y `robocasa-MG_300-pointmap`. Al cargar desde el checkpoint preentrenado se remapearon los cuatro tensores de la cabeza de acciones dependientes del layout.

## Capacidades

- Prediccion de acciones de robot en simulacion: chunks de 16 acciones de 15 dimensiones condicionados por instruccion en lenguaje natural, estado y tres vistas de camara.
- Integracion de geometria 3D mediante pointmaps metricos en el marco de la base del robot (requiere profundidad metrica, intrinsecos y extrinsecos camara-mundo).
- Percepcion multi-vista: camaras izquierda, derecha y de muneca.
- Generacion de acciones mediante flow matching con 4 pasos de Euler (generacion rapida, sin pasos de difusion largos).
- wwwControl de tareas de cocina multi-paso con horizonte de accion de 16 pasos y evaluacion de hasta 720 pasos por episodio.
- Modo de pensamiento desactivado de forma explicita: el prompt usa `enable_thinking: false` (bloque think vacio).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso fuera de la politica de control: no disponibles.

## Casos de uso

- Evaluacion reproducible de politicas VLA en RoboCasa: usar el harness `scripts/eval/run_eval_robocasa.sh` para reproducir la tasa de exito de 78,2 % en las 24 tareas con semillas de entorno y de politica fijas (42 y 0).
- Desarrollo de lineas base para nuevas tareas de cocina: comparar politicas propias frente a este checkpoint en el mismo protocolo de 24 tareas x 50 episodios, maximo 720 pasos y chunk ejecutado completo.
- Servidor de politica en entornos simulados: desplegar `deployment/model_server/server_policy.py` en bf16 en el puerto 20000 y conectarlo a un simulador que envie imagenes 224x224, estado normalizado y pointmaps en metros.
- Investigacion en integracion de geometria 3D en VLA: el codificador de pointmaps permite estudiar el efecto de la informacion XYZ metrica frente a politicas exclusivamente RGB en el mismo backbone Qwen3.5-4B.
- Generacion de datos con MimicGen: reutilizar la receta de fine-tuning con datasets MG-300 para entrenar variantes con otra distribucion de demostraciones.
- Adaptacion a otro robot o layout: partir de `PointmapVLA-Pretrained` y reajustar con el esquema de prompt y dimensiones de estado/accion del nuevo entorno, ya que este checkpoint fija el layout de 15-D/18-D.
- Analisis de fallos en cocina simulada: inspeccionar episodios fallidos en las tareas con menor tasa de exito para identificar modos de fallo antes de portar la politica a hardware fisico.

## Benchmarks y rendimiento

| Benchmark | Resultado | Detalles |
|---|---|---|
| RoboCasa kitchen-24 (tasa de exito) | 78,2 +/- 0,9 % | 24 tareas x 50 episodios, maximo 720 pasos, chunk 16 ejecutado completo, 4 pasos de Euler, semilla de entorno 42 (episodio i: 42*100000 + i), semilla de ruido de politica 0 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas frente a otros modelos.

## Requisitos de hardware

- Inferencia en bf16: los pesos ocupan unos 11 GB, por lo que se necesita una GPU con al menos 16 GB de VRAM para cargar el modelo y procesar las tres vistas y los pointmaps.
- GPU recomendadas para fines de desarrollo: RTX 4090 (24 GB) en consumer de gama alta; A100 40 GB u 80 GB, o H100, para evaluacion y despliegue en servidor.
- Fine-tuning: la receta usa 4 GPU x 32 de batch global con DeepSpeed ZeRO-2; existe una variante `_80gb.yaml` con acumulacion de gradiente para GPU de 80 GB.
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (por ejemplo RTX 4090) en bf16; no se documentan cuantizaciones alternativas que reduzcan el requisito.
- Despliegue: servidor de politica del repositorio (`deployment/model_server/server_policy.py`, puerto 20000, bf16) y evaluacion con `scripts/eval/run_eval_robocasa.sh`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables con datos numericos detallados en la informacion proporcionada. Referencias directas del mismo proyecto:

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointmapVLA-RoboCasa | 6,08 B | no disponible | 78,2 +/- 0,9 % en RoboCasa kitchen-24 | MIT (pesos derivados de Qwen3.5-4B, Apache 2.0) | Hugging Face |
| PointmapVLA-Pretrained | no disponible (misma base de 6,08 B en la release) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint de benchmark en simulacion para las tareas RoboCasa kitchen-24 (Panda-Omron, distribucion MG-300) y no ha sido validado en robots fisicos.
- Layout fijo: accion de 15 dimensiones y horizonte 16, estado de 18 dimensiones; para otro robot o layout debe reajustarse `PointmapVLA-Pretrained`.
- Requiere profundidad metrica, intrinsecos conocidos y extrinsecos camara-mundo para construir el pointmap; el modelo se entreno con pointmaps presentes.
- La tasa de exito tiene un intervalo de +/- 0,9 % entre semillas; puede degradar con configuraciones de camara o iluminacion fuera de la distribucion de entrenamiento.
- El sesgo, el riesgo de alucinacion en la generacion de lenguaje y las limitaciones de idioma del backbone Qwen3.5-4B no estan documentados en esta release; el uso previsto es la generacion de acciones, no de texto libre.
- Restricciones de licencia: codigo y pesos de esta release bajo MIT, pero los pesos derivan de Qwen3.5-4B (Apache 2.0); consultar el `NOTICE` del repositorio. La entrada de cita BibTeX se anadira con la publicacion en arXiv.

## Enlaces

- Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-RoboCasa
- Repositorio de codigo: https://github.com/DAVIAN-Robotics/PointmapVLA
- Checkpoint preentrenado: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Pretrained
- Dataset RoboCasa MG-300 (r6): https://huggingface.co/datasets/DAVIAN-Robotics/robocasa-MG_300-r6
- Dataset RoboCasa MG-300 (pointmap): https://huggingface.co/datasets/DAVIAN-Robotics/robocasa-MG_300-pointmap
