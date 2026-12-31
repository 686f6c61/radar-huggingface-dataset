# abhishekgupta92/hindi-english-piper-voice

## Resumen

Hindi-English Piper Voice es un modelo de síntesis de voz (text-to-speech) para el motor Piper, desarrollado por NavGurukul, una organización sin ánimo de lucro india, para sus aplicaciones educativas gratuitas. El modelo emplea una arquitectura VITS exportada a ONNX y lee en una única voz tanto hindi como inglés, además de frases que mezclan ambos idiomas (code-switching), con acento indio. Se distribuye en dos variantes: una completa de 64 MB (`hi_IN-navgurukul-medium.onnx`) y una reducida de 32 MB con pesos en 16 bits (`hi_IN-navgurukul-medium-small.onnx`), lo que permite inferencia offline en ordenador, navegador o teléfono.

Su relevancia radica en el escenario concreto que cubre: texto mixto hindi-inglés con pronunciación controlada mediante un conjunto de datos de espeak-ng propio. El autor reporta una tasa de acierto de palabras reconocidas por un ASR de 98,6 % en inglés y 98,0 % en hindi sobre 31 líneas escritas en el formato esperado, que baja a 93,2 % y 84,6 % respectivamente sobre las 61 líneas con dígitos, signos y hindi en alfabeto latino. El modelo se entrenó a partir de unos 39 segundos de voz real clonada con VoxCPM2 hasta generar unas 3 horas de clips sintéticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech), exportado a ONNX, compatible con Piper y sherpa-onnx |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo TTS) |
| Tipos de cuantizacion | FP32/FP16 en ONNX; versión "small" con pesos en 16 bits (32 MB frente a 64 MB) |
| Idiomas soportados | Hindi (Devanagari) e inglés, incluido texto mixto hindi-inglés |
| Licencia | Voz: CC BY 4.0; datos de pronunciación y scripts: GPL-3.0-or-later (licencia compuesta `cc-by-4.0-voice-gpl-3.0-sound-data`) |
| Formato de pesos | ONNX (`.onnx`) con ficheros `*.onnx.json` y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VITS propia de Piper, empaquetada como grafo ONNX para ejecución offline. El pipeline de creación consta de cuatro pasos documentados: grabación de unos 39 segundos de voz de una persona con su consentimiento; clonación de esa voz con [VoxCPM2](https://huggingface.co/openbmb/VoxCPM2) para generar aproximadamente 3 horas de clips a partir de un conjunto de textos diseñado para el proyecto ([hindi-english-tts-text](https://huggingface.co/datasets/abhishekgupta92/hindi-english-tts-text)); entrenamiento con Piper (commit `cb32f9b`) partiendo del checkpoint público `lj-med` durante 1200 épocas en GPUs gratuitas de Kaggle; y ajuste del paso de pronunciación para hindi con inglés incrustado.

Los ajustes de pronunciación incluyen la asignación de sonidos propios a las letras ड़ y ढ़, el tratamiento del punto final hindi como cierre de frase y la conservación de la letra r en palabras inglesas que la contienen en la escritura. El repositorio incluye el directorio `espeak-ng-data/` (1 MB) con los datos de pronunciación exactos usados en entrenamiento; el autor advierte explícitamente de que debe usarse este directorio y no el estándar de espeak-ng. No se especifica en la documentación disponible el número de tokens de entrenamiento ni si se aplicó RLHF o DPO.

## Capacidades

- Síntesis de voz en hindi (texto en Devanagari) y en inglés con acento indio en una misma voz.
- Lectura de frases mixtas hindi-inglés sin cambio de voz, relevante para habla cotidiana india (por ejemplo, "मुझे कल एक interview देना है").
- Ejecución completamente offline en equipos modestos, navegador y móvil gracias al formato ONNX y al tamaño de 32-64 MB.
- Integración con Piper (`piper1-gpl`, probado con la versión 1.9.2) y con sherpa-onnx (versión 1.13.8 en el ejemplo del autor).
- Incluye `text_cleanup.py`, con la función `text_step_rewrite`, para normalizar el texto antes de la síntesis.
- Reproducción de audio mediante el script de ejemplo `speak.py` incluido en el repositorio.
- Registro de referencia para el navegador en el paquete npm `speech-to-speech` como `hi_IN-navgurukul-medium`.
- No soporta tool calling, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un modelo TTS.

## Casos de uso

- Aplicaciones educativas offline de NavGurukul: lectura de lecciones y consignas en hindi e inglés en dispositivos sin conexión, aprovechando el fichero de 32 MB.
- Tutorías de idiomas: dictado de palabras y frases mezcladas hindi-inglés en ejercicios de práctica, con la pronunciación controlada del conjunto espeak-ng incluido.
- Atención al usuario con voz india: respuestas en una única voz para consultas que alternan hindi e inglés, desplegable en servidor o en dispositivo mediante sherpa-onnx.
- Accesibilidad y lectores de pantalla: conversión de texto a voz en aplicaciones para usuario final que necesitan una voz local multilingüe sin dependencias de red.
- Asistentes de voz en navegador: integración directa en aplicaciones web mediante el paquete npm `speech-to-speech`, sin backend de inferencia.
- Prototipado de sistemas de voz en TTS: esqueleto reutilizable (scripts incluidos, pesos ONNX y datos de pronunciación) para ajustar nuevas voces con Piper partiendo de `lj-med`.
- Generación de audio de formación o avisos: locuciones cortas de indicaciones en entornos rurales con conectividad intermitente.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la tasa de reconocimiento de palabras por un ASR sobre la versión completa del modelo:

| Prueba | Inglés | Hindi |
|---|---|---|
| 31 líneas escritas en el formato esperado por la voz | 98,6 % | 98,0 % |
| 61 líneas con dígitos, signos y hindi en alfabeto latino | 93,2 % | 84,6 % |

Las métricas se refieren al fichero completo (`hi_IN-navgurukul-medium.onnx`). No se ha publicado evaluación MOS de esta versión concreta: el autor indica que en una prueba a ciegas de diciembre de 2026, nueve personas evaluaron seis voces del proyecto con puntuaciones de 1 a 5, y que una versión posterior del mismo entrenamiento obtuvo 3,9 en naturalidad y 4,5 en claridad; las diferencias entre las seis no resultaron concluyentes. Hay una prueba de escucha en curso. No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks no aplicables a un modelo TTS.

## Requisitos de hardware

- Inferencia en CPU: viable gracias a los 32-64 MB del modelo y al formato ONNX; el ejemplo del autor se ejecuta en CPU sin requisitos de GPU.
- VRAM estimada: no disponible; como referencia de tamaño, el fichero completo ocupa 64 MB y la variante small 32 MB de pesos.
- GPU recomendadas: no se documentan; el proyecto se entrenó en GPUs gratuitas de Kaggle, lo que indica que el entrenamiento es asequible, pero no se detalla el hardware de inferencia.
- Ejecución en GPU de consumo: no se aportan datos específicos sobre RTX 4090 u otras; dada la huella de 32 MB no hay limitación de memoria esperable, aunque no hay cifras verificadas.
- Opciones de despliegue: Piper 1.9.2 (`piper_tts.PiperVoice`), sherpa-onnx 1.13.8 (ampliamente usado en móviles y ordenadores) y navegador vía el paquete npm `speech-to-speech`.
- Latencia y throughput: no disponibles en la documentación proporcionada.
- Configuración importante: en sherpa-onnx hay que fijar `silence_scale` a 1.0, ya que el valor por defecto reduce cada pausa a una quinta parte.

## Comparativa con modelos similares

No se dispone de una comparativa de rendimiento entre este modelo y otras alternativas en la información consultada. Como referencia estructural del propio proyecto, el repositorio ofrece dos variantes del mismo modelo:

| Variante | Tamaño | Pesos | Uso previsto |
|---|---|---|---|
| `hi_IN-navgurukul-medium-small.onnx` | 32 MB | 16 bits | Aplicaciones: calidad equivalente según el autor |
| `hi_IN-navgurukul-medium.onnx` | 64 MB | completo | Voz completa; es la evaluada en las métricas ASR |

Otras alternativas genéricas de TTS para Piper, sherpa-onnx u otros motores no cuentan con datos comparativos publicados en esta ficha.

## Limitaciones y advertencias

- Una sola voz y un único modo de hablar; no hay variación de estilo ni de hablante.
- Entrenamiento a partir de voz sintética generada con VoxCPM2: el modelo puede heredar defectos de la voz clonada y algunas palabras salen poco claras.
- El autor no ha probado el modelo con voces infantiles ni con oyentes fuera de India; la evaluación de naturalidad con esta versión está pendiente.
- El hindi escrito con alfabeto latino ("mujhe kal jaana hai") se lee como si fuera inglés: hay que escribir en Devanagari para obtener la pronunciación esperada.
- Los números y signos deben escribirse como palabras o normalizarse antes de la síntesis; si no, la tasa de acierto baja con claridad (84,6 % en hindi frente a 98,0 % en el formato esperado).
- Es obligatorio usar el `espeak-ng-data/` incluido en el repositorio; el directorio estándar de espeak-ng produce sonidos distintos, sobre todo en ड़ y ढ़.
- Restricciones de licencia: la voz es CC BY 4.0 con atribución a "NavGurukul"; los datos de pronunciación y scripts son GPL-3.0-or-later, lo que condiciona su redistribución o incorporación a productos propietarios.
- Sesgos y alucinaciones: no aplica alucinación textual, pero sí mala pronunciación en palabras aisladas; no hay estudio publicado de sesgos lingüísticos o sociodemográficos.
- Advertencia ética del autor: no usarlo para simular que una persona real dijo algo que no dijo y avisar a los oyentes de que se trata de una voz sintética.
- Las grabaciones originales de la persona que aportó la voz no se han publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abhishekgupta92/hindi-english-piper-voice
- Licencia y detalles legales: https://huggingface.co/abhishekgupta92/hindi-english-piper-voice/blob/main/LICENSE.md
- Conjunto de textos de entrenamiento: https://huggingface.co/datasets/abhishekgupta92/hindi-english-tts-text
- Piper (motor TTS, `OHF-Voice/piper1-gpl`): https://github.com/OHF-Voice/piper1-gpl
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- VoxCPM2 (clonación de voz usada en el proceso): https://huggingface.co/openbmb/VoxCPM2
- Paquete npm `speech-to-speech`: https://github.com/navgurukul/stt-tts-lib
- NavGurukul: https://www.navgurukul.org
- Muestras de audio de referencia: https://huggingface.co/abhishekgupta92/hindi-english-piper-voice/blob/main/samples/hindi.wav , https://huggingface.co/abhishekgupta92/hindi-english-piper-voice/blob/main/samples/english.wav , https://huggingface.co/abhishekgupta92/hindi-english-piper-voice/blob/main/samples/mixed.wav
