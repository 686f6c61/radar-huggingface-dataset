# muyleanging/Yantra-Rune-Khmer

## Resumen

Yantra-Rune-Khmer es un clasificador de trazos de escritura khmer empaquetado en formato ONNX, publicado por el usuario muyleanging en Hugging Face. Su proposito no es la generacion de texto ni el reconocimiento general de escritura, sino la identificacion de 12 "runas magicas" inspiradas en letras khmers y en la caligrafia de yantras, pensado como componente de un videojuego: el jugador dibuja un glifo en pantalla tactil o con el raton y el modelo determina que hechizo lanza y con que calidad de trazo.

El modelo es extremadamente pequeno (179 KB) y esta disenado para inferencia en dispositivo, con una latencia declarada de 0,02 ms por trazo en CPU con ONNX Runtime. Recibe como entrada una secuencia de 32 puntos remuestreados con cuatro canales por punto (x, y, dx, dy) y devuelve logits sobre 12 clases mas una puntuacion de calidad continua en el rango [0, 1].

La relevancia de esta ficha es limitada dentro del ecosistema de modelos de lenguaje: no es un LLM ni un modelo multimodal generativo, sino un clasificador de series temporales 2D de dominio muy especifico. Se documenta aqui por su interes como ejemplo de modelo ONNX on-device para interaccion en tiempo real y por su enfoque peculiar de reconocimiento de trazos khmers orientado a juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de trazos sobre secuencia de 32 puntos; arquitectura interna no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 32 puntos x 4 canales (x, y, dx, dy) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | khmer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del modelo | 179 KB |
| Entrada | `stroke` [batch, 4, 32] |
| Salidas | `rune_logits` [batch, 12] + `quality_score` [batch] en [0, 1] |
| Latencia declarada | 0,02 ms por trazo en CPU con ONNX Runtime |
| Clases | 12 runas (FIRE, WIND, EARTH, WATER, LIGHT, SHIELD, HEAL, NAGA, LIGHTNING, SPEED, STEALTH, TELEPORT) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red. Por el formato de entrada (secuencia de 32 puntos con coordenadas absolutas y diferenciales) y por el tamano del artefacto (179 KB en ONNX), se trata con alta probabilidad de una red pequena orientada a series temporales 2D, como una CNN 1D, una red recurrente ligera o un transformer de pocas capas, pero el autor no lo especifica. El modelo produce dos cabezas: una de clasificacion sobre 12 clases y otra de regresion escalar para la calidad del trazo.

Tampoco se documentan el volumen ni la composicion del dataset de entrenamiento, ni si hubo aumentado de datos, regularizacion o ajuste fino. El unico dato de rendimiento declarado es una exactitud del 100,0 % sobre el conjunto de validacion retenido (held-out), lo que sugiere un problema de clasificacion cerrado y bien separado, con 12 clases y trazos sinteticos o muy controlados. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni cuantizacion, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de trazos manuscritos en 12 clases de runas khmers asociadas a hechizos.
- Puntuacion de calidad del trazo en el rango [0, 1], util para calcular bonificaciones de dano o criticos en el juego.
- Entrada de series temporales 2D con coordenadas y derivadas, adecuada para trazos capturados en pantalla tactil o raton.
- Inferencia en dispositivo en formato ONNX, sin dependencia de servidor ni de GPU.
- Latencia muy baja (0,02 ms por trazo en CPU), compatible con bucles de juego en tiempo real.
- No soporta generacion de texto, razonamiento, codigo, vision general, tool calling ni agentes.
- Cobertura linguistica limitada al khmer y a un conjunto cerrado de 12 glifos.

## Casos de uso

- Lanzamiento de hechizos en videojuegos moviles: el jugador dibuja un glifo khmer y el modelo clasifica la runa en menos de un milisegundo, integrable en el bucle de render sin afectar a los fotogramas por segundo.
- Sistema de combate por calidad de trazo: la salida `quality_score` permite modular el dano o la probabilidad de critico segun la precision del dibujo, anadiendo profundidad mecanica sin coste de servidor.
- Minijuegos educativos de escritura khmer: el clasificador puede reutilizarse para validar si el usuario ha dibujado correctamente una letra del alfabeto khmer dentro de un conjunto acotado.
- Prototipado rapido de interfaces de entrada gestual: al ser un ONNX de 179 KB, se puede incrustar en demos web con onnxruntime-web o en apps moviles con onnxruntime-mobile para experimentar con reconocimiento de trazos.
- Accesibilidad en dispositivos de gama baja: la ausencia de requisitos de GPU y el reducido tamano permiten desplegarlo en telefonos antiguos o en navegadores sin aceleracion hardware.
- Filtrado y validacion de entradas en sistemas de dibujo: descartar trazos mal formados antes de enviarlos a un reconocedor mayor o a un servicio en la nube, reduciendo coste y latencia.
- Base para experimentos de caligrafia y yantras: sirve como punto de partida para quien quiera entrenar clasificadores similares con otras escrituras o conjuntos de glifos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud en runas (held-out) | 100,0 % |
| Latencia CPU (ONNX Runtime) | 0,02 ms por trazo |
| Tamano del modelo | 179 KB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es un LLM ni un modelo generativo. Los unicos datos de rendimiento son los declarados por el autor en la model card.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Caben en GPU consumer: si, aunque es innecesario; el modelo ocupa 179 KB y puede ejecutarse en CPU sin penalizacion.
- Despliegue: ONNX Runtime (CPU, mobile o web), onnxruntime-web para navegador, onnxruntime-mobile para Android/iOS, o cualquier runtime compatible con ONNX.
- Latencia: 0,02 ms por trazo en CPU segun el autor; el throughput depende del runtime y del hardware, pero con este orden de magnitud permite miles de inferencias por segundo en un solo nucleo.
- Memoria: despreciable frente a cualquier otro componente del juego o aplicacion.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion de trazos khmers orientados a videojuegos. Como referencia cualitativa, los reconocedores de escritura generales (por ejemplo, modelos CTC sobre imagenes de texto) operan sobre mapas de pixeles y tienen ordenes de magnitud mas de parametros y latencia, mientras que este modelo trabaja sobre secuencias de puntos y esta especializado en 12 clases cerradas.

## Limitaciones y advertencias

- Dominio muy restringido: solo reconoce 12 glifos khmers concretos; no es un OCR ni un reconocedor general de escritura khmer.
- Exactitud del 100 % declarada sobre un conjunto held-out no descrito; sin informacion sobre el tamano o la diversidad de ese conjunto, la cifra no es extrapolable a usuarios reales.
- Entrada fija de 32 puntos: requiere un paso de remuestreo previo y puede degradarse con trazos muy largos, muy cortos o con ruido tactil.
- No se documentan sesgos, pero al ser un modelo de dominio cerrado y con datos no descritos, no puede evaluarse su robustez ante variaciones de estilo, velocidad o dispositivo.
- Riesgo de sobreajuste al conjunto de entrenamiento del autor, dado el reducido tamano del modelo y la ausencia de datos de validacion publicos.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero conviene revisar las condiciones de los datos de entrenamiento, no documentadas.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se referencia documentacion adicional, paper ni repositorio de codigo.
- No apto para tareas de lenguaje natural, generacion de texto ni razonamiento; su uso fuera del ambito de clasificacion de trazos no esta soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muyleanging/Yantra-Rune-Khmer
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
