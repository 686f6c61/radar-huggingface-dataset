# Jakgal9/Ikar-2.6

## Resumen

Ikar 2.6 es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada con LeRobot 0.6.1 para el brazo izquierdo del robot ALOHA 2 en simulación MuJoCo. Resuelve una tarea de clasificación de formas: en cada episodio aparece un bloque aleatorio (círculo, cuadrado o rectángulo) en una posición aleatoria y el robot debe cogerlo e insertarlo en el orificio correspondiente, con una holgura de 3,5 mm entre bloque y orificio. El modelo tiene 51,67 millones de parámetros y ocupa 0,2 GB en el repositorio.

Es un proyecto de fin de asignatura de IA en robótica (UAM, 2026) y destaca por ser un caso documentado de sobreajuste: extiende el entrenamiento de Vega 2.5 hasta 200 000 pasos (unas 40 épocas) con una pérdida de entrenamiento menor, pero con una tasa de éxito inferior (39/60, 65%, frente a 41/60, 68%, con temporal ensembling). Es relevante para desarrolladores e investigadores de imitation learning que quieran evaluar políticas ACT pequeñas, reproducir experimentos de sobreajuste o comparar checkpoints de una misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con CVAE: ResNet18 (ImageNet) como backbone visual, d_model 512, 8 cabezas, FFN 3200, encoder de 4 capas, decoder de 1 capa, chunk 100, latente CVAE 32, peso KL 10 |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de observación por chunk de 100 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La política sigue la implementación por defecto de ACT en LeRobot: un encoder visual ResNet18 preentrenado en ImageNet procesa dos cámaras (frontal y de muñeca, 128×128), se combina con el estado del robot (7 valores: 6 articulaciones más pinza) y se pasa por un transformer con encoder de 4 capas y decoder de 1 capa (d_model 512, 8 cabezas, FFN 3200). El decoder genera chunks de 100 acciones mediante un CVAE con latente de 32 dimensiones y peso KL de 10. La acción representa posiciones objetivo de las articulaciones.

El entrenamiento usó 250 episodios (80 000 fotogramas a 30 fps) durante 200 000 pasos con batch 16 (unas 40 épocas), optimizador AdamW con lr 1e-5 también en el backbone, weight decay 1e-4 y grad clip 10, sobre una RTX 5060 Laptop de 8 GB. El autor documenta explícitamente que esta versión es un ejemplo de sobreajuste: la pérdida de entrenamiento baja respecto a Vega 2.5 pero la tasa de éxito empeora. La variante Lens aplica temporal ensembling (`temporal_ensemble_coeff = 0.01`, `n_action_steps = 1`) sobre los mismos pesos.

## Capacidades

- Control robótico de imitación para el brazo izquierdo de ALOHA 2 en MuJoCo: agarre e inserción de bloques en orificios con 3,5 mm de holgura.
- Política de acción por chunks de 100 pasos con CVAE, adecuada para tareas de manipulación de precisión.
- Entrada multimodal: estado de 7 valores más dos imágenes de 128×128 (frontal y muñeca).
- Inferencia con temporal ensembling opcional (variante Lens) para suavizar la ejecución.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de robótica.
- Estadísticas de normalización incluidas en los ficheros de preprocesador y postprocesador del repositorio.

## Casos de uso

- Evaluación de sobreajuste en imitation learning: el modelo sirve como caso controlado para comparar curvas de pérdida y tasas de éxito frente a Vega 2.5 y estudiar cuándo el entrenamiento prolongado degrada la generalización en políticas ACT.
- Reproducción de experimentos académicos: con 51,67 M de parámetros y 0,2 GB de pesos, se puede cargar en una GPU de consumo para replicar el entrenamiento y las métricas publicadas (39/60 y 41/60).
- Benchmark de inserción de precisión en simulación: la tarea con 3,5 mm de holgura permite medir robustez de políticas de manipulación en MuJoCo sin hardware real.
- Base para fine-tuning en tareas de clasificación de formas: al estar entrenada con LeRobot 0.6.1, se puede continuar el entrenamiento con nuevos episodios o variaciones de la tarea.
- Comparación de decodificación con y sin temporal ensembling: los mismos pesos permiten medir el efecto de `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1` sobre la tasa de éxito (65% frente a 68%).
- Docencia y prototipado en robótica: proyecto de asignatura con pipeline completo documentado (datos, arquitectura, hiperparámetros y evaluación) reutilizable como plantilla para prácticas de IA en robótica.
- Integración en pipelines de evaluación de LeRobot: la API `ACTPolicy.from_pretrained("Jakgal9/Ikar-2.6")` permite incorporarlo a scripts de rollout automatizados en MuJoCo.

## Benchmarks y rendimiento

Tasa de éxito en la tarea de clasificación de formas (éxito = bloque insertado en el orificio correcto), 30 episodios por semilla:

| Configuracion | Semilla 1000 | Semilla 2000 | Total |
|---|---|---|---|
| Ikar 2.6 (estandar) | 21/30 | 18/30 | 39/60 (65%) |
| Ikar 2.6 con temporal ensembling (Lens) | 21/30 | 20/30 | 41/60 (68%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 M de parámetros y pesos de 0,2 GB, la inferencia cabe holgadamente en GPUs de consumo (menos de 1 GB de pesos en precisión completa, más el overhead de las dos cámaras de 128×128).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB; el propio autor entrenó en una RTX 5060 Laptop de 8 GB.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot 0.6.1 (`ACTPolicy.from_pretrained`), con rollout en MuJoCo; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas de robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ikar 2.6 | 51,67 M | no disponible (chunk de 100 acciones) | 39/60 (65%); 41/60 (68%) con Lens | no disponible | Hugging Face (Jakgal9/Ikar-2.6) |
| Vega 2.5 | no disponible | no disponible | mejor checkpoint de la familia v2 según el autor | no disponible | Hugging Face (Jakgal9/Vega-2.5) |
| Polaris 3.5 | no disponible | no disponible | modelo final de la familia, con feedback y DART a 224 px | no disponible | Hugging Face (Jakgal9/Polaris-3.5) |
| Luna 1.0 | no disponible | no disponible | primer modelo funcional de la familia | no disponible | Hugging Face (Jakgal9/Luna-1.0) |

Los modelos comparables son los de la propia familia del autor (Luna 1.0, Vega 2.0, Vega 2.5, Polaris 3.0 y Polaris 3.5), todos políticas ACT para la misma tarea en ALOHA 2 y MuJoCo. No se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sobreajuste documentado por el propio autor: la pérdida de entrenamiento es menor que en Vega 2.5 pero la tasa de éxito es inferior; no es el mejor checkpoint de la familia para producción.
- Tasa de éxito del 65-68%: insuficiente para despliegues reales sin supervisión; un tercio de los episodios falla en simulación.
- Específico de una tarea y un entorno: solo brazo izquierdo de ALOHA 2 en MuJoCo, cámara 128×128, tres formas y holgura fija de 3,5 mm; no generaliza a otras tareas sin reentrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier uso fuera de ámbito académico.
- Entrenado en simulación: no hay evidencia de transferencia a hardware real (sim-to-real no documentado).
- Sin capacidades de lenguaje, visión general ni tool calling; no debe evaluarse con benchmarks de LLM.
- Repositorio con 48 descargas y 0 likes: proyecto académico con soporte y mantenimiento no garantizados.
- Dependencia de la versión de LeRobot 0.6.1 y de las estadísticas de normalización incluidas en el repo; cambios de versión pueden romper la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakgal9/Ikar-2.6
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Vega 2.0: https://huggingface.co/Jakgal9/Vega-2.0
- Vega 2.5: https://huggingface.co/Jakgal9/Vega-2.5
- Polaris 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
- Polaris 3.5: https://huggingface.co/Jakgal9/Polaris-3.5
