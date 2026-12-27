# abishek-aiml/ada-tts-tamil-english

## Resumen

ADA-TTS v0.1 es un sistema de síntesis de voz (text-to-speech) de un solo hablante para tamiz y para inglés, publicado por el usuario abishek-aiml en Hugging Face. Su rasgo más diferencial es el objetivo de despliegue: dos redes VITS independientes, una por idioma, empaquetadas como ficheros ONNX de 114 MB cada una, que funcionan en CPU sin GPU ni PyTorch y generan audio a aproximadamente 6 veces la velocidad de tiempo real sobre 4 hilos de CPU. El empleo de VITS y de una salida de 22,05 kHz sitúa el modelo en la familia de TTS ligero orientado a entornos con recursos limitados.

El modelo resuelve un problema concreto: disponer de voces locales de calidad aceptable para tamiz e inglés en portátiles o servidores sin acelerador, con un consumo de disco de unos 0,2 GB por repositorio. La voz tamil se entrenó con grabaciones reales femeninas del corpus Rasa de AI4Bharat, mientras que la voz inglesa se distinguió por aprender de habla sintética generada por Kokoro-82M (voz af_sarah). La licencia de los pesos es CC BY 4.0, con código MIT.

Conviene señalarlo desde el principio: el repositorio no registra descargas ni "likes" en el momento de redactar esta ficha, la versión es v0.1 y el propio autor declara que el cambio de código entre tamiz e inglés dentro de una misma frase es un punto débil. Aun así, la combinación de licencia permisiva, despliegue íntegro en CPU y evaluación reproducible con datos públicos lo hace relevante para quien necesite TTS tamil-inglés autoalojado y auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (red de síntesis extremo a extremo de un solo hablante), una red independiente por idioma; entrada de caracteres y salida de audio a 22,05 kHz |
| Parametros totales | No disponible (el autor solo informa del tamaño de fichero: 114 MB por voz en ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a voz, no de lenguaje generativo) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en formato ONNX y no se documenta cuantización adicional |
| Idiomas soportados | Tamiz (ta) e inglés (en); palabras inglesas dentro de una frase tamil se pronuncian con la voz tamil |
| Licencia | CC BY 4.0 para los pesos (código MIT) |
| Formato de pesos | ONNX, con librería `ada-speech` para inferencia |
| Frecuencia de muestreo | 22,05 kHz |
| Voces | Una voz femenina por idioma (dos en total), estilo de habla uniforme |
| Tasa de inferencia | Aproximadamente 6 veces tiempo real sobre 4 hilos de CPU |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

Cada idioma usa una red VITS de un solo hablante entrenada directamente sobre caracteres en lugar de fonemas, con señales de audio a 22,05 kHz. No hay un modelo compartido entre tamiz e inglés: son dos redes entrenadas por separado, y la selección de voz se decide automáticamente a partir del sistema de escritura del texto de entrada. Los números, importes de rupias, horas y números de teléfono se normalizan a palabras antes de la síntesis. El punto de partida de la voz inglesa procede de la voz abierta LJSpeech de VITS de Coqui, lo que explica el linaje arquitectónico.

En cuanto a los datos, la voz tamil se entrenó con la hablante femenina del corpus Rasa Tamil en dos rondas: una primera con 9.246 clips verificados (15,4 horas) y una segunda con los 6.299 de esos clips que no corresponden a conversación informal. La lista de clips está publicada en el dataset `abishek-aiml/ada-tts-train`. La voz inglesa se entrenó con 26,7 horas de habla generada por Kokoro-82M (voz af_sarah), es decir, habla sintética y no humana, leyendo las frases de LJSpeech y 9.000 frases cotidianas de Taskmaster. Los checkpoints se eligieron sobre conjuntos de desarrollo separados y el conjunto de test se evaluó una sola vez al final. No se documenta uso de RLHF ni de DPO, algo esperable en un modelo de esta familia.

## Capacidades

- Generación de voz en tamiz e inglés a partir de texto plano, con dos voces femeninas, una por idioma.
- Selección automática de voz según el sistema de escritura detectado en la entrada; el inglés incrustado en una frase tamil se lee con la voz tamil.
- Normalización de números, importes en rupias, horas y números de teléfono a palabras habladas.
- Inferencia en CPU sin GPU ni PyTorch, con ONNX como único formato de pesos.
- Salida de fichero WAV (`save`) y de audio en memoria junto con su frecuencia de muestreo (`speak`) mediante la API `ada.tts.Speaker`.
- No se documenta soporte de control emocional, cambio de velocidad o tono, clonación de voz, streaming, tool calling ni capacidades multimodales distintas del texto a voz.

## Casos de uso

- Locución de avisos en aplicaciones para usuarios de Tamil Nadu o Sri Lanka: el modelo lee anuncios cortos de forma local, con una latencia muy inferior al tiempo real sobre CPU, y puede integrarse en un servicio web sin depender de API externas de TTS.
- Accesibilidad y lectura en voz alta en aplicaciones de escritorio: al pesar 114 MB por voz y no requerir GPU, encaja en instaladores ligeros o en plugins de lectura que se ejecutan en el portátil del usuario final.
- Atención al cliente telefónica o por IVR en entornos con presupuesto de cómputo reducido: el modelo puede generar mensajes de bienvenida y respuesta en tamiz e inglés desde un único servidor sin tarjeta gráfica, aunque la falta de variedad emocional limita la naturalidad.
- Generación de audiolibros y contenidos educativos en tamiz partiendo de material escrito: la voz tamil se entrenó con grabaciones humanas del corpus Rasa, lo que le da una prosodia más creíble que la voz inglesa para lecturas largas.
- Doblaje de prototipos o vídeos internos en inglés: la voz inglesa, aunque derivada de habla sintética, permite prototipar guiones y revisiones con coste cero de licencias y sin salida a servicios en la nube.
- Pruebas e investigación en TTS de bajos recursos: el repositorio incluye un conjunto de evaluación público (`ada-tts-bench`) y un protocolo reproducible con dos reconocedores automáticos, útil como referencia en experimentos de destilación o de reducción de modelos.
- Normalización de texto previa a lectura en contextos financieros locales: las reglas de lectura de importes en rupias y horas simplifican la generación de avisos de cobro o recordatorios en tamiz.

## Benchmarks y rendimiento

El autor publica una evaluación de inteligibilidad basada en reconocedores automáticos: cada voz lee un conjunto de frases y dos reconocedores transcriben lo escuchado; se cuentan los errores frente al texto original. En cada celda, el primer número corresponde al reconocedor del autor y el segundo a un reconocedor externo (IndicConformer para tamiz, wav2vec2 para inglés). Menor es más claro.

Tamiz, errores por carácter (%):

| Voz | Tamaño | Frases Rasa reservadas | Frases FLORES |
|---|---|---|---|
| ADA-TTS v0.1 | 114 MB | 5,8 / 2,9 | 9,4 / 8,2 |
| Kuyil 5M | 16 MB | 3,5 / 2,8 | 8,6 / 7,7 |
| Kuyil 20M | 87 MB | 3,3 / 2,4 | 8,4 / 7,7 |
| Piper Rasa, masculina | 63 MB | 6,1 / 3,2 | 10,0 / 8,4 |
| Piper Rasa, femenina | 63 MB | 7,6 / 3,4 | 9,7 / 8,3 |
| Grabaciones reales | — | 5,8 / 2,7 | no disponible |

Inglés, errores por palabra (%):

| Voz | Tamaño | Frases LJSpeech reservadas | Frases FLORES |
|---|---|---|---|
| ADA-TTS v0.1 | 114 MB | 4,8 / 3,2 | 8,6 / 13,5 |
| Kokoro 82M (su profesor) | 327 MB | 4,4 / 2,6 | 6,5 / 11,6 |
| Kitten TTS mini 0.8 | 78 MB | 4,5 / 2,9 | 6,5 / 11,1 |
| Supertonic 3 | 398 MB | 4,5 / 3,0 | 6,3 / 11,0 |
| Pocket TTS | 219 MB | 4,7 / 3,0 | 6,8 / 11,3 |
| Piper, lessac | 63 MB | 5,8 / 3,6 | 8,4 / 13,8 |

Según los contrastes por intervalos de confianza al 95 % que documenta el autor: en tamiz, ADA-TTS es más claro que Piper femenina en 2 de 4 comprobaciones y sin diferencia clara en el resto; frente a Piper masculina, en 1 de 4; sin diferencia clara frente a grabaciones reales en 2 de 2; Kuyil 5M es más claro en 3 de 4 y Kuyil 20M en 4 de 4. En inglés, ADA-TTS es más claro que Piper en 2 de 4; Kitten, Supertonic y Pocket TTS son más claros en 2 de 4; Kokoro es más claro en 4 de 4. La comparación de Piper y la voz tamil no es completamente independiente, porque ambos aprendieron del mismo corpus Rasa que las frases de test; por eso la columna FLORES es la más justa. Las métricas no valoran naturalidad percibida. Todos los datos y puntuaciones están en `ada-tts-bench`.

## Requisitos de hardware

- Inferencia en CPU sin GPU: es el escenario principal y el único documentado por el autor.
- Tamaño de cada voz: 114 MB en ONNX; el repositorio completo ocupa 0,2 GB, por lo que encaja en cualquier portátil, servidor pequeño o dispositivo embebido con almacenamiento modesto.
- No requiere PyTorch ni CUDA; la dependencia es el paquete `ada-speech` con su extra de TTS.
- Rendimiento declarado: aproximadamente 6 veces tiempo real con 4 hilos de CPU; la latencia absoluta y el throughput en otros recuentos de hilos no están disponibles.
- GPU recomendadas: no aplicable ni documentado; el modelo no se distribuye ni se evalúa para GPU.
- Encaja en cualquier GPU de consumo, e incluso sin ella, al no necesitar aceleración.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Despliegue | Inteligibilidad tamil (FLORES, menor mejor) | Inteligibilidad inglesa (FLORES, menor mejor) |
|---|---|---|---|---|---|---|
| ADA-TTS v0.1 | 114 MB/voz | ta, en | CC BY 4.0 (pesos), MIT (código) | ONNX en CPU | 9,4 / 8,2 | 8,6 / 13,5 |
| Kuyil 5M | 16 MB | ta | no disponible | no disponible | 8,6 / 7,7 | no aplica |
| Kuyil 20M | 87 MB | ta | no disponible | no disponible | 8,4 / 7,7 | no aplica |
| Piper Rasa | 63 MB | ta | no disponible | CPU (Piper) | 9,7–10,0 / 8,3–8,4 | no aplica |
| Piper lessac | 63 MB | en | no disponible | CPU (Piper) | no aplica | 8,4 / 13,8 |
| Kokoro 82M | 327 MB | en | no disponible | no disponible | no aplica | 6,5 / 11,6 |

La ventaja de ADA-TTS frente a los Piper es el tamaño y la licencia explícita; frente a Kuyil, pierde en inteligibilidad tamil pero cubre también inglés con un único repositorio. Para inglés puro, la propia voz tamil-inglesa es superada por ADA Tiny Voice del mismo autor (21 MB), que no se distingue en tamaño pero sí en el resultado sobre FLORES.

## Limitaciones y advertencias

- El cambio de código tamil-inglés es un punto débil reconocido: en 57 de 100 frases cotidianas breves se reconoció cada palabra inglesa comprobada, frente a 75 de Kuyil 5M; palabras cortas como "charge", "late" o "file" se difuminan.
- Una sola voz por idioma y un estilo de habla uniforme, sin emociones ni prosodia variable.
- Números largos, nombres poco frecuentes y abreviaturas inusuales pueden leerse mal.
- La voz inglesa se entrenó con habla sintética generada por Kokoro-82M, no con grabaciones humanas; la voz tamil procede de una única hablante del corpus Rasa, con el sesgo de estilo de esa fuente.
- Riesgo de alucinación en síntesis de voz: el modelo puede pronunciar o normalizar mal el texto de entrada; no existe control de fidelidad más allá de revisar el audio generado.
- Licencia CC BY 4.0: permite uso comercial con atribución explícita a AI4Bharat (Rasa) y al autor; el código es MIT. Conviene documentar la atribución en productos derivados.
- El autor advierte de no usar el modelo para simular la voz de una persona real.
- El repositorio no registra descargas ni "likes" y la versión es 0.1, por lo que el soporte y la evolución del proyecto no están garantizados.
- La evaluación mide inteligibilidad con reconocedores automáticos, no naturalidad percibida; no hay datos de MOS.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abishek-aiml/ada-tts-tamil-english
- Perfil del autor: https://huggingface.co/abishek-aiml
- Paquete PyPI `ada-speech`: https://pypi.org/project/ada-speech/
- Dataset de entrenamiento: https://huggingface.co/datasets/abishek-aiml/ada-tts-train
- Dataset de evaluación: https://huggingface.co/datasets/abishek-aiml/ada-tts-bench
- Dataset Rasa de AI4Bharat: https://huggingface.co/datasets/ai4bharat/Rasa
- Voz inglesa alternativa del mismo autor: https://huggingface.co/abishek-aiml/ada-tiny-voice
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
