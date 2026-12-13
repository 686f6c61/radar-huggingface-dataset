# DecentVLA/droid8_pi05_cent

## Resumen

droid8_pi05_cent es un checkpoint de robótica basado en π0.5 (pi05), la política vision-language-action (VLA) de Physical Intelligence, publicada por el colectivo DecentVLA dentro de su iniciativa de aprendizaje federado. El modelo parte de `pi05_base` y se somete a un fine-tuning completo sobre la unión de los datos de ocho "edificios" (clientes) del dataset DROID, con un presupuesto de 100.000 pasos y batch de 256, replicando la receta `pi05_full_droid_finetune` de openpi. La variante "cent" corresponde a un entrenamiento centralizado, es decir, con acceso agregado a todos los datos de los clientes, y sirve como referencia frente a las variantes federadas del mismo proyecto.

El modelo resuelve el problema de control robótico de manipulación a partir de observaciones visuales y estado propioceptivo: recibe dos cámaras (exterior izquierda y muñeca) junto con siete posiciones articulares y el estado del gripper, y genera chunks de 15 pasos de acciones de posición articular absoluta más gripper. Es relevante porque proporciona un punto de comparación reproducible y de código abierto (Apache 2.0) para estudiar el coste de la federación frente al entrenamiento centralizado en robótica, usando el conjunto DROID de 38.979 episodios.

El checkpoint se distribuye en formato openpi oficial (parámetros JAX más estadísticas de normalización) y se sirve con el servidor de openpi; el repositorio incluye además un checkpoint de reanudación de decent-vla y un cliente para robot DROID real con control en posición articular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5 de openpi, en JAX; no se detalla la composición interna en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo opera sobre observaciones de cámara y estado, no sobre texto libre) |
| Tipos de cuantizacion | no disponible (checkpoint en precisión de entrenamiento para openpi) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint openpi (`params/` + `assets/droid/norm_stats.json`); checkpoint de reanudación en `.pt` (`server_round_0400.pt`) |
| Tamano del repositorio | 18,7 GB |
| Entradas | Cámara exterior 1 + cámara de muñeca; 7 posiciones articulares + gripper |
| Salidas | Chunks de 15 pasos de posiciones articulares absolutas + gripper |
| Dataset de entrenamiento | `DecentVLA/droid8_openpi` (38.979 episodios DROID de los 8 edificios más grandes) |
| Presupuesto de entrenamiento | 100.000 pasos, batch 256 |
| Hardware de servicio | GPU NVIDIA; servicio ≥ 16 GB de VRAM; RoboLab ≥ 48 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `pi05_base`, la política π0.5 de openpi implementada en JAX. Sigue la receta "joint-position DROID" de openpi, con las mismas entradas y salidas que `pi05_droid_jointpos`: dos flujos de cámara, estado articular de siete dimensiones más gripper, y predicción de chunks de 15 acciones de posición articular absoluta. No se especifican en la información disponible el número de parámetros, la composición exacta del backbone ni detalles de atención o decodificación.

El entrenamiento es centralizado sobre la unión de los datos de los ocho clientes del dataset `DecentVLA/droid8_openpi` (38.979 episodios DROID), con 100.000 pasos y batch 256, el mismo presupuesto que `pi05_full_droid_finetune`. No se documentan en la información proporcionada fases de RLHF, DPO ni otras etapas de alineación posteriores al fine-tuning supervisado. La innovación metodológica del proyecto es el marco de comparación federado-centralizado: este checkpoint "cent" actúa como referencia centralizada frente a las variantes federadas del mismo colectivo.

## Capacidades

- Control robótico de manipulación por imitación: genera secuencias de acciones de posición articular a partir de imágenes y estado propioceptivo.
- Predicción en chunks de 15 pasos de posiciones articulares absolutas más gripper, con estadísticas de normalización específicas del dataset.
- Operación con dos cámaras (exterior izquierda y muñeca) y control en posición articular, compatible con la plataforma DROID.
- Servicio mediante el servidor de openpi (`scripts/serve_policy.py`) con configuración `pi05_droid_jointpos`.
- Evaluación en simulación con RoboLab (tareas de la familia pi0, por ejemplo la variante de color) y despliegue en robot DROID real mediante `droid_jointpos_main.py`.
- Límite de seguridad por paso articular configurable (`--max-joint-step`, por defecto 0,25 rad) en el cliente de robot real.
- No se documentan capacidades de tool calling, agentes multi-paso, diálogo multilingüe ni modalidades de audio en la información disponible.

## Casos de uso

- Investigación en aprendizaje federado para robótica: este checkpoint centralizado sirve como línea base para medir la brecha de rendimiento de las variantes federadas entrenadas sobre los mismos ocho clientes, usando el mismo dataset y presupuesto de pasos.
- Reproducción de la receta openpi DROID: permite replicar el fine-tuning `pi05_full_droid_finetune` sobre un subconjunto documentado de DROID y comparar resultados con el checkpoint oficial `pi05_droid_jointpos`.
- Evaluación estandarizada en simulación: con RoboLab y el servidor de openpi se pueden ejecutar tareas de manipulación (por ejemplo, la tarea de color) y obtener métricas comparables entre checkpoints.
- Despliegue en un robot DROID real: el cliente `droid_jointpos_main.py` conecta el servidor de política con el hardware mediante control en posición articular, con límite de seguridad por paso.
- Estudio de normalización y transferencia entre dominios: las estadísticas `norm_stats.json` incluidas permiten analizar cómo afecta la agregación de datos de ocho edificios a la distribución de acciones.
- Punto de partida para fine-tuning adicional: el checkpoint `server_round_0400.pt` y su configuración YAML permiten reanudar o continuar el entrenamiento sobre datos propios.
- Docencia y prototipado en VLA: al ser Apache 2.0 y servirse con openpi, es adecuado para cursos y experimentos que requieran una política de manipulación reproducible sin entrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para servicio: al menos 16 GB en una GPU NVIDIA para servir la política con openpi.
- VRAM para evaluación en RoboLab: al menos 48 GB (por ejemplo, RTX de gama alta o A100/H100).
- El repositorio ocupa 18,7 GB; conviene descargar solo el subdirectorio `openpi/*` para el servicio (`--include "openpi/*"`).
- El servidor de openpi se lanza con `XLA_PYTHON_CLIENT_MEM_FRACTION=0.5` en el ejemplo de la model card, lo que sugiere reservar aproximadamente la mitad de la memoria de la GPU al proceso JAX.
- Despliegue mediante el servidor de openpi (`scripts/serve_policy.py`) con el fork de openpi de RoboLab; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Entrenamiento | Entradas/salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| droid8_pi05_cent | π0.5 (`pi05_base`) | Centralizado sobre 8 clientes DROID, 100k pasos, batch 256 | Cámara exterior + muñeca; 7 articulaciones + gripper; chunks de 15 | Apache 2.0 | Hugging Face (DecentVLA) |
| `pi05_droid_jointpos` (openpi) | π0.5 | Fine-tuning DROID estándar de openpi | Mismas entradas/salidas que este modelo | Según openpi (no verificada en la información disponible) | openpi |
| Variantes federadas de DecentVLA | π0.5 | Federado sobre los mismos 8 clientes | Mismas entradas/salidas | Apache 2.0 (según el proyecto) | Hugging Face (DecentVLA) |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en control robótico DROID con posición articular; no es un modelo de lenguaje general ni admite prompts de texto libre.
- Depende de la configuración exacta de cámaras y del orden de articulaciones del dataset; un montaje distinto requiere recalibrar y probablemente reentrenar.
- Entrenado solo con los ocho edificios más grandes de DROID; puede generalizar mal a entornos, objetos o morfologías no representados.
- El cliente de robot real aplica un límite de paso articular por defecto de 0,25 rad; valores mayores aumentan el riesgo de movimientos bruscos.
- No se documentan evaluaciones de sesgo, robustez ante cambios de iluminación ni tasas de éxito en el robot real.
- El checkpoint se distribuye como pull request pendiente de fusión en el repositorio; verificar la integridad de los archivos antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos DROID y las condiciones del dataset subyacente deben revisarse por separado.
- No se especifican requisitos de versión de openpi ni de JAX; usar el fork indicado por RoboLab para evitar incompatibilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DecentVLA/droid8_pi05_cent
- Dataset de entrenamiento: https://huggingface.co/datasets/DecentVLA/droid8_openpi
- Openpi (Physical Intelligence): no disponible en la información proporcionada
- RoboLab (NVLabs): no disponible en la información proporcionada
- Runbook y código de decent-vla (`examples/droid/README_droid8.md`, tag `droid8-v1`): no disponible en la información proporcionada
