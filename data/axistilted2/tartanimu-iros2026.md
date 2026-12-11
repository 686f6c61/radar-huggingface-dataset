# AxisTilted2/tartanimu-iros2026

## Resumen

Tartanimu es la entrega final del equipo AxisTilted2 para el Tartan IMU Challenge de IROS 2026, una competicion centrada en la estimacion de velocidad en el marco del cuerpo a partir de datos brutos de IMU de seis ejes. El modelo, denominado internamente CalibratedIMU, es una red neuronal pequena (3.549.642 parametros) que combina caracteristicas espectrales y recurrentes con un suavizador gaussiano calibrado y aprendido, y que funciona con un unico conjunto de pesos compartido para cuatro plataformas: coche, cuadrupedo, dron y dispositivo de mano. Lo desarrollan dos investigadores independientes, Sanjayan Sreekala y Chinmayan Pradeep.

La relevancia del artefacto es doble. Por un lado, demuestra que una arquitectura compacta y entrenada exclusivamente con los datos liberados de la competicion (475 trayectorias etiquetadas, sin datos externos ni pesos preentrenados) puede obtener resultados competitivos en odometria inercial. Por otro, el repositorio es un ejemplo poco habitual de trazabilidad: incluye los pesos, el codigo de inferencia, las predicciones exactas, hashes SHA256, el archivo fuente congelado del entrenamiento y un informe tecnico con las respuestas de cumplimiento.

La inferencia es offline y no causal dentro de una trayectoria, con ventanas de contexto de 64 segundos y paso de 32. El modelo obtuvo una puntuacion publica de 0,27765 en Kaggle (submission 56287620) y, en la evaluacion oficial sobre las 89 secuencias, un resultado de 0,21556, con ATE20 de 0,56008 m, AVE de 0,17614 m/s y RTE de 0,82921 m. No es un modelo de lenguaje: es un estimador de estado para robotica y sistemas inerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: CNN 1D dilatada sobre IMU bruta (caracteristicas a 20 Hz), rama de estadisticas por segundo, rama de espectrograma local, GRU bidireccional de dos capas a 4 Hz, decodificador a 20 Hz con cuatro cabezas residuales con soft-gating y subred de calibracion de sensores (86.610 parametros) |
| Parametros totales | 3.549.642 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 64 segundos, paso 32, mezcla ponderada por solapamiento; contexto no causal dentro de una trayectoria |
| Tipos de cuantizacion | No disponible (pesos en `model.pt`, PyTorch) |
| Idiomas soportados | No aplica (modelo numerico); la documentacion esta en ingles |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | PyTorch (`model.pt`), SHA256 `0caa21fed31c77b5ed11f258d49459064e5cf6e6a72a318f3e52e28718fcd1f9` |

## Arquitectura y entrenamiento

El modelo procesa IMU bruto de seis ejes a 200 Hz. La primera etapa es una CNN 1D dilatada que extrae caracteristicas a 20 Hz, complementada por una rama de estadisticas por segundo y una rama de espectrograma local. Esas representaciones alimentan un GRU bidireccional de dos capas que opera a 4 Hz, y un decodificador a 20 Hz produce una velocidad compartida mas cuatro cabezas residuales internas con soft-gating supervisado por plataforma (en inferencia solo se usa la senal, sin etiquetas de plataforma). Una subred de calibracion de sensores, supervisada por separado con etiquetas de rotacion relativa y gravedad y despues congelada, aporta correcciones de giroscopio, direccion de gravedad y confianza a un suavizador gaussiano condicional de nueve estados (velocidad, sesgo del acelerometro, gravedad). La salida del suavizador se mezcla con la velocidad neuronal cruda mediante una fuerza aprendida.

El entrenamiento uso exclusivamente los datos de entrenamiento y validacion liberados por la competicion (475 trayectorias), sin datos externos ni pesos preentrenados. Se aplico EMA con factor 0,995 durante el entrenamiento y la seleccion de modelo se hizo con tres particiones agrupadas por familia sobre las 475 trayectorias; los pesos finales son un ajuste unico sobre todas ellas. No hay ensemble, ni test-time augmentation, ni adaptacion en test. La inferencia es offline y no causal dentro de cada trayectoria, con mezcla ponderada por solapamiento de contextos de 64 s a paso 32.

## Capacidades

- Estimacion de velocidad en el marco del cuerpo a partir de IMU de seis ejes brutos a 200 Hz.
- Modelo unico compartido para cuatro dominios de movimiento: coche, cuadrupedo, dron y dispositivo de mano.
- Correccion de giroscopio y estimacion de direccion de gravedad mediante la subred de calibracion.
- Estimacion de sesgo del acelerometro y de gravedad dentro del suavizador gaussiano de nueve estados.
- Salida a 20 Hz con mezcla de velocidad neuronal y velocidad suavizada.
- Funcionamiento offline no causal: aprovecha contexto futuro dentro de una trayectoria para refinar la estimacion.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso; no es un modelo generativo.
- Sin capacidades multilingues, de vision ni de audio.

## Casos de uso

- Odometria inercial en robotica movil: integracion del modelo en pipelines de fusion de sensores (por ejemplo, con LiDAR o vision) para aportar una estimacion de velocidad robusta cuando el resto de sensores degrada su senal.
- Navegacion de vehiculos en entornos con GNSS degradado: estimacion de velocidad a partir de la IMU para mantener la localizacion en tuneles, aparcamientos o canones urbanos.
- Analisis de movimiento de cuadrupedos: caracterizacion de la velocidad del cuerpo en robots con patas para control de marcha y evaluacion de estabilidad.
- Telemetria de drones: estimacion de velocidad en vuelo a partir de la IMU de a bordo para registro, diagnostico o apoyo a lazos de control.
- Analisis de movimiento humano con dispositivos de mano: seguimiento de velocidad en aplicaciones de deporte, rehabilitacion o wearables.
- Reproduccion y auditoria de resultados de competicion: el repositorio permite regenerar la submission exacta y verificar hashes, util para revisar metodologias en publicaciones.
- Generacion de etiquetas o pseudoetiquetas de velocidad para conjuntos de datos inerciales sin ground truth, dentro de un entorno de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion publica Kaggle (submission 56287620) | 0,27765 |
| Puntuacion oficial (89 secuencias) | 0,21556 |
| ATE20 | 0,56008 m |
| AVE | 0,17614 m/s |
| RTE | 0,82921 m |

No se han publicado resultados comparativos con otros equipos o modelos en la informacion disponible. La model card advierte que la poblacion de la evaluacion oficial sobre 89 secuencias es distinta de la del leaderboard publico.

## Requisitos de hardware

- Memoria GPU: aproximadamente 0,5 GB para el conjunto de test completo (0,52 GB de memoria CUDA reservada en pico en una RTX 4090).
- Tiempo de inferencia: unos 10 s en una RTX 3090 y 8,31 s para las 30.644 filas en una RTX 4090.
- GPU probadas: RTX 3090 (salida de referencia enviada) y RTX 4090 (reproduccion con hash distinto).
- Cabe holgadamente en cualquier GPU consumer con al menos 1 GB de VRAM; tambien se ha probado inferencia en CPU (macOS), con diferencias numericas respecto a la salida GPU.
- Despliegue: script `scripts/infer_candidate.py` con PyTorch 2.10.0+cu128 y Python 3.12; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Reproducibilidad: la salida no es bit-exacta entre GPUs; la diferencia media por ventana del vector velocidad entre RTX 3090 y RTX 4090 es de 0,000421 m/s y la maxima por componente de 0,014917 m/s. Se sospecha de BF16 y de kernels cuDNN dependientes del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tartanimu (CalibratedIMU) | 3.549.642 | 64 s, paso 32, no causal | CNN + GRU + suavizador gaussiano calibrado | Apache-2.0 | Pesos, codigo y predicciones en HF |
| Modelos de referencia del Tartan IMU Challenge | No disponible | No disponible | No disponible | Apache-2.0 (codigo de referencia del organizador) | No disponible |
| Otros estimadores de odometria inercial aprendidos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicos de otros participantes ni de modelos comparables con especificaciones verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito especifico: no genera texto, no razona y no admite instrucciones; solo estima velocidad a partir de IMU.
- Entrenado unicamente con 475 trayectorias del Tartan IMU Challenge; la generalizacion a otros sensores, frecuencias de muestreo o montajes no esta validada.
- Inferencia offline y no causal: requiere la trayectoria completa o ventanas de 64 s, por lo que no es apto para estimacion en tiempo real estricto sin adaptacion.
- Reproducibilidad no bit-exacta entre hardware (RTX 3090 frente a RTX 4090) ni entre GPU y CPU; en produccion hay que fijar el entorno y validar tolerancias.
- El propio autor advierte de que la puntuacion publica de Kaggle (0,27765) y la evaluacion oficial (0,21556) corresponden a poblaciones distintas y no son directamente comparables.
- Los datos de la competicion tienen licencia solo para uso no comercial y academico; no se redistribuyen en el repositorio. El uso comercial del modelo queda sujeto a la licencia Apache-2.0 de los pesos, pero requiere datos propios.
- El paquete de entrenamiento es un espacio de trabajo de investigacion con rutas de maquina remota, no una release reproducible con un solo comando.
- Riesgo de sesgo hacia las plataformas y condiciones presentes en el conjunto de entrenamiento (coche, cuadrupedo, dron, handheld); el rendimiento en dominios no vistos no esta cuantificado.
- No hay informacion sobre cuantizacion, por lo que las opciones de despliegue en hardware embebido no estan documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxisTilted2/tartanimu-iros2026
- Informe tecnico: https://huggingface.co/AxisTilted2/tartanimu-iros2026/blob/main/report.pdf
- Mediciones en RTX 4090 y CSV de referencia: https://huggingface.co/AxisTilted2/tartanimu-iros2026/blob/main/verification/20260920_rtx4090/RESULT.md
- Tartan IMU Challenge (IROS 2026): no disponible en la informacion proporcionada
- Repositorio de codigo de referencia del organizador: no disponible en la informacion proporcionada
