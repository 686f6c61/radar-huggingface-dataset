# learner1119/gr00t-n1.7-posco-r2s-tp-round-eef29-50k

## Resumen

`gr00t-n1.7-posco-r2s-tp-round-eef29-50k` es un fine-tuning de la politica robotica GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`, 3.000 millones de parametros) publicado por el usuario `learner1119` en Hugging Face. Se trata de una politica de una sola tarea ("one-task policy") entrenada para que un brazo robotico con mano antropomorfica coja un plato redondo (saggar) con la mano izquierda y lo deposite en la bandeja izquierda, en el contexto de un caso POSCO (TP only frente a MP only).

El entrenamiento combina datos reales y simulados: los episodios de teleoperacion real del 12-09 se replicaron en un modelo MuJoCo real2sim (`posco_square_round_tray_tp_real2sim_mujoco`), junto con los episodios redondos de los layouts de entrenamiento compartidos y 10 layouts reales reservados por tarea. Las camaras utilizadas son la de la cabeza y la de la muneca activa, renderizadas en MuJoCo.

Es relevante como ejemplo de flujo de trabajo real2sim para politicas de manipulacion con modelos fundacionales: parte de un VLM congelado, define una accion de horizonte 30 sobre un espacio de estado/accion `eef29` (pose de la palma mas 20 articulaciones de la mano) y entrena 50.000 pasos con un unico B200. El repositorio no incluye model card completa, licencia ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`); VLM congelado durante el fine-tuning |
| Parametros totales | 3B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de GR00T N1.7, la politica robotica de NVIDIA basada en un VLM de 3.000 millones de parametros. En este entrenamiento el VLM se mantiene congelado y se ajustan las cabezas de accion. La accion se define sobre un espacio `eef29`: la pose del sitio de la palma activa (`lpalm` / `rpalm`) en `arm_base_link` como xyz mas las dos primeras filas de la matriz de rotacion R (9 dimensiones, obtenidas por cinematica directa de las articulaciones medidas para el estado y de las articulaciones comandadas para la accion, sobre el modelo `rim_v6 ffw_sh5`), mas las 20 articulaciones de la mano activa. En inferencia, los objetivos articulares se recuperan mediante la cinematica inversa de `rim_v6`.

El entrenamiento usa un horizonte de accion de 30, learning rate 1e-4, batch de 32, semilla 42 y 50.000 pasos con checkpoint cada 10.000, ejecutado en una sola NVIDIA B200. Los datos provienen de los episodios de teleoperacion real del 12-09 replicados en el modelo real2sim de MuJoCo, los episodios redondos de los layouts de entrenamiento compartidos y 10 layouts reales reservados por tarea. La configuracion se define en `gr00t_ffw_sh5_posco_task_eef29_h30_config.py` y `modality.json` (colocado en `meta/` del dataset). No se detalla el numero total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Manipulacion robotica de una sola tarea: coger el plato redondo con la mano izquierda y depositarlo en la bandeja izquierda.
- Control de brazo y mano antropomorfica mediante objetivos articulares recuperados por IK.
- Percepcion visual desde dos camaras: cabeza y muneca activa (render de MuJoCo).
- Prediccion de acciones con horizonte de 30 pasos.
- Integracion con el ecosistema GR00T N1.7 de NVIDIA para politicas de robot.
- No se documentan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues, al tratarse de una politica robotica especializada.

## Casos de uso

- Automatizacion de picking y placing en linea de produccion: el modelo ejecuta la secuencia de coger el plato redondo y dejarlo en la bandeja izquierda, adecuado para tareas repetitivas de una sola estacion.
- Validacion de pipelines real2sim: sirve para comprobar que los episodios de teleoperacion real replicados en MuJoCo producen politicas que luego se transfieren al robot real.
- Evaluacion de espacios de accion `eef29`: util para comparar el control por pose de palma mas articulaciones de mano frente a otras representaciones de accion.
- Prototipado rapido de politicas de una tarea: con 50.000 pasos y un solo B200, es un punto de partida para experimentos de fine-tuning sobre GR00T N1.7.
- Benchmark interno de generalizacion: los 10 layouts reales reservados por tarea permiten medir la transferencia a configuraciones no vistas.
- Investigacion en manipulacion con manos antropomorficas: el uso de 20 articulaciones de mano y camara de muneca es representativo de tareas de destreza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 3B parametros, por lo que en fp16 requeriria del orden de 6 GB solo para pesos, sin contar cabezas de accion ni buffers.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA B200; para inferencia no se especifica.
- Cabe en GPU consumer: no confirmado; por tamano del modelo base (3B) seria plausible en GPUs con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: no disponibles (no se documenta vLLM, llama.cpp, Ollama ni TGI; se trata de una politica robotica, no de un LLM de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la informacion recibida.

## Limitaciones y advertencias

- Politica de una sola tarea: no generaliza a otras tareas ni objetos fuera del plato redondo y la bandeja izquierda.
- Entrenada principalmente sobre datos real2sim de MuJoCo; la transferencia al robot real puede degradarse por diferencias de simulacion a realidad.
- Solo se evalua con 10 layouts reales reservados por tarea; la robustez ante variaciones no esta cuantificada.
- Licencia no declarada: no se puede confirmar el uso comercial.
- Idiomas no declarados; irrelevante para una politica robotica, pero impide cualquier uso como modelo de lenguaje.
- Riesgo de alucinacion no aplicable en el sentido de LLM, pero si de acciones incorrectas o inseguras en el robot.
- No hay model card completa ni documentacion de sesgos; el repositorio tiene 0 descargas y 0 likes, sin validacion externa.
- El checkpoint publicado corresponde a 50.000 pasos; no se indica cual de los checkpoints intermedios es el recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-tp-round-eef29-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
