# mdhamidhosen/tartanimu-unified-hosen42

## Resumen

TartanIMU Unified es un modelo de odometría inercial desarrollado por el equipo Hack2Publish (Md. Hamid Hosen y colaboradores) para el TartanIMU Challenge de IROS 2026, organizado por el CMU AirLab. El modelo resuelve un problema concreto: estimar la velocidad tridimensional media en el marco del cuerpo a partir únicamente de datos brutos de una IMU de 6 ejes (acelerómetro y giroscopio a 200 Hz, con gravedad retenida), sin etiqueta de plataforma, pose, marcas de tiempo ni metadatos adicionales. La innovación principal es que un único conjunto de pesos compartidos sirve para cuatro plataformas radicalmente distintas (coche, perro, dron y humano), evitando clasificadores de plataforma o enrutamiento en inferencia.

Arquitectónicamente es un modelo híbrido compacto: un stem convolucional con stride que reduce de 200 Hz a tokens de 20 Hz, seguido de 8 bloques de convolución temporal dilatada con conexiones residuales (campo receptivo de aproximadamente 13 s) y un encoder transformer de 3 capas. La entrada se enriquece con características deterministas de strap-down (orientación relativa integrada del giroscopio, aceleración sin gravedad, cambio de velocidad integrado, bajo dos hipótesis de signo del eje z del giroscopio). El modelo principal tiene 3,9 M de parámetros y una variante secundaria de 1,8 M.

Su relevancia práctica es doble: por un lado, demuestra que modelos de menos de 4 M de parámetros pueden competir en una tarea de odometría inercial multi-plataforma (7.º de 132 en el leaderboard privado final del challenge); por otro, su huella de inferencia es mínima (menos de 2 GB de VRAM, aproximadamente 1 minuto para 89 trayectorias en una GPU, y ejecutable en CPU). La licencia Apache 2.0 facilita su reutilización en robótica y wearables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: stem convolucional con stride + 8 bloques de convolución temporal dilatada con conexiones residuales + encoder transformer de 3 capas + cabeza de velocidad por token |
| Parámetros totales | 3,9 M (entrada principal); 1,8 M (variante secundaria width-128 / 2 capas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Chunks de 16 s a 200 Hz; campo receptivo temporal de aproximadamente 13 s; inferencia por chunks deslizantes con stride de 2 ventanas |
| Tipos de cuantización | No disponible (pesos en PyTorch `model.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo de señales IMU, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`, `model_secondary_final_v4_160.pt`), con SHA-256 en `SHA256SUMS` |

## Arquitectura y entrenamiento

El pipeline procesa chunks de IMU bruta a 200 Hz de 16 s de duración. El stem convolucional con stride reduce la frecuencia de 200 Hz a tokens de 20 Hz. A la señal se le concatenan características deterministas de strap-down: orientación relativa integrada del giroscopio, aceleración sin gravedad, cambio de velocidad integrado y todo ello bajo dos hipótesis de signo del eje z del giroscopio. Después, 8 bloques de convolución temporal dilatada con conexiones residuales (campo receptivo de aproximadamente 13 s) alimentan un encoder transformer de 3 capas sobre el chunk. Una cabeza por token produce velocidad densa a 20 Hz, que se promedia a un único vector por ventana de 1 s. En inferencia, los chunks se deslizan por la trayectoria completa con stride de 2 ventanas y las predicciones solapadas se promedian con ponderación Hann.

El entrenamiento usa exclusivamente los conjuntos train y val del challenge, sin datos externos ni pesos preentrenados. Emplea AdamW con OneCycle, 160 épocas de 250 pasos con 64 chunks por paso, EMA (0,998) y SWA sobre las últimas 20 épocas. La función de pérdida combina Huber vectorial sobre la velocidad de ventana, 0,5 de Huber denso a 20 Hz, 0,2 de error integrado (drift) y 0,05 de entropía cruzada auxiliar de plataforma (solo como señal de entrenamiento, nunca usada para enrutar). El muestreo es uniforme sobre plataformas y uniforme sobre trayectorias dentro de cada plataforma. Las aumentaciones incluyen rotaciones aleatorias de montaje del sensor (hasta 15°, hasta 45° para chunks de dron) aplicadas a IMU y objetivo, dilatación temporal físicamente exacta (factor 0,77–1,3) y ruido blanco, sesgo y escala de IMU.

## Capacidades

- Estimación de velocidad tridimensional media en el marco del cuerpo a partir de IMU de 6 ejes (acelerómetro y giroscopio) a 200 Hz, con gravedad retenida.
- Modelo único y conjunto de pesos compartido para cuatro plataformas: coche, perro, dron y humano, sin clasificador ni enrutamiento en inferencia.
- Inferencia sobre trayectorias completas mediante chunks deslizantes con solapamiento y promedio ponderado Hann.
- Procesamiento independiente de cada trayectoria (nunca se concatenan).
- Funcionamiento determinista: TF32 desactivado; diferencias GPU a GPU de hasta 1e-3 m/s.
- Ejecución en GPU con menos de 2 GB de VRAM o en CPU.
- No requiere acceso a internet en inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de regresión sobre señales inerciales, no un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Odometría inercial en robótica móvil: integrado en la pila de navegación de un robot terrestre, el modelo estima la velocidad del cuerpo a 20 Hz (promediada a ventanas de 1 s) a partir de la IMU, sirviendo como fuente redundante cuando el LIDAR o la cámara fallan o tienen latencia.
- Fusión de sensores en vehículos: como entrada de velocidad al filtro de Kalman extendido de un coche autónomo, el modelo aporta una estimación de velocidad de bajo coste computacional (3,9 M de parámetros) que complementa el GPS en túneles y entornos urbanos.
- Navegación de drones en interiores: con aumentación de entrenamiento específica para drones (rotaciones de montaje de hasta 45°), el modelo estima velocidad en el marco del cuerpo sin depender de visión, útil en espacios sin GPS.
- Análisis de marcha y wearables: para dispositivos vestibles con IMU, el modelo estima la velocidad del cuerpo humano en ventanas de 1 s, lo que permite calcular distancia recorrida y cadencia sin necesidad de un modelo específico por usuario.
- Segmentación y etiquetado de datasets inerciales: al procesar trayectorias independientes y no requerir etiqueta de plataforma, el modelo puede preanotar velocidad en grandes grabaciones multi-plataforma para curación de datos.
- Despliegue en dispositivos de borde: con menos de 2 GB de VRAM y ejecución en CPU en decenas de minutos para 89 trayectorias, es viable en estaciones de trabajo modestas o en pipelines offline de laboratorio.
- Reproducción de resultados de competición: el repositorio incluye `infer.py`, `model.py` y `requirements.txt` con entorno fijado, lo que permite reproducir la submission de Kaggle 56402554 (MD5 `fd12d4f25d7b52d44aaa4e4a14534378`).

## Benchmarks y rendimiento

| Métrica | Entrada principal (`model.pt`) | Entrada secundaria (`model_secondary_final_v4_160.pt`) |
|---|---|---|
| Parámetros | 3,9 M | 1,8 M |
| Kaggle submission | 56402554 | 56332266 |
| Private leaderboard | 0,16141 | 0,16625 |
| Public leaderboard | 0,28609 | 0,28696 |
| Posición final | 7.º de 132 | No disponible |
| VRAM de inferencia | < 2 GB | < 2 GB |
| Tiempo de inferencia (89 trayectorias, GPU) | ≈ 1 min | ≈ 1 min |
| Tiempo de inferencia (89 trayectorias, CPU) | Decenas de minutos | Decenas de minutos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que la tarea es de regresión inercial y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB en GPU (modelo de 3,9 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta ejecución en Kaggle P100 y T4.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores).
- Opciones de despliegue: script de inferencia propio (`infer.py`) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 1 minuto para las 89 trayectorias del test set en una GPU; en CPU, decenas de minutos. Diferencias GPU a GPU de hasta 1e-3 m/s; reproducibilidad de la submission hasta 0,005 m/s por ventana.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras propuestas de odometría inercial ni referencias a baselines del TartanIMU Challenge, por lo que no es posible elaborar una tabla comparativa con datos verificables.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en estimación de velocidad a partir de IMU de 6 ejes a 200 Hz con gravedad retenida; no acepta otras frecuencias, otros formatos de sensor ni entradas multimodales.
- No procesa texto, imágenes ni audio; no dispone de tool calling, agentes ni capacidades multilingües.
- Entrenado únicamente con los datos train y val del TartanIMU Challenge, sin datos externos ni pesos preentrenados; la generalización a plataformas, montajes o condiciones de ruido fuera de esa distribución no está validada.
- El modelo principal y la variante secundaria se seleccionaron por rendimiento en el leaderboard privado de Kaggle; el error en el conjunto privado (0,16141) es sustancialmente mayor que en el público (0,28609), lo que sugiere sensibilidad a la distribución de los datos de evaluación.
- La reproducibilidad exacta depende del dispositivo: se garantiza hasta 0,005 m/s por ventana, no una coincidencia bit a bit.
- La pérdida auxiliar de clasificación de plataforma se usa solo durante el entrenamiento; en inferencia no hay enrutamiento, lo que implica que el modelo debe resolver las cuatro plataformas con los mismos pesos y puede degradarse en plataformas poco representadas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar el aviso de licencia y no ofrece garantías.
- No se documentan sesgos de datos ni análisis de robustez ante IMUs de distinta calidad, temperaturas extremas o fallos de sensor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mdhamidhosen/tartanimu-unified-hosen42
- Repositorio de código, configuraciones e informe técnico: https://github.com/hamidhosen42/TartanIMU-Challenge-Multi-Platform-Inertial-Odometry
- Competición TartanIMU Challenge IROS 2026 en Kaggle: https://www.kaggle.com/competitions/tartan-imu-challenge-iros2026
