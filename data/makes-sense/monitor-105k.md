# makes-sense/monitor-105k

## Resumen

makes-sense/monitor-105k es un modelo de mundo (*world model*) de 104.611 parámetros desarrollado por makes-sense, un proyecto que explora la inferencia en dispositivos muy restringidos. No es un transformador ni un modelo de lenguaje: recibe el estado de un pequeño mundo simulado (clima, una franja de terreno de 80 columnas y hasta 16 animales) y predice el estado siguiente. El dibujado del estado lo hace código convencional, no el modelo.

Su relevancia radica en el despliegue: el modelo en enteros ocupa 22 KB de RAM (incluyendo el estado del mundo), el programa completo 30 KB, y se ejecuta en el procesador AEON R2 a 345 MHz del escalador MediaTek MT9700 de un monitor HP M27f, con unos 4 pasos por segundo y sin aritmética en coma flotante. Es la segunda pieza del proyecto makes-sense, tras un modelo de lenguaje de 36 KB integrado en un teclado.

El repositorio contiene el modelo entero tal como lo guarda el monitor (`model.bin`, 147.492 bytes con sus tablas), el checkpoint original en float32 (`student.pt`) y el registro de pérdida de entrenamiento (`log.json`). El empaquetado de `student.pt` reproduce `model.bin` byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal modular sin transformers: cuatro subredes (clima y lago con 3 capas densas; terreno con 2 convoluciones y 3 capas densas; animales con 10 capas densas) entrenadas conjuntamente |
| Parametros totales | 104.611 (103.680 pesos y 931 sesgos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay secuencia; el siguiente paso depende solo del estado actual) |
| Tipos de cuantizacion | Enteros: 74.336 pesos en 8 bits y 29.344 en 16 bits; activaciones entre capas en 8 bits; sesgos, sumas y estado del mundo en 32 bits; sin coma flotante |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.bin` (modelo entero empaquetado con tablas, 147.492 bytes), `student.pt` (checkpoint float32 en PyTorch) |

## Arquitectura y entrenamiento

El modelo se compone de subredes especializadas: una red de clima y lago (27.812 parámetros, 3 capas densas) que además produce 32 números leídos por el resto de partes; una red de terreno (37.481 parámetros, 2 convoluciones a lo largo del terreno y 3 capas densas) que decide en qué se convierte cada columna; y una red de animales (39.318 parámetros, 10 capas densas) que decide qué hace cada animal, quién es cazado, quién tiene crías o llega. La asignación exacta de los 104.611 parámetros a las cuatro subredes no está detallada en la información disponible. Un mismo modelo sirve para los cuatro climas: recibe el clima y los rasgos de cada animal como números, pero no el terreno en el que está. El código ordinario calcula el depredador, la presa y el pariente más cercanos de cada animal.

Entrenamiento por destilación de una regla escrita a mano, sin dataset: la regla y el modelo ejecutan mundos en paralelo y la regla indica qué haría en cada estado alcanzado por cualquiera de los dos. Se entrenó durante 40.000 pasos (64 minutos en la GPU de un Mac), con el redondeo del chip aplicado en el último 35 % de los pasos. El redondeo debe coincidir exactamente con el del chip: un modelo anterior redondeado sobre una rejilla ligeramente distinta hacía crecer las plantas hasta un cuarto de menos en enteros. El empaquetado de `student.pt` genera `model.bin` byte a byte, y el código C que lo ejecuta coincide bit a bit con el modelo entero en Python (`tiles.ecointeger`).

## Capacidades

- Simulación de mundos: predice el siguiente paso de un mundo con clima, franja de terreno de 80 columnas y hasta 16 animales, en cuatro climas (montaña, desierto, isla y campo nevado).
- Generalización a climas no vistos durante el entrenamiento: el clima de colinas, generado por la misma regla con otros números, mantiene un comportamiento comparable a los climas entrenados.
- Inferencia en enteros sin coma flotante, con pesos de 8 y 16 bits, diseñada para hardware embebido.
- Ejecución determinista y verificable: la salida en el monitor coincide bit a bit con la implementación en Python tras 52 pasos en cada uno de los cuatro mundos.
- Despliegue en chip: funciona en el AEON R2 a 345 MHz del MediaTek MT9700, usando 22 KB de RAM para el modelo y el estado del mundo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Simulaciones en pantallas comerciales: el modelo se ejecuta en el escalador del propio monitor y permite mantener mundos vivos en el panel sin depender de un ordenador externo, con 22 KB de RAM y unos 4 pasos por segundo.
- Investigación en TinyML y edge AI: el repositorio permite entrenar y evaluar el modelo en Python (`tiles.ecolearn`, `tiles.ecoeval`) y comparar la versión entera con el emulador, sin necesidad de tener el monitor.
- Validación de pipelines de cuantización: el proyecto documenta un fallo real introducido al redondear sobre una rejilla distinta a la del hardware (crecimiento de plantas hasta un 25 % menor) y exige coincidencia bit a bit entre Python y C, lo que lo convierte en un ejemplo reproducible para diseñar flujos de cuantización para chips concretos.
- Prototipos de hardware con IA integrada: la separación entre estado (lo que decide el modelo) y dibujado (código convencional usando el hardware del menú del monitor) sirve como patrón para integrar modelos de mundo o predictivos en firmware existente.
- Demostraciones educativas: el espacio de demostración con mundos vivos dibujados en estilo pixel art ilustra cómo entrenar sin dataset mediante destilación de una regla, y cómo evaluar el resultado frente a la regla con y sin la misma suerte.
- Entorno de pruebas para políticas de decisión: los animales son decididos por redes densas y la interacción con botones del monitor está modelada, lo que permite experimentar con modificaciones del mundo o de la regla y medir el efecto sobre la fidelidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Sí hay una evaluación comparativa frente a la regla que generó los datos: 32 mundos por clima, ninguno visto en entrenamiento, ejecutados durante dos años. Cada celda muestra el valor de la regla, el de la regla con otra secuencia aleatoria y el del modelo:

| Metrica (por año) | Mountain | Desert | Island | Snowfield | Hills, never trained on |
|---|---|---|---|---|---|
| Prey caught a year | 9.95 / 10.30 / 10.22 | 6.14 / 6.55 / 5.16 | 12.45 / 12.03 / 11.06 | 11.64 / 11.14 / 11.39 | 18.86 / 18.31 / 17.45 |
| Hunters | 1.17 / 1.22 / 1.25 | 1.43 / 1.46 / 1.29 | 1.14 / 1.11 / 1.06 | 1.51 / 1.52 / 1.58 | 1.53 / 1.44 / 1.48 |
| Small grazers | 4.95 / 4.72 / 4.93 | 3.95 / 4.15 / 4.09 | 5.55 / 5.41 / 6.36 | 6.80 / 6.38 / 6.54 | 7.51 / 8.15 / 7.22 |
| Large grazers | 5.96 / 6.01 / 5.90 | 7.33 / 7.03 / 7.42 | 5.04 / 5.26 / 3.87 | 2.75 / 2.93 / 2.92 | 3.20 / 2.44 / 3.19 |
| Flyers | 0.20 / 0.20 / 0.26 | 0.27 / 0.26 / 0.28 | 0.37 / 0.35 / 0.45 | 0.52 / 0.53 / 0.61 | 0.31 / 0.29 / 0.31 |
| Plants | 53.6 / 53.4 / 52.8 | 57.2 / 56.9 / 56.0 | 36.1 / 36.1 / 35.7 | 49.5 / 49.5 / 49.0 | 50.6 / 50.8 / 50.1 |
| Plant growth | 36.8 / 35.6 / 35.6 | 43.0 / 42.0 / 41.6 | 29.6 / 29.7 / 29.9 | 28.6 / 28.3 / 28.7 | 42.0 / 42.7 / 42.0 |

Conclusiones recogidas por el autor: las plantas y su crecimiento se mantienen dentro del 2 % de la regla de media; el modelo captura un 6 % menos de presas (en un conjunto anterior de 160 mundos, del que el entrenamiento pudo haber extraído datos, un 14 % menos); conserva alrededor de un 14 % más de voladores y, en la isla, demasiados herbívoros pequeños y demasiado pocos grandes. Los datos de rendimiento en dispositivo se limitan a unos 4 pasos por segundo medidos en el monitor HP M27f, con coincidencia bit a bit frente a la implementación en Python tras 52 pasos en cada uno de los cuatro mundos.

## Requisitos de hardware

- Uso en dispositivo: procesador AEON R2 a 345 MHz del escalador MediaTek MT9700 del monitor HP M27f; 22 KB de RAM para modelo y estado del mundo, 30 KB para el programa completo y unos 1 KB adicionales de pila del firmware durante la ejecución.
- Uso en PC: no requiere GPU; la inferencia en Python (`tiles.ecolearn`, `tiles.ecoeval`) se ejecuta con Python y PyTorch, gestionados con `uv`, y se puede leer directamente `model.bin`.
- VRAM estimada: no disponible para el caso general; el modelo entero ocupa 22 KB de RAM en el chip y el archivo empaquetado 147.492 bytes.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 64 minutos en la GPU de un Mac, sin modelo de GPU especificado.
- Latencia y throughput: aproximadamente 4 pasos por segundo en el monitor HP M27f. No hay cifras de throughput para ejecución en CPU o GPU de escritorio.
- Opciones de despliegue: código Python del repositorio (`tiles`), firmware C del repositorio `monitor/`, y el formato empaquetado `model.bin` para el chip. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

No hay modelos comparables con datos suficientes en la información disponible. La referencia dentro del mismo proyecto es makes-sense/keyboard-36kb, un modelo de lenguaje de 36 KB integrado en un teclado, con propósito, modalidad y dominio distintos. Los modelos de mundo convencionales (basados en transformadores o difusión y orientados a vídeo o robótica) no son comparables en parámetros, memoria ni hardware objetivo. Por tanto, la comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Dominio muy acotado: solo conoce un tipo de mundo con 80 columnas de terreno, 16 animales y lo que la regla docente puede enseñar; no generaliza a mundos con otras reglas.
- Sesgos y desviaciones observadas: infravaloración de las presas capturadas (un 6 % menos de media y un 14 % en el conjunto anterior), exceso de voladores de alrededor del 14 %, y en la isla exceso de herbívoros pequeños y déficit de grandes.
- Evaluación limitada a un conjunto de 32 mundos por clima y dos años simulados; no hay resultados de benchmarks estándar ni comparaciones externas publicadas.
- Integración en hardware: las velocidades se midieron únicamente en el monitor HP M27f. El firmware de HP no está incluido en el repositorio, y escribir la memoria flash de un monitor puede inutilizarlo; hay que extremar la precaución antes de flashear.
- La generalización al clima de colinas solo está demostrada para la misma regla con otros números; no aporta garantías sobre reglas distintas.
- Licencia Apache-2.0, permisiva para uso comercial con las obligaciones de atribución y aviso habituales; no se documentan restricciones adicionales.
- No es un modelo de propósito general: no genera texto ni imágenes, no admite instrucciones y no debe evaluarse como un modelo de lenguaje.
- Los datos de idiomas, pipeline y benchmarks no están disponibles en el repositorio, que tiene 0 descargas y 1 marca de "me gusta" en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makes-sense/monitor-105k
- Demostración y explicación: https://huggingface.co/spaces/makes-sense/monitor
- Repositorio de código: https://github.com/narasim-teja/makes-sense (directorio `monitor/`)
- Modelo de lenguaje del teclado, primera parte del proyecto: https://huggingface.co/makes-sense/keyboard-36kb
