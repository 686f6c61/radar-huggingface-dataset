# espetro/gato-tts-nl

## Resumen
gato-tts-nl es un checkpoint temprano de síntesis de voz (text-to-speech) en neerlandés desarrollado por el usuario espetro, obtenido mediante ajuste fino del modelo alemán KittenML/kitten-tts-2-pico sobre 21,8 horas de voz en neerlandés de Common Voice 17.0. Su interés principal es el tamaño: ocupa 5,1 MB en formato ONNX, funciona en CPU y genera audio a 24 kHz, lo que lo hace apto para despliegue en dispositivo (on-device) en entornos con muy pocos recursos.

No es un producto acabado, sino una referencia sobre la que iterar según el propio autor. Ofrece dos voces (`female` y `male`), no realiza conversión grafema-fonema con un modelo aprendido sino con reglas escritas a mano sin dependencias, y presenta una tasa de error de palabras (WER) de 11,9% en la voz femenina y 16,2% en la masculina, frente al 4,4% de las grabaciones humanas de referencia.

Su relevancia actual radica en la combinación de licencia permisiva (Apache-2.0), peso mínimo y ejecución en CPU, útil para prototipos de TTS en neerlandés en dispositivos embebidos, aunque la calidad queda por debajo de alternativas como Piper `nl_NL-pim-medium` (63 MB, WER 3,8%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (base Kitten TTS 2 Pico, ajustada); detalles internos no disponibles |
| Parametros totales | No disponible (peso del repositorio 5,1 MB; el README indica almacenamiento en 8 bits con el resto empaquetado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS; no disponible longitud máxima de texto de entrada) |
| Tipos de cuantizacion | Pesos almacenados en 8 bits con el resto empaquetado en formato reducido; no se detallan esquemas estándar (Q4, Q8, etc.) |
| Idiomas soportados | Neerlandés (`nl`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento
El modelo parte de KittenML/kitten-tts-2-pico (un TTS alemán) y se ajusta durante 5.000 pasos sobre 21,8 horas de audio en neerlandés procedente de Common Voice 17.0 (27 hablantes, licencia CC0), mezclado con voz sintética en español generada por el modelo base. El autor no documenta la arquitectura interna de la red más allá de su naturaleza de TTS; el repositorio contiene `model.onnx` y un directorio `g2p/` con reglas escritas a mano para la conversión de texto a fonemas y los fonemas a índices numéricos que consume el modelo.

Durante el ajuste se detectó que la parte encargada de generar el sonido se había degradado, por lo que se mezcló el checkpoint ajustado con el original en proporción 60% Kitten / 40% propio. La prosodia (ritmo y melodía) resulta del promedio de las voces voluntarias neerlandesas; el timbre de cada voz procede del promedio de dos voces alemanas del modelo base. La voz `male` está claramente peor valorada que la `female`, pese a que la mayoría del audio de entrenamiento es masculino.

## Capacidades
- Síntesis de voz a partir de texto en neerlandés, con salida a 24 kHz.
- Dos voces seleccionables: `female` y `male`.
- Ejecución en CPU con `onnxruntime` y `numpy`, sin dependencias adicionales para la conversión grafema-fonema.
- Conversión de texto a fonemas mediante reglas escritas a mano (no aprende la G2P).
- No soporta tool calling ni function calling: es un modelo TTS, no un LLM.
- No dispone de capacidades de agentes ni razonamiento multi-paso.
- No dispone de vision ni audio de entrada; solo entrada de texto y salida de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso
- Prototipado de TTS en neerlandés en dispositivo: el modelo ocupa 5,1 MB y corre en CPU con ONNX Runtime, por lo que permite integrar voz en aplicaciones móviles, Raspberry Pi o dispositivos embebidos con restricciones de memoria.
- Avisos y mensajes predefinidos de baja complejidad: al generar audio a 24 kHz y ejecutarse en CPU, es apto para anuncios breves en comercio o transporte, siempre que los números se escriban como palabras.
- Lectura de contenido para accesibilidad en neerlandés: puede narrar frases cortas de interfaz o artículos breves en aplicaciones con recursos limitados, aceptando el WER de 11,9% en la voz femenina.
- Base de referencia para investigación en ajuste fino de TTS: sus 5.000 pasos sobre Common Voice 17.0 documentados sirven como línea base reproducible para comparar técnicas de adaptación multilingüe.
- Evaluación de impacto de mezcla de datos sintéticos: haber mezclado español sintético del modelo base con neerlandés real ofrece un caso de estudio sobre cómo afecta esa mezcla a la prosodia y a la fidelidad del audio.
- Generación de muestras de datos sintéticos en neerlandés para entrenar modelos de reconocimiento de voz, dado que el audio resultante es utilizable en escenarios de aumento de datos aunque no cumpla calidad de producción.
- Pruebas de conversión grafema-fonema: el módulo `g2p/` basado en reglas puede aprovecharse de forma aislada para validar la fonemización de neerlandés en otros sistemas.

## Benchmarks y rendimiento
El autor publica una evaluación por tasa de error de palabras (WER) sobre 100 frases en neerlandés de Common Voice (hablantes no usados en entrenamiento), transcritas con Whisper large-v3-turbo. Los resultados son:

| Modelo | WER |
|---|---|
| Grabaciones humanas | 4,4% |
| gato-tts-nl (`female`) | 11,9% |
| gato-tts-nl (`male`) | 16,2% |
| Piper `nl_NL-pim-medium` (63 MB, referencia) | 3,8% |

El autor advierte que esta métrica mide inteligibilidad, no naturalidad, y que ningún oyente ha valorado aún las voces.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y el repositorio pesa 5,1 MB en ONNX.
- GPU recomendadas: no disponible; el autor designa CPU como destino principal.
- Cabe en GPU de consumo: sí, en cualquier GPU actual, aunque no es el caso de uso planteado.
- Opciones de despliegue: `onnxruntime` junto con `numpy`, invocando `model.onnx` y el módulo `g2p/` (se muestra un ejemplo con `uv run --python 3.13 --with onnxruntime --with numpy`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no se orientan a TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tamano | WER (mismo test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gato-tts-nl (`female`) | Neerlandés | 5,1 MB (ONNX, 8 bits) | 11,9% | Apache-2.0 | HF, texto a fonemas con reglas propias |
| gato-tts-nl (`male`) | Neerlandés | 5,1 MB (ONNX, 8 bits) | 16,2% | Apache-2.0 | HF, texto a fonemas con reglas propias |
| Piper `nl_NL-pim-medium` | Neerlandés | 63 MB | 3,8% | No disponible en la información proporcionada | Referencia del autor |
| KittenML/kitten-tts-2-pico | Alemán | No disponible | No disponible | No disponible en la información proporcionada | Modelo base |

La alternativa más directa en neerlandés es Piper `nl_NL-pim-medium`, con el que el autor compara directamente: el Piper obtiene 3,8% de WER frente al 11,9% del `female`, a cambio de ocupar 63 MB. El modelo base `kitten-tts-2-pico` sirve como referencia para la parte de timbre y prosodia heredadas.

## Limitaciones y advertencias
- Los dígitos se omiten: hay que escribir los números como palabras para obtener una lectura correcta.
- Los nombres propios y palabras extranjeras se suelen pronunciar según las reglas del neerlandés.
- La voz `male` es claramente peor: más errores de palabras y timbre más áspero y robótico que la `female`, pese a que la mayoría del audio de entrenamiento es masculino.
- Las grabaciones de entrenamiento provienen de micrófonos de voluntarios, por lo que parte del ruido de sala puede filtrarse en el audio generado.
- El autor no documenta qué datos usó el modelo base, por lo que no puede avalarse esa porción.
- Riesgo de artefactos de pronunciación y de inteligibilidad en texto fuera del dominio de Common Voice.
- Las lecturas de prosodia provienen de promedios de hablantes, corresponde a una voz sintética sin control de estilo, emoción ni velocidad.
- Aunque la licencia es Apache-2.0, el repositorio remite a `NOTICE` para las fuentes; conviene revisar ese archivo antes de un despliegue comercial.
- No hay valoración subjetiva de oyentes; la métrica disponible es solo de inteligibilidad.
- Es un checkpoint temprano declarado como punto de partida, no un producto listo para producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/espetro/gato-tts-nl
- Modelo base: KittenML/kitten-tts-2-pico (referenciado en la model card)
- Dataset de entrenamiento: fsicoli/common_voice_17_0 (Common Voice 17.0)
- Muestras de audio: https://huggingface.co/espetro/gato-tts-nl/resolve/main/samples/female-1.wav (y equivalentes `male-1.wav`, `female-2.wav`, `male-2.wav`, `female-3.wav`, `male-3.wav`)
- Repositorio y script de inferencia (`tts.py`, módulo `g2p/`): incluidos en el repositorio Hugging Face del modelo
- No se han encontrado paper ni blog técnicos adicionales en la información proporcionada.
