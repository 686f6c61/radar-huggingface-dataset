# DAVIAN-Robotics/PointmapVLA-LIBERO

## Resumen

PointmapVLA-LIBERO es un checkpoint de un modelo de vision-lenguaje-accion (VLA) desarrollado por DAVIAN-Robotics, publicado bajo licencia MIT y aceptado en ICLR 2027. Se construye sobre el backbone vision-lenguaje Qwen3.5-4B y añade un codificador de pointmaps metricos (una copia de la torre de vision alimentada con coordenadas XYZ en el marco de la base del robot) junto con un experto de accion DiT de 32 capas con flow-matching por capas. El modelo completo tiene 5.440 millones de parametros en bf16 y predice bloques de 8 acciones de 10 dimensiones para el robot Franka Panda en los entornos simulados LIBERO.

El checkpoint ha sido ajustado especificamente sobre las cuatro suites de LIBERO (spatial, object, goal y 10), con una unica politica para todas ellas, a partir del modelo preentrenado PointmapVLA-Pretrained. Es relevante ahora porque reporta un 99,0 % de tasa de exito en LIBERO y un 92,4 % en LIBERO-Plus en evaluacion zero-shot, cifras que lo situan en la frontera de los modelos VLA evaluados en simulacion. Su principal innovacion es el uso explicito de pointmaps metricos como entrada adicional a las imagenes RGB, lo que aporta informacion geometrica 3D sin necesidad de reconstruccion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone VLM Qwen3.5-4B + codificador de pointmaps + experto de accion DiT de 32 capas con flow-matching |
| Parametros totales | 5.440 millones (5,44 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (3 shards, ~11 GB en bf16) |

## Arquitectura y entrenamiento

PointmapVLA combina tres componentes: el backbone Qwen3.5-4B (interface vision-lenguaje), un codificador de pointmaps que es una copia de la torre de vision alimentada con pointmaps XYZ metricos en el marco de la base del robot (cuyas caracteristicas se suman por parche a los tokens RGB) y un experto de accion DiT de 32 capas con flow-matching por capas que se ejecuta con 4 pasos de Euler en inferencia. El checkpoint predice bloques de 8 acciones de 10 dimensiones (posicion del efector final 3, rotacion r6 6, pinza 1) a partir de dos vistas de camara (agentview y wrist), la instruccion en lenguaje natural y un estado del efector final de 11 dimensiones.

El modelo parte del checkpoint PointmapVLA-Pretrained, entrenado en dos fases sobre 76,3 millones de fotogramas de robot y 10,7 millones de muestras de VQA espacial 3D. El ajuste fino para LIBERO se realizo durante 30.000 pasos de optimizador con batch global 128 (4 GPU x 32), AdamW, schedule coseno con 1.500 pasos de calentamiento, learning rates de 1e-5 para backbone y codificador de pointmaps y 1e-4 para el experto de accion y las proyecciones, DeepSpeed ZeRO-2 y bf16. Los datos de ajuste son los conjuntos libero-r6 y libero-r6-pointmap: 1.693 episodios sobre 40 tareas con 2 camaras. Al cargar desde el checkpoint preentrenado se remapearon cuatro tensores de la cabeza de accion cuyo tamano depende del layout; el resto de pesos se transfirio sin cambios.

## Capacidades

- Generacion de acciones roboticas en bloques de 8 pasos y 10 dimensiones (posicion, rotacion r6 y pinza) para un efector final Franka Panda.
- Comprension de instrucciones en lenguaje natural ("put the bowl on the plate").
- Fusion de dos vistas de camara (agentview y wrist) con pointmaps metricos XYZ en el marco de la base del robot.
- Integracion de estado del efector final de 11 dimensiones como entrada adicional.
- Ejecucion con modo de pensamiento del chat template por defecto (sin clave `enable_thinking`), segun la model card.
- Inferencia por flow-matching con 4 pasos de Euler, sin necesidad de pasos adicionales de refinamiento.
- Una unica politica compartida para las cuatro suites de LIBERO (spatial, object, goal, 10).

## Casos de uso

- Evaluacion de referencia en LIBERO: usar el checkpoint como linea base de comparacion en las cuatro suites con el arnes scripts/eval/run_eval_libero.sh del repositorio y 2.000 episodios (4 suites x 10 tareas x 50 ensayos).
- Pruebas zero-shot en LIBERO-Plus: evaluar la robustez frente a perturbaciones con las 10.030 tareas perturbadas del conjunto, repartidas en 2.402 / 2.518 / 2.591 / 2.519 por suite.
- Investigacion en representaciones 3D para robotica: servir de base para estudiar el efecto de los pointmaps metricos frente a politicas VLA solo-RGB en tareas manipulativas de LIBERO.
- Desarrollo de agentes de servidor de politica: desplegar el modelo con deployment/model_server/server_policy.py (puerto 21000, bf16, semilla 7) para servir acciones en tiempo real a un entorno simulado paralelizado (K = 12 entornos).
- Punto de partida para ajuste fino en otros robots o layouts: partir de PointmapVLA-Pretrained o re-ajustar este checkpoint para nuevas configuraciones de accion o estado, teniendo en cuenta el remapeo de la cabeza de accion descrito en la model card.
- Validacion de pipelines de deep learning distribuido con DeepSpeed ZeRO-2: reproducir la receta de entrenamiento publicada (30.000 pasos, batch 128, lr 1e-5 y 1e-4, warm-up 1.500 pasos) con los ficheros pointmapvla_libero.yaml y _80gb.yaml.
- Analisis de robustez en condiciones de depth ausente: usar la mascara pointmap_valid para probar el comportamiento del modelo cuando hay huecos en la profundidad metrico.

## Benchmarks y rendimiento

Resultados reportados en el paper (checkpoint unico, evaluacion en simulacion):

| Benchmark | Tasa de exito (%) |
|---|---|
| LIBERO (4 suites; 2.000 episodios) | 99,0 ± 0,1 |
| LIBERO-Plus (zero-shot; 10.030 tareas) | 92,4 ± 0,3 |

Condiciones: bloque de accion 8 ejecutado completo, 4 pasos de Euler, K = 12 entornos en paralelo, semilla 7 en servidor y entorno. No hay en la informacion disponible resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos VLA.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 11 GB de pesos mas activaciones y buffers de inferencia; el repo ocupa 10,9 GB. No se publica cifra oficial de VRAM total.
- GPU recomendadas: la receta de entrenamiento usa 4 GPU con 32 muestras por GPU (apuntando a A100/H100 de 80 GB en la variante _80gb.yaml y configuracion de gradientes); para inferencia, las GPUs de la generacion Ampere o superior.
- Cabida en GPU de consumo: los pesos bf16 caben en GPUs con 16 GB o mas (p. ej., RTX 4080/4090). No se confirma en la model card si hay variantes cuantizadas.
- Opciones de despliegue: servidor propio deployment/model_server/server_policy.py con --use_bf16 y --seed; atencion con la variable STARVLA_FORCE_SDPA=1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card no menciona modelos VLA comparables. Los siguientes datos son la referencia disponible para contraste interno del ecosistema, sin resultados de LIBERO verificados en la informacion suministrada:

| Modelo | Parametros | Contexto | LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointmapVLA-LIBERO | 5,44 B | No disponible | 99,0 % (paper) | MIT | Hugging Face (DAVIAN-Robotics) |
| Otros modelos VLA comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de benchmark en simulacion para LIBERO y LIBERO-Plus (Franka Panda); no validado en robots fisicos.
- Layouts fijos: accion de 10-D (posicion EE 3, rotacion r6 6, pinza 1) con horizonte 8; estado de 11-D (posicion EE 3 en marco mundo del simulador, rotacion r6 6, pinza 2). Para otros robots o layouts se recomienda ajustar PointmapVLA-Pretrained.
- Requiere profundidad metrica con intrinsecos conocidos y extrins-ecos camara-mundo para el pointmap; el modelo se entreno con pointmaps presentes.
- Las entradas de imagen deben seguir la convencion LIBERO (224x224, rotadas 180 grados, agentview y wrist) y las acciones deben desnormalizarse con dataset_statistics.json.
- Licencia MIT: permite uso comercial, pero no hay validacion fuera del entorno simulado ni idiomas declarados.
- Riesgo de alucinacion en instrucciones o lenguajes fuera del repertorio entrenado: no disponible en la informacion.
- Sesgos conocidos: no disponibles en la informacion.
- No se publican cifras de contexto, cuantizacion ni latencia, lo que complica la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-LIBERO
- Paper: https://arxiv.org/abs/2612.43639
- Repositorio de codigo: https://github.com/DAVIAN-Robotics/PointmapVLA
- Checkpoint preentrenado: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Pretrained
- Conjunto libero-r6: https://huggingface.co/datasets/DAVIAN-Robotics/libero-r6
- Conjunto libero-r6-pointmap: https://huggingface.co/datasets/DAVIAN-Robotics/libero-r6-pointmap
