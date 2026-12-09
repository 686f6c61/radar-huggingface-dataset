# Juro2008/act_jenga_panel_multi

## Resumen

`act_jenga_panel_multi` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un algoritmo de aprendizaje por imitación presentado en el paper arXiv:2304.13705. El modelo ha sido entrenado y publicado en Hugging Face mediante LeRobot, la librería de aprendizaje por imitación para robótica de Hugging Face, por el usuario Juro2008. Su propósito es controlar un robot manipulador (aparentemente una plataforma SO-101/SO-100) para ejecutar una tarea concreta de manipulación de paneles tipo Jenga, aprendida a partir de demostraciones teleoperadas.

El modelo es un transformer pequeño, con 51.668.614 parámetros totales según los pesos en safetensors, y un tamaño de repositorio de 0,2 GB. No es un modelo de lenguaje: no procesa ni genera texto, sino que mapea observaciones visuales y de estado del robot a secuencias cortas de acciones motoras (chunks). Esto lo hace relevante para quienes trabajan en manipulación robótica de bajo coste con LeRobot y quieren reutilizar o comparar políticas ACT entrenadas sobre el dataset `Juro2008/so101_jenga_panel_multi`.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos del repositorio; muchos datos técnicos (contexto, idiomas, benchmarks) no aplican o no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observaciones) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice chunks de acciones de corta duración en lugar de acciones individuales paso a paso. La arquitectura combina un codificador visual (típicamente ResNet) con un transformer que procesa las observaciones y genera una secuencia de acciones; el chunking reduce el error de acumulación y mejora la estabilidad en tareas de manipulación fina. El modelo se entrena con datos teleoperados, en este caso el dataset `Juro2008/so101_jenga_panel_multi`, que contiene episodios de demostración de la tarea de paneles Jenga sobre una plataforma SO-101.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables en este contexto). La model card no detalla hiperparámetros, aumentos de datos ni innovaciones adicionales más allá del propio método ACT. El entrenamiento se realizó con `lerobot-train` y la evaluación con `lerobot-record`, según los comandos incluidos en la model card.

## Capacidades

- Control motor de un robot manipulador SO-101/SO-100 para la tarea de manipulación de paneles Jenga.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (no requiere recompensa explícita).
- Predicción de chunks de acciones, lo que permite movimientos más suaves y robustos que el control paso a paso.
- Entrada multimodal: observaciones visuales (cámara) y estado del robot (posiciones articulares).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Automatización de tareas de ensamblaje tipo Jenga: el modelo ejecuta la secuencia de manipulación de paneles aprendida de demostraciones, adecuado para prototipos de manipulación fina en laboratorio.
- Investigación en aprendizaje por imitación: sirve como política de referencia para comparar variantes de ACT, datasets o hiperparámetros sobre la misma plataforma SO-101.
- Evaluación de pipelines LeRobot: útil para validar el flujo completo de entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`) con un checkpoint real.
- Docencia y formación en robótica: ejemplo reproducible de entrenamiento de una política ACT con un dataset pequeño y hardware de bajo coste.
- Benchmarking de hardware: permite medir latencia y éxito de una política de 51,7 M de parámetros en GPUs de consumo, al ser un modelo pequeño.
- Base para fine-tuning: punto de partida para adaptar la política a variantes de la tarea (distintos paneles, posiciones o agarres) con nuevos datos teleoperados.
- Pruebas de simulación a realidad: útil para estudiar la transferencia de políticas ACT entrenadas con datos reales a entornos simulados o viceversa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos en safetensors (0,2 GB), la inferencia cabe holgadamente en GPUs de consumo (menos de 2 GB en FP32, menos de 1 GB en FP16).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes. También puede ejecutarse en CPU para pruebas, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en placas integradas para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a políticas robóticas).
- Latencia y throughput estimados: no disponibles; dependen del hardware, de la frecuencia de control del robot y del tamaño del chunk de acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_jenga_panel_multi (este) | 51,7 M | no aplica | no publicado | apache-2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot Hub | variable (decenas de M) | no aplica | variable según dataset | generalmente apache-2.0 | Hugging Face |
| Políticas Diffusion Policy | variable | no aplica | no disponible | variable | Hugging Face / repos académicos |
| Políticas VQ-BeT | variable | no aplica | no disponible | variable | Hugging Face / repos académicos |

No se dispone de datos cuantitativos para comparar rendimiento con alternativas; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo específico para una tarea y plataforma (SO-101 con paneles Jenga); no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- Riesgo de fallo ante cambios de iluminación, posición de cámara, fondo o variaciones en los objetos no presentes en el dataset de entrenamiento.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; cualquier uso fuera de control robótico no es válido.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Sin benchmarks publicados, no es posible estimar la tasa de éxito real de la política.
- El dataset de entrenamiento (`Juro2008/so101_jenga_panel_multi`) puede contener sesgos de demostración (posiciones, velocidades o estrategias concretas del teleoperador) que la política reproduzca.
- No se documentan limitaciones de contexto o idioma porque no aplican; aun así, la ventana de observación y el horizonte de chunking están fijados por la arquitectura y no son configurables sin reentrenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juro2008/act_jenga_panel_multi
- Dataset de entrenamiento: https://huggingface.co/datasets/Juro2008/so101_jenga_panel_multi
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
