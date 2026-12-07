# adoamesh/tiny-voca-swahili

## Resumen

tiny-voca Kiswahili (55k) es un modelo de síntesis de voz (text-to-speech) para suajili desarrollado por el usuario adoamesh, entrenado desde cero con la receta tiny-voca de Nazeem (@n4ze3m). Con solo 4,54 millones de parámetros y 21,4 MB en formato ONNX, está diseñado para ejecutarse íntegramente en CPU y sin conexión, incluso en teléfonos Android de gama baja. El modelo sintetiza frases completas en tiempo real (RTF 0,16-0,21) consumiendo apenas 71-75 MB de RAM en un Redmi 9A.

La relevancia del modelo reside en su extrema ligereza y su enfoque en un idioma con recursos limitados como el suajili. No se trata de un ajuste fino de un checkpoint en inglés, sino de un entrenamiento desde cero sobre el corpus `swa_tts` de google/WaxalNLP, lo que garantiza una fonética nativa. Su arquitectura es un vocoder source-filter con cabeza de duración y cuatro capas de encoder, que recibe fonemas (no grafemas) y produce audio mono a 24 kHz junto con las duraciones exactas por token.

El modelo está pensado para aplicaciones de lectura offline, como el lector de la constitución keniana que lo utiliza y que resalta cada palabra hablada a partir de las duraciones fonémicas generadas por el propio modelo. Su licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir igual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | tiny-voca: vocoder source-filter con cabeza de duración, 4 capas de encoder |
| Parámetros totales | 4,54 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por llamada; 3.000 frames (32 s) de audio |
| Tipos de cuantización | fp32 (ONNX principal); int8 (usado por el lector Android, mismas medianas de F0 con ±2 Hz) |
| Idiomas soportados | suajili (sw) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (21,4 MB fp32); checkpoint PyTorch (18 MB) |
| Frecuencia de muestreo | 24 kHz, hop 256 muestras (10,67 ms por frame) |
| Entrada | ids de fonemas de un inventario de 76 símbolos, una marca de acento por token |
| Voces | 7 ids de hablante (1-6, 8), todos del corpus WAXAL de suajili |
| Pasos de entrenamiento | 55.000 de 104.000 planificados |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura tiny-voca, un vocoder source-filter con una cabeza de duración y cuatro capas de encoder. La entrada no es texto sino fonemas: un transductor determinista de letra a fonema para suajili (`ch`→tʃ, `sh`→ʃ, `ny`→n j, `ng'`→ŋ, `th`/`dh`→θ/ð, acento en la penúltima sílaba) convierte el texto en ids de un inventario de 76 símbolos con marcas de acento. No hay modelo de grafemas ni atención involucrada. Los dígitos, fechas, importes y referencias legales deben expandirse a palabras antes de la fonemización; el modelo solo ve fonemas.

El entrenamiento se realizó sobre `swa_tts` de google/WaxalNLP (CC-BY-SA-4.0), remuestreado a 24 kHz. De las grabaciones, 2.497 enunciados (~13 h) de 7 hablantes pasaron alineamiento forzado con `facebook/wav2vec2-lv-60-espeak-cv-ft` (umbral del 55 %). Los splits separan el texto de las frases, no los archivos, porque WAXAL reutiliza frases prompt entre grabaciones. El entrenamiento se detuvo a los 55.000 pasos cuando las muestras de la etapa 8 resultaron claras al escuchar, en lugar de gastar las horas de GPU restantes en alcanzar el recuento planificado. Se usaron dos T4 en la capa gratuita de Kaggle.

La salida incluye `durations` por token, con la garantía exacta de que `sum(durations) * 256 == N`, lo que permite resaltar palabras a nivel de muestra en la misma pasada que genera el audio. El grafo emite un token `<bos>` inicial y un `<eos>` final alrededor de cada frase.

## Capacidades

- Síntesis de voz en suajili a 24 kHz con calidad inteligible en CPU.
- Control de velocidad mediante el parámetro `speed` (divisor de duración; 1,2 = 20 % más rápido).
- Control de tono mediante `pitch_shift` (desplazamiento en log-Hz) y `pitch_range` (multiplicador de dispersión prosódica).
- Selección entre 7 voces de hablantes nativos de WAXAL, con F0 mediana entre 114 Hz y 227 Hz según la voz.
- Generación de duraciones exactas por token para alineamiento y resaltado de palabras.
- Ejecución offline en Android de gama baja (probado en Redmi 9A, ARMv7, Android 11).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente TTS.
- No puede imitar voces arbitrarias: no hay encoder de hablante y las 7 voces son fijas.

## Casos de uso

- Lector offline de documentos legales: el modelo sintetiza artículos de la constitución keniana y, gracias a las duraciones exactas por token, permite resaltar la palabra que se está pronunciando en pantalla. Es adecuado por su bajo consumo de RAM y su funcionamiento sin conexión.
- Aplicaciones de accesibilidad en Android de gama baja: integración en lectores de pantalla para personas con discapacidad visual en dispositivos con 1-2 GB de RAM, donde modelos TTS más grandes no caben.
- Asistentes de voz locales para suajili: síntesis de respuestas en asistentes sin conexión en zonas con conectividad limitada, con RTF inferior a 0,25 en CPU.
- Aprendizaje de idiomas: generación de pronunciaciones de frases en suajili con velocidad ajustable (por ejemplo, `speed` 0,8 para práctica lenta) y siete voces para variar la exposición.
- Lectura de noticias o contenidos web: conversión de texto a voz en aplicaciones de lectura que necesitan una voz nativa de suajili sin depender de servicios en la nube.
- Sistemas de anuncios o información pública: síntesis de avisos con fechas e importes (previa verbalización de dígitos y moneda) para megafonía o aplicaciones móviles de servicios públicos.
- Prototipado de pipelines TTS multilingües: uso como componente de suajili en un sistema mayor, con exportación ONNX ligera que facilita el despliegue en dispositivos edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de rendimiento en dispositivo (RTF 0,16-0,21 en Redmi 9A, 71-75 MB de RAM) y mediciones de F0 por voz, pero no comparaciones con otros modelos TTS en conjuntos de evaluación estándar.

| Voz | Hablante WAXAL | F0 mediana | Rango por frase | Desviación típica |
|---|---|---|---|---|
| 0 | 1 | 196 Hz | 184-207 Hz | 6,4 |
| 1 | 2 | 218 Hz | 196-229 Hz | 12,0 |
| 2 | 3 | 189 Hz | 170-202 Hz | 10,3 |
| 3 | 4 | 114 Hz | 105-137 Hz | 8,7 |
| 4 | 5 | 189 Hz | 179-201 Hz | 6,4 |
| 5 | 6 | 227 Hz | 216-236 Hz | 5,3 |
| 6 | 8 | 157 Hz | 139-171 Hz | 9,2 |

## Requisitos de hardware

- VRAM: no requiere GPU; funciona en CPU con 71-75 MB de RAM en el dispositivo de prueba.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó en 2× T4 (Kaggle).
- Cabe en cualquier GPU consumer e incluso en teléfonos Android de gama baja (ARMv7).
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider`; el grafo ONNX es portable a Android mediante las APIs de ONNX Runtime Mobile.
- Latencia: RTF 0,16-0,21 en Redmi 9A (ARMv7, Android 11), es decir, una frase de 3 segundos se sintetiza en aproximadamente 0,5-0,6 segundos.
- Throughput: no disponible de forma agregada; depende del dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/duración | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca Kiswahili (55k) | 4,54 M | 512 tokens / 32 s | suajili | CC-BY-SA-4.0 | ONNX en Hugging Face |
| Piper (voces suajili) | variable, típicamente 5-20 M | variable | múltiples, incluido suajili en algunas voces | MIT/GPL según voz | ONNX, ampliamente desplegado |
| Coqui TTS (modelos multilingües) | 20-100 M+ | variable | múltiples | MPL-2.0 / CC-BY según modelo | PyTorch, requiere más recursos |
| VITS (entrenado en suajili) | 20-80 M | variable | suajili si se entrena | según checkpoint | depende del autor |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer diferencias de calidad objetivas frente a estas alternativas.

## Limitaciones y advertencias

- El modelo solo acepta fonemas: cualquier texto arbitrario requiere un front end de suajili y un verbalizador para dígitos, fechas, importes y referencias legales antes de la fonemización.
- Límite de 512 tokens por llamada y 3.000 frames (32 s) de audio por síntesis.
- La prosodia varía entre frases para un mismo id de voz (dispersión de 20-33 Hz en F0), y a 55.000 pasos esto no se puede normalizar desde la llamada; si una voz suena irregular en una lectura larga, conviene probar otro id.
- No puede imitar hablantes arbitrarios: las siete voces son fijas y corresponden a hablantes de WAXAL.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de artefactos acústicos en fonemas mal transducidos o en entradas fuera del inventario de 76 símbolos.
- Licencia CC-BY-SA-4.0: el uso comercial está permitido con atribución y compartir igual; las obras derivadas deben distribuirse bajo la misma licencia.
- El entrenamiento se detuvo antes de lo planificado (55.000 de 104.000 pasos), por lo que la calidad puede ser inferior a la de un modelo completamente entrenado.
- Solo soporta suajili; no hay capacidades multilingües.
- El corpus de entrenamiento son 2.497 enunciados de 7 hablantes, lo que limita la diversidad de estilos y acentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adoamesh/tiny-voca-swahili
- Receta tiny-voca (GitHub): https://github.com/n4ze3m/tiny-voca
- Dataset google/WaxalNLP: https://huggingface.co/datasets/google/WaxalNLP
- Modelo de alineamiento forzado: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
