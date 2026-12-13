# LexHo/tartanimu-a3v21

## Resumen

TartanIMU `a3v21_s42` es un modelo de odometría inercial desarrollado por el equipo Lexxxxx (autor LexHo) para el TartanIMU Challenge de IROS 2026. Resuelve el problema de estimar la velocidad en el marco del cuerpo a partir únicamente de datos brutos de IMU de 6 ejes, sin etiqueta de plataforma, sin verdad de referencia y sin acceso a internet en tiempo de inferencia. Es relevante porque aborda con un único conjunto de pesos compartido las cuatro plataformas del reto (coche, perro, dron y humano), lo que evita especialización por plataforma.

El modelo emplea un tronco ResNet 1-D dilatado sobre ventanas densas de 1 segundo con 14 canales de entrada (IMU bruta más una descomposición de 8 canales en torno a una dirección "arriba" estimada por filtro complementario), modulado mediante FiLM por un descriptor de 35 dimensiones de la grabación completa, seguido de una GRU bidireccional sobre fragmentos de 40 ventanas y una cabeza lineal que produce velocidad por ventana. Se entrenó con pérdida Huber (β 0,05) y el tronco se inicializó con preentrenamiento autosupervisado enmascarando la IMU de los conjuntos train y val liberados.

Esta es la segunda entrada considerada del equipo: obtuvo la posición 12 en la evaluación interna de los organizadores y la 20 de 131 en la clasificación privada provisional de Kaggle, con un TartanIMU Score oficial de 0,26306 sobre las 89 secuencias de test. La entrada entregada oficialmente fue `a3v20_s42` (0,25878), disponible en un repositorio separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet 1-D dilatado con modulación FiLM + GRU bidireccional + cabeza lineal |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de 1 s; fragmentos de 40 ventanas para la GRU |
| Tipos de cuantización | no disponible (pesos en punto flotante, `weights/tartanimu_a3v21_s42.pt`) |
| Idiomas soportados | no disponible (modelo de series temporales, no lingüístico) |
| Licencia | CC BY-NC 4.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint congelado, sha256 `7d90badeb2873b1d8f3e13ffca21a624cf2b2ae8a5f838473a7ac44964f9c07b`) |

## Arquitectura y entrenamiento

La entrada al modelo son ventanas densas de 1 segundo con desplazamiento aleatorio que se transforman en 14 canales: los 6 ejes brutos de la IMU más una descomposición de 8 canales respecto a una dirección "arriba" lenta calculada con un filtro complementario sobre la propia IMU. El tronco es un ResNet 1-D dilatado que produce 5 tokens por ventana; cada bloque se modula con FiLM (escala y desplazamiento por canal) a partir de un descriptor de 35 dimensiones de la grabación completa, que incluye media y dispersión por eje, rugosidad de pasos de la IMU bruta, estadísticas de ventanas en reposo, un espectro de 10 bins de |acc|, percentiles de tasa de giro y logaritmo de la duración. Este descriptor se calcula únicamente con la IMU de la propia grabación, sin etiquetas ni identificador de plataforma. Después, una GRU bidireccional procesa fragmentos de 40 ventanas y una cabeza lineal emite la velocidad en el marco del cuerpo por ventana.

El entrenamiento usa pérdida Huber (β 0,05) y el tronco se inicializa desde un preentrenamiento autosupervisado con enmascaramiento de IMU sobre los datos train y val liberados, sin etiquetas. Las aumentaciones incluyen dilatación temporal k ∈ [0,7; 1,5] (limitada a 1,2 en la familia de carreras con fuente identidad) y, solo para esa familia, escalado de traslación s ∈ [1,0; 1,8] aplicado a las etiquetas de velocidad y a la fuerza específica sin gravedad; también se aplica aumento de guiñada en torno a la dirección "arriba" estimada. Los pesos finales corresponden a la última época de una ejecución de 120 épocas sobre train+val con semilla 42, predesignada. Existe una cabeza auxiliar de clasificación de plataforma que solo actúa como pérdida de entrenamiento y no se usa en inferencia. No hay ensembling, promedio de checkpoints ni test-time augmentation; solo se promedian predicciones solapadas del mismo modelo con stride K/2 dentro de una trayectoria.

## Capacidades

- Estimación de velocidad en el marco del cuerpo a partir exclusivamente de IMU bruta de 6 ejes.
- Odometría inercial unificada para cuatro plataformas (coche, perro, dron, humano) con un único conjunto de pesos.
- Inferencia determinista sin etiqueta de plataforma, sin verdad de referencia y sin conexión a internet.
- Acondicionamiento a nivel de grabación mediante FiLM a partir de estadísticas de la propia señal IMU.
- Preentrenamiento autosupervisado con enmascaramiento de IMU para inicializar el tronco.
- Capacidad de ejecución en CPU (1 min 10 s, 1,4 GB RSS) y en GPU (menos de 1 min, menos de 1 GB de VRAM).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Odometría para robots móviles terrestres: el modelo estima velocidad a partir de la IMU de un coche o un robot cuadrúpedo, útil cuando la rueda o el LiDAR no están disponibles o son poco fiables; su ventana de 1 s y su procesado por fragmentos permiten integrarlo en bucles de control a decenas de hercios.
- Navegación de drones en entornos sin GNSS: al funcionar solo con IMU, se puede desplegar en un dron con una IMU de bajo coste para obtener una estimación de velocidad relativa que alimente un filtro de fusión junto con un sensor visual o barométrico.
- Localización de personas con wearables: el modelo acepta IMU de 6 ejes de un dispositivo vestible y produce velocidad en el marco del cuerpo, lo que permite reconstruir trayectorias en interiores sin infraestructura externa.
- Fusión de sensores en pipelines de SLAM: las velocidades por ventana pueden actuar como factor inercial en un grafo de optimización junto con odometría visual o LiDAR, aprovechando que el modelo no requiere etiqueta de plataforma y generaliza entre dominios.
- Prototipado rápido en investigación: con menos de 1 GB de VRAM y ejecución en CPU de poco más de un minuto para todo el conjunto de test, sirve como línea base reproducible para experimentos de odometría inercial y para comparar variantes de preprocesado.
- Evaluación de calidad de IMU y detección de anomalías: comparar la velocidad predicha con la integración bruta de la IMU puede señalar sesgos, saturación o ventanas en reposo mal caracterizadas en un sensor concreto.
- Docencia y reproducción de resultados: el repositorio incluye el código, las reglas de evaluación, el informe técnico y el registro completo de desarrollo, lo que facilita reproducir el pipeline y verificar la puntuación declarada.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| TartanIMU Score (servicio oficial, 89 secuencias de test) | 0,26306 |
| Macro ATE₂₀ | 0,637 m |
| Macro AVE | 0,222 m/s |
| Puntuación privada de Kaggle (provisional, de `a3v20_s42`) | 0,19912 |
| Posición en evaluación interna de los organizadores | 12 |
| Posición en clasificación privada de Kaggle (provisional) | 20 de 131 |
| TartanIMU Score de la entrada entregada (`a3v20_s42`) | 0,25878 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el archivo de predicciones se generó en una RTX 5090, y no se especifican otros modelos probados.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 1 GB o más de VRAM.
- Ejecución en CPU: 1 min 10 s de tiempo de pared y 1,4 GB de RSS para el conjunto de test completo, en entorno aislado con bloqueo de sockets y caché vacía.
- Opciones de despliegue: script `predict.py` del repositorio con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: no se publican cifras por muestra; solo el tiempo total de ejecución sobre las 89 secuencias de test (menos de 1 minuto en GPU, 1 min 10 s en CPU).
- Tolerancia numérica entre máquinas respecto a `submission.csv`: media por componente 1,8e-5, p99 1,6e-4, máximo 1,6e-3 m/s.

## Comparativa con modelos similares

| Modelo | Tipo | Plataformas | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TartanIMU `a3v21_s42` (este) | ResNet 1-D + GRU con FiLM | 4 (coche, perro, dron, humano) | ventanas de 1 s, fragmentos de 40 ventanas | CC BY-NC 4.0 | Hugging Face, pesos y código |
| TartanIMU `a3v20_s42` (entrada entregada) | Misma red principal con submódulos INS aprendidos y cabeza de recursión | 4 | no disponible | CC BY-NC 4.0 | Hugging Face, pesos y código |
| NeuroBEM | Modelo de aprendizaje para IMU, usado solo en experimentos de desarrollo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos públicos de otros participantes del reto ni de modelos comparables con especificaciones verificables en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial; cualquier despliegue en producto requiere autorización del autor.
- Modelo de series temporales de IMU: no procesa texto, imágenes ni audio, y no admite tool calling ni razonamiento multi-step.
- Requiere exactamente el formato de entrada del reto (`index/test_windows.csv` y `test/*.npz` con IMU bruta de 6 ejes); no se documenta robustez ante otras frecuencias de muestreo, escalas o ejes distintos.
- El rendimiento reportado (macro ATE₂₀ de 0,637 m, macro AVE de 0,222 m/s) corresponde al conjunto de test del reto; no hay validación en dominios externos ni en sensores distintos a los del TartanIMU Challenge.
- La clasificación en Kaggle es provisional y la posición oficial la deciden los organizadores; la puntuación privada de 0,19912 proviene de la entrada `a3v20_s42`, no de este modelo.
- El autor declara experimentos de desarrollo con el conjunto externo NeuroBEM y una sonda en el leaderboard público con una regla de posprocesado físico; aunque ninguno de esos pesos o datos entra en el modelo, conviene revisar el informe técnico para evaluar el alcance.
- El README indica que ha sido editado tras la publicación, por lo que su línea en `SHA256SUMS` reporta una discrepancia; la verificación de pesos, código y `submission.csv` sí está cubierta.
- No se publican datos sobre sesgos, alucinación o comportamiento fuera de distribución más allá de la tolerancia numérica entre máquinas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LexHo/tartanimu-a3v21
- Entrada entregada oficialmente (`a3v20_s42`): https://huggingface.co/LexHo/tartanimu-a3v20
- Código, reglas de evaluación, informe técnico y registro de desarrollo: https://github.com/Jadiouo/tartanimu-unified-io
- Resultados y verificación de la posición: https://github.com/Jadiouo/tartanimu-unified-io/blob/main/docs/results.md
- Informe técnico (PDF): https://github.com/Jadiouo/tartanimu-unified-io/blob/main/report/technical_report.pdf
- Página de portafolio: https://jadiouo.github.io/tartanimu-unified-io/
- Competición en Kaggle: https://www.kaggle.com/competitions/tartan-imu-challenge-iros2026
- Clasificación privada provisional de Kaggle: https://www.kaggle.com/competitions/tartan-imu-challenge-iros2026/leaderboard?search=Lexxxxx
- Página del reto: https://superodometry.com/imuchallenge/
