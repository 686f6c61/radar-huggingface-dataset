# ishika/Cosmos3-Edge-SO101-Busybox-FD-2400eps-step640-20261203

## Resumen

Cosmos3-Edge-SO101-Busybox-FD es un modelo de dinámica directa (forward dynamics) para robótica, obtenido mediante ajuste fino del modelo base nvidia/Cosmos3-Edge. Lo publica el usuario ishika en Hugging Face y está especializado en predecir la evolución visual de un brazo robótico SO101 mientras empuja un botón verde en un entorno tipo BusyBox. Dado un fotograma inicial multi-cámara y una secuencia de acciones articulares, el modelo genera el vídeo de los fotogramas futuros, lo que permite simular el resultado de una política de control antes de ejecutarla en hardware real.

El modelo parte de un generador Cosmos3-Edge de 4B parámetros y se ha entrenado exclusivamente con dinámica directa sobre un conjunto de 2.400 episodios de rollouts del dataset AutoRLBench. El checkpoint publicado corresponde al paso 640 de optimizador de una campaña mayor de 1.000 actualizaciones que sigue en marcha, y se exporta con media móvil exponencial (EMA) de los pesos. El repositorio ocupa 10,6 GB e incluye un wrapper de inferencia y un ejemplo ejecutable.

Es relevante porque demuestra el flujo completo de especialización de un modelo generativo de vídeo para una tarea robótica concreta, con métricas de evaluación reproducibles sobre episodios retenidos y un pipeline de inferencia empaquetado. Su utilidad práctica está acotada a la predicción de dinámica en el dominio SO101/BusyBox, no a generación de texto ni a propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Generador de vídeo Cosmos3 (familia cosmos3_omni) con VAE de vídeo Wan2.2-TI2V-5B; ajuste fino de dinámica directa |
| Parámetros totales | 3.369.657.024 (3,37B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de 16 fotogramas de acción, 17 fotogramas de vídeo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de vídeo/robótica, no lingüístico) |
| Licencia | openmdw1.1-license (OpenMDW 1.1) |
| Formato de pesos | safetensors (custom_code, librería cosmos-framework) |

## Arquitectura y entrenamiento

El modelo es un generador de vídeo condicionado por acciones basado en la arquitectura Cosmos3-Edge de NVIDIA, con un VAE de vídeo Wan2.2-TI2V-5B empaquetado para la decodificación de fotogramas. La tarea es de dinámica directa pura: se entrena al 100% en forward dynamics, es decir, predecir los 16 fotogramas futuros a partir de un fotograma de condicionamiento y un chunk de 16 acciones de 6 dimensiones (posición de hombro, codo, muñeca y pinza). La entrada visual usa una rejilla de 832x480 con tres cámaras (superior, frontal y muñeca) más una celda en blanco.

El entrenamiento se realizó con batch de 250 por GPU y global de 2.000, sobre dos nodos con cuatro GB200 cada uno, con prioridad P2. El linaje de optimizador retiene 1.280.000 ventanas observadas, de las cuales 877.026 son válidas, lo que equivale a 1,459478 épocas de ventana. El conjunto de entrenamiento contiene 2.400 episodios tras retener 100 episodios de validación (identificadores 25, 75, ..., 4975). El checkpoint publicado es una exportación EMA tras 640 actualizaciones de optimizador, con pérdida de flow-matching de ruido fijo de 0,52774123 sobre las 800 ventanas fijas de los 100 episodios retenidos, usando semilla 20261202 más el identificador global de ventana. La evaluación histórica del paso 500 se registra por separado.

## Capacidades

- Predicción de dinámica directa: genera 16 fotogramas futuros de vídeo a partir de un fotograma inicial y un chunk de 16 acciones articulares de 6 dimensiones.
- Condicionamiento multi-cámara: integra vistas superior, frontal y de muñeca en una única rejilla de entrada.
- Simulación de rollouts de política: permite evaluar visualmente el efecto de una secuencia de control antes de ejecutarla en el robot.
- Modelado de contacto y movimiento: entrenado específicamente en la tarea de empujar un botón verde en el entorno BusyBox con brazo SO101.
- Decodificación de vídeo mediante VAE Wan2.2: produce fotogramas decodificados verificables (se incluye prediction.mp4 de ejemplo).
- Inferencia empaquetada: wrapper infer.py con request.json de ejemplo, ejecutado y verificado en GPU real.
- No soporta tool calling, agentes, texto, matemáticas ni capacidades multilingües: es un modelo de vídeo-robótica especializado.

## Casos de uso

- Evaluación offline de políticas de control: dado un fotograma inicial y una secuencia de acciones candidata, el modelo predice el vídeo resultante, lo que permite descartar políticas peligrosas o ineficaces sin riesgo sobre el hardware.
- Aprendizaje por refuerzo basado en modelo: el modelo puede actuar como simulador de dinámica para generar rollouts sintéticos y aumentar los datos de entrenamiento de políticas SO101.
- Detección de fallos de manipulación: comparar el vídeo predicho con el observado en tiempo real permite identificar desviaciones que indiquen agarre fallido o colisión.
- Planificación de trayectorias: generar varios chunks de acción y seleccionar el que produzca una predicción visual más cercana al objetivo deseado.
- Validación de datasets de robótica: comprobar la coherencia física de nuevos rollouts comparando la predicción del modelo con la grabación real.
- Depuración de calibración de cámaras: la sensibilidad del modelo a la disposición de las vistas permite detectar desalineaciones en la rejilla de entrada.
- Investigación en modelos generativos de vídeo para robótica: servir como punto de partida para ajustes finos en otras tareas de dinámica directa.

## Benchmarks y rendimiento

Métricas de dinámica directa sobre 800 ventanas fijas de 100 episodios retenidos (16 fotogramas futuros, 3 vistas, 30 pasos, guidance 1.0, sin guardrails):

| Métrica | Valor | Desviación entre ventanas |
|---|---|---|
| PSNR (dB) | 24,4160 | 3,0740 |
| dPSNR (dB) | 19,6815 | 3,3516 |
| SSIM | 0,8381 | 0,0470 |
| PSNR repetir primer fotograma (dB) | 23,7765 | 5,6437 |
| Ganancia PSNR sobre estático (dB) | 0,6395 | 3,2023 |

Pérdida de flow-matching de ruido fijo (EMA, paso 640): 0,52774123 (menor es mejor). La ganancia sobre repetir el primer fotograma es de solo 0,64 dB, lo que indica que el modelo supera la línea base estática de forma modesta en este checkpoint intermedio. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 3,37B parámetros en precisión de entrenamiento (probablemente bf16) el peso ronda los 7 GB, más el VAE Wan2.2 y las activaciones de vídeo, por lo que se recomienda al menos 24-40 GB para inferencia cómoda.
- GPU recomendadas: el entrenamiento usó GB200; para inferencia se espera compatibilidad con GPUs NVIDIA de datacenter (A100, H100) y posiblemente RTX 4090/5090 con suficiente VRAM.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) si se usa precisión reducida, aunque no está confirmado en la información.
- Despliegue: exclusivamente mediante NVIDIA Cosmos Framework (commit probado ef8a399c48c2e04d070e23d62c1287bfaa4b677b) e infer.py; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; la evaluación usó 30 pasos de muestreo por ventana.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Edge-SO101-Busybox-FD (este) | 3,37B | 16 acciones / 16 fotogramas | Dinámica directa SO101 | OpenMDW 1.1 | Hugging Face |
| nvidia/Cosmos3-Edge (base) | ~4B (generador) | no disponible | Generación de vídeo general | OpenMDW 1.1 | Hugging Face |
| Wan2.2-TI2V-5B (VAE empaquetado) | 5B | no disponible | VAE de vídeo | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de dinámica directa en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado solo en la tarea SO101 BusyBox de empujar un botón verde; no generaliza a otras tareas, objetos o robots sin nuevo ajuste fino.
- Checkpoint intermedio: corresponde al paso 640 de una campaña de 1.000 actualizaciones; el autor indica que el entrenamiento continúa, por lo que el rendimiento puede mejorar en versiones posteriores.
- Ganancia modesta sobre la línea base estática (0,64 dB de PSNR), lo que sugiere que la predicción de movimiento aún es limitada en este paso.
- Requiere seguir estrictamente el formato de entrada: rejilla 832x480 con vistas en posiciones fijas, controles divididos por 100 y orden de articulaciones concreto; cualquier desviación degrada la salida.
- Dependencia de un framework concreto (Cosmos Framework, commit específico) y de CUDA; no hay soporte para otros runtimes.
- Licencia OpenMDW 1.1: es necesario revisar sus términos para uso comercial; el autor la etiqueta como "other".
- No hay información sobre sesgos, alucinación visual ni comportamiento fuera de distribución; se recomienda validar cualitativamente antes de usar en producción.
- Las métricas se calcularon con semilla y ventanas fijas; la reproducibilidad fuera de ese protocolo no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishika/Cosmos3-Edge-SO101-Busybox-FD-2400eps-step640-20261203
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Edge
- Dataset de entrenamiento: https://huggingface.co/datasets/AutoRLBench/so101_busybox_push_green_button_rollouts_20261123
- Informe de snapshots intermedios: https://huggingface.co/datasets/ishika/so101-busybox-cosmos3-edge-fd-evaluations-20261202/blob/main/intermediate_snapshots/README.md
- NVIDIA Cosmos Framework: https://github.com/NVIDIA/cosmos-framework
- VAE Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
