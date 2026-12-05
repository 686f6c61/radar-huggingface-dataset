# muacha/robotum-act-dk1-peg-insertion

## Resumen

Robotum ACT DK1 peg insertion es una politica de control robótico basada en la arquitectura ACT (Action Chunking with Transformers) de LeRobot, publicada por el usuario muacha. El modelo resuelve una tarea concreta de inserción de clavija (peg insertion) en simulación, entrenado sobre 50 episodios del conjunto de datos muacha/robotum-sim-dk1-peg-insertion. Su rasgo diferencial es que se ha entrenado exclusivamente con entradas "embodiment-free": tres flujos de cámara embomask de 320x240 y un estado TCP canónico de 20 dimensiones, de modo que predice acciones TCP canónicas (posición, rotación 6D y cierre por brazo) que cualquier robot puede ejecutar mediante su propia cinemática inversa.

Con 51.646.100 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en bucle cerrado a baja latencia. El autor declara una frecuencia de al menos 10 Hz con tres cámaras sobre una GPU de portátil RTX A3000, lo que lo sitúa en el rango de despliegue en hardware de consumo.

La relevancia actual reside en la propuesta de "cross-embodiment": un mismo modelo entrenado en el robot DK-1 puede ejecutarse en un SO-101 sin reentrenamiento, gracias a la abstracción del estado y las acciones a un espacio canónico. La licencia Apache 2.0 facilita su reutilización comercial, aunque la validación publicada se limita a simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot |
| Parametros totales | 51.646.100 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer que predice secuencias de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y estabiliza el control en bucle cerrado. En esta variante "embodiment-free", las entradas se abstraen a tres cámaras embomask de 320x240 y un vector de estado TCP canónico de 20 dimensiones; la salida es una acción TCP canónica por brazo compuesta por posición, rotación en representación 6D y señal de cierre del gripper. Esta representación intermedia permite que el mismo modelo se ejecute en robots distintos traduciendo las acciones canónicas mediante la cinemática inversa de cada plataforma.

El entrenamiento se realizó sobre los 50 episodios de entrenamiento del dataset muacha/robotum-sim-dk1-peg-insertion, en simulación sobre el robot DK-1. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables de forma habitual en políticas de imitación como ACT). La innovación destacable es la separación entre representación canónica y ejecución específica del robot, que habilita el transfer entre DK-1 y SO-101.

## Capacidades

- Control robótico de inserción de clavija (peg insertion) en bucle cerrado a partir de observaciones visuales y de estado.
- Predicción de acciones TCP canónicas: posición, rotación 6D y cierre del gripper por brazo.
- Generalización cross-embodiment: ejecución sobre DK-1 y SO-101 mediante cinemática inversa propia de cada robot.
- Procesamiento de tres flujos de cámara embomask a 320x240 como entrada visual.
- Inferencia a al menos 10 Hz con tres cámaras sobre GPU de portátil (RTX A3000).
- No dispone de capacidades de lenguaje, tool calling, agentes ni razonamiento multi-paso; es una política de control especializada.

## Casos de uso

- Automatización de ensamblaje en simulación: el modelo ejecuta la inserción de clavijas en entornos simulados, útil para validar pipelines de control antes de transferir a hardware real.
- Transferencia entre plataformas robóticas: al predecir acciones TCP canónicas, permite desplegar la misma política entrenada en DK-1 sobre un SO-101 sin reentrenamiento, reduciendo el coste de adaptación.
- Evaluación de arquitecturas cross-embodiment: sirve como referencia reproducible para investigar la abstracción de estado y acción entre robots con morfologías distintas.
- Generación de datos sintéticos de control: puede integrarse en bucles de simulación para producir trayectorias de inserción que alimenten otros entrenamientos.
- Prototipado rápido en hardware de consumo: con 51,6 M de parámetros y más de 10 Hz en una RTX A3000, es adecuado para pruebas en portátiles con GPU sin infraestructura dedicada.
- Benchmark de políticas de imitación: su configuración concreta (50 episodios, tres cámaras, estado TCP 20-D) permite comparar variantes de ACT y de representaciones canónicas en tareas de precisión.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados en bucle cerrado (simulación, 10 escenas de test reservadas por robot) cuya cabecera es "executed on / setting / success", pero los valores de las filas no están presentes en la información disponible. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors el peso en FP32 ronda los 0,2 GB, por lo que la VRAM necesaria es modesta y dominada por los buffers de las tres cámaras.
- GPU recomendadas: el autor valida ejecución a 10 Hz o más con tres cámaras en una RTX A3000 de portátil; GPUs de consumo equivalentes o superiores (RTX 3060, 4060, 4090) son suficientes.
- Cabe en GPU de consumo: sí, según la validación del autor en RTX A3000.
- Opciones de despliegue: librería LeRobot; el autor publica un runner de evaluación y de robot real en el repositorio de GitHub indicado.
- Latencia y throughput: al menos 10 Hz con tres cámaras en RTX A3000 (dato del autor); no se detallan cifras para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robotum ACT DK1 peg insertion | 51,6 M | no disponible | Peg insertion, cross-embodiment | Apache 2.0 | Hugging Face (muacha) |
| ACT original (LeRobot) | no disponible en la información | no disponible | Imitación visomotora genérica | Apache 2.0 (LeRobot) | Hugging Face / GitHub |
| Diffusion Policy | no disponible en la información | no disponible | Políticas de imitación basadas en difusión | según implementación | Repositorios académicos |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Validación exclusivamente en simulación: los resultados publicados corresponden a escenas simuladas; no hay evidencia de éxito en robot real en la información disponible.
- Tarea única: el modelo está especializado en inserción de clavijas y no generaliza a otras tareas sin reentrenamiento.
- Dataset reducido: entrenado con solo 50 episodios, lo que puede limitar la robustez ante variaciones de iluminación, textura u objetos no vistos.
- Dependencia de la representación canónica: el rendimiento cross-embodiment depende de que la cinemática inversa de cada robot traduzca fielmente las acciones TCP canónicas.
- Sin capacidades de lenguaje ni de razonamiento simbólico; no debe emplearse fuera del ámbito de control robótico.
- Riesgo de sobreajuste a la distribución del simulador DK-1; la transferencia a SO-101 requiere validación empírica adicional.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la procedencia del dataset asociado antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/robotum-act-dk1-peg-insertion
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/robotum-sim-dk1-peg-insertion
- Código, evaluación y runner de robot real: https://github.com/muayad-chalabi/robotum-embodiment-free-sim
- LeRobot (librería): https://github.com/huggingface/lerobot
