# DAVIAN-Robotics/PointmapVLA-LIBERO

## Resumen

PointmapVLA-LIBERO es un modelo vision-lenguaje-accion (VLA) para robótica desarrollado por DAVIAN-Robotics, publicado en Hugging Face el 15 de octubre de 2026. Se trata del checkpoint de ajuste fino sobre las cuatro suites de LIBERO (spatial, object, goal y 10) del modelo PointmapVLA, y corresponde al resultado de LIBERO y al resultado cero-disparo de LIBERO-Plus presentados en el artículo asociado.

El modelo parte del backbone visual-lenguaje Qwen3.5-4B, al que añade un codificador de mapas de puntos (una copia de la torre de visión alimentada con mapas de puntos XYZ métricos en el marco de la base del robot, cuyas características se suman a nivel de parche a los tokens RGB) y un experto de acciones DiT de 32 capas con flow-matching por capas y 4 pasos de Euler en inferencia. El conjunto suma 6.080 millones de parámetros en bf16 y ocupa unos 10,9 GB en el repositorio.

Es relevante porque demuestra un enfoque de representación espacial geométrica explícita (mapas de puntos) combinada con un experto de difusión de acciones para manipulación robótica, alcanzando un 99,0 % de éxito en LIBERO y un 92,4 % en LIBERO-Plus cero-disparo con una única política para las cuatro suites, y con licencia MIT sobre pesos y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone VLM Qwen3.5-4B + codificador de mapas de puntos + experto de acciones DiT de 32 capas con flow-matching por capas |
| Parametros totales | 6,08 B (bf16) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bf16) |
| Idiomas soportados | No disponible (instrucciones en texto; no se especifican idiomas) |
| Licencia | MIT (codigo y pesos de esta release); los pesos derivan de Qwen3.5-4B, distribuido bajo Apache 2.0 |
| Formato de pesos | safetensors (3 shards, ~11 GB, bf16) + `model.safetensors.index.json` |

## Arquitectura y entrenamiento

PointmapVLA combina tres componentes: el backbone Qwen3.5-4B (configuracion, tokenizador y procesador en `base_vlm/`), un codificador de mapas de puntos que replica la torre de visión y procesa mapas de puntos XYZ métricos en el marco de la base del robot, cuyas características se suman por parche a los tokens RGB, y un experto de acciones DiT de 32 capas con flow-matching por capas que ejecuta 4 pasos de Euler en inferencia. El modelo predice bloques de 8 acciones LIBERO (10 dimensiones) a partir de dos vistas de camara (agentview y wrist), la instruccion y un estado de efector final de 11 dimensiones. El head del modelo de lenguaje esta atado al embedding de tokens y se almacena una sola vez, con re-atado en la carga.

El entrenamiento parte de `PointmapVLA-Pretrained` (pretraining en Stage 1 + Stage 2 sobre 76,3 millones de frames de robot y 10,7 millones de muestras de VQA espacial 3D) y aplica ajuste fino durante 30.000 pasos de optimizador con lote global de 128 (4 GPUs x 32), AdamW, esquema coseno con 1.500 pasos de calentamiento, tasas de aprendizaje de 1e-5 (backbone y codificador de mapas de puntos) y 1e-4 (experto de acciones y proyecciones), DeepSpeed ZeRO-2 y bf16. Los datos son `DAVIAN-Robotics/libero-r6` y `DAVIAN-Robotics/libero-r6-pointmap` (1.693 episodios sobre 40 tareas, 2 camaras), y una unica politica cubre las cuatro suites. Al cargar desde el checkpoint preentrenado se remapearon cuatro tensores de la cabeza de acciones dependientes del layout: los slots compartidos de efector final y pinza se copiaron y los nuevos se inicializaron desde cero; el resto de pesos se transfirio sin cambios. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Prediccion de acciones roboticas en espacio continuo: bloques de 8 acciones de 10 dimensiones (posicion del efector final 3, rotacion r6 6, pinza 1) a partir de dos vistas de camara.
- Integracion de entrada de mapas de puntos XYZ metricos en el marco de la base del robot, con mascara de validez por pixel.
- Condicionamiento por instruccion en lenguaje natural (prompt con plantilla de chat por defecto; etiquetas think desactivables, sin clave `enable_thinking`, a diferencia del checkpoint de RoboCasa).
- Soporte de multiples suites de manipulacion: spatial, object, goal y LIBERO-10 con un solo conjunto de pesos.
- Generacion de acciones mediante flow-matching con 4 pasos de Euler (inferencia de pocos pasos).
- Conversion de accion r6 a eje-angulo y desnormalizacion de acciones y estados gestionadas por el servidor de politica del repositorio (`dataset_statistics.json`).
- Capacidades VLM subyacentes heredadas del backbone Qwen3.5-4B: no detalladas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponibles como capacidad declarada.

## Casos de uso

- Evaluacion de referencia en LIBERO: ejecutar el harness `scripts/eval/run_eval_libero.sh` con `CKPT=DAVIAN-Robotics/PointmapVLA-LIBERO` para reproducir el 99,0 ± 0,1 % de exito sobre las 4 suites (2.000 episodios). Es adecuado porque el checkpoint es exactamente el que respalda el resultado del articulo.
- Evaluacion cero-disparo de robustez con LIBERO-Plus: con `BENCH=libero_plus` y `GPUS=0,1` se ejecutan 10.030 tareas perturbadas y se obtiene el 92,4 ± 0,3 % de exito sin reentrenamiento, util como linea base para metodos de generalizacion.
- Servidor de politica para entornos simulados: lanzar `deployment/model_server/server_policy.py --ckpt DAVIAN-Robotics/PointmapVLA-LIBERO --port 21000 --use_bf16 --seed 7` y conectar el entorno Franka Panda de LIBERO por socket, con K = 12 entornos paralelos y semilla 7 como en la evaluacion.
- Investigacion sobre representaciones geometricas explicitas: comparar el codificador de mapas de puntos frente a baselines que solo usan RGB en tareas de manipulacion, aislando el efecto de la entrada XYZ en las metricas de LIBERO.
- Aprendizaje y ajuste fino de nuevas politicas: reutilizar `PointmapVLA-Pretrained` (el modelo base de esta release) para otros layouts, robots o tareas, tomando la receta del checkpoint LIBERO (`train_files/pointmapvla_libero.yaml`) como plantilla.
- Validacion de tuberias de conversion de acciones: usar `dataset_statistics.json` y el servidor de politica para verificar la desnormalizacion y la conversion de r6 a eje-angulo en un flujo de simulacion antes de integrar otras tareas.

## Benchmarks y rendimiento

Resultados publicados en el articulo (configuracion: bloque de acciones 8 ejecutado completo, 4 pasos de Euler, K = 12 entornos paralelos, semilla 7 en servidor y entorno):

| Benchmark | Tasa de exito (%) | Detalle |
|---|---|---|
| LIBERO (4 suites) | 99,0 ± 0,1 | 4 suites x 10 tareas x 50 ensayos = 2.000 episodios |
| LIBERO-Plus | 92,4 ± 0,3 | Cero-disparo, mismo checkpoint; 10.030 tareas perturbadas x 1 ensayo (2402 / 2518 / 2591 / 2519 por suite) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan unos 10,9-11 GB, por lo que se necesita aproximadamente 12-16 GB de VRAM considerando activaciones y buffering, aunque no hay cifra oficial publicada.
- GPU recomendadas: el entrenamiento se ejecuto con 4 GPUs x 32 de lote global, sin modelo concreto especificado; el repositorio incluye una receta `_80gb.yaml` que apunta a GPUs de 80 GB (A100/H100). Para inferencia, una A100 40 GB, H100 o L40S es holgada.
- GPU de consumo: los 11 GB de pesos en bf16 no caben en GPUs de 8 GB (RTX 3070, RTX 4060 Ti 8 GB) sin cuantizacion; en 16-24 GB (RTX 4080, RTX 4090, RTX 5080) se espera que quepa en bf16, aunque no se han publicado pruebas que lo confirmen.
- Opciones de despliegue: servidor de politica propio (`deployment/model_server/server_policy.py`, flag `--use_bf16`), libreria `pointmapvla` / `starVLA` (`PointmapVLA.from_pretrained`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se indica que la inferencia usa 4 pasos de Euler y que la evaluacion se ejecuto con K = 12 entornos paralelos.

## Comparativa con modelos similares

No se han encontrado datos comparativos de otros modelos de la misma categoria en la informacion proporcionada (la model card solo menciona un checkpoint hermano de RoboCasa y el propio `PointmapVLA-Pretrained`).

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointmapVLA-LIBERO | 6,08 B | No disponible | 99,0 ± 0,1 % | MIT (pesos) | Hugging Face |
| PointmapVLA-Pretrained | No disponible | No disponible | No disponible | MIT (pesos) | Hugging Face |
| PointmapVLA-RoboCasa | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de simulacion para LIBERO y LIBERO-Plus (Franka Panda); no validado en robots fisicos.
- Layouts fijos: accion de 10-D (posicion EE 3, rotacion EE r6 6, pinza 1) con horizonte 8, y estado de 11-D (posicion EE 3, rotacion r6 6, pinza 2). Para otro robot o layout hay que ajustar `PointmapVLA-Pretrained`.
- Requiere profundidad metrica con intrinsecos conocidos y extrinsicos camara-mundo para construir el mapa de puntos; el modelo se entreno con mapas de puntos presentes y no se ha evaluado sin ellos.
- Las imagenes de LIBERO estan rotadas 180 grados, codificado en los datasets como `fx` negativo; alimentar imagenes sin esa convencion rompe la entrada.
- La plantilla de chat usa la configuracion por defecto de thinking (sin clave `enable_thinking`), distinta a la del checkpoint de RoboCasa; usar la del parametro podria degradar el rendimiento.
- Riesgo de alucinacion en las capacidades VLM del backbone: no se han publicado evaluaciones de seguridad, sesgos ni tasas de alucinacion en texto.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: esta release bajo MIT, pero los pesos derivan de Qwen3.5-4B (Apache 2.0); hay que revisar `NOTICE` en el repositorio para cumplir con las atribuciones de terceros.
- La citation BibTeX no esta disponible todavia (se añadira con la publicacion de arXiv).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-LIBERO
- Repositorio de codigo, recetas y harness de evaluacion: https://github.com/DAVIAN-Robotics/PointmapVLA
- Checkpoint preentrenado: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Pretrained
- Dataset de episodios LIBERO: https://huggingface.co/datasets/DAVIAN-Robotics/libero-r6
- Dataset con mapas de puntos: https://huggingface.co/datasets/DAVIAN-Robotics/libero-r6-pointmap
- Articulo arXiv: pendiente de publicacion (no disponible)
