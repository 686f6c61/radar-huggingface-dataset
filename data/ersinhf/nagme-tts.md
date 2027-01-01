# ersinhf/nagme-tts

## Resumen

Nağme (modelo `ersinhf/nagme-tts`) es un modelo de síntesis de voz (text-to-speech) en turco, desarrollado por `ersinhf`, entrenado desde cero con 6,55 millones de parámetros y una única voz femenina sintética a 24 kHz. El modelo resuelve la conversión de texto turco a audio con un consumo de recursos mínimo: su peso es de 26 MB y está diseñado para ejecutarse en CPU sin necesidad de tarjeta gráfica, lo que lo hace adecuado para entornos con recursos limitados.

Su relevancia radica en ser un TTS muy compacto, entrenado desde cero y con licencia Apache-2.0, con un pipeline específico de normalización de texto turco (números, fechas, horas, dinero, teléfonos, unidades, abreviaturas, números romanos y direcciones web), lo que simplifica su integración en aplicaciones locales. El entrenamiento utilizó 11,86 horas de audio y 15.620 frases, generadas con VoxCPM2 a partir de una voz sintética y una lista de frases de Common Voice en turco.

No se dispone de información sobre arquitectura detallada ni longitud de contexto, más allá de que el autor indica que el código se escribió desde cero y que sobre el modelo principal se añadió una pequeña red de forma de onda (waveform network).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el autor indica modelo principal propio con una red de forma de onda añadida) |
| Parámetros totales | 6,55 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `nagme-v1.1.pt` (PyTorch) |

## Arquitectura y entrenamiento

El autor indica que la arquitectura se escribió desde cero y que, sobre el modelo principal, se añadió una pequeña red de forma de onda (waveform network). No se detalla el tipo exacto de modelo principal (transformer, SSM, etc.), ni el número de capas,-dimensionalidad o mecanismo de atención. El modelo genera audio a 24 kHz con una única voz femenina sintética.

El entrenamiento se realizó desde cero sobre 11,86 horas de audio correspondientes a 15.620 frases. Las voces se generaron con VoxCPM2 (Apache-2.0) a partir de una voz diseñada por descripción, no clonada de una persona real. Las frases proceden de la lista de frases turcas de Common Voice (CC0) y de plantillas propias para números, fechas y dinero. El audio se filtró mediante Whisper y dos modelos de letras turcas, descartando las muestras que no cumplían. No se menciona el uso de RLHF, DPO ni datos de tokens de entrenamiento.

## Capacidades

- Síntesis de voz en turco a 24 kHz con una única voz femenina sintética.
- Normalización de texto turco antes de la síntesis: números, fechas, horas, dinero, teléfonos, unidades, tasas, números romanos, abreviaturas frecuentes y direcciones de internet (por ejemplo, `14.30` se lee "on dört otuz").
- Ajuste de velocidad, tono y entonación mediante los parámetros `--hiz`, `--perde` y `--ezgi`.
- Ejecución en CPU sin GPU; el autor mide una velocidad de aproximadamente 6 veces el tiempo real en un único núcleo de procesador.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso, razonamiento profundo, visión ni audio de entrada.

## Casos de uso

- Lectura de textos en turco en aplicaciones de escritorio o servidores sin tarjeta gráfica: el modelo solo requiere CPU y 26 MB de pesos, por lo que puede integrarse en scripts de línea de comandos para convertir ficheros de texto en audio.
- Accesibilidad en interfaces locales: generación de avisos y mensajes de voz en turco dentro de aplicaciones con pocos recursos, aprovechando la decodificación en tiempo real en CPU.
- Lectura de cifras y formatos turcos: la normalización de números, fechas, horas, dinero, unidades y direcciones web permite leer de forma correcta contenidos con esas referencias sin preprocesar manualmente (por ejemplo, "Toplantı 14.30'da başlayacak. Bilet fiyatı 1.250 TL").
- Prototipos educativos de TTS en turco: al ser un modelo entrenado desde cero con licencia Apache-2.0, sirve como referencia para experimentar con entrenamiento de síntesis de voz y redes de forma de onda.
- Avisos y mensajes de Estado o recordatorios en turco: generación de locuciones cortas para alertas, pomodoro, recordatorios o notificaciones dentro de aplicaciones locales.
- Generación de audio sin conexión: el autor menciona que el texto no sale del dispositivo, por lo que es viable en entornos con requisitos de privacidad para mensajes cortos en turco.
- Participación en espacios de Hugging Face: el modelo se puede probar directamente en el Space `ersinhf/nagme-tts`, lo que facilita su evaluación rápida por parte de desarrolladores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para ejecutarse en CPU.
- GPU recomendadas: no disponible; el autor indica que no requiere tarjeta gráfica.
- Capacidad en GPU de consumo: no procede, ya que no necesita GPU.
- Opciones de despliegue: script Python propio (`kod/seslendir.py`) con el fichero `nagme-v1.1.pt`; no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores.
- Latencia y throughput estimados: aproximadamente 6 veces el tiempo real en un único núcleo de CPU (medición propia del autor); no se publican cifras de latencia por frase ni de throughput con GPU.
- Tamaño en disco: 26 MB de pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Ejecución en CPU | Disponibilidad |
|---|---|---|---|---|---|
| Nağme (`ersinhf/nagme-tts`) | 6,55 M | Turco | Apache-2.0 | Sí | Hugging Face, GitHub, Space |
| VoxCPM2 (usado para generar los datos de entrenamiento) | No disponible | No disponible | Apache-2.0 | No disponible | Hugging Face |
| Alternativas TTS en turco | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada más allá de VoxCPM2, que el autor cita como generador de las voces de entrenamiento y no como modelo directamente comparable en prestaciones.

## Limitaciones y advertencias

- Solo lee turco; los nombres extranjeros se leen tal como se escriben y comete errores o errores frecuentes.
- En palabras poco frecuentes se producen errores de mayúsculas/minúsculas (el autor cita "röportaj" como ejemplo).
- El audio es más plano y mecánico que las grabaciones de entrenamiento.
- Existe una única voz y no hay control de emoción.
- Riesgo de alucinación o mala pronunciación en texto no normalizado o poco frecuente; no se han publicado evaluaciones cuantitativas de calidad.
- La licencia es Apache-2.0, que permite uso comercial con atribución, pero el autor pide indicar que el audio es sintético y prohíbe su uso para suplantación, fraude o contenido engañoso.
- El repositorio aparece con 0 descargas y 0 "likes" en el momento de la consulta, y con un tamaño de repositorio de 0.0 GB pese a que el autor menciona un fichero de 26 MB; conviene verificar los archivos antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ersinhf/nagme-tts
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ersinhf/nagme-tts
- Código en GitHub: https://github.com/ersinhf/nagme-tts
- VoxCPM2 (generador de las voces de entrenamiento): https://huggingface.co/openbmb/VoxCPM2
- Common Voice (lista de frases turcas): https://commonvoice.mozilla.org
