# harrypham/kokoro-35m

## Resumen

Kokoro-35M es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Harry Pham en Melipy AI Labs, derivado de hexgrad/Kokoro-82M mediante destilación. El objetivo declarado era reducir el tamaño del modelo a unos 35 millones de parámetros para ejecución en dispositivos; el resultado final tiene 43,4 millones de parámetros (28,5 M conservados de Kokoro-82M y 14,9 M en un decodificador nuevo). No es un lanzamiento oficial de Kokoro ni está afiliado a hexgrad.

La particularidad técnica es que se mantiene intacta la parte de texto del modelo original (fonemas, temporización y tono) y se sustituye únicamente el decodificador de audio por uno más pequeño entrenado para reproducir el audio del modelo base. El modelo se distribuye como un único fichero ONNX de 45,6 MB en INT8, con seis voces y salida a 24 kHz, y funciona por CPU sin GPU ni NPU.

Su relevancia actual reside en el despliegue en el borde: en un Galaxy S22 completa un segundo de audio en 0,36 a 0,53 segundos (factor de tiempo real inferior a 1), y en un portátil Apple M5 Pro con dos hilos alcanza un RTF de 0,13 a 0,14 según la voz. La licencia Apache 2.0 y la ausencia de dependencia de PyTorch facilitan su integración en aplicaciones móviles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz derivada de Kokoro-82M (decodificador de audio sustituido por uno de 14,9 M de parámetros; arquitectura interna detallada no disponible) |
| Parámetros totales | 43,4 millones (28,5 M del modelo base + 14,9 M del decodificador nuevo) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; límite de 508 fonemas por llamada |
| Tipos de cuantización | INT8 con capas sensibles en FP16; pesos de precisión completa en 172 MB |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero único de 45,6 MB en 8 bits); también pesos de precisión completa |
| Frecuencia de muestreo | 24 kHz |
| Voces | 6: af_heart, af_bella, af_sarah, am_michael (acento americano); bf_emma, bm_george (acento británico) |
| Librería | ONNX (sin necesidad de PyTorch) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo hereda del base el componente de texto de Kokoro-82M, que convierte texto en fonemas y gestiona la temporización y el tono sin cambios. La modificación se concentra en el decodificador de audio, denominado "la parte que hace el sonido", que se sustituyó por una versión de 14,9 millones de parámetros entrenada para reproducir el audio generado por el modelo original. No hay función MoE ni mecanismos de decodificación especulativa documentados.

El flujo de inferencia se apoya en misaki, que transforma el texto en fonemas y descarga el modelo de spaCy en_core_web_sm en el primer uso. Las palabras ausentes del diccionario pueden derivarse a eSpeak NG (licencia GPL-3.0-or-later, no incluido en el repositorio), y existe una opción --no-espeak para ejecutar sin él. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en inglés a 24 kHz con seis voces distintas, cuatro americanas (tres femeninas, una masculina) y dos británicas (una femenina, una masculina).
- Inferencia sobre CPU sin GPU ni NPU, con un único fichero ONNX de 45,6 MB en INT8.
- Funcionamiento en tiempo real o por encima de tiempo real en hardware de consumo: RTF de 0,13 a 0,14 en portátil con dos hilos y de 0,36 a 0,53 en un Galaxy S22 con cuatro hilos.
- Generación de audio por chunks de hasta 508 fonemas, con división manual de textos largos en frases.
- Integración opcional con eSpeak NG para palabras fuera del diccionario de misaki.
- No dispone de control de emociones, clonación de voz, tool calling, capacidad de agentes ni otras modalidades distintas del audio.

## Casos de uso

- Lectura en voz alta en dispositivos móviles: el modelo funciona en la CPU de un teléfono con RTF inferior a 1 en hardware como el Galaxy S22, lo que permite integrarlo en aplicaciones de accesibilidad sin despertar la GPU ni consumir batería de aceleradores dedicados.
- Asistentes de voz locales y apps de lectura: al ocupar un único fichero de 45,6 MB en INT8 y requerir unos 393 MB de memoria en portátil, se puede desplegar como componente embebido en escritorio y móvil sin servidores externos.
- Aprendizaje de idiomas: las seis voces cubren acentos americano y británico, lo que permite exponer al usuario distintas pronunciaciones dentro de una misma aplicación.
- Videojuegos y avatares con diálogo dinámico: el modelo no necesita PyTorch y puede ejecutarse en el hilo de audio de un motor, generando locuciones a partir de texto generado en tiempo de ejecución.
- Sistemas de aviso y notificación: la latencia de 0,14 s de cómputo por segundo de audio en portátil y la licencia Apache 2.0 lo hacen adecuado para anuncios cortos en aplicaciones comerciales.
- Integración en pipelines de TTS como sustituto de Kokoro-82M cuando el presupuesto de memoria o almacenamiento es la restricción: reduce el peso un 50 % (45,6 MB frente a 92,4 MB en INT8) y la memoria a la mitad (393 MB frente a 778 MB).

## Benchmarks y rendimiento

Métricas de velocidad comparadas con Kokoro-82M según la model card (RTF: tiempo de cómputo dividido por duración del audio; valores por debajo de 1 indican ejecución más rápida que tiempo real). Portátil Apple M5 Pro, solo CPU, 2 hilos; Kokoro-82M a precisión completa salvo indicación.

| Escenario | Kokoro-35M | Kokoro-82M | Diferencia |
|---|---|---|---|
| Parámetros | 43,4 M | 82 M | 1,9 veces menos |
| ONNX 8 bits | 45,6 MB | 92,4 MB | 2 veces menor |
| Memoria en portátil, 2 hilos | 393 MB | 778 MB | Aproximadamente la mitad |
| RTF portátil, 2 hilos (Heart) | 0,13 | 0,29 | 2,2 veces más rápido |
| RTF portátil, 2 hilos (Bella) | 0,14 | 0,27 | 2,0 veces más rápido |
| RTF portátil, 2 hilos (Michael) | 0,14 | 0,26 | 1,8 veces más rápido |
| RTF Galaxy S22, 4 hilos (Heart) | 0,36 a 0,53 | 0,55 a 0,77 (8 bits: 0,80 a 0,82) | Más rápido |

Evaluación propia por voz (82 palabras sueltas y 16 frases por voz, transcritas con Whisper base.en en INT8, una ejecución):

| Voz | Palabras correctas | Palabras difíciles | WER de frases | RTF 2 hilos | RTF 4 hilos |
|---|---|---|---|---|---|
| af_heart | 84 % | 80 % | 0,0 % | 0,141 | 0,090 |
| bf_emma | 79 % | 80 % | 0,0 % | – | – |
| af_bella | 76 % | 72 % | 1,4 % | – | – |
| am_michael | 76 % | 72 % | 1,4 % | 0,192 | 0,093 |
| af_sarah | 67 % | 65 % | 0,0 % | – | – |
| bm_george | 50 % | 50 % | 0,0 % | 0,127 | 0,097 |

Puntuaciones automáticas comparadas con Kokoro-82M:

| Métrica | Kokoro-35M | Kokoro-82M |
|---|---|---|
| Heart: palabras correctas (Whisper / Cohere) | 84 % / 88 % | 77 % / 89 % |
| Bella: palabras correctas (Whisper / Cohere) | 78 % / 88 % | 80 % / 88 % |
| Michael: palabras correctas (Whisper / Cohere) | 66 % / 89 % | 54 % / 82 % |
| UTMOS (1 a 5): Heart / Bella / Michael | 4,43 / 3,89 / 4,02 | 4,30 / 3,84 / 3,91 |

El autor advierte de que las diferencias no son significativas con la muestra empleada, de que las puntuaciones no demuestran que el modelo más pequeño suene mejor y de que no se ha realizado una prueba de escucha a ciegas. En los núcleos lentos del Galaxy S22 el RTF es de 1,8 a 2,2; el programa de benchmark utilizó 360 MB.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU ni NPU. Un único fichero ONNX INT8 de 45,6 MB y 172 MB en precisión completa.
- Memoria en portátil con dos hilos: aproximadamente 393 MB, frente a 778 MB de Kokoro-82M.
- Rendimiento en CPU de portátil (Apple M5 Pro): RTF de 0,090 a 0,192 según voz y número de hilos (2 o 4 hilos).
- Rendimiento en móvil: Galaxy S22 con cuatro hilos, RTF de 0,36 a 0,53; en los núcleos lentos del mismo terminal, RTF de 1,8 a 2,2 (más lento que tiempo real).
- Dispositivos no evaluados: teléfonos de gama baja e iPhone, según el autor.
- Opciones de despliegue: runtime ONNX con Python y infer.py incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a modelos TTS.
- Dependencias: misaki (fonemas) y spaCy en_core_web_sm descargado en el primer uso; eSpeak NG opcional para palabras fuera de diccionario.

## Comparativa con modelos similares

| Modelo | Parámetros | Fichero ONNX 8 bits | Idiomas | Voces | Licencia | RTF portátil (2 hilos, Heart) |
|---|---|---|---|---|---|---|
| Kokoro-35M | 43,4 M | 45,6 MB | Inglés | 6 | Apache 2.0 | 0,13 |
| Kokoro-82M | 82 M | 92,4 MB | Varios (no detallados en la información disponible) | Muchas más (número no disponible) | Apache 2.0 | 0,29 |
| onnx-community/Kokoro-82M-v1.0-ONNX | Derivado de Kokoro-82M | Exportación comunitaria de 8 bits | No disponible | No disponible | No disponible en la información proporcionada | No disponible |

La única alternativa comparable documentada en la información disponible es Kokoro-82M, del que este modelo es derivado. El modelo reducido mantiene la ventana de fonemas (508) y renuncia a la cobertura de idiomas y voces del base.

## Limitaciones y advertencias

- Solo inglés; no se documenta soporte multilingüe.
- Más lento que tiempo real en los núcleos lentos de telefonía móvil (RTF de 1,8 a 2,2 en el S22); los teléfonos de gama baja y los iPhone no se han medido.
- La voz bm_george es débil en palabras sueltas (50 % de acierto) y el autor no la usa en sus aplicaciones; af_sarah es la siguiente más débil (67 %).
- Límite duro de 508 fonemas por llamada; los textos largos deben trocearse en frases.
- Sin control de emociones y sin clonación de voz; la prosodia queda fijada por la voz elegida.
- La pronunciación depende de misaki, por lo que los nombres poco frecuentes pueden pronunciarse incorrectamente.
- Las puntuaciones automáticas incluyen errores del propio reconocedor (Whisper) y solo son comparables dentro de la tabla del autor; no hay prueba de escucha a ciegas que respalde afirmaciones de calidad subjetiva.
- Las mediciones se hicieron en días distintos y con runtimes de voz diferentes (portátil frente a móvil), lo que limita la comparación directa.
- El modelo no es un lanzamiento oficial de Kokoro ni está afiliado a hexgrad; úsese con la debida cautela en soporte de producción.
- eSpeak NG, si se usa, tiene licencia GPL-3.0-or-later y no se incluye en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero conviene informar a los oyentes de que la voz es sintética (indicación del autor, truncada en la model card).
- Riesgo de alucinación aplicable: producción de pronunciaciones o palabras incorrectas en nombres raros y textos fuera del dominio del diccionario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/harrypham/kokoro-35m
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Exportación ONNX comunitaria de Kokoro-82M: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Repositorio misaki (conversión de texto a fonemas): https://github.com/hexgrad/misaki
- Muestras de audio: samples/af_heart.wav, samples/af_bella.wav, samples/af_sarah.wav, samples/am_michael.wav, samples/bf_emma.wav, samples/bm_george.wav (dentro del repositorio del modelo)
- Listas de evaluación: training/eval (dentro del repositorio del modelo)
