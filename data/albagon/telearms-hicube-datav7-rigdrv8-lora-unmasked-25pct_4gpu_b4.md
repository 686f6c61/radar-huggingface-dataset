# albagon/telearms-hicube-datav7-rigdrv8-lora-unmasked-25pct_4gpu_b4

## Resumen

`albagon/telearms-hicube-datav7-rigdrv8-lora-unmasked-25pct_4gpu_b4` es un fine-tune mediante LoRA del modelo de robotica `lerobot/pi05_base` (pi0.5), desarrollado por el usuario albagon. El modelo esta orientado a control bimanual de un robot manipulador (TeleArms YAM) para la tarea de colocacion de cubos ("hi-cube placement"), dentro del ecosistema LeRobot de Hugging Face.

Se trata de un adaptador LoRA (r=128, alpha=128) entrenado sobre el 25% de un dataset propio de 20,3 millones de frames, con un total de 317.956 pasos de entrenamiento en 4 GPUs y batch global de 16. El repositorio incluye tanto los adaptadores LoRA por checkpoint como pesos fusionados completos en cuatro pasos intermedios, lo que permite evaluar la evolucion del entrenamiento.

Su relevancia es acotada: es un experimento de investigacion reproducible sobre politicas de robotica (vision-lenguaje-accion) y no un modelo de proposito general. No hay descargas ni likes, y la licencia y los idiomas no estan declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica vision-lenguaje-accion pi0.5 (base `lerobot/pi05_base`) con adaptador LoRA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (chunk de accion de 50 pasos, `n_action_steps` = 50) |
| Tipos de cuantizacion | no disponible (entrenamiento en `bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores LoRA y pesos fusionados) |
| Tamano del repositorio | 92,3 GB |
| Libreria | lerobot |
| Modelo base | `lerobot/pi05_base` |
| Rango LoRA | r = 128, alpha = 128 |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, una politica de robotica del tipo vision-lenguaje-accion (VLA) de la familia pi0.5. Sobre esa base se aplica un adaptador LoRA de rango 128 y alpha 128, con `train_vision = False` (la torre de vision permanece congelada) y atencion `sdpa`. El entrenamiento usa `bfloat16`, sin gradient checkpointing, con `loss_mask` desactivado y una tasa de aprendizaje de 1e-4 para LoRA y 2,5e-5 para el resto de modulos, con decaimiento hasta 2,5e-6 y 1000 pasos de warmup.

Los datos provienen del repositorio `albagon/telearms-hi-cube-placement-datav7-rigdrv8` (revision `7cd0fd15...`), del que se usa el 25% (20.349.168 frames), con un split de evaluacion del 9,98%. El entrenamiento se ejecuto en 4 GPUs con batch por GPU de 4 (batch global 16), durante 317.956 pasos, guardando cada 15.898 pasos y evaluando cada 500. Se generaron pesos fusionados en los pasos 79.490, 158.980, 238.470 y 317.956.

## Capacidades

- Generacion de acciones de control para robot bimanual (TeleArms YAM) en tareas de manipulacion, especificamente colocacion de cubos.
- Politica VLA: consume observaciones visuales y de estado del robot y produce secuencias de acciones de 50 pasos (`chunk_size` = 50).
- Fine-tune LoRA sobre pi0.5, lo que permite adaptar la politica base a un entorno y tarea concretos sin reentrenar la torre de vision.
- Multiples checkpoints intermedios y pesos fusionados para evaluar el progreso del entrenamiento.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues; el modelo es exclusivamente una politica de robotica.

## Casos de uso

- Investigacion en aprendizaje por imitacion: evaluar como escala el rendimiento de un adaptador LoRA de pi0.5 al aumentar los pasos de entrenamiento, comparando los cuatro checkpoints fusionados disponibles.
- Control de robot bimanual en laboratorio: desplegar la politica sobre un robot TeleArms YAM para ejecutar la tarea de colocacion de cubos en un entorno controlado.
- Reproduccion de experimentos: el repositorio guarda la configuracion de lanzamiento y de entrenamiento, lo que permite reproducir el run con los mismos hiperparametros (4 GPUs, batch 16, 25% de datos).
- Estudio de eficiencia de LoRA en VLA: comparar r=128 frente a fine-tuning completo o rangos menores en tareas de manipulacion.
- Generacion de datos sinteticos de acciones: usar la politica como referencia para etiquetar trayectorias o validar politicas candidatas antes de desplegarlas.
- Benchmark interno de infraestructura de entrenamiento distribuido: el run documenta throughput y configuracion en 4 GPUs con `sdpa` y `bfloat16`, util para calibrar pipelines de LeRobot.
- Base para transferencia a otras tareas: reutilizar el adaptador como punto de partida para nuevos fine-tunes en tareas de manipulacion similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta hiperparametros y metricas de entrenamiento (pasos, frames vistos, split de evaluacion), sin valores de exito de la tarea ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 92,3 GB, pero incluye multiples checkpoints LoRA y pesos fusionados; el tamano de un unico checkpoint no se detalla.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 4 GPUs con batch por GPU de 4, pero no se especifica el modelo de GPU.
- Cabe en consumer GPU: no disponible; no hay datos de VRAM por checkpoint.
- Opciones de despliegue: el modelo usa la libreria `lerobot` y pesos safetensors. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una politica de robotica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `albagon/telearms-hicube-datav7-rigdrv8-lora-unmasked-25pct_4gpu_b4` | LoRA de pi0.5 para robotica | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| `lerobot/pi05_base` | Politica VLA base pi0.5 | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros fine-tunes de pi0.5 en LeRobot | Politicas VLA adaptadas | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Entrenado sobre un unico dataset y una unica tarea (colocacion de cubos con TeleArms YAM); la generalizacion a otras tareas o robots no esta demostrada.
- Solo se uso el 25% de los datos disponibles (`data_seen_percent` = 25,0), lo que puede limitar el rendimiento frente a un entrenamiento con el dataset completo.
- La torre de vision esta congelada (`train_vision = False`), por lo que la adaptacion visual al nuevo entorno es limitada.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor y al modelo base.
- No hay metricas de exito de la tarea publicadas; el rendimiento real en el robot es desconocido.
- Repositorio muy grande (92,3 GB) por la acumulacion de checkpoints y pesos fusionados; requiere planificacion de almacenamiento.
- Sin descargas ni validacion comunitaria: es un experimento de investigacion, no un modelo listo para produccion.
- Riesgo de sobreajuste al entorno de entrenamiento y de fallos ante variaciones de iluminacion, posicion de objetos o configuracion del robot.

## Enlaces

- Hugging Face: https://huggingface.co/albagon/telearms-hicube-datav7-rigdrv8-lora-unmasked-25pct_4gpu_b4
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/albagon/telearms-hi-cube-placement-datav7-rigdrv8
