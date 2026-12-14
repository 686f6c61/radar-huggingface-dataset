# brouthen/act_so101_pick_rb_mixed_b32_38k

## Resumen

`act_so101_pick_rb_mixed_b32_38k` es una política de imitación basada en la arquitectura ACT (Action Chunking Transformer) entrenada desde cero con LeRobot 0.7.0 sobre el conjunto de datos `molnrb/so101_pick_rb_mixed`. El autor, brouthen, la publica como una colección de checkpoints completos de `pretrained_model` para controlar un brazo robótico SO-101 en una tarea concreta de manipulación: recoger una pelota rayada de un cuenco lleno de pelotas rojas y azules.

El modelo no es un LLM ni un modelo multimodal generativo, sino una política visomotora que mapea observaciones (dos cámaras, `top` y `wrist`, a 640x480 y 30 fps) a secuencias de acciones articulares. Su relevancia es práctica: sirve como referencia reproducible de un pipeline completo de entrenamiento ACT en robótica de bajo coste con LeRobot, incluyendo checkpoints intermedios y métricas de pérdida en episodios no vistos.

El repositorio ocupa 1,2 GB y contiene seis checkpoints (de 5.000 a 30.000 pasos) más el estado final del entrenamiento, que se detuvo manualmente en torno al paso 31.500 de los 38.000 planificados. No se publican datos de benchmarks de éxito en la tarea, solo pérdida de validación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder con *action chunking*: el encoder procesa las observaciones visuales y el estado del robot, y el decoder predice un bloque de acciones futuras en lugar de una sola acción, lo que reduce el error de acumulación y suaviza el control. En esta ficha no se detalla la configuración interna (número de capas, dimensión oculta, tamaño del chunk), porque la model card no la especifica; se indica únicamente que se entrenó con LeRobot 0.7.0 y precisión bf16.

El entrenamiento se realizó sobre 80 episodios del dataset `molnrb/so101_pick_rb_mixed`, con dos cámaras (`top` y `wrist`) a 640x480 y 30 fps. Hiperparámetros declarados: batch 32, learning rate 2e-5, bf16, 38.000 pasos planificados y parada manual alrededor del paso 31.500. Se reservó un 5 % de episodios para validación (4 episodios, semilla 1000). No se menciona RLHF, DPO ni aumento de datos; es entrenamiento supervisado de imitación puro.

La pérdida en validación se estabiliza pronto: 0,3434 a 5.000 pasos, 0,3292 a 10.000 (el mínimo), 0,3339 a 15.000, 0,3356 a 20.000, 0,3330 a 25.000 y 0,3314 a 30.000. El propio autor advierte que, con solo cuatro episodios de validación, diferencias de unos puntos porcentuales son ruido.

## Capacidades

- Control visomotor de un brazo SO-101 para una tarea de picking concreta (pelota rayada en un cuenco de pelotas rojas y azules).
- Predicción de secuencias de acciones (*action chunks*) a partir de dos vistas de cámara y del estado del robot.
- Generalización limitada dentro de la distribución del dataset de entrenamiento (posiciones y apariencias similares a las grabadas).
- No soporta tool calling, function calling ni razonamiento multi-paso simbólico: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo *thinking*, visión generativa ni audio.

## Casos de uso

- Reproducción de un pipeline ACT completo: descargar un checkpoint concreto (`010000/`) y ejecutar `lerobot-rollout` con el mismo robot, nombres de cámara y resolución que en la grabación, para validar el flujo de LeRobot de extremo a extremo.
- Base para *fine-tuning* en tareas de picking similares: al ser un `pretrained_model` completo, se puede reentrenar con un dataset propio de otro objeto o color y comparar curvas de pérdida.
- Estudio de dinámicas de entrenamiento en robótica de bajo coste: los seis checkpoints permiten analizar cómo evoluciona la política entre 5.000 y 30.000 pasos con un dataset pequeño (80 episodios).
- Referencia para investigación en imitación con action chunking: útil para comparar ACT frente a otras políticas (difusión, VLA) en el mismo banco de pruebas SO-101.
- Demostración educativa de manipulación robótica: el modelo y el dataset son reproducibles en un SO-101 físico para talleres o cursos de robótica.
- Evaluación de robustez ante cambios de iluminación o posición: sirve como punto de partida para medir la degradación de una política entrenada con pocos episodios cuando se altera el entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la pérdida en validación (media sobre 4 episodios no vistos):

| Checkpoint | Pérdida en validación |
|---|---|
| `005000/` | 0,3434 |
| `010000/` | 0,3292 |
| `015000/` | 0,3339 |
| `020000/` | 0,3356 |
| `025000/` | 0,3330 |
| `030000/` | 0,3314 |

No hay tasas de éxito en la tarea ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política ACT de tamaño moderado (repositorio de 1,2 GB con seis checkpoints, es decir, unos 200 MB por checkpoint), cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; una RTX 3060 o superior debería bastar para inferencia en bf16, y una RTX 4090 o A100 para reentrenamiento.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño de los pesos; no confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con `--policy.path` apuntando al directorio del checkpoint; el resto del ecosistema (vLLM, llama.cpp, Ollama, TGI) no aplica a este tipo de política.
- Latencia y throughput: no disponibles. La inferencia debe ejecutarse a 30 fps para coincidir con la frecuencia de grabación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas ACT o alternativas comparables (por ejemplo, políticas de difusión o VLA sobre SO-101) con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenada con solo 80 episodios y validada con 4: la generalización fuera de la distribución grabada es muy limitada y las diferencias de pérdida entre checkpoints son ruido según el propio autor.
- El entrenamiento se detuvo manualmente antes de completar los 38.000 pasos planificados; el último checkpoint es el 030000.
- Requiere exactamente el mismo robot, nombres de cámara y resolución que en la grabación para que `lerobot-rollout` funcione correctamente.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- No hay tasas de éxito publicadas, por lo que no se puede garantizar el rendimiento real en la tarea.
- Riesgo de sobreajuste al entorno visual del dataset (colores, iluminación, posiciones del cuenco).
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento simbólico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brouthen/act_so101_pick_rb_mixed_b32_38k
- Dataset de entrenamiento: https://huggingface.co/datasets/molnrb/so101_pick_rb_mixed
- LeRobot (librería): https://github.com/huggingface/lerobot
