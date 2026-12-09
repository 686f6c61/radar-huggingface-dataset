# huyvux3005/osu-vision-agent

## Resumen

osu-vision-agent es un agente de visión artificial entrenado para jugar a osu!lazer en modo standard, desarrollado por el usuario huyvux3005. El modelo recibe únicamente píxeles: 4 fotogramas apilados en escala de grises de 160x120 del campo de juego, y produce acciones de apuntado y pulsación a 100 Hz. No utiliza información estructurada del beatmap ni del estado del juego, lo que lo convierte en un ejemplo de aprendizaje por imitación (behavior cloning) aplicado a un dominio de control motor de alta frecuencia.

La arquitectura, denominada FrameNet, es una red convolucional de aproximadamente 2,4 millones de parámetros que genera tres salidas: una posición de apuntado, una probabilidad de clic y un mapa de atención espacial. El modelo se distribuye en formato ONNX (con pesos PyTorch también incluidos) y está pensado para ser ejecutado por el motor en Rust del propio autor, que replica la inferencia a 100 Hz con paridad numérica verificada frente a PyTorch.

Es relevante ahora porque demuestra un pipeline completo y reproducible de agente visual de baja latencia: dataset público, entrenamiento en Kaggle con dos T4, exportación a ONNX con verificación de paridad y evaluación en bucle cerrado sobre el juego real. Su licencia MIT y su tamaño reducido lo hacen accesible para experimentación en GPUs de consumo, aunque su ámbito de aplicación es muy específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (FrameNet), 4 fotogramas de entrada apilados |
| Parametros totales | ~2,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 4 fotogramas (stack=4, offsets=[0,1,2,3]) |
| Tipos de cuantizacion | no disponible (se distribuye FP16/ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (joint_best.onnx + joint_best.onnx.data), PyTorch (joint_best.pt) |

## Arquitectura y entrenamiento

FrameNet es una red convolucional que procesa 4 fotogramas en escala de grises de 160x120 (entrada de 120x160 con 4 canales) y emite tres salidas: coordenadas de apuntado, probabilidad de pulsación y un mapa de atención espacial de 15x20. El modelo se entrenó mediante aprendizaje por imitación (behavior cloning) sobre el dataset huyvux3005/osu-auto-v4-project-minimalist, generado con la skin "[NM] Project Minimalist". El entrenamiento se realizó durante 40 épocas en Kaggle con dos Tesla T4 en FP16, batch 128, chunks de 3 GB y tasa de aprendizaje 3e-4.

El pipeline incluye exportación a ONNX Runtime con verificación de paridad sobre 100 fotogramas reales (error de apuntado de 6,67e-04 px, error de probabilidad de clic de 1,86e-06, error de atención de 1,77e-06). El autor proporciona además un motor en Rust (play/runner-rs) que ejecuta la inferencia a 100 Hz con paridad frente a PyTorch en 500 ticks: 3,128 ms/tick en CUDA y 5,812 ms/tick en CPU, con diferencias máximas de 2,10e-06 y 1,80e-06 respectivamente y cero discrepancias de apuntado o de teclas. El modelo se construye sobre el proyecto TareHimself/osu-auto (MIT). El metadato de runtime fija latency_max_ms=40,0.

## Capacidades

- Control visual de apuntado continuo sobre el campo de juego de osu!lazer standard a 100 Hz.
- Predicción de pulsación (clic) con probabilidad por fotograma.
- Generación de un mapa de atención espacial de 15x20 que indica las regiones relevantes de la pantalla.
- Procesamiento exclusivamente de píxeles, sin acceso a beatmap, timestamps ni estado interno del juego.
- Inferencia de baja latencia en ONNX Runtime (CUDA y CPU) y en motor Rust propio.
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible de behavior cloning sobre un dominio de control motor de alta frecuencia, con dataset, configuración de entrenamiento y métricas publicadas.
- Benchmark de latencia de inferencia visual: el modelo y su motor Rust permiten medir throughput y latencia a 100 Hz en CUDA y CPU con paridad numérica verificada.
- Desarrollo de agentes visuales para juegos de ritmo: el pipeline de captura de pantalla, inferencia y envío de acciones es reutilizable para otros juegos con mecánicas similares.
- Estudio de atención espacial en redes convolucionales: el mapa de atención de 15x20 permite analizar qué regiones del campo de juego guían la predicción.
- Validación de exportación ONNX: los checksums y la paridad documentada permiten usar el modelo como caso de prueba para pipelines de exportación y despliegue.
- Experimentación en GPUs de consumo: con ~2,4 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer y permite iterar sobre variantes de arquitectura o datos.
- Automatización de pruebas de regresión del propio motor de juego: el agente puede ejecutar partidas controladas para detectar cambios de comportamiento en el cliente osu!lazer.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Validacion, epoca 39 (menor error de apuntado) | val_mean_px = 11,23 px; val_median_px = 6,52 px; press_recall_tol1 = 97,99%; press_precision_tol1 = 91,18%; down_acc = 98,81% |
| Validacion, epoca 36 (menor train_loss = 0,4250) | val_mean_px = 11,59 px; val_median_px = 6,77 px; press_recall_tol1 = 97,11%; press_precision_tol1 = 93,04%; down_acc = 98,75% |
| Paridad ONNX (100 fotogramas reales) | aim 6,67e-04 px; click prob 1,86e-06; attention 1,77e-06 |
| Bucle cerrado OsuAuto.Host, 1761111 [X] (delay=0) | 99,28% circle hit; 97,59% accuracy; 646.822 puntos |
| Bucle cerrado OsuAuto.Host, 241526 [Hard] (delay=0) | 98,38% circle hit; 97,89% accuracy; 651.551 puntos |
| Bucle cerrado OsuAuto.Host, 241526 [Hard] (delay=2, 20 ms, primeros 1.200 pasos) | 100,00% (SS) |
| osu!lazer en vivo ([NM] Project Minimalist) | 97,55% — Grade A |
| Motor Rust 100 Hz, 500 ticks vs PyTorch | CUDA 3,128 ms/tick (diff max 2,10e-06); CPU 5,812 ms/tick (diff max 1,80e-06); 0,00e0 diff de apuntado; 0/500 discrepancias de teclas |

No se han publicado resultados de benchmarks estándar de NLP (MMLU, HumanEval, GSM8K) porque el modelo no realiza tareas de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con FP16; el modelo tiene ~2,4 M de parámetros y entrada de 4x120x160.
- GPU recomendadas: cualquier GPU con soporte CUDA para el motor Rust (por ejemplo T4, RTX 3060 o superiores); el entrenamiento documentado usó 2x Tesla T4.
- Cabe en cualquier GPU consumer, incluidas integradas con soporte ONNX Runtime CPU.
- Opciones de despliegue: ONNX Runtime (CUDA y CPU), PyTorch (joint_best.pt) y el motor Rust play/runner-rs del repositorio del autor.
- Latencia estimada: 3,128 ms/tick en CUDA y 5,812 ms/tick en CPU, suficiente para el objetivo de 100 Hz (10 ms por tick); el metadato de runtime fija latency_max_ms=40,0.
- Throughput: no documentado más allá de la latencia por tick.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El ámbito (agentes visuales para osu!lazer) es muy específico y no se han documentado alternativas con parámetros, contexto, rendimiento y licencia comparables en las fuentes consultadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| osu-vision-agent (joint_v4) | ~2,4 M | 4 fotogramas | 97,55% Grade A en vivo | MIT | Hugging Face, GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ámbito muy restringido: solo funciona en osu!lazer standard con la skin "[NM] Project Minimalist"; cambios de skin, resolución o HUD pueden degradar el rendimiento.
- Dependencia de la captura de pantalla y del pipeline de preprocesado del autor; no es un modelo de propósito general.
- Riesgo de sobreajuste al dataset de imitación: el comportamiento en beatmaps con patrones no representados en el dataset no está documentado.
- No procesa lenguaje ni información estructurada del beatmap, por lo que no puede razonar sobre la partitura.
- El rendimiento en bucle cerrado depende del retardo del sistema; con delay=0 se obtienen los mejores resultados documentados y con delay=2 (20 ms) el agente alcanza SS en los primeros 1.200 pasos del beatmap indicado.
- Licencia MIT permite uso comercial, pero el proyecto se apoya en TareHimself/osu-auto (MIT); conviene revisar las condiciones de osu!lazer y de la skin utilizada.
- No se documentan sesgos sociales ni riesgos de alucinación en el sentido habitual, pero sí existe riesgo de fallo silencioso en situaciones fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huyvux3005/osu-vision-agent
- Repositorio GitHub (entrenamiento y motor Rust): https://github.com/Huyvux12/osu-vision-agent
- Dataset en Hugging Face: https://huggingface.co/datasets/huyvux3005/osu-auto-v4-project-minimalist
- Dataset en Kaggle: https://www.kaggle.com/datasets/huyv12345/osu-auto-v4-project-minimalist
- Proyecto base: https://github.com/TareHimself/osu-auto
