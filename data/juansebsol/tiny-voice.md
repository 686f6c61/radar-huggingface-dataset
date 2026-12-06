# juansebsol/tiny-voice

## Resumen

tiny-voice es un encoder de audio de tipo keyword spotting diseñado para ejecutarse íntegramente en microcontroladores. Lo desarrolla juansebsol y se publica como vista previa de investigación bajo licencia Apache 2.0. El modelo convierte un segundo de audio a 16 kHz en un vector de 64 dimensiones (una "huella" o embedding) que permite enseñar palabras nuevas al dispositivo por voz, sin reentrenar ni flashear de nuevo el firmware: basta con pronunciar la palabra ocho veces y almacenar el promedio de sus huellas.

La red es una CNN pequeña con convoluciones separables en profundidad, cuantizada a int8 con pesos por canal y activaciones int8 calibradas sobre datos reservados. Tiene 66.048 pesos (72.640 bytes) y consume aproximadamente 4,04 millones de multiply-adds por clip, lo que la sitúa en el rango de TinyML para hardware sin instrucciones vectoriales. El objetivo declarado es el M5Stack Core2 (ESP32 original a 240 MHz).

El modelo no conoce ninguna palabra de fábrica: aprende una métrica general de similitud entre grabaciones de la misma palabra (entrenamiento con pérdida GE2E) y en tiempo de ejecución compara la huella de entrada con las almacenadas mediante similitud coseno, con una regla de decisión que devuelve "no estoy seguro" cuando la confianza es baja. Es relevante como ejemplo de reconocimiento de voz personalizable on-device, sin internet ni nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con convoluciones separables en profundidad, encoder de embeddings (GE2E-64) |
| Parametros totales | 66.048 pesos |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 1 s de audio (49 x 40 espectrograma log-Mel) |
| Tipos de cuantizacion | int8 (pesos por canal, activaciones int8); pesos int32 para sesgos |
| Idiomas soportados | ingles (entrenado con palabras inglesas de MSWC) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON propietario (`model.json`) con pesos int8 y escalas en base64; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La entrada es un espectrograma log-Mel de 49 x 40 (ventanas Hann de 30 ms cada 20 ms, FFT de 512 puntos, 40 bandas Mel entre 60 y 7.800 Hz, en dB con pasos de 0,5 dB), normalizado respecto al fotograma más fuerte para ser robusto a volumen y distancia. La red aplica una convolución 10x4 con stride 2, seguida de cinco bloques separables en profundidad (dos de ellos con stride 2), un pooling global sobre tiempo y frecuencia, una capa densa a 64 dimensiones y normalización a longitud 1. El resultado es la huella de 64 números.

El entrenamiento usa 907 palabras inglesas del Multilingual Spoken Words Corpus (hasta 200 grabaciones por palabra), con exclusión estricta de todas las palabras de Google Speech Commands y sus variantes, 180 palabras adicionales de desarrollo y prueba, y todos los hablantes de evaluación. Se aumenta con ruido de babble, ruidos de fondo de Speech Commands, ruido sintético (blanco, rosa, marrón, zumbido de red y ventilador), eco de sala, coloración de micrófono, variación de velocidad de ±15 %, desplazamientos temporales y enmascaramiento parcial. La pérdida es GE2E, que acerca cada clip al centroide de su palabra y lo aleja de los demás, replicando el proceso de enrolamiento en inferencia.

## Capacidades

- Keyword spotting few-shot: reconocer palabras nuevas a partir de ocho grabaciones de enrolamiento, incluidas palabras inventadas.
- Generación de embeddings de voz de 64 dimensiones (similitud coseno entre −1 y 1).
- Detección de palabras desconocidas mediante regla de decisión con umbral y margen ("no estoy seguro").
- Funcionamiento completamente on-device, sin conexión a internet ni reentrenamiento.
- Inferencia con aritmética entera int8 reproducible bit a bit entre las implementaciones TypeScript y C++.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio generativo; es exclusivamente un clasificador/encoder de audio.
- Multilingüe: no; solo inglés en el entrenamiento.

## Casos de uso

- Activación por palabra clave en dispositivos embebidos: integrado en el firmware de un M5Stack Core2 o ESP32, permite definir una palabra de activación personalizada sin recompilar, útil en wearables y electrodomésticos.
- Control por voz de dispositivos sin conectividad: en entornos industriales o agrícolas sin red, el dispositivo aprende comandos locales ("encender", "parar") y los reconoce con latencia de milisegundos.
- Interfaces de accesibilidad de bajo coste: un usuario con movilidad reducida puede enseñar al dispositivo nombres de acciones y activarlas por voz, con la ventaja de que el modelo cabe en microcontroladores de menos de un euro.
- Prototipado rápido de productos de voz: el playground en TypeScript sobre Mac reproduce exactamente la aritmética del dispositivo, lo que permite validar la viabilidad de un comando antes de invertir en hardware.
- Investigación en TinyML: sirve como referencia reproducible para estudiar embeddings de voz cuantizados, calibración de umbrales y despliegue en MCU.
- Clasificación de eventos acústicos personalizada: aunque está pensado para palabras, el esquema de enrolamiento por promedio de huellas puede aplicarse a sonidos cortos y repetibles (golpes, alarmas) con validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que todas las cifras se midieron sobre habla grabada en un ordenador con la aritmética entera exacta del dispositivo, y que aún no se ha medido nada en el Core2 real (ni velocidad, ni memoria en ejecución, ni precisión con su micrófono). El umbral por defecto de 0,787 y el margen de 0,06 se calibraron para un 5 % de falsos positivos sobre hablantes de desarrollo y se comprobaron una vez sobre hablantes de test.

## Requisitos de hardware

- VRAM: no aplica; el modelo ocupa 72.640 bytes de pesos y requiere dos buffers de activación de 32.000 bytes.
- Hardware objetivo: M5Stack Core2 con ESP32 a 240 MHz sin instrucciones vectoriales; también apto para otros ESP32 y MCU con suficiente RAM y flash.
- GPU: no requiere GPU; la inferencia es puramente de CPU/MCU con aritmética int8.
- Cabe en cualquier microcontrolador con al menos ~140 KB de RAM libre para pesos y buffers.
- Despliegue: firmware PlatformIO en `firmware/`, biblioteca C++ sin dependencias en `firmware/lib/tiny_voice/src/`, y playground TypeScript (`npm run playground`) para Mac.
- Latencia y throughput: no medidos en el dispositivo; la model card lo declara explícitamente como pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Enfoque |
|---|---|---|---|---|
| tiny-voice (ge2e-64) | 66.048 pesos int8 | 1 s de audio, 49x40 log-Mel | Apache 2.0 | Embeddings few-shot en MCU |
| Google Speech Commands baseline (CNN) | ~decenas de miles | 1 s, 40 MFCC | Varía | Clasificación cerrada de 12 palabras |
| Modelos de keyword spotting en TFLite Micro | ~10k-100k | 1 s | Varía | Detección fija, sin few-shot |

No se dispone de datos de benchmarks comparativos publicados para tiny-voice; la comparación se limita a características estructurales.

## Limitaciones y advertencias

- Estado de vista previa de investigación: no se ha validado en el hardware objetivo ni con su micrófono.
- Solo inglés en entrenamiento; el rendimiento con otras lenguas o acentos no está caracterizado.
- No conoce palabras de fábrica; requiere enrolamiento por el usuario (ocho repeticiones por palabra).
- Sensible al front-end de audio: cualquier desviación en el pipeline log-Mel invalida las huellas.
- Riesgo de falsos positivos y confusiones entre palabras acústicamente próximas, mitigado parcialmente por la regla de umbral y margen.
- Sin datos publicados sobre sesgos por edad, género o acento de los hablantes.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No apto para tareas generativas, razonamiento, código ni visión.

## Enlaces

- Hugging Face: https://huggingface.co/juansebsol/tiny-voice
- Repositorio GitHub: https://github.com/juansebsol/tiny-voice
- Documentación de dispositivo: https://github.com/juansebsol/tiny-voice/blob/main/docs/DEVICE.md
- Front-end TypeScript: https://github.com/juansebsol/tiny-voice/blob/main/src/features/logmel.ts
- Motor TypeScript: https://github.com/juansebsol/tiny-voice/blob/main/src/device/engine.ts
- Biblioteca C++: https://github.com/juansebsol/tiny-voice/tree/main/firmware/lib/tiny_voice/src
- Dataset MSWC: https://huggingface.co/datasets/MLCommons/ml_spoken_words
- Dataset Speech Commands: https://huggingface.co/datasets/google/speech_commands
- Paper de referencia (arXiv 1804.03209): https://arxiv.org/abs/1804.03209
