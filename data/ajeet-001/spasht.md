# Ajeet-001/Spasht

## Resumen

Spasht (स्पष्ट, "claro" en hindi) es un sistema de síntesis de voz (text-to-speech) de dominio público desarrollado por el usuario independiente Ajeet-001, diseñado específicamente para lectores de pantalla en hindi y hinglish que funcionan de forma totalmente offline. El modelo resuelve un problema concreto de accesibilidad: las voces TTS neuronales de alta calidad suelen requerir conexión a la nube o GPUs, lo que las hace inviables para lectores de pantalla como NVDA en equipos modestos. Spasht ofrece una alternativa de 6,12 millones de parámetros y 23,90 MiB en FP32 ONNX que se ejecuta en CPU.

La arquitectura combina un transformer compacto no autorregresivo de fonemas a tramas con una cabeza DSP de fuente-filtro cepstral de solo 25.862 parámetros, evitando el coste computacional de un vocoder neuronal pesado. El resultado es una síntesis a 24 kHz mono con tramas de 10,0 ms que corre entre 27 y 37 veces más rápido que el tiempo real en un único hilo de CPU. Está empaquetado como complemento para NVDA 2026.1+ en Windows de 64 bits y como pipeline ONNX Runtime Web para navegadores offline.

El modelo es relevante por su enfoque en eficiencia extrema y accesibilidad: una voz neutral femenina de estudio en hindi, con modos de pronunciación dedicados para caracteres sueltos y para enunciados completos, cancelación inmediata y streaming por frases. Se distribuye con licencia CC-BY-4.0 para los pesos y Apache 2.0 para el código, con atribución obligatoria al dataset AI4Bharat Rasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer no autorregresivo de fonemas a tramas + cabeza DSP de fuente-filtro cepstral (estilo FastSpeech2 + DDSP) |
| Parametros totales | 6,12 M (modelo principal) + 25.862 (cabeza DSP) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (síntesis por frases/oraciones, sin ventana de contexto definida) |
| Tipos de cuantizacion | FP32 (ONNX opset 14); no se documentan otras precisiones |
| Idiomas soportados | Hindi (hi), inglés (en), hinglish |
| Licencia | CC-BY-4.0 (pesos y dataset derivado); Apache 2.0 (código) |
| Formato de pesos | ONNX (`hindi_tts.onnx`, 23,901 MiB, 45 operaciones estándar); checkpoint PyTorch `ema_step050000.pt` |

## Arquitectura y entrenamiento

Spasht emplea un transformer no autorregresivo que mapea fonemas a tramas acústicas, seguido de una cabeza DSP de fuente-filtro cepstral de 25.862 parámetros que sustituye al vocoder neuronal convencional. La señal se genera a 24 kHz mono con un salto de trama de 10,0 ms. El checkpoint promocionado es `ema_step050000.pt`, correspondiente al paso 50.000 de pesos EMA dentro de una fase de pulido GAN que abarca de 30k a 60k pasos. El modelo se entrenó sobre el dataset AI4Bharat Rasa y se evaluó con la métrica CER (character error rate).

La innovación principal es la eliminación del vocoder neuronal pesado en favor de una cabeza DSP paramétrica muy ligera, lo que reduce el tamaño del artefacto a 23,90 MiB y permite inferencia en CPU a velocidad muy superior al tiempo real. El modelo se implementó desde cero (clean-room) y se exportó a ONNX con 45 operaciones estándar, lo que facilita su despliegue en entornos Windows y en navegadores mediante ONNX Runtime Web. No se documentan detalles sobre volumen de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Síntesis de voz en hindi, inglés y hinglish con una única voz femenina neutral de estudio (`hi_IN`).
- Generación de audio a 24 kHz mono con tramas de 10,0 ms.
- Modos de pronunciación diferenciados: modo "char" para caracteres sueltos y modo "utterance" para enunciados completos.
- Streaming por frases u oraciones con cancelación inmediata de la síntesis.
- Manejo de números, monedas (₹), OTP y términos bancarios en contexto hinglish.
- Ejecución totalmente offline, sin llamadas a la nube.
- Integración como complemento para NVDA 2026.1+ en Windows de 64 bits.
- Funcionamiento en navegadores offline mediante ONNX Runtime Web.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Lectores de pantalla para personas con discapacidad visual: Spasht se integra como complemento de NVDA 2026.1+ y lee en voz alta el contenido de la pantalla en hindi, inglés y hinglish sin conexión, aprovechando su velocidad de 27 a 37 veces el tiempo real en un solo hilo de CPU para una respuesta fluida.
- Navegación web accesible offline: mediante ONNX Runtime Web, el modelo puede sintetizar texto en navegadores sin conexión, útil en entornos con conectividad limitada o por privacidad.
- Lectura de notificaciones y mensajes del sistema: el modelo maneja números, horas y alertas de calendario, como se muestra en sus demos de "Messages & Calendar" y "Workspace alerts".
- Accesibilidad en banca y servicios financieros: la demo de hinglish con OTP, importes en rupias y transferencias UPI demuestra su utilidad para leer confirmaciones bancarias y códigos de un solo uso en voz alta.
- Anuncios de transporte público: la demo de anuncio de tren con número de convoy, hora y andén sugiere su uso en sistemas de megafonía o aplicaciones de información al viajero en hindi.
- Lectura de contenido educativo y narrativo: las demos de prosa y narrativa muestran su adecuación para leer libros, artículos y materiales formativos en hindi con entonación natural.
- Aplicaciones de escritorio ligeras en Windows: al ser un artefacto ONNX de 23,90 MiB, puede incrustarse en utilidades de accesibilidad o lectores de documentos sin requerir GPU ni dependencias de nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad de inferencia | 27×–37× más rápido que tiempo real en un solo hilo de CPU |
| Tamano del artefacto ONNX | 23,901 MiB (FP32) |
| Frecuencia de muestreo | 24 kHz mono |
| Salto de trama | 10,0 ms |
| Metrica declarada | CER (character error rate); no se publican valores numéricos |

No se han publicado resultados numéricos de benchmarks (CER, MOS u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU y no requiere GPU.
- GPU recomendadas: no necesarias; el modelo corre en CPU.
- Cabe en GPU consumer: sí, pero es innecesario; su diseño prioriza CPU.
- Opciones de despliegue: ONNX Runtime (Windows x64), ONNX Runtime Web (navegadores), complemento NVDA 2026.1+, checkpoint PyTorch `ema_step050000.pt`.
- Latencia y throughput: 27×–37× más rápido que tiempo real en un único hilo de CPU; streaming por frases con cancelación inmediata.
- Tamaño en disco: 23,90 MiB (ONNX) y 48,72 MiB (complemento NVDA autocontenido para Windows x64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spasht | 6,12 M (+25.862 DSP) | no disponible | hi, en, hinglish | CC-BY-4.0 (pesos), Apache 2.0 (código) | Hugging Face, GitHub, complemento NVDA |
| Piper TTS | no disponible | no disponible | múltiples | no disponible | open source, orientado a CPU |
| Coqui TTS (VITS) | variable | no disponible | múltiples | no disponible | open source |
| eSpeak NG | no disponible | no disponible | múltiples | no disponible | open source, síntesis por formantes |

No se dispone de datos comparativos de rendimiento (CER, MOS) entre Spasht y estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Una sola voz: únicamente una voz femenina neutral de estudio en hindi (`hi_IN`); no hay variedad de hablantes ni de género.
- Idiomas limitados: hindi, inglés y hinglish; no cubre otras lenguas de la India ni otros idiomas.
- Sin datos de sesgo: no se documentan evaluaciones de sesgo lingüístico, de género o cultural.
- Riesgo de errores de pronunciación: al ser un modelo fonema a trama con cabeza DSP, puede fallar en palabras fuera del vocabulario o en neologismos; el CER no se publica numéricamente.
- Sin contexto conversacional: no es un modelo de lenguaje; no mantiene diálogo ni razonamiento, solo sintetiza texto.
- Licencia CC-BY-4.0: requiere atribución a AI4Bharat Rasa para los pesos y datos derivados; el código es Apache 2.0.
- Dependencia de plataforma: el complemento NVDA está limitado a Windows de 64 bits y NVDA 2026.1+; el despliegue web requiere ONNX Runtime Web.
- Modelo muy reciente y con pocas descargas: sin validación comunitaria amplia ni informes independientes de calidad.

## Enlaces

- [Hugging Face: Ajeet-001/Spasht](https://huggingface.co/Ajeet-001/Spasht)
- [Repositorio de código: github.com/Ajeetkrup/Spasht](https://github.com/Ajeetkrup/Spasht)
- [Dataset AI4Bharat Rasa](https://huggingface.co/datasets/ai4bharat/Rasa)
- [Paper FastSpeech 2 (arXiv:2006.04558)](https://arxiv.org/abs/2006.04558)
- [Paper DDSP (arXiv:2001.04643)](https://arxiv.org/abs/2001.04643)
- [Paper (arXiv:2010.05646)](https://arxiv.org/abs/2010.05646)
- [Paper (arXiv:2106.07889)](https://arxiv.org/abs/2106.07889)
- [Demo de audio: hindi news](https://huggingface.co/Ajeet-001/Spasht/resolve/main/samples/01_hindi_weather_news.wav)
- [Demo de audio: hinglish UPI/OTP](https://huggingface.co/Ajeet-001/Spasht/resolve/main/samples/07_hinglish_upi_otp.wav)
