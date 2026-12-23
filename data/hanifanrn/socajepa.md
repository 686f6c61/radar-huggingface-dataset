# Hanifanrn/socaJEPA

## Resumen

socaJEPA es un conjunto de checkpoints de modelos del mundo (world models) auto-supervisados basados en la arquitectura H-JEPA (Hierarchical Joint Embedding Predictive Architecture) con un tokenizador QuadTree-B. Lo desarrolla el usuario Hanifanrn y se publica bajo licencia MIT en Hugging Face, con el codigo y la documentacion en el repositorio de GitHub `hanriman/socaJEPA`. El modelo aborda el problema de aprender representaciones latentes del entorno para tareas de planificacion en robotica y vision activa, sin necesidad de reconstruir pixeles ni de etiquetas supervisadas.

Los checkpoints disponibles cubren dos entornos de control: `fourroom` (navegacion en cuatro habitaciones) y `pusht` (empuje de objetos en 2D). Se entrenaron en una GPU NVIDIA L4 de Colab con precision mixta `bf16-mixed` y `batch_size = 128`, durante 7 epocas en `fourroom` y 9 en `pusht`. El interes actual radica en que los world models basados en JEPA se han consolidado como alternativa eficiente a los modelos generativos para planificacion basada en modelos, y estos checkpoints permiten reproducir experimentos de planificacion MPC con metricas de exito publicadas.

El tamano de cada checkpoint ronda los 66-95 MB, lo que indica modelos compactos orientados a investigacion y prototipado mas que a despliegue a gran escala. La informacion disponible no detalla el numero de parametros ni la arquitectura interna mas alla de las referencias a H-JEPA L2 y al tokenizador QuadTree-B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-JEPA L2 (world model jerarquico basado en JEPA) con tokenizador QuadTree-B |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en `bf16-mixed`) |
| Idiomas soportados | no disponible (modelo de vision/robotica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`*_object.ckpt`) acompanado de `normalizer.pt` |

## Arquitectura y entrenamiento

socaJEPA se basa en H-JEPA (Hierarchical Joint Embedding Predictive Architecture), una familia de world models que aprenden a predecir representaciones latentes futuras en lugar de reconstruir observaciones. El modelo incorpora un brazo L2 y un tokenizador QuadTree-B, que en la variante `learned_quadtree` aprende una discretizacion jerarquica del espacio de observacion. Los checkpoints incluyen modos de lectura (`readout_mode: cls`), modos posicionales (`pos_mode: sr_rope` o `learned_quadtree`), un numero variable de splits (`num_splits` de 0 a 8) y la opcion de un modelo inverso de dinamica (`coarse_idm`).

El entrenamiento se realizo de forma auto-supervisada en una NVIDIA L4 de Colab con `bf16-mixed` y `batch_size = 128`, con 7 epocas para `fourroom` y 9 para `pusht`, semilla 42. No se especifica el numero de tokens ni la composicion del dataset de entrenamiento. La evaluacion se realiza mediante planificacion MPC sobre 50 tareas fijas, con semilla del planificador igual a la del modelo, y en `pusht` con versiones fijadas de `pymunk==7.3.0` y `torch==2.7.1+cu128`.

## Capacidades

- Prediccion de representaciones latentes futuras en entornos de control 2D (`fourroom`, `pusht`).
- Planificacion basada en modelos mediante MPC (Model Predictive Control) sobre 50 tareas fijas.
- Vision activa y seleccion jerarquica de tokens mediante QuadTree-B.
- Aprendizaje auto-supervisado sin etiquetas ni reconstruccion de pixeles.
- Soporte de modelo inverso de dinamica (`coarse_idm`) para inferir acciones a partir de transiciones latentes.
- Extraccion de latentes y evaluacion mediante `probe_latents.py` y `eval.py`.
- No dispone de capacidades linguisticas, de generacion de texto ni de tool calling.

## Casos de uso

- Planificacion en robotica de manipulacion 2D: usar los checkpoints de `pusht` con planificacion MPC para predecir el resultado de acciones de empuje y seleccionar la secuencia optima, aprovechando que las metricas de exito estan publicadas y son reproducibles.
- Navegacion en entornos discretizados: emplear los checkpoints de `fourroom` para planificar rutas en un entorno de cuatro habitaciones, con tasas de exito del 90-94% en las 50 tareas de evaluacion.
- Investigacion en world models: servir como linea base reproducible para comparar variantes de tokenizacion (QuadTree aprendido frente a uniforme) y de modo posicional (`sr_rope` frente a `learned_quadtree`).
- Vision activa: utilizar el tokenizador QuadTree-B para seleccionar regiones de la observacion con mayor relevancia, reduciendo el coste computacional frente a procesar la imagen completa.
- Aprendizaje de representaciones: extraer latentes con `probe_latents.py` para entrenar clasificadores o sondas sobre las representaciones aprendidas por el modelo.
- Prototipado de pipelines de planificacion: integrar los checkpoints en un bucle MPC personalizado usando `normalizer.pt` para normalizar observaciones, con requisitos de hardware modestos (GPU consumer o incluso CPU para inferencia puntual).
- Reproduccion de experimentos: descargar un run concreto con `snapshot_download` y reproducir las metricas publicadas con las versiones fijadas de `torch` y `pymunk`.

## Benchmarks y rendimiento

| Entorno | Modelo | Epocas | 50-Task SR% | Notas |
|---|---|---|---|---|
| `fourroom` | `fourroom_hjepa_l2_soca96` | 7 | 90.0% (`eval_l2`) | Brazo principal, `sr_rope` + `cls`, con IDM |
| `fourroom` | `fourroom_hjepa_l2_uniform64` | 7 | 94.0% (`eval_l2`) | Linea base sin IDM, `sr_rope` + `cls` |
| `pusht` | `pusht_hjepa_l2_soca96` | 9 | 34.0% (`eval_l2_pymunk730`) | Ablacion posicional legacy |
| `pusht` | `pusht_hjepa_l2_soca96_learned_quadtree` | 9 | 36.0% (`eval_l2_pymunk730`) | Brazo principal por defecto |
| `pusht` | `pusht_hjepa_l2_uniform64` | 9 | 32.0% (`eval_l2_pymunk730`) | Linea base sin IDM |

Las metricas corresponden a tasas de exito (SR%) en 50 tareas de planificacion MPC fijas. En `pusht` se usaron `pymunk==7.3.0` y `torch==2.7.1+cu128`; en `fourroom` los splits oficiales de `val`/`probing` son prefijos de la coleccion semilla 3072. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints pesan entre 66 y 95 MB, por lo que la huella en memoria es reducida (del orden de cientos de MB en `bf16`).
- GPU recomendadas: el entrenamiento se realizo en NVIDIA L4 de Colab; para inferencia y planificacion cabe en GPU consumer (RTX 3060, RTX 4090) y probablemente en CPU para tareas puntuales.
- Cabe en GPU consumer: si, dado el tamano de los checkpoints (66-95 MB).
- Opciones de despliegue: no se documentan servidores de inferencia tipo vLLM, llama.cpp, Ollama o TGI; el uso previsto es mediante los scripts `eval.py` y `probe_latents.py` del repositorio de GitHub con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| socaJEPA (`fourroom_hjepa_l2_soca96`) | no disponible (checkpoint de 67.7 MB) | no disponible | 90.0% SR en 50 tareas | MIT | Hugging Face `Hanifanrn/socaJEPA` |
| socaJEPA (`pusht_hjepa_l2_soca96_learned_quadtree`) | no disponible (checkpoint de 94.7 MB) | no disponible | 36.0% SR en 50 tareas | MIT | Hugging Face `Hanifanrn/socaJEPA` |
| H-JEPA `Uniform-256` (baseline oficial) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face `jepa-world-models/h-jepa` |

No se dispone de datos suficientes para comparar con otras familias de world models (por ejemplo, variantes de Dreamer o TD-MPC) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las predicciones latentes pueden degradarse fuera de la distribucion de entrenamiento de cada entorno (`fourroom` o `pusht`).
- Limitaciones de contexto o idioma: el modelo no es linguistico; no soporta idiomas ni contexto textual. Su alcance se limita a los dos entornos de control entrenados.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no obstante, el modelo es de investigacion y no se documentan garantias de robustez en produccion.
- Caveats para produccion: las metricas de `pusht` dependen de versiones fijadas de `pymunk==7.3.0` y `torch==2.7.1+cu128`; los resultados pueden variar con otras versiones. El run legacy `fourroom_hjepa_l2_rand96` se excluye intencionadamente y no debe usarse como referencia. No se documentan requisitos de normalizacion mas alla de mantener `normalizer.pt` junto al checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Hanifanrn/socaJEPA
- Repositorio de codigo y documentacion: https://github.com/hanriman/socaJEPA
- Baselines oficiales `Uniform-256` (H-JEPA): https://huggingface.co/jepa-world-models/h-jepa
