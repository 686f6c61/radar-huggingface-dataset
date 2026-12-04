# AskGPT/pi05-aloha-green-beans

## Resumen

pi05-aloha-green-beans es un ajuste fino del modelo de vision-lenguaje-accion (VLA) pi0.5, publicado por el usuario AskGPT sobre la base `lerobot/pi05_base`. El modelo está especializado en una única tarea de manipulación bimanual sobre un montaje ALOHA: coger una lata de judías verdes y colocarla en un cuenco verde. Se entrenó con LeRobot 0.7.0 sobre el dataset `HomaSim/aloha-pick-place`, que contiene 200 episodios y 64.423 fotogramas a 30 Hz con tres cámaras (superior y dos muñecas) y 14 articulaciones.

Se trata de un fine-tune completo de los 4.140 millones de parámetros del modelo base, con pérdida de flow matching y pesos en fp32. El repositorio ocupa 49,8 GB e incluye tres checkpoints (pasos 5.000, 10.000 y 15.000), cada uno con pesos, preprocesador, postprocesador y tokenizador PaliGemma, de modo que no se requiere acceso a los pesos cerrados de Google.

Es relevante como ejemplo reproducible de adaptación de un VLA generalista a una política robótica concreta: documenta con precisión el contrato de entrada/salida, la normalización de acciones y las limitaciones del dataset (el brazo izquierdo no se mueve). No obstante, el autor advierte de que no se ha realizado ninguna evaluación en bucle cerrado ni sobre robot real, por lo que su utilidad práctica en producción está por demostrar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA pi0.5 (transformer con flow matching, visión PaliGemma) |
| Parametros totales | 4.140 millones (4,14 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (el prompt de tarea está en inglés) |
| Licencia | gemma |
| Formato de pesos | safetensors (LeRobot `pretrained_model`), fp32 |
| Modelo base | lerobot/pi05_base |
| Dataset de entrenamiento | HomaSim/aloha-pick-place (200 episodios, 64.423 fotogramas) |
| Entrada de visión | 3 cámaras RGB 480x640, reescaladas a 224x224 |
| Estado de entrada | 14 articulaciones (float32) |
| Salida | chunk de 50x14 posiciones absolutas a 30 Hz (1,67 s) |
| Frecuencia de control | 30 Hz |
| Tamaño del repositorio | 49,8 GB |

## Arquitectura y entrenamiento

El modelo parte de pi0.5 (`lerobot/pi05_base`), un VLA que combina un codificador visual PaliGemma con un transformer que genera acciones mediante flow matching. La política recibe tres imágenes RGB (cámara superior y dos cámaras de muñeca), el estado articular actual y un prompt de tarea en lenguaje natural, y produce un chunk de 50 pasos de acción. Internamente reescala las imágenes a 224x224 con padding para preservar la relación de aspecto y tokeniza el prompt junto con el estado discretizado.

El ajuste fino entrena los 4,14 B parámetros completos con pérdida de flow matching, batch de 256 (4 x 64), AdamW con lr 2,5e-5, betas 0,9/0,95, weight decay 0,01, grad clip 1,0, warmup de 1.000 pasos y decaimiento coseno hasta 2,5e-6 en 15.000 pasos. Se usa bf16 para cómputo con pesos maestros fp32 y FSDP2, sin EMA. Los datos son 200 episodios tras descartar uno (un humano mueve la lata) y recortar fotogramas inactivos; los fotogramas se muestrean uniformemente. Las acciones de los 12 joints de brazo son relativas a un ancla (`a[t+k] = q[t+k+1] - q[t]`) y las de los dos grippers son absolutas; los pasos de relleno más allá del final del episodio se enmascaran en la pérdida. El preprocesador renombra las cámaras, aplica normalización por cuantiles y tokeniza; el postprocesador desnormaliza y suma q[t] a los 12 joints de brazo.

## Capacidades

- Generación de acciones robóticas de manipulación bimanual: produce chunks de 50x14 posiciones articulares absolutas a 30 Hz.
- Percepción visual multi-cámara: procesa simultáneamente cámara superior y dos cámaras de muñeca.
- Condicionamiento por prompt de lenguaje natural: la tarea se especifica con una cadena de texto.
- Control de brazo y pinza: 12 joints de brazo (radianes) y 2 grippers (unidades del dataset, 0 a 0,1).
- Ejecución de una tarea concreta: coger la lata de judías verdes y colocarla en el cuenco verde.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; el prompt de entrenamiento está en inglés.

## Casos de uso

- Reproducción de investigación en manipulación bimanual: sirve como punto de partida para estudiar el ajuste fino de pi0.5 sobre ALOHA con LeRobot 0.7.0, ya que el repositorio documenta el contrato de entrada/salida y los procesadores completos.
- Evaluación de políticas VLA en simulación: el modelo puede integrarse en un entorno simulado tipo ALOHA para medir la tasa de éxito de la tarea pick-and-place antes de transferir a hardware.
- Benchmark de normalización de acciones: el checkpoint ejemplifica el esquema de acciones relativas al ancla con grippers absolutos, útil para comparar variantes de preprocesado en nuevos datasets.
- Generación de datos sintéticos de trayectorias: el chunk de 50 pasos permite generar secuencias de referencia para aumentar datasets de manipulación con la misma morfología.
- Estudio de sesgos en datasets robóticos: al estar documentado que el brazo izquierdo no se mueve en los datos, es un caso útil para analizar cómo un dataset degenerado afecta a la política entrenada.
- Docencia y formación en robótica con IA: el código de inferencia de referencia, probado en CPU, permite a estudiantes ejecutar el modelo sin GPU y comprender el flujo completo de un VLA.
- Base para fine-tunes posteriores: al incluir tokenizador PaliGemma y procesadores, puede reutilizarse como inicialización para otras tareas ALOHA sin depender de pesos cerrados de Google.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se ha realizado evaluación en bucle cerrado ni sobre robot. Como única métrica se reporta la pérdida de entrenamiento (media móvil de 200 pasos): 0,002 en el paso 5.000, 0,001 en el 10.000 y 0,001 en el 15.000. En dos fotogramas de entrenamiento, el error medio frente a los objetivos registrados es de 0,0015 y 0,0027 rad, con chunks que se mueven 0,0088 y 0,083 rad respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos fp32 ocupan 16,6 GB por checkpoint; se necesita al menos esa cantidad más el overhead de activaciones y cámaras, por lo que se recomienda 24 GB o más.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en fp32.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con los pesos fp32; en GPUs de 16 GB requeriría conversión a bf16 o fp16, no documentada.
- Opciones de despliegue: LeRobot 0.7.0 con `PI05Policy` (probado en CPU y CUDA); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El código de referencia se probó en CPU con entradas sintéticas, pero no se reportan tiempos.
- Entorno probado: Python 3.12, torch 2.11.0+cu128, transformers 5.22.2, lerobot 0.7.0, huggingface_hub 2.5.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AskGPT/pi05-aloha-green-beans | 4,14 B | no disponible | Pick-and-place ALOHA (1 tarea) | gemma | Hugging Face, 0 descargas |
| lerobot/pi05_base | 4,14 B | no disponible | VLA generalista base | no disponible | Hugging Face |
| Otros fine-tunes de pi0.5 sobre ALOHA | no disponible | no disponible | Manipulación bimanual | variable | no disponible |

La comparación cuantitativa de rendimiento no está disponible porque este checkpoint no reporta evaluación en bucle cerrado. Frente a `lerobot/pi05_base`, la diferencia principal es la especialización en una única tarea y el uso de un dataset concreto de 200 episodios; frente a otros fine-tunes de la misma familia, no se dispone de datos públicos para comparar.

## Limitaciones y advertencias

- No se ha evaluado en bucle cerrado ni en robot real; el rendimiento real de la política es desconocido.
- El brazo izquierdo nunca se mueve en los datos de entrenamiento (variación máxima de 0,05 rad dentro de un episodio); la política probablemente no aprenderá a usarlo y su normalización de acciones se toma del brazo derecho por ser degenerada.
- El modelo está especializado en una sola tarea y un solo prompt; no generaliza a otras instrucciones ni objetos.
- El dataset tiene solo 200 episodios tras descartar uno, lo que limita la robustez ante variaciones de iluminación, posición o apariencia.
- Riesgo de sobreajuste: la pérdida baja a 0,001 en el paso 15.000 con 59,6 épocas, sin validación independiente reportada.
- Licencia "gemma": conviene revisar los términos de la licencia Gemma antes de cualquier uso comercial, ya que puede imponer restricciones de redistribución y uso.
- El prompt de tarea está en inglés; no hay evidencia de soporte multilingüe.
- Los pesos están en fp32 (16,6 GB por checkpoint); no se documentan cuantizaciones oficiales, lo que dificulta el despliegue en GPUs de menos de 24 GB.
- El repositorio incluye tres checkpoints; usar el último (paso 15.000) sin validación previa puede no ser óptimo si hay sobreajuste.
- La fecha de creación indicada (2026-12-02) es futura respecto a la información habitual de modelos; verificar la vigencia de los enlaces.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AskGPT/pi05-aloha-green-beans
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/HomaSim/aloha-pick-place
- Librería LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
- Página de licencia Gemma: https://ai.google.dev/gemma/terms
