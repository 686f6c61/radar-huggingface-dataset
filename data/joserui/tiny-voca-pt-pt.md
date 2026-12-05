# joserui/tiny-voca-pt-pt

## Resumen

tiny-voca PT-PT es un modelo de síntesis de voz (text-to-speech) para portugués europeo desarrollado por el usuario joserui, publicado en Hugging Face bajo licencia Apache-2.0. Se trata de una adaptación al portugués de Portugal del modelo tiny-voca de Muhammed Nazeem, con un tamaño extremadamente reducido: 4,53 millones de parámetros en el generador de forma de onda, a los que se añade una cabeza neuronal ("wave head") de 1,43 millones de parámetros por cada una de las dos voces disponibles, F07 (femenina, ronca) y M02 (masculina, grave y lenta), para un total de 7,39 millones de parámetros.

El modelo resuelve el problema de la síntesis de voz ligera en una lengua con poca cobertura comercial como el portugués europeo, ofreciendo dos voces sintéticas inventadas (no clonadas de hablantes reales) con salida mono a 24 kHz. Su relevancia radica en el tamaño excepcionalmente pequeño (el checkpoint principal ocupa 29,6 MB y existe una variante "mini" de 14,9 MB con pesos en 16 bits, además de una exportación ONNX de 41,3 MB para navegador), lo que permite su despliegue en entornos con recursos muy limitados.

La versión 2.1.1, publicada el 1 de diciembre de 2026, incorpora el conversor fonético pronuncia-pt 0.4.6 con correcciones de pronunciación para palabras como «molho», «padeiro» y «padaria». El modelo no parte de pesos preentrenados de terceros: fue entrenado desde cero sobre un conjunto de datos propio de 38.490 frases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca (generador de forma de onda neuronal con cabeza wave head por voz) |
| Parámetros totales | 7.390.099 (4.532.875 del generador + 1.428.612 por voz) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por frase) |
| Tipos de cuantización | pesos en 32 bits (principal) y 16 bits (variante mini); exportación ONNX en 32 bits |
| Idiomas soportados | portugués europeo (pt-PT, norma de Lisboa) |
| Licencia | Apache-2.0 (tablas de pronunciación derivadas de diccionarios Natura bajo MPL 1.1) |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) |
| Voces | F07 (femenina, ronca) y M02 (masculina, grave y lenta) |
| Frecuencia de salida | 24 kHz mono |
| Entrada | Texto convertido a fonemas con pronuncia-pt 0.4.6 |
| Pesos preentrenados de terceros | ninguno |
| Tamaño de ficheros | 29,6 MB (.pt principal), 14,9 MB (mini), 41,3 MB (ONNX) |
| Dataset de entrenamiento | joserui/tiny-voca-pt-pt-data, 38.490 frases |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca de Muhammed Nazeem, un generador de forma de onda neuronal de muy baja complejidad. Sobre el generador base de 4,53 millones de parámetros se añade una cabeza neuronal específica por voz de 1,43 millones de parámetros, que según el autor elimina la mayor parte del sonido metálico característico de los modelos TTS minúsculos. La entrada de texto se convierte primero a fonemas mediante pronuncia-pt 0.4.6, un conversor grafema-fonema específico para portugués europeo incluido en el repositorio de código.

El entrenamiento se realizó desde cero (sin pesos preentrenados) sobre 38.490 frases en portugués europeo. Las voces se generaron con un "profesor" TTS (Qwen3-TTS) y fueron validadas por un oyente nativo. La versión 2.1 introdujo un ajuste fino específico para la palabra «molho»: se generaron 133 frases nuevas con el mismo profesor, se midió cada clip y se conservaron 569, entrenando durante 1.000 pasos únicamente los embeddings de fonema, acento y voz, el codificador y el predictor de duración, con la pérdida calculada solo sobre la palabra objetivo y manteniendo el resto del modelo congelado en 2.0. La versión 2.1.1 actualiza a pronuncia-pt 0.4.6, que corrige 17 de las 38.490 frases de entrenamiento (todas con «padeiro» o «padaria») y garantiza paridad entre el port a JavaScript y Python en 13.683 de 13.683 textos de prueba.

## Capacidades

- Síntesis de voz (text-to-speech) en portugués europeo con dos voces: F07 (femenina, ronca) y M02 (masculina, grave y lenta).
- Conversión de texto a fonemas mediante pronuncia-pt 0.4.6, con reglas de pronunciación para vocales abiertas y cerradas, plurales, femeninos, verbos en -olher y palabras en -ola/-ole.
- Salida de audio mono a 24 kHz.
- Pronunciación específica de la norma de Lisboa (por ejemplo, «ou» se realiza como [o]).
- Manejo de números, preguntas y frases largas (hay muestras en el directorio `samples/`).
- Desambiguación léxica contextual para palabras homógrafas como «molho» (salsa cerrada, manojo abierto) y «pôr de molho» (cerrado).
- Ejecución en navegador mediante la exportación ONNX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de noticias y artículos en portugués europeo: el modelo puede convertir titulares y párrafos en audio a 24 kHz con una huella de memoria mínima (29,6 MB), adecuado para aplicaciones móviles o de bajo consumo que necesiten locución en pt-PT.
- Asistentes de voz para dispositivos embebidos: con 7,39 millones de parámetros y una variante mini de 14,9 MB, cabe en microcontroladores o SoC con poca RAM y permite respuestas habladas en portugués sin depender de la nube.
- Accesibilidad web: la exportación ONNX de 41,3 MB puede cargarse en el navegador para leer contenido en voz alta a usuarios con discapacidad visual, sin enviar texto a servidores externos.
- Aprendizaje de portugués europeo: las dos voces permiten generar material de escucha con pronunciación de la norma de Lisboa, útil para estudiantes que necesiten distinguir vocales abiertas y cerradas en contextos como «molho» o «padeiro».
- Audiolibros y pódcast de bajo coste: la generación por frase con dos voces permite producir narraciones largas alternando F07 y M02, con un coste computacional muy inferior al de modelos TTS de gran tamaño.
- Pruebas automatizadas de sistemas de reconocimiento de voz: el modelo puede generar corpus sintéticos en pt-PT con pronunciación controlada para evaluar ASR en condiciones reproducibles.
- Prototipado rápido de interfaces conversacionales: al ser Apache-2.0 y ejecutable en CPU, permite integrar voz en demos y pruebas de concepto sin licencias adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente evaluaciones cualitativas y perceptuales: comparación ciega entre la versión principal y la mini (dos oyentes eligieron la mini en 7 de 9 pares, con una diferencia media de espectro mel de 0,2 a 0,7 dB y coincidencia de sonoridad del 97 al 99,5 % de las tramas), y recuentos de pronunciación correcta para «molho» (30 de 32 lecturas cerradas en frases no entrenadas, frente a 0 de 32 en la versión 2.0).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el checkpoint principal pesa 29,6 MB y la variante mini 14,9 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo está pensado para ejecución en CPU.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, GTX 1650) e incluso en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo (.pt), ONNX Runtime (incluido el navegador) y el repositorio de código con pronuncia-pt para la conversión a fonemas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca PT-PT 2.1.1 | 7,39 M (con cabezas) | no disponible | pt-PT | Apache-2.0 | Hugging Face, ONNX |
| tiny-voca (original, n4ze3m) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-TTS (profesor usado) | no disponible | no disponible | multilingüe | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Solo soporta portugués europeo (pt-PT); no está entrenado para portugués de Brasil ni para otras lenguas.
- Las voces son inventadas y sintéticas, no clonadas de hablantes reales; pueden sonar menos naturales que modelos TTS de mayor tamaño.
- La variante mini presenta diferencias audibles en comparación ciega (7 de 9 pares preferidos frente a la principal), aunque las métricas objetivas indiquen diferencias pequeñas.
- La pronunciación depende de pronuncia-pt 0.4.6; errores en el conversor grafema-fonema se propagan directamente al audio.
- Riesgo de alucinación acústica: al ser un modelo generativo de forma de onda, puede producir artefactos en frases largas o con puntuación atípica.
- La licencia Apache-2.0 aplica al modelo, pero las tablas de pronunciación derivadas de los diccionarios Natura están bajo MPL 1.1, lo que impone condiciones adicionales sobre esos componentes.
- No dispone de control de prosodia, emoción ni velocidad más allá de lo aprendido durante el entrenamiento.
- No hay datos publicados sobre sesgos demográficos o acentuales dentro del portugués europeo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joserui/tiny-voca-pt-pt
- Modelo original tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Repositorio de código y LEIA-ME en portugués: https://github.com/joseruimemory/tiny-voca-pt-pt/blob/main/LEIA-ME.md
- Dataset de entrenamiento: https://huggingface.co/datasets/joserui/tiny-voca-pt-pt-data
- Muestras de audio: https://huggingface.co/joserui/tiny-voca-pt-pt/resolve/main/samples/F07-1-jardim.wav y https://huggingface.co/joserui/tiny-voca-pt-pt/resolve/main/samples/M02-1-jardim.wav
- Exportación ONNX: https://huggingface.co/joserui/tiny-voca-pt-pt/resolve/main/onnx/tiny-voca-pt-pt-2.1.onnx
