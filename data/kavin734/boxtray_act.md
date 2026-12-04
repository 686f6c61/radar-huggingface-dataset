# kavin734/boxtray_act

## Resumen

`boxtray_act` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo lo publica el usuario kavin734 en Hugging Face, se ha entrenado y subido con la librería LeRobot de Hugging Face y está asociado al dataset `kavin734/boxtray`, presumiblemente grabaciones de teleoperación de un brazo robótico.

ACT se apoya en un transformer con codificador visual y un decodificador que genera "chunks" de acciones, lo que reduce el error de acumulación típico de las políticas paso a paso y suaviza la ejecución. El modelo tiene 51.689.104 parámetros (unos 51,7 millones) en formato safetensors, un tamaño muy contenido que permite inferencia en tiempo real en GPUs de consumo.

Es relevante para quienes trabajan en manipulación robótica de bajo coste: el ecosistema LeRobot está pensado para robots tipo SO-100/SO-101 y permite entrenar y desplegar políticas de imitación con hardware asequible. La licencia Apache 2.0 facilita su reutilización comercial, aunque el modelo está especializado en una única tarea y un único robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.689.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT combina un backbone visual (típicamente ResNet) que codifica las imágenes de las cámaras del robot con un transformer encoder-decoder que, a partir de las observaciones (imágenes y estado de las articulaciones), predice un chunk de k acciones futuras. Esta predicción por chunks, junto con el uso de una CVAE (variational autoencoder condicional) durante el entrenamiento para modelar la variabilidad humana, es la innovación central del método descrito en el paper arXiv:2304.13705.

El modelo se ha entrenado con el pipeline de LeRobot sobre el dataset `kavin734/boxtray`, compuesto por episodios de teleoperación. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de cámaras ni si se aplicaron técnicas de aumento de datos. No hay indicios de RLHF ni de ajuste por preferencias, ya que no es un modelo generativo de texto.

## Capacidades

- Control robótico por imitación: genera trayectorias de acciones para un brazo manipulador a partir de observaciones visuales y propioceptivas.
- Predicción de chunks de acciones, lo que reduce el jitter y mejora la suavidad del movimiento frente a políticas paso a paso.
- Ejecución en tiempo real en hardware de consumo gracias a su tamaño reducido (51,7 M de parámetros).
- Integración nativa con LeRobot: entrenamiento con `lerobot-train`, evaluación con `lerobot-record` y despliegue sobre robots compatibles (por ejemplo, SO-100 follower).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de visión general; su entrada visual está ligada a la configuración de cámaras del robot de entrenamiento.

## Casos de uso

- Manipulación de objetos en laboratorio: el modelo ejecuta la tarea de recogida y colocación aprendida del dataset `boxtray`, adecuado para prototipos de investigación en brazos de bajo coste.
- Automatización de tareas repetitivas de pick-and-place: al predecir chunks de acciones, el robot completa ciclos de agarre y traslado con movimientos suaves y menor tasa de fallo por acumulación de error.
- Base para fine-tuning en nuevas tareas: al ser una política ACT pequeña y con licencia Apache 2.0, sirve como punto de partida para reentrenar con un dataset propio de teleoperación.
- Docencia y formación en robótica: su reducido tamaño permite entrenar y desplegar en estaciones con una sola GPU de consumo, ideal para cursos de aprendizaje por imitación.
- Evaluación comparativa de políticas: sirve como referencia ACT en experimentos que comparen métodos de imitación sobre el mismo robot y dataset.
- Despliegue en robots SO-100/SO-101: la integración con LeRobot permite ejecutar la política directamente con `lerobot-record` sobre el follower compatible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 51,7 M de parámetros; en la práctica, la memoria dominante es la de las activaciones visuales y el buffer de imágenes de las cámaras.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. Para entrenamiento conviene una GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no se documenta soporte de vLLM, llama.cpp ni Ollama, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, del número de cámaras y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boxtray_act (este) | 51,7 M | ACT, imitación | no aplica | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT de LeRobot (genéricas) | ~51 M | ACT, imitación | no aplica | Apache 2.0 | Hugging Face |
| Diffusion Policy | variable (decenas de M) | difusión para acciones | no aplica | MIT/Apache según implementación | Repos públicos |
| VLA tipo OpenVLA | ~7 B | vision-language-action | miles de tokens | según versión | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea y un único robot; no generaliza a otros objetos, entornos ni configuraciones de cámara sin reentrenamiento.
- Sin capacidades lingüísticas ni de razonamiento: no debe evaluarse como modelo de lenguaje ni usarse para tareas de texto.
- Riesgo de sobreajuste al dataset de teleoperación: con 0 descargas y 0 likes, no hay evidencia pública de validación fuera del entorno de entrenamiento.
- Sensible a cambios de iluminación, fondo y calibración del robot; el rendimiento puede degradarse fuera de las condiciones de grabación.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la procedencia de los datos de entrenamiento antes de un despliegue en producción.
- No hay información sobre sesgos, alucinación (no aplica en el sentido lingüístico) ni métricas de éxito publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/boxtray_act
- Dataset asociado: https://huggingface.co/datasets/kavin734/boxtray
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
