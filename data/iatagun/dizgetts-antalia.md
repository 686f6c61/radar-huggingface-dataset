# iatagun/DizgeTTS-Antalia

## Resumen

DizgeTTS-Antalia es un modelo experimental de síntesis de voz (text-to-speech) para turco, desarrollado por el usuario iatagun y publicado en Hugging Face bajo licencia CC-BY-4.0. Se trata de un modelo acústico basado en Matcha-TTS con flow matching, de un solo hablante y con una frecuencia de muestreo de 22,05 kHz, entrenado sobre un corpus de lectura de 4,2 horas (con un preentrenamiento previo de 20 horas de habla sintética en turco) en una GPU de portátil de 4 GB.

El modelo no funciona de forma autónoma: requiere un front-end específico, DizgeBERT-G2PTTS, que realiza la normalización de texto, la conversión a fonemas, la asignación de acento prosódico y la predicción de pausas. El pipeline completo es texto → DizgeBERT-G2PTTS → DizgeTTS-Antalia (Matcha-TTS) → HiFi-GAN → audio. No utiliza espeak.

Es relevante como ejemplo de enfoque prosódico para turco, un idioma con escasa oferta de TTS open source de calidad, aunque el propio autor lo etiqueta como experimental y no apto para calidad comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (flow matching) con vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa el texto frase a frase) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (librería pytorch); tamano del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo acústico sigue la arquitectura Matcha-TTS, un modelo de flow matching no autorregresivo que genera representaciones acústicas intermedias a partir de la secuencia de fonemas con marcas de acento y características de pausa. La salida se convierte en audio mediante un vocoder HiFi-GAN a 22,05 kHz. El front-end DizgeBERT-G2PTTS realiza cuatro tareas: normalización de números, fechas, horas y abreviaturas; conversión grafema-fonema con reglas y diccionario de pronunciación; predicción de acento léxico mediante una cabeza ELECTRA combinada con reglas y diccionario; y predicción del nivel de pausa tras cada palabra, que se pasa como atributo adicional al estimador de duración.

El entrenamiento se realizó sobre el corpus de voz Antalia (4,2 horas de lectura de un único hablante), precedido de un preentrenamiento con 20 horas de habla sintética en turco (dataset alania-synthetic-speech-tr). El modelo se entrenó en una GPU de portátil de 4 GB. El autor advierte que la versión v2 cambió simultáneamente los datos de preentrenamiento y una ampliación de 60 ejemplos (texto truncado en la model card), por lo que no se puede aislar la contribución de cada cambio.

## Capacidades

- Síntesis de voz en turco a partir de texto, con un único hablante.
- Normalización automática de números, fechas, horas, moneda, abreviaturas y códigos antes de la síntesis.
- Conversión grafema-fonema con reglas y diccionario (precisión del 96,7 % en prueba ciega de 120 palabras).
- Predicción de acento prosódico (precisión del 92,8 % en prueba ciega de 97 palabras).
- Predicción de pausas a nivel de frontera entre palabras (F1 de 0,50 frente a duración medida).
- Control de velocidad mediante el parámetro `length_scale`.
- Control del número de pasos de flow matching (`steps`, 10 por defecto) y de la temperatura.
- Procesamiento frase a frase; no gestiona párrafos largos de forma automática.
- No soporta tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Investigación en TTS para turco: el modelo sirve como base experimental para estudiar el efecto de la prosodia (acento y pausas) en la inteligibilidad, gracias a su front-end explícito y a sus métricas publicadas con intervalos de confianza.
- Generación de audiolibros o narración de prototipos en turco: al ser de un solo hablante y 22,05 kHz, puede emplearse para maquetas de lectura en voz alta de textos normalizados, siempre que se procesen frase a frase.
- Accesibilidad en aplicaciones turcófonas: lectura de notificaciones o mensajes cortos en entornos donde no hay un TTS turco disponible con licencia abierta, aceptando la calidad experimental.
- Evaluación comparativa de vocoders: al usar HiFi-GAN estándar y Matcha-TTS, permite medir el impacto del front-end frente a otros sistemas turcos con espeak.
- Integración en pipelines de investigación con Whisper: el propio autor evalúa la inteligibilidad transcribiendo la síntesis con Whisper-small y calculando CER/WER, un flujo reproducible para validar modelos TTS.
- Demostración interactiva: el Space iatagun/dizge-demo permite probar la síntesis en navegador, útil para docencia o validación rápida antes de integrar el modelo.
- Prototipado de asistentes de voz en turco: aunque no es calidad comercial, permite construir demos de conversación con texto normalizado y control de velocidad.

## Benchmarks y rendimiento

Evaluación sobre 84 clips de test de Antalia y 400 frases del corpus UD Turkish (484 frases en total), no usadas en entrenamiento ni en selección de modelo. La inteligibilidad se mide transcribiendo con Whisper-small (CER/WER) y la naturalidad con UTMOS (el autor advierte que UTMOS está entrenado principalmente en inglés y su valor absoluto no es fiable en turco, solo las diferencias entre sistemas).

| Sistema | CER % | WER % | UTMOS |
|---|---|---|---|
| Grabación real (solo 84 clips de test; base Whisper) | 3,1 | 9,9 | — |
| Versión anterior (v1) | 3,1 [2,8–3,4] | 14,1 [12,9–15,3] | 3,16 [3,14–3,19] |
| Este modelo (v2) | 2,6 [2,4–2,9] | 12,3 [11,3–13,4] | 3,09 [3,07–3,12] |

Diferencias emparejadas significativas: CER −0,50 [−0,74, −0,24], WER −1,77 [−2,79, −0,81], UTMOS −0,07 [−0,09, −0,05]. La correlación log-duración del estimador de duración se mantuvo en 0,62 en ambas versiones. El autor indica que v2 no pasó una prueba de escucha humana.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB y el pipeline completo con DizgeBERT-G2PTTS descarga aproximadamente 440 MB, por lo que cabe en GPU de consumo.
- GPU recomendadas: el autor entrenó en una GPU de portátil de 4 GB; para inferencia basta una GPU de gama media o incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM; también funciona en CPU (una frase tarda unos segundos).
- Opciones de despliegue: paquete `matcha-tts==0.0.7.2` instalado con `--no-deps`, más el paquete `dizgetts` desde el repositorio `iatagun/lemma-rule-based`; se usa la clase `Synth.from_hub` con `device="cpu"` o `"cuda"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS).
- Latencia y throughput: no disponibles; el autor solo indica que en CPU una frase tarda unos segundos y que 10 pasos de flow matching son suficientes.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos TTS turcos en la información disponible. La única comparación interna es con la versión anterior del mismo modelo (v1), recogida en la tabla de benchmarks. Como referencia estructural, el modelo se apoya en Matcha-TTS (arquitectura acústica) y HiFi-GAN (vocoder), ambos de código abierto, pero no se aportan métricas frente a otros sistemas turcos como Piper o Coqui TTS.

## Limitaciones y advertencias

- Modelo experimental: el autor indica explícitamente que no es de calidad comercial y que v2 no pasó una prueba de escucha humana; la mejora en CER/WER va acompañada de un descenso en UTMOS.
- Dependencia estricta del front-end: el modelo solo reconoce las secuencias producidas por la versión concreta de DizgeBERT-G2PTTS con la que se entrenó; el paquete compara 30 frases de ejemplo y rechaza ejecutarse si detecta diferencias sistemáticas.
- Un solo hablante y 22,05 kHz: no permite cambio de voz ni síntesis de alta fidelidad.
- Procesamiento frase a frase: los párrafos largos deben dividirse manualmente en frases.
- Calidad prosódica limitada: la predicción de pausas tiene un F1 de 0,50 y la de acento un 92,8 % en prueba ciega, lo que deja margen de error audible.
- Riesgo de alucinación acústica: como todo TTS, puede producir pronunciaciones incorrectas en palabras fuera del vocabulario o en extranjerismos; el autor no documenta tasas específicas.
- Sesgos: al entrenarse con un único lector y un corpus de lectura, el estilo es uniforme y puede no representar variedades dialectales del turco.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el autor advierte que el audio generado es sintético y no debe presentarse como grabación real.
- Reproducibilidad: la v2 cambió simultáneamente datos de preentrenamiento y un conjunto adicional de ejemplos, por lo que las mejoras no son atribuibles a un único factor.
- Instalación frágil: `matcha-tts` tiene dependencias fijadas a versiones antiguas y requiere instalación sin dependencias y con compilador de C; el autor solo probó en Windows con Python 3.12 y transformers 4.57 y 5.x.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iatagun/DizgeTTS-Antalia
- Front-end DizgeBERT-G2PTTS: https://huggingface.co/iatagun/DizgeBERT-G2PTTS
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/iatagun/dizge-demo
- Repositorio Matcha-TTS: https://github.com/shivammehta25/Matcha-TTS
- Repositorio del paquete dizgetts: https://github.com/iatagun/lemma-rule-based
- Dataset Antalia Voice Corpus: https://huggingface.co/datasets/cloud0day3/antalia-voice-corpus
- Dataset Alania Synthetic Speech TR: https://huggingface.co/datasets/cloud0day3/alania-synthetic-speech-tr
- Muestras de audio: https://huggingface.co/iatagun/DizgeTTS-Antalia/resolve/main/samples/00.wav
