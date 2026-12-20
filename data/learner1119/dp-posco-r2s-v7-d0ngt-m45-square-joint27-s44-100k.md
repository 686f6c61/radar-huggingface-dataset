# learner1119/dp-posco-r2s-v7-d0ngt-m45-square-joint27-s44-100k

## Resumen

`dp-posco-r2s-v7-d0ngt-m45-square-joint27-s44-100k` es una política de robótica entrenada con Diffusion Policy sobre el framework LeRobot 0.4.4, publicada por el usuario `learner1119`. No es un modelo de lenguaje: es un checkpoint de control motor para una tarea concreta de manipulación (una "one-task policy") en la que un brazo robótico con mano de 20 grados de libertad debe colocar un "square saggar" (una bandeja o crisol cuadrado) sobre la bandeja derecha.

El modelo se entrenó con el conjunto de datos `posco_r2s_v7_d0ngt_m45_square_joint27`, que combina 45 layouts reales con un modelo real2sim en MuJoCo (incluyendo la pantalla derecha como muro de colisión y un saggar de 400 g). Las observaciones son dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y el espacio de estado/acción son 27 articulaciones (7 del brazo derecho + 20 de la mano derecha) en coordenadas absolutas.

Su relevancia es acotada pero clara para quien trabaja en imitation learning: sirve como referencia reproducible de un pipeline completo de Diffusion Policy con datos sintéticos real2sim, horizonte de predicción 32 y entrenamiento de 100.000 pasos en una NVIDIA B200. El repositorio ocupa 1,1 GB y no incluye model card con licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de accion: 32 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadisticas de normalizacion) |

## Arquitectura y entrenamiento

La arquitectura es Diffusion Policy, un modelo generativo de difusion que produce trayectorias de accion condicionadas por observaciones. Segun la model card, la politica usa 2 observaciones (camaras de cabeza y muñeca derecha, imagenes de 192 x 336 pixeles renderizadas en MuJoCo), un horizonte de prediccion de 32 pasos y estado/accion normalizados a [-1, 1]. El espacio de accion es `joint27`: 7 articulaciones del brazo derecho mas 20 de la mano derecha, con objetivos articulares absolutos.

El entrenamiento se realizo con AdamW (learning rate 1e-4, scheduler coseno), batch de 32, semilla 44 y 100.000 pasos, guardando un checkpoint cada 50.000 pasos. Se ejecuto en una unica NVIDIA B200. Los datos provienen del dataset `posco_r2s_v7_d0ngt_m45_square_joint27`, que escala el tiempo de cada fase segun el layout manteniendo la trayectoria, usa 45 layouts reales (los que sobrevivieron a las siete escalas del "v7 data ladder") y un modelo real2sim en MuJoCo con la pantalla derecha como muro de colision y un saggar de 400 g. No se menciona RLHF, DPO ni tecnicas de refuerzo: es imitation learning puro sobre demostraciones.

## Capacidades

- Control motor de un brazo derecho de 7 DoF con mano de 20 DoF mediante objetivos articulares absolutos.
- Generacion de trayectorias de accion multimodales via difusion, condicionadas por dos vistas de camara (cabeza y muñeca).
- Ejecucion de una unica tarea: colocar el saggar cuadrado sobre la bandeja derecha.
- Operacion sobre observaciones renderizadas en MuJoCo (real2sim), no sobre video real directo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo "thinking", vision generativa, audio ni generacion de texto.

## Casos de uso

- Evaluacion de pipelines de imitation learning: sirve como checkpoint de referencia para comparar configuraciones de Diffusion Policy (horizonte, normalizacion, numero de pasos) en una tarea de pick-and-place estandarizada.
- Simulacion en MuJoCo de politicas real2sim: el modelo puede desplegarse en el mismo entorno MuJoCo usado para generar los datos, permitiendo validar el bucle observacion-accion sin hardware.
- Transferencia sim-a-real como linea base: al haberse entrenado con un modelo real2sim (saggar de 400 g, pantalla como muro), es un punto de partida para experimentos de domain randomization y ajuste fino con datos reales.
- Benchmark de escalado de datos: el dataset esta disenado como "data ladder" de siete escalas; este checkpoint (45 layouts, 100k pasos) permite estudiar como escala el exito con el numero de layouts.
- Investigacion en manipulacion bimanual parcial: el espacio `joint27` (brazo + mano) sirve para probar representaciones de accion conjunta frente a espacios desacoplados.
- Reproducibilidad de entrenamiento: con los hiperparametros documentados (AdamW 1e-4, batch 32, seed 44, 100k pasos, B200) se puede replicar el experimento y medir varianza entre semillas.
- Prototipado de control de manos de 20 DoF: la salida de 27 articulaciones absolutas es util para validar retargeting y control de manos antropomorficas en simulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, metricas de error de posicion ni comparaciones cuantitativas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,1 GB, lo que sugiere un checkpoint de ese orden, pero no se especifica el desglose por paso ni el consumo en inferencia.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia no se indica hardware objetivo.
- Cabe en GPU consumer: no disponible (no se documenta).
- Opciones de despliegue: el checkpoint es `model.pt` de PyTorch con pesos y estadisticas, pensado para el script `posco_act_task_train.py` y LeRobot 0.4.4; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a una politica de difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, Diffusion Policy (Chi et al., 2023) y las implementaciones de LeRobot son las alternativas naturales, pero no hay cifras de rendimiento en esta ficha para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0ngt-m45-square-joint27-s44-100k | no disponible | no disponible (horizonte 32) | no disponible | no disponible | Hugging Face |
| Alternativas de Diffusion Policy | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Politica de tarea unica: solo resuelve la colocacion del saggar cuadrado sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Dependencia del simulador: las observaciones son renders de MuJoCo; el rendimiento en camaras reales no esta documentado y puede degradarse por la brecha sim-a-real.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial queda sin marco legal claro y debe consultarse con el autor.
- Sin model card completa: faltan pipeline, idiomas, licencia y parametros; la documentacion se limita a una descripcion tecnica breve.
- Riesgo de sobreajuste a los 45 layouts: el dataset es pequeno en variedad de escenas, lo que puede limitar la robustez ante objetos o posiciones no vistas.
- Sin metricas publicadas: no hay tasas de exito ni evaluaciones que permitan estimar fiabilidad en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion externa.
- El checkpoint incluye estadisticas de normalizacion; usarlo sin ellas o con otra normalizacion invalida las acciones generadas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ngt-m45-square-joint27-s44-100k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
