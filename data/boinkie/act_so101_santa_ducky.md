# boinkie/act_so101_santa_ducky

## Resumen

`boinkie/act_so101_santa_ducky` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv 2304.13705. No es un modelo de lenguaje: es un controlador visomotor que consume el estado articular de un brazo SO-101 y dos cámaras (muñeca y cenital) para producir comandos de acción de 6 dimensiones. Lo publica el usuario boinkie a través de la librería LeRobot de Hugging Face, con 51,7 millones de parámetros en formato safetensors.

El modelo resuelve una tarea única y muy concreta: coger un pato de Santa y colocarlo en un plato. Se entrenó con 51 episodios de teleoperación (11.673 fotogramas a 30 FPS) recogidos sobre un robot `so_follower`. Su relevancia es la de un ejemplo reproducible de extremo a extremo del flujo de trabajo de LeRobot: grabación de datos, entrenamiento con ACT y despliegue con `lerobot-rollout`.

Al ser una política de robótica y no un modelo generativo de texto, carece de ventana de contexto lingüística, de capacidades multilingües y de benchmarks de razonamiento. Su evaluación se mide en tasa de éxito por ensayos físicos, dato que el autor no ha publicado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana temporal de observaciones, no especificada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un codificador visual (procesa las imágenes de las cámaras `wrist` y `top` a 480x640) con un transformer que predice trozos de acciones (action chunks) en lugar de pasos individuales. Esta predicción por bloques reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad del control. La entrada de estado es un vector de 6 dimensiones (`observation.state`) y la salida es un vector de acción también de 6 dimensiones, correspondiente a las articulaciones del SO-101.

El entrenamiento se realizó con LeRobot 0.6.2: 40.000 pasos, batch de 8, optimizador AdamW, tasa de aprendizaje 1e-5 y semilla 1000. El dataset `boinkie/santa_ducky_20261103_145920` contiene 51 episodios y 11.673 fotogramas a 30 FPS de una única tarea de manipulación. No se documenta uso de RLHF, DPO ni aumentación de datos; es aprendizaje por imitación supervisado puro sobre teleoperación.

## Capacidades

- Control visomotor de un brazo robótico SO-101 (`so_follower`) a partir de estado articular e imágenes.
- Ejecución de la tarea de picking and placing: coger el pato de Santa y depositarlo en el plato.
- Predicción de acciones por chunks para movimiento suave y consistente.
- Fusión de dos vistas de cámara (muñeca y cenital) para localización del objeto.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Reproducción de un pipeline completo de imitación: sirve como referencia docente para grabar datos con LeRobot, entrenar una política ACT y desplegarla en un SO-101 real.
- Automatización de una celda de picking acotada: el modelo ejecuta de forma autónoma la tarea de coger el pato y colocarlo en el plato durante sesiones de hasta 60 segundos con `--duration=60`.
- Base para fine-tuning en tareas similares: al ser un checkpoint ACT de 51,7 M de parámetros y licencia MIT, se puede reentrenar con un dataset propio de manipulación de objetos pequeños.
- Validación de hardware SO-101: útil para comprobar calibración de cámaras y articulaciones antes de entrenar políticas más complejas.
- Benchmark interno de infraestructura de inferencia robótica: permite medir latencia de `lerobot-rollout` en una GPU concreta con una política de tamaño conocido.
- Demostraciones en investigación de aprendizaje por imitación: ejemplo de cómo ACT generaliza (o no) ante cambios de posición del objeto o iluminación, aunque el autor no reporta esas pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (ni número de ensayos ni tasa de éxito).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros, el checkpoint en FP32 ocupa del orden de 200 MB, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060, RTX 4090, A100, H100); el cuello de botella real es la captura de dos cámaras a 30 FPS, no el modelo.
- Cabe en GPU consumer: sí, en prácticamente todas las NVIDIA modernas; también es viable en CPU para pruebas, aunque con mayor latencia.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), o scripts propios con PyTorch y la librería `lerobot`; no aplica vLLM, llama.cpp ni Ollama porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del hardware, de las cámaras y de la frecuencia de control del SO-101 (30 FPS en los datos de entrenamiento).

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boinkie/act_so101_santa_ducky | 51,7 M | ACT | Picking de un objeto en SO-101 | MIT | Hugging Face (30 descargas) |
| Políticas ACT de LeRobot (referencia) | ~50 M (configuración estándar) | ACT | Manipulación genérica | MIT (código) | Hugging Face / GitHub |
| Políticas Diffusion Policy | variable (mayor) | Diffusion | Manipulación visomotora | MIT (código) | Repos de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, tipo y licencia.

## Limitaciones y advertencias

- Entrenada para una única tarea y un único entorno: "Pick up the santa ducky and place it in the plate"; no generaliza a otros objetos ni posiciones sin reentrenamiento.
- Sin resultados de evaluación publicados: se desconoce la tasa de éxito real y la robustez ante cambios de iluminación, distracciones o variaciones de posición.
- Requiere hardware concreto: robot `so_follower` y dos cámaras con los nombres `wrist` y `top`; los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- Dataset pequeño: 51 episodios y 11.673 fotogramas, lo que limita la diversidad de situaciones cubiertas.
- Riesgo de sobreajuste al entorno de grabación y de fallos ante objetos o configuraciones distintas.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos, pero puede heredar sesgos de la teleoperación humana (posiciones, velocidades y estilos del operador).
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- La model card deja la licencia como "More Information Needed" en la sección de detalles, aunque el campo del repositorio indica MIT; conviene verificar antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boinkie/act_so101_santa_ducky
- Dataset de entrenamiento: https://huggingface.co/datasets/boinkie/santa_ducky_20261103_145920
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=boinkie/santa_ducky_20261103_145920
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
