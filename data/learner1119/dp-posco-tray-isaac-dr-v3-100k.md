# learner1119/dp-posco-tray-isaac-dr-v3-100k

## Resumen

dp-posco-tray-isaac-dr-v3-100k es una política de difusión (Diffusion Policy) para control robótico de manipulación bimanual, desarrollada por el usuario learner1119 y publicada en Hugging Face. No es un modelo de lenguaje: se trata de un checkpoint de imitación entrenado con la implementación DiffusionPolicy de lerobot 0.4.4 (tamaños por defecto, backbone ResNet-18) para ejecutar una tarea concreta de pick-and-place sobre dos bandejas con un robot de dos brazos.

El modelo resuelve una tarea específica de la factoría POSCO: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un cilindro gris en la bandeja izquierda. Se entrenó sobre 100 episodios a 10 fps con imágenes renderizadas en Isaac Sim aplicando domain randomization, y las trayectorias motoras provienen de movimientos MP ejecutados con la física PhysX de Isaac. El checkpoint final corresponde al paso 100.000 de entrenamiento.

Es relevante como ejemplo de pipeline completo de aprendizaje por imitación en simulación con aleatorización de dominio, y por su empaquetado reproducible: checkpoints cada 10.000 pasos, estadísticas de normalización incluidas y episodios de validación reservados. Su utilidad es acotada: no acepta instrucciones en lenguaje natural y está atado a una morfología de robot y a una tarea concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (lerobot 0.4.4, tamaños por defecto, backbone ResNet-18) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos de acción |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt` de PyTorch) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save`: `model`, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

Diffusion Policy es un modelo generativo de acciones basado en difusión que predice secuencias de acciones (chunks) condicionadas por observaciones visuales y de estado. En este caso se usa la implementación de lerobot 0.4.4 con tamaños por defecto y un extractor visual ResNet-18. La entrada son tres cámaras (cam_head, cam_wrist_left, cam_wrist_right) redimensionadas a 192 x 336 píxeles, más el estado de 57 articulaciones. La salida son las 57 articulaciones como objetivos absolutos a 10 Hz, con un horizonte de 32 pasos y 10 pasos de muestreo DDIM.

El entrenamiento se realizó durante 100.000 pasos con batch 32, optimizador AdamW con learning rate 1e-4, warm-up y decaimiento coseno, semilla 42, en una única NVIDIA B200. El dataset (`learner1119/posco_square_cylinder_tray_mp_isaac_dr`, revisión v2.1, 100 episodios a 10 fps) se generó ejecutando movimientos MP con la física PhysX de Isaac e imágenes renderizadas en Isaac Sim con domain randomization. La tarea se codifica como +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) en la dimensión 55 del estado normalizado (head_joint2), una articulación que nunca se mueve en los datos. El modelo no acepta lenguaje.

## Capacidades

- Generación de secuencias de acción de 57 articulaciones a 10 Hz para control bimanual.
- Condicionamiento multimodal: tres vistas de cámara más estado articular.
- Política de difusión con muestreo DDIM de 10 pasos, lo que permite inferencia relativamente rápida.
- Selección de tarea mediante un valor escalar (+1/-1) inyectado en el estado, no mediante instrucciones en lenguaje.
- Movimientos bimanuales coordinados: colocación simultánea de dos objetos en dos bandejas.
- Robustez parcial a variaciones visuales gracias al domain randomization del dataset de entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües, de visión general ni de audio.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como checkpoint de referencia para reproducir experimentos de Diffusion Policy con lerobot 0.4.4 y comparar curvas de error frente a otros pasos de entrenamiento (hay checkpoints cada 10.000 pasos).
- Evaluación de sim-to-real: el modelo se entrenó con domain randomization en Isaac Sim, por lo que es un candidato directo para probar transferencia a un robot físico con la misma morfología de 57 articulaciones.
- Benchmark interno de políticas de manipulación: los episodios de validación reservados (4 cuadrados y 4 cilindros) y `val_mse.json` permiten medir error de acción en unidades normalizadas de forma objetiva.
- Docencia y demostraciones de robótica bimanual: ilustra cómo codificar una tarea discreta mediante una dimensión del estado cuando el modelo no acepta lenguaje.
- Base para fine-tuning en tareas de pick-and-place sobre bandejas: al incluir estadísticas de normalización y estructura de checkpoint documentada, se puede reentrenar con nuevos objetos o posiciones.
- Integración en pipelines de simulación a gran escala: el formato `model.pt` y las funciones `make_dp_policy` / `make_act_policy` facilitan el despliegue en bucles de evaluación automatizados dentro de Isaac.
- Estudio de la influencia del número de pasos de entrenamiento: la serie de checkpoints permite analizar la convergencia del error de validación a lo largo de 100.000 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es `val_mse.json`, que recoge el error de acción en unidades normalizadas sobre los episodios de validación reservados, pero no se proporcionan sus valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 2,2 GB e incluye pesos y estadísticas, pero no se detalla el tamaño del modelo ni el consumo en GPU.
- GPU de entrenamiento: una NVIDIA B200 (según la model card).
- GPU recomendadas para inferencia: no disponible; al usar ResNet-18 y un horizonte de 32, es plausible que quepa en GPUs de consumo, pero no hay confirmación en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado.
- Opciones de despliegue: carga mediante `torch.save` y las funciones `posco_act_common.make_act_policy` / `make_dp_policy`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; se conoce la frecuencia de control de 10 Hz y 10 pasos DDIM, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-tray-isaac-dr-v3-100k | Diffusion Policy (lerobot 0.4.4) | no disponible | horizonte 32, DDIM 10 | no disponible | Hugging Face |
| Otras Diffusion Policy de lerobot | Diffusion Policy | no disponible | según configuración | según repositorio | Hugging Face / GitHub |
| ACT (Action Chunking Transformer) | Transformer de imitación | no disponible | chunks de acción | según repositorio | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no acepta lenguaje natural: la tarea se selecciona mediante un valor +1/-1 en la dimensión 55 del estado, lo que limita su generalidad.
- Está atado a una morfología concreta de 57 articulaciones y a tres cámaras con nombres y resoluciones específicos (192 x 336).
- Entrenado únicamente en simulación (Isaac Sim con PhysX); el rendimiento en un robot real no está validado en la información disponible.
- Solo 100 episodios de entrenamiento y 8 de validación: riesgo de sobreajuste y de baja cobertura de situaciones fuera de distribución.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- Riesgo de alucinación en el sentido generativo no aplica, pero sí de acciones erróneas o inseguras fuera del dominio de entrenamiento.
- Sin datos publicados de benchmarks ni de latencia; difícil evaluar su idoneidad en producción sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/dp-posco-tray-isaac-dr-v3-100k
- Dataset de entrenamiento: `learner1119/posco_square_cylinder_tray_mp_isaac_dr` (revisión v2.1 / main)
- Repositorio de lerobot (implementación DiffusionPolicy 0.4.4): no disponible en la información proporcionada
- Paper de Diffusion Policy: no disponible en la información proporcionada
- Documentación de Isaac Sim: no disponible en la información proporcionada
