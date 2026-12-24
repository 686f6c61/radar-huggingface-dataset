# DimQ1/redimnet2-b3-onnx

## Resumen

ReDimNet2 b3 ONNX es una conversión a ONNX de la red de verificación de hablante ReDimNet2 b3 desarrollada por Palabra.ai, publicada por el usuario DimQ1. El modelo recibe una forma de onda mono a 16 kHz de cualquier duración y devuelve un vector de embedding de hablante de 192 dimensiones, que sirve para reconocimiento y verificación de voz mediante similitud coseno. El preprocesado de características está integrado dentro del grafo, de modo que no hace falta código de extracción de features.

El archivo `model.onnx` ocupa 10.454.812 bytes e incorpora cuantización de las convoluciones 2D a 8 bits (int8), con el resto de pesos en media precisión. Está diseñado específicamente para procesadores: el propio autor indica que las convoluciones de 8 bits son más lentas en tarjeta gráfica que en CPU. La versión publicada del modelo tarda unos 72 ms en procesar 3 segundos de habla en un núcleo de un procesador de portátil, con un pico de memoria de 75 MB.

Es relevante ahora por su uso en aplicaciones offline de transcripción de voz, como VoiceType, donde los vectores de voz permanecen en el dispositivo del usuario y permiten reconocer quién habló sin enviar audio a ningún servidor. La licencia MIT y el formato ONNX de un único archivo facilitan su integración en aplicaciones de escritorio y móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 (red convolucional con reshape de dimensión agrupada en el tiempo); front end de extracción de características integrado en el grafo |
| Parametros totales | no disponible (tamaño del archivo ONNX: 10.454.812 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; acepta formas de onda de cualquier duración, con mínimo recomendado de 0,5 s y óptimo de 3 s o más |
| Tipos de cuantizacion | convoluciones 2D en int8; resto de pesos en media precisión (float16) |
| Idiomas soportados | no especificado formalmente; evaluado con Common Voice 17 en ruso e inglés |
| Licencia | MIT, Copyright (c) 2026 Palabra.ai |
| Formato de pesos | ONNX (`model.onnx`), SHA-256 `1b07e27163b29d35ac5b50e99d9b79d2b2700933cdbd0182b3dd1c22e6e13a07` |

## Arquitectura y entrenamiento

ReDimNet2 es una red neuronal convolucional para verificación de hablante basada en el artículo "ReDimNet2: Scaling Speaker Verification via Time-Pooled Dimension Reshaping" de Yakovlev y Okhotnikov (Interspeech 2026). La variante b3 produce vectores de 192 dimensiones a partir de audio mono a 16 kHz, con batch 1 por ejecución. El modelo no fue reentrenado para esta conversión: el proceso de optimización (script `optimize.py` en el repositorio nemotron-speech-csharp) reescribe la red para reducir el coste de cómputo, elimina frames repetidos entre etapas, fusiona las BatchNorm en convoluciones vecinas con constantes exactas para los bordes y descarta 37 de 2.448 unidades ocultas que nunca respondían.

Después se cuantizan a 8 bits las convoluciones de los bloques 2D. Para ello se lleva todos los canales de un tensor a un mismo rango (aprovechando que ReLU, las convoluciones depthwise y las sumas permiten un factor por canal), se eligen los rangos que minimizan el error cuadrático y se resta el error medio de cada bloque a su sesgo. El resto de pesos se almacena en media precisión. La calibración se hizo con 33 clips cortos de 33 personas. Tras el paso de reescritura, los vectores coinciden con el modelo PyTorch con un coseno de 0,9999 o más; el archivo final obtiene un coseno medio de 0,996.

## Capacidades

- Extracción de embeddings de hablante de 192 valores a partir de audio mono de 16 kHz.
- Reconocimiento de hablante contra una biblioteca de personas (identificación 1:N) y verificación de hablante (1:1) mediante similitud coseno.
- Acepta audio de cualquier duración con el front end de características incluido en el grafo ONNX.
- Robustez medida frente a ruido (10 dB), reverberación de sala, voces de fondo a 10 dB y audio telefónico.
- Procesamiento por lotes de tamaño 1; para varias grabaciones de una misma persona se recomienda la media de sus vectores unitarios.
- Inferencia offline en CPU sin dependencias de extracción de features.
- No dispone de capacidades generativas de texto, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Reconocimiento de locutor en aplicaciones de transcripción offline: VoiceType utiliza el modelo para identificar voces que el usuario ha decidido recordar, manteniendo los vectores en el dispositivo. Adecuado por su tamaño de 10 MB y su consumo de CPU.
- Control de acceso por huella vocal en dispositivos locales: comparar el embedding de una grabación de 3 s con el vector medio registrado de cada usuario y aplicar el umbral calibrado según el tamaño de la biblioteca.
- Diarización asistida en grabaciones: generar embeddings por ventanas de audio y agrupar por similitud coseno para separar participantes en reuniones o transcripciones.
- Verificación antifraude en call centers: comprobar si la voz de una llamada coincide con la registrada del cliente, usando el umbral coseno recomendado por el autor según el número de usuarios.
- Indexado y búsqueda de archivos de audio personales: crear una biblioteca de embeddings de personas conocidas y etiquetar automáticamente grabaciones sin conexión.
- Añadir identificación de hablante a asistentes de voz en el propio dispositivo: al ejecutarse en CPU con 75 MB de pico de memoria, encaja en portátiles y equipos sin GPU.
- Filtrado de datos de entrenamiento de habla: asignar un embedding a cada clip de un corpus para deduplicar hablantes o equilibrar el número de muestras por persona.

## Benchmarks y rendimiento

Reconocimiento de persona correcta sobre una biblioteca de 100 personas, con 3 s de habla y un clip corto por persona, umbral que deja pasar a aproximadamente el 1 % de locutores desconocidos. Todo medido sobre Common Voice 17, con hablantes no usados para calibrar los umbrales, y en la red antes de la cuantización. "Antes" corresponde al modelo combinado CAM++ y TitaNet-small.

| Tipo de habla | Ruso, antes | Ruso, b3 | Inglés, antes | Inglés, b3 |
|---|---|---|---|---|
| Limpio | 88,5 % | 90,3 % | 96,1 % | 97,1 % |
| Ruido, 10 dB | 73,4 % | 81,7 % | 89,1 % | 92,4 % |
| Eco de sala | 57,9 % | 78,2 % | 76,4 % | 90,8 % |
| Otras voces, 10 dB | 68,5 % | 82,8 % | 84,3 % | 93,8 % |
| Teléfono | 60,2 % | 66,8 % | 72,3 % | 80,1 % |

Con una única regla aplicada a todas las condiciones, b3 identifica correctamente el 89,6 % en ruso limpio y el 97,1 % en inglés limpio; en ruido, el 77,5 % y el 90,8 % respectivamente. La regla para una biblioteca de L personas y 3 s de habla es un umbral coseno de `0,482 + 0,080 * log10(max(L, 20))` en ruso y `0,447 + 0,066 * log10(max(L, 20))` en inglés.

Coste de la cuantización a 8 bits en tasa de error igual (240 hablantes rusos, 1.647 ventanas):

| Modelo | Limpio | Ruido, 10 dB | Teléfono | Eco + ruido | Otras voces |
|---|---|---|---|---|---|
| PyTorch | 1,94 % | 2,07 % | 2,30 % | 4,55 % | 2,32 % |
| Este archivo | 1,81 % | 1,72 % | 2,27 % | 4,81 % | 1,91 % |

Rendimiento: 3 s de habla en unos 72 ms en un núcleo de CPU de portátil, frente a 123 ms del ONNX en float publicado; pico de memoria de 75 MB frente a 102 MB.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. Pico de memoria de 75 MB y ~72 ms por cada 3 s de habla en un núcleo de portátil.
- El autor advierte que las convoluciones de 8 bits son más lentas en GPU que en CPU; el archivo está orientado a procesadores.
- Cabe sin problemas en cualquier equipo de consumo, incluidos portátiles y, potencialmente, dispositivos móviles, por tamaño (10 MB) y memoria.
- Despliegue mediante ONNX Runtime (la model card usa `CPUExecutionProvider`), con integración directa en C#, Python o C++.
- Sin datos de throughput en 3D o en GPUs; no disponible.
- Se recomienda batch 1 por ejecución; no está documentado el comportamiento con lotes mayores.

## Comparativa con modelos similares

| Modelo | Dimensión del embedding | Formato | Licencia | Notas |
|---|---|---|---|---|
| ReDimNet2 b3 ONNX (este) | 192 | ONNX int8/float16, 10 MB | MIT | Diseñado para CPU; licencia permisiva y archivo único |
| ReDimNet2+ ONNX (DimQ1) | no disponible | ONNX | no disponible | Más preciso según el autor; no disponible su tamaño ni licencia |
| Speaker-embedding hybrid ONNX (CAM++ y TitaNet-small, DimQ1) | no disponible | ONNX | no disponible | Sirve de referencia ("antes") en las tablas de reconocimiento |
| ReDimNet2 original (Palabra.ai) | no disponible | PyTorch | no disponible en la información proporcionada | Checkpoint upstream, 123 ms por 3 s en ONNX float |

No hay datos de benchmarks de otros modelos de verificación de hablante en la información disponible; la comparación se limita a los modelos citados en la model card.

## Limitaciones y advertencias

- Es una copia convertida y modificada, no una release oficial del proyecto upstream; consúltese `NOTICE.md`.
- El umbral coseno depende del idioma y del tamaño de la biblioteca; usar un umbral fijo sin calibrar aumenta falsos positivos o rechazos.
- Los umbrales publicados solo se han evaluado en ruso e inglés; no hay evidencia para otros idiomas.
- El rendimiento cae en condiciones difíciles: con la regla única, la precisión baja al 77,5 % en ruso con ruido y al 66,8 % en ruso telefónico con umbral por condición.
- Duración mínima recomendada de 0,5 s y óptima de 3 s o más; clips más cortos pueden degradar la calidad del embedding.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí de errores de identificación en entornos con locutores muy parecidos o audio degradado.
- No se han publicado análisis de sesgos por edad, género o acento en la información disponible.
- Evaluado a batch 1; no hay garantías de comportamiento con lotes mayores.
- Licencia MIT permite uso comercial, pero se pide citar a los autores del artículo original.

## Enlaces

- [Hugging Face: DimQ1/redimnet2-b3-onnx](https://huggingface.co/DimQ1/redimnet2-b3-onnx)
- [Repositorio upstream ReDimNet2 (PalabraAI)](https://github.com/PalabraAI/redimnet2)
- [Script de optimización y conversión](https://github.com/DimQ1/nemotron-speech-csharp/blob/master/tools/converters/ReDimNet2/optimize.py)
- [Aplicación VoiceType](https://github.com/DimQ1/nemotron-speech-csharp)
- [Modelo combinado CAM++ y TitaNet-small](https://huggingface.co/DimQ1/speaker-embedding-hybrid-onnx)
- [ReDimNet2+ ONNX](https://huggingface.co/DimQ1/redimnet2-plus-onnx)
- Artículo: Yakovlev y Okhotnikov, "ReDimNet2: Scaling Speaker Verification via Time-Pooled Dimension Reshaping", Interspeech 2026 (sin enlace disponible en la información proporcionada)
