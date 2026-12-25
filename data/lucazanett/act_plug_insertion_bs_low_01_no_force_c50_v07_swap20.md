# lucazanett/act_plug_insertion_bs_low_01_no_force_c50_v07_swap20

## Resumen

La política `act_plug_insertion_bs_low_01_no_force_c50_v07_swap20` es un modelo de imitación robótica basado en ACT (Action Chunking with Transformers), desarrollado por el usuario `lucazanett` y entrenado con LeRobot 0.7.0. Resuelve una tarea concreta de manipulación: recoger un cargador e insertarlo en la toma central. En lugar de predecir una acción por paso, genera fragmentos (chunks) de acciones, lo que aporta estabilidad ante el ruido del entorno.

El modelo cuenta con 51,6 millones de parámetros (metadatos del Hub) y una ventana de contexto equivalente a su horizonte de acción, no especificado en la información disponible. Consume observaciones de estado (12 dimensiones) y dos vistas RGB de 480×640 (cámara trasera y de muñeca), y produce acciones de 10 dimensiones.

Es relevante como ejemplo reproducible de entrenamiento de políticas robotizadas de código abierto con LeRobot, aunque carece de licencia declarada, resultados de evaluación y datos de idiomas. Su tamaño pequeño (0,2 GB) permite desplegarlo en una GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.627.658 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de chunk de acciones no especificado) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (política robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que predice fragmentos cortos de acciones en lugar de acciones individuales; el paper de referencia es arXiv 2304.13705. El modelo recibe `observation.state` (12 dimensiones) y dos imágenes RGB de 480×640 (`behind_rgb` y `wrist_rgb`) y emite un vector `action` de 10 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `lucazanett/plug_insertion_bs_low_01_clean`: 100 episodios, 78.286 frames a 50 FPS, tarea "Pick up the charger and insert it in the middle socket", con un robot `hrii_panda`. Se usaron 400.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documentan técnicas de RLHF/DPO ni detalles extra de arquitectura (atención, número de capas o cabezas).

## Capacidades

- Ejecución de una tarea específica de manipulación robótica: recoger un cargador e insertarlo en la toma central.
- Generación de secuencias de acciones a partir de observaciones visuales (dos cámaras) y de estado.
- Control de un robot `hrii_panda` con actuador de 10 dimensiones.
- No dispone de capacidades de generación de texto, código, matemáticas, visión generalista, tool calling, agentes ni multilingüismo.
- No se ha documentado modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Automatización de ensamblaje en laboratorio: la política ejecuta la tarea de inserción de un cargador en una toma cuando el entorno coincide con las condiciones del dataset de entrenamiento.
- Prototipado de pipelines de imitación con LeRobot: sirve como ejemplo reproducible para validar el flujo de `lerobot-rollout` antes de entrenar políticas propias.
- Investigación en robótica de manipulación: punto de partida para estudiar el efecto de distintos chunks de acción y configuraciones de entrenamiento.
- Evaluación de la generalización visual: permite probar la sensibilidad del modelo ante cambios de iluminación, posición de objetos o cámaras mediante variaciones controladas.
- Benchmark interno de referencia: base para comparar formalmente con políticas ACT entrenadas en otros datasets del mismo robot.
- Formación y demostración educativa: ilustra el ciclo completo de recogida de datos con teleoperación, entrenamiento y despliegue en un robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,6 millones de parámetros y pesos de 0,2 GB, el modelo cabe en cualquier GPU de consumo actual (estimación orientativa, no publicada).
- GPU recomendadas: no disponibles; por tamaño, una RTX 4090 o una A100/H100 son más que suficientes.
- Cabe en consumer GPU: sí, por tamaño de pesos (tarjetas tipo RTX 3060 o superiores son suficientes, según la estimación).
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de inferencia en PyTorch; no se documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría y tamaño (políticas ACT para el robot `hrii_panda`).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; por la naturaleza del entrenamiento por imitación, el modelo está condicionado a las condiciones del dataset (`plug_insertion_bs_low_01_clean`), con 100 episodios y a 50 FPS.
- Riesgo de alucinación: no aplica en el sentido de lenguaje; el riesgo equivalente es la ejecución de trayectorias no seguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma; el modelo no procesa texto. La generalización a nuevas posiciones, iluminaciones o distracciones no está documentada.
- Restricciones de licencia: la licencia no está disponible, por lo que el uso comercial no está autorizado de forma explícita.
- Caveats para producción: no hay resultados de éxito en robot real, no se documentan métricas de robustez ni latencia, y el despliegue exige calibrar el robot y las cámaras con los mismos nombres de observación del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/act_plug_insertion_bs_low_01_no_force_c50_v07_swap20
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/plug_insertion_bs_low_01_clean
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/plug_insertion_bs_low_01_clean
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de aprendizaje por imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
