# ishika/Cosmos3-Edge-SO101-Busybox-FD-4900eps-step702-20261203

## Resumen

Cosmos3-Edge-SO101-Busybox-FD-4900eps-step702-20261203 es un ajuste fino (fine-tuning) del modelo generativo Cosmos3-Edge de NVIDIA, publicado por el usuario ishika en Hugging Face. Se trata de un modelo de dinámica directa (forward dynamics) para robótica: dado un estado inicial observado (fotogramas de tres cámaras y una secuencia de acciones de control), predice los fotogramas futuros de la escena, es decir, genera un vídeo de lo que ocurrirá al ejecutar dichas acciones sobre un brazo robótico SO101 en una tarea de pulsación de un botón verde sobre una caja BusyBox.

El modelo parte de la arquitectura Cosmos3-Edge (etiqueta `cosmos3_omni`), un generador de vídeo de 4B parámetros, y se ha entrenado exclusivamente con datos de forward dynamics del dataset AutoRLBench/so101_busybox_push_green_button_rollouts_20261123 (4.900 episodios tras retener 100 para validación). El checkpoint publicado es una exportación EMA tras 702 actualizaciones del optimizador, con una pérdida de flow-matching de 0,5226 sobre 800 ventanas fijas de los 100 episodios de validación.

Su relevancia es acotada pero específica: sirve como modelo de mundo (world model) para planificación y evaluación de políticas robóticas en el ecosistema Cosmos, y demuestra el flujo de trabajo de ajuste fino de Cosmos3-Edge sobre un robot concreto (SO101) y una tarea concreta. No es un modelo de lenguaje general ni un asistente conversacional: su pipeline es `robotics` y su uso está orientado a la simulación y predicción visual de dinámicas de manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de vídeo Cosmos3-Edge (etiqueta `cosmos3_omni`), flow-matching; VAE de vídeo Wan2.2-TI2V-5B |
| Parametros totales | 3.369.657.024 (3,37 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de acciones fija de 16 pasos; 17 fotogramas por ventana) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vídeo/robótica, no de texto) |
| Licencia | openmdw1.1-license (OpenMDW 1.1) |
| Formato de pesos | safetensors (repo de 10,6 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del generador Cosmos3-Edge de 4B parámetros, un modelo de difusión/generación de vídeo basado en flow-matching que incorpora un VAE de vídeo Wan2.2-TI2V-5B (revisión 921dbaf3f1674a56f47e83fb80a34bac8a8f203e) para codificar y decodificar fotogramas. La entrada se organiza como una rejilla de primer fotograma de 832x480 con cuatro celdas: cámara superior (top), frontal (front), muñeca (wrist) y una celda inferior derecha en blanco; cada cámara se redimensiona a 416x240. Las acciones se suministran como 16x6 controles en el orden shoulder_pan.pos, shoulder_lift.pos, elbow_flex.pos, wrist_flex.pos, wrist_roll.pos, gripper.pos, dividiendo los controles brutos registrados entre 100 una sola vez.

El entrenamiento se realizó al 100 % con forward dynamics, con batch de 250 por GPU y 2.000 global, en dos nodos con cuatro GPU GB200 cada uno. El checkpoint publicado es una exportación EMA tras 702 actualizaciones del optimizador; la campaña original de 1.000 actualizaciones continúa de forma independiente. Se retuvieron 1.404.000 ventanas de entrenamiento observadas sobre un linaje del optimizador, con 1.787.092 ventanas válidas y 0,785634 épocas de ventana. La evaluación se hizo sobre las 800 ventanas fijas de los 100 episodios retenidos (IDs 25, 75, ..., 4975), con semilla 20261202 + ID global de ventana, sin usar ningún episodio retenido en entrenamiento. El commit del framework probado es ef8a399c48c2e04d070e23d62c1287bfaa4b677b y la revisión base del modelo es 6afc1256321c3a8e623d89be3bc5117a1e90f96b.

## Capacidades

- Predicción de dinámica directa (forward dynamics): genera 16 fotogramas futuros a partir de un fotograma de condición y una secuencia de 16 acciones de control.
- Generación de vídeo multivista: sintetiza simultáneamente las vistas top, front y wrist en una rejilla 832x480.
- Control de robot SO101: acepta acciones de 6 dimensiones (5 articulaciones más pinza) en el dominio `rlbench_so101_joint`.
- Predicción condicionada por prompt: el request de inferencia incluye un prompt en formato JSON.
- Salida de vídeo decodificada: el wrapper incluido produce un MP4 de predicción (example/prediction.mp4) verificado en GPU real.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo de vídeo/robótica, no un LLM.

## Casos de uso

- Modelo de mundo para planificación robótica: dado el estado actual del SO101 y una secuencia candidata de acciones, el modelo predice el resultado visual y permite seleccionar la acción que lleva a pulsar el botón verde sin ejecutar en hardware real.
- Evaluación offline de políticas: simular rollouts de una política de manipulación sobre la tarea BusyBox para estimar su tasa de éxito antes del despliegue físico, reduciendo el desgaste del robot y el tiempo de experimentación.
- Aumento de datos sintéticos: generar fotogramas futuros plausibles para ampliar el dataset de entrenamiento de políticas de imitación en tareas de pulsación de botones.
- Depuración de controladores: comparar el vídeo predicho con el vídeo real grabado para detectar discrepancias en la ejecución de trayectorias de las articulaciones.
- Investigación en world models: servir como referencia reproducible de ajuste fino de Cosmos3-Edge sobre un robot y tarea concretos, con métricas de PSNR, dPSNR y SSIM publicadas.
- Detección de fallos de percepción: usar la diferencia entre predicción y observación real como señal de anomalía cuando el robot se desvía de la dinámica aprendida.

## Benchmarks y rendimiento

Evaluación sobre 800 ventanas fijas de los 100 episodios de validación, 16 fotogramas futuros puntuados, tres vistas por ventana, 30 pasos de muestreo y guía 1,0:

| Metrica | Valor |
|---|---|
| Perdida flow-matching (media, ruido fijo) | 0,52259949 (menor es mejor) |
| PSNR (dB) | 24,5592 |
| dPSNR (dB) | 19,7906 |
| SSIM | 0,8401 |
| PSNR repitiendo primer fotograma (dB) | 23,7765 |
| Ganancia de PSNR sobre estático (dB) | 0,7826 |

Desviación típica entre ventanas: PSNR 3,0769 dB; dPSNR 3,3828 dB; SSIM 0,0468; PSNR estático 5,6437 dB; ganancia 3,1330 dB. La definición de dPSNR es PSNR sobre píxeles de movimiento real (GT) por encima del percentil 80 por cámara, con máscara del GT completo de 17 fotogramas y puntuación sobre los 16 futuros; los casos estáticos usan PSNR. La agregación es media sobre 3 vistas por ventana y luego media sobre 800 ventanas. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 10,6 GB en safetensors y el VAE Wan2.2-TI2V-5B añade carga adicional, por lo que se requiere una GPU con al menos 24-40 GB en función de la resolución y del número de pasos.
- GPU recomendadas: el entrenamiento se realizó en GB200; para inferencia se probó en un entorno GPU compatible con Cosmos. No se especifican modelos concretos de consumo.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repo (10,6 GB) y el VAE sugieren que una RTX 4090 (24 GB) podría ser el mínimo práctico, pero no está verificado en la información disponible.
- Opciones de despliegue: NVIDIA Cosmos Framework (commit ef8a399c48c2e04d070e23d62c1287bfaa4b677b) con dependencias CUDA; el wrapper `infer.py` incluido en el repo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; la evaluación usa 30 pasos de muestreo con guía 1,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-SO101-Busybox-FD (este) | 3,37 B | 16 acciones, 17 fotogramas | Forward dynamics SO101 | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge (base) | ~4 B (generador) | no disponible | Generación de vídeo general | no disponible en la información | Hugging Face |
| Wan2.2-TI2V-5B (VAE empaquetado) | 5 B (VAE) | no disponible | VAE de vídeo | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de forward dynamics en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice dinámicas de la tarea SO101 BusyBox (pulsar botón verde); no generaliza a otras tareas, robots o escenas sin reentrenamiento.
- Estado de entrenamiento parcial: el checkpoint corresponde al paso 702 de una campaña de 1.000 actualizaciones; la campaña original continúa y este snapshot puede quedar obsoleto.
- Métricas modestas: la ganancia de PSNR sobre repetir el primer fotograma es de solo 0,78 dB, lo que indica que la predicción de movimiento aporta una mejora limitada frente a una línea base estática.
- Sin guardrails: la evaluación se realizó con `guardrails: false`; no hay filtros de seguridad en la generación.
- Licencia OpenMDW 1.1: es una licencia "other" con términos específicos; debe revisarse antes de uso comercial (enlace en la model card).
- Idiomas no aplicables: es un modelo de vídeo/robótica, no de texto; no soporta conversación ni generación lingüística.
- Dependencia estricta del framework: requiere NVIDIA Cosmos Framework y un commit concreto; cambios de versión pueden romper la inferencia.
- Riesgo de alucinación visual: al ser un modelo generativo, puede producir fotogramas futuros plausibles pero incorrectos, especialmente en contactos físicos complejos.
- Sin datos de sesgo demográfico ni de idioma: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishika/Cosmos3-Edge-SO101-Busybox-FD-4900eps-step702-20261203
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Framework Cosmos: https://github.com/NVIDIA/cosmos-framework
- Dataset de entrenamiento: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_20261123
- Informe de snapshots intermedios: https://huggingface.co/datasets/ishika/so101-busybox-cosmos3-edge-fd-evaluations-20261202/blob/main/intermediate_snapshots/README.md
- VAE Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
