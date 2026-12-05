# ishika/Cosmos3-Edge-SO101-Busybox-FD-600eps-1k-20261202

## Resumen

Cosmos3-Edge-SO101-Busybox-FD-600eps-1k-20261202 es un modelo de dinámica directa (forward dynamics) para robótica, desarrollado por el usuario ishika como ajuste fino del modelo base nvidia/Cosmos3-Edge. El modelo predice los 16 fotogramas de vídeo siguientes a partir de un fotograma inicial multicámara y una secuencia de 16 acciones de control articular, a 20 Hz. Está especializado en el dominio del robot SO101 en la tarea de pulsar un botón verde sobre una caja BusyBox, dentro del entorno RLBench.

El modelo parte de la arquitectura Cosmos3-Edge (aproximadamente 4B parámetros, según la model card) y se ha post-entrenado en modo 100% forward-dynamics durante exactamente 1.000 iteraciones de optimización, sobre 600 episodios de entrenamiento y con 100 episodios de validación disjuntos. La relevancia de este modelo es acotada: se trata de un artefacto de investigación muy específico, útil para estudiar dinámicas de manipulación en un robot concreto, no un modelo de propósito general.

El repositorio ocupa 10,6 GB e incluye pesos en safetensors, un wrapper de inferencia propio, ejemplos de entrada y utilidades de evaluación. La licencia es OpenMDW 1.1, y el VAE de vídeo incluido procede de Wan2.2-TI2V-5B, cuyos términos de licencia upstream deben conservarse.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cosmos3-Edge (generador vídeo-acción, cosmos3_omni) |
| Parametros totales | 3.369.657.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de 17 fotogramas: 1 de condicionamiento + 16 predichos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a vídeo y acciones, no a texto) |
| Licencia | OpenMDW 1.1 (openmdw1.1-license); VAE de vídeo sujeto a licencia upstream de Wan2.2-TI2V-5B |
| Formato de pesos | safetensors (con código custom, librería cosmos-framework) |

## Arquitectura y entrenamiento

El modelo es un generador de vídeo condicionado por acciones, basado en Cosmos3-Edge (revisión base 6afc1256321c3a8e623d89be3bc5117a1e90f96b). Emplea un objetivo de rectified flow (flow matching) escalado para predecir la evolución visual del entorno dado un fotograma inicial y un chunk de 16 acciones. La entrada visual es una rejilla de 832x480 que concatena tres vistas de cámara (top, front y wrist) más una celda negra, y las acciones se normalizan dividiendo los controles crudos por 100 una única vez, sin estadísticas ajustadas a los datos. El VAE de vídeo proviene de Wan2.2-TI2V-5B (revisión 921dbaf3f1674a56f47e83fb80a34bac8a8f203e).

El post-entrenamiento se realizó en modo forward-dynamics puro durante 1.000 iteraciones de optimización, sobre 600 episodios del dataset AutoRLBench/so101_busybox_push_green_button_rollouts_20261123 (revisión d774b61a8d331dabc245223acc9f94c9a2ad78a8). Se usaron dos nodos con cuatro GPUs GB200 cada uno, programación P2, batch por GPU de 250 y batch global de 2.000, con 2.000.000 de ventanas observadas (9,17 épocas de datos). Se exportaron los pesos EMA. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre ventanas de vídeo-acción.

## Capacidades

- Predicción de dinámica directa: genera los 16 fotogramas siguientes de vídeo a 20 Hz a partir de un fotograma inicial multicámara y un chunk de 16 acciones.
- Control articular de 6 grados de libertad en el orden shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll y gripper.
- Condicionamiento por prompt textual (por ejemplo, "Push the green button.") con formato JSON opcional.
- Soporte de rollouts recursivos de episodio completo, realimentando el último fotograma generado y el siguiente chunk de acciones.
- Evaluación reproducible con semillas fijas y protocolo documentado (30 pasos de denoising, guidance 1.0).
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Simulación de dinámica para planificación: usar el modelo como predictor de transiciones en un bucle de planificación basado en modelo, evaluando mentalmente secuencias de acciones antes de ejecutarlas en el robot SO101.
- Aumento de datos sintéticos: generar rollouts visuales adicionales de la tarea de pulsar el botón verde para ampliar datasets de entrenamiento de políticas, aprovechando que el modelo predice 16 fotogramas coherentes por chunk.
- Validación de controladores: comparar las trayectorias predichas con las ejecuciones reales para detectar desviaciones en el controlador articular antes de desplegarlo en hardware.
- Investigación en forward dynamics: banco de pruebas reproducible para estudiar la calidad de predicción vídeo-acción con métricas PSNR, dynamic PSNR y SSIM sobre episodios reservados.
- Aprendizaje por refuerzo basado en modelo: emplear el modelo como entorno aprendido para entrenar políticas en simulación antes de transferirlas al robot físico.
- Diagnóstico de tareas de manipulación: analizar rollouts recursivos de episodio completo para identificar puntos donde la predicción diverge y correlacionarlos con fallos de la política real.

## Benchmarks y rendimiento

Métricas de vídeo sobre 800 ventanas fijas de 100 episodios reservados, con pesos EMA de la iteración 1.000:

| Metrica | Valor |
|---|---|
| PSNR | 24,761478 dB |
| Dynamic PSNR | 19,954963 dB |
| SSIM | 0,842906 |
| PSNR de repetir primer fotograma | 23,776523 dB |
| Ganancia de PSNR del modelo | 0,984955 dB |
| Pérdida de validación flow-matching (iteración 1.000) | 0,51671267 |

La pérdida de validación es el objetivo rectified-flow escalado sobre 800 ventanas fijas con semillas de ruido fijas; no es una tasa de éxito de la tarea robótica. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.369.657.024 parámetros, en fp16 serían unos 6,7 GB solo de pesos, más el VAE y las activaciones de vídeo.
- GPU recomendadas: el entrenamiento usó GB200; para inferencia se recomienda al menos una GPU profesional con memoria suficiente para pesos, VAE y búferes de vídeo (A100, H100 o similar).
- Cabe en GPU de consumo: no confirmado; probablemente requiere al menos 16-24 GB de VRAM en función del VAE y la resolución 832x480.
- Opciones de despliegue: NVIDIA Cosmos Framework (commit probado ef8a399c48c2e04d070e23d62c1287bfaa4b677b) mediante el script infer.py incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el protocolo de evaluación usa 30 pasos de denoising con guidance 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmos3-Edge-SO101-Busybox-FD (este) | 3,37B | ventana de 17 fotogramas | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge (base) | ~4B (según model card) | no disponible | no disponible | Hugging Face |
| Wan2.2-TI2V-5B (VAE upstream) | ~5B | no aplica | términos upstream | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice dinámica para el robot SO101 en la tarea de pulsar el botón verde; no generaliza a otras tareas, robots ni dominios.
- La pérdida de validación y las métricas de vídeo no equivalen a tasa de éxito de la tarea robótica; no deben interpretarse como rendimiento de control.
- Riesgo de divergencia en rollouts largos: los rollouts recursivos de episodio completo pueden acumular error al realimentar fotogramas generados.
- Entrada muy restringida: requiere rejilla 832x480 con vistas concretas y normalización fija de acciones (dividir por 100); un uso incorrecto invalida las predicciones.
- Licencia OpenMDW 1.1 con posibles restricciones para uso comercial; el VAE de vídeo conserva los términos upstream de Wan2.2-TI2V-5B, que deben revisarse por separado.
- Sin datos publicados sobre sesgos, alucinación o comportamiento multilingüe; el modelo no es un LLM y no genera texto libre.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria independiente.
- El código requiere la librería cosmos-framework con código custom; la compatibilidad con versiones futuras no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/ishika/Cosmos3-Edge-SO101-Busybox-FD-600eps-1k-20261202
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_20261123
- NVIDIA Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- VAE upstream Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
