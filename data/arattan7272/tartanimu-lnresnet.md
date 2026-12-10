# arattan7272/tartanimu-lnresnet

## Resumen

TartanIMU ln_resnet_unified (v25) es un modelo de odometría inercial desarrollado por el usuario arattan7272 para el TartanIMU Challenge. Resuelve un problema concreto: estimar la velocidad media en el sistema de referencia del cuerpo a partir únicamente de datos brutos de una IMU de 6 ejes (acelerómetro y giroscopio), sin usar etiquetas de plataforma, poses ni marcas de tiempo. Un único conjunto de pesos compartidos (5,38 M de parámetros) sirve para cuatro plataformas distintas: coche, perro (con patas), dron y humano.

La arquitectura se denomina Lie Neuron ResNet (LN-ResNet): una red residual de neuronas vectoriales equivariante a SO(3), con convoluciones temporales compartidas en xyz, activaciones VN leaky ReLU, características basadas en el producto cruzado (corchete de Lie so(3)), puertas escalares invariantes y pooling de atención invariante por ventana de 1 segundo. Se complementa con adaptadores de marco no equivariantes y una BiLSTM de 2 capas que opera entre ventanas.

El modelo es relevante por su enfoque de equivarianza geométrica aplicada a un problema de robótica y localización, y por incorporar una puerta de velocidad determinista basada en cinemática de giro que corrige un sesgo dependiente de la velocidad. Obtiene una puntuación oficial de 0,25650 en el split de test completo del desafío.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lie Neuron ResNet (LN-ResNet), red residual de neuronas vectoriales equivariante a SO(3) con convoluciones temporales compartidas en xyz, VN leaky ReLU, características de corchete de Lie, puertas escalares invariantes y pooling de atención invariante; más adaptadores de marco y BiLSTM de 2 capas |
| Parametros totales | 5,38 M |
| Parametros activos | no disponible (no es MoE; n_experts = 1) |
| Longitud de contexto | Secuencia de 64 ventanas consecutivas con 7 ventanas de contexto a cada lado (ventanas de 1,0 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico; procesa señales IMU) |
| Licencia | apache-2.0 |
| Formato de pesos | model.pt (checkpoint PyTorch); repositorio de 17,9 GB |

## Arquitectura y entrenamiento

El núcleo es LN-ResNet, una red residual de neuronas vectoriales equivariante a SO(3). Las convoluciones temporales comparten parámetros entre las componentes xyz, las activaciones son VN leaky ReLU y se incorporan características de producto cruzado (corchete de Lie so(3)) junto con puertas escalares invariantes y pooling de atención invariante por ventana de 1 s. El modelo predice la velocidad media en el marco del cuerpo de cada ventana de 1,0 s. Se añaden componentes no equivariantes: 5 adaptadores de marco (mapas de salida 3x3 aprendidos, mezclados por pesos invariantes) y una BiLSTM bidireccional de 2 capas con 256 unidades ocultas que opera entre ventanas y lee las componentes xyz brutas de los tokens de ventana.

El entrenamiento utiliza únicamente los splits train+val liberados del desafío, sin datos externos ni pesos preentrenados. Los pesos publicados son una media exponencial móvil (EMA) de un único entrenamiento en el paso 32000, sin ensamblado ni aumento en tiempo de test. El modelo incluye cabezas auxiliares (velocidad en marco de sensor y detector de flujo IMU en marco mundial) que solo sirven como señal de entrenamiento; el clasificador de plataforma se usa en inferencia únicamente para escalar los descriptores de vibración multibanda antes de la BiLSTM, sin enrutar expertos ni posprocesar la velocidad. La puerta de velocidad (physics_gate.py) es un reescalado determinista de la propia salida del modelo, basado en la relación |v| ~ sqrt(|f|^2 - g^2)/|w| para giros estacionarios, aplicado solo a trayectorias con velocidad media predicha ≥ 1,5 m/s y r = mediana(velocidad física / velocidad predicha) > 1,1, con un factor min(1 + 0,5(r - 1), 1,3).

## Capacidades

- Estimación de velocidad media en el marco del cuerpo por ventana de 1,0 s a partir de IMU de 6 ejes (ax, ay, az, gx, gy, gz).
- Odometría inercial unificada para cuatro plataformas: coche, perro (con patas), dron y humano, con un único conjunto de pesos.
- Detección implícita de plataforma a partir de la señal IMU (usada solo para escalar descriptores de vibración).
- Procesamiento en modo secuencia con contexto de 7 ventanas a cada lado (64 ventanas por bloque, replicación en bordes y enmascaramiento).
- Puerta de velocidad determinista basada en cinemática de giro para corregir el sesgo en vuelos rápidos.
- Inferencia determinista (TF32 desactivado; reproducibilidad de 1,3e-6).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Odometría inercial para drones: estimación de velocidad en vuelo a partir de IMU bruta, con la puerta de velocidad corrigiendo la subestimación en vuelos rápidos (mejora de AVE aéreo de 0,64768 a 0,63611).
- Localización de vehículos en entornos sin GPS: uso de IMU de 6 ejes para estimar velocidad media por ventana en túneles o zonas urbanas densas.
- Análisis de marcha humana: estimación de velocidad de desplazamiento a partir de sensores inerciales portátiles para aplicaciones de salud o deporte.
- Robótica con patas: odometría para robots cuadrúpedos usando solo IMU, sin depender de encoders o visión.
- Fusión de sensores en pipelines de navegación: el modelo puede actuar como fuente de velocidad previa para filtros de Kalman o SLAM inercial.
- Evaluación y benchmarking de métodos de odometría inercial: el modelo y su informe técnico sirven como referencia reproducible en el TartanIMU Challenge.
- Despliegue en dispositivos con recursos limitados: con 5,38 M de parámetros y menos de 16 GB de VRAM (unos 10 s para el test completo en RTX 5080), es viable en GPU de consumo e incluso en CPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuación oficial (test completo) | 0,25650 |
| Macro ATE20 | 0,64242 |
| AVE | 0,21338 |
| RTE | 0,96484 |
| Puntuación sin puerta de velocidad | 0,26105 |
| AVE aéreo (con puerta) | 0,63611 (antes 0,64768) |
| ATE20 aéreo (con puerta) | 1,12112 (antes 1,18942) |
| RTE aéreo (con puerta) | 2,81525 (antes 3,01999) |

La puerta de velocidad se activa en 9 de 89 trayectorias del test, todas aéreas. Las métricas de coche, patas y handheld no cambian hasta cinco decimales. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy por debajo de 16 GB para inferencia (modelo de 5,38 M de parámetros).
- GPU recomendadas: cualquier GPU moderna; se cita una RTX 5080 con unos 10 s para el test completo.
- Cabe en GPU de consumo: sí, ampliamente (RTX 4090, RTX 3080, etc.).
- Opciones de despliegue: inferencia vía infer.py con PyTorch; soporta --device cpu para ejecución en CPU.
- Latencia y throughput: aproximadamente 10 s para el conjunto de test completo en RTX 5080; determinismo garantizado con TF32 desactivado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo está diseñado específicamente para el TartanIMU Challenge y no se han publicado comparativas con otras soluciones de odometría inercial en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado únicamente con los splits train+val del desafío, sin datos externos; su generalización a otras distribuciones de sensores o plataformas no está garantizada.
- La puerta de velocidad solo corrige el sesgo en el rango de velocidad alta (≥ 1,5 m/s) y con dispersión de aproximadamente ±20 %; no corrige trayectorias lentas.
- El sesgo del estimador es dependiente de la velocidad: mediana (física / real) de 1,47 por debajo de 2 m/s, 1,26 entre 2 y 5 m/s, y 0,95 por encima de 5 m/s.
- No procesa texto ni datos multimodales; no dispone de capacidades de razonamiento, código o visión.
- No se han documentado sesgos específicos más allá de los sesgos de los datos de entrenamiento del desafío.
- Licencia apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del TartanIMU Challenge para el uso de los datos asociados.
- El repositorio ocupa 17,9 GB, lo que puede dificultar su descarga y almacenamiento.
- Requiere que las trayectorias se procesen de forma independiente y en el formato .npz con la estructura esperada.

## Enlaces

- Hugging Face: https://huggingface.co/arattan7272/tartanimu-lnresnet
- Informe técnico: ENIO_TartanIMU_Report.pdf (incluido en el repositorio)
- Script de inferencia: infer.py (incluido en el repositorio)
- Puerta de velocidad: physics_gate.py (incluido en el repositorio)
