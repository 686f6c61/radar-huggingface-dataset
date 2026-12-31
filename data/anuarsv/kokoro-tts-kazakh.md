# AnuarSv/kokoro-tts-kazakh

## Resumen
Kokoro TTS Kazakh es un modelo de síntesis de voz (text-to-speech) en kazajo de un solo hablante, desarrollado por el usuario AnuarSv mediante afinamiento de Kokoro-82M sobre el corpus ISSAI KazakhTTS2. Hereda de Kokoro una arquitectura de tan solo 82 millones de parámetros y genera audio a 24 kHz, lo que lo mantiene ligero y rápido: la inferencia se ejecuta cómodamente en tiempo real sobre una CPU convencional sin necesidad de GPU.

Su relevancia radica en que cubre el kazajo, un idioma con recursos limitados en el ecosistema TTS open source, y lo hace con una licencia Apache 2.0 permisiva. El checkpoint incluido (`km_m1`, voz masculina) se entrenó específicamente con la canalización de StyleTTS2 implementada en kikiri-tts, e incluye la fonemización por espeak-ng mediante misaki en formato IPA, lo que facilita su integración en aplicaciones de producción.

El proyecto ha sido formalmente reemplazado por un modelo posterior del mismo autor, Pocket TTS KZ, con voces masculinas y femeninas y seis emociones, según indica la propia model card; aun así, este checkpoint sigue siendo una referencia práctica para inferencia ligera en CPU en entornos con recursos escasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en StyleTTS2 (pipeline kikiri-tts) sobre Kokoro-82M |
| Parametros totales | 82M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (`kk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (checkpoint PyTorch con clave `weight_norm` heredada) y `.pt` para el voicepack |
| Frecuencia de muestreo | 24.000 Hz, 80 bandas mel |
| Hablante | `km_m1` (masculino, voz única) |
| Fonemizacion | espeak-ng vía misaki, formato IPA |
| Datos de entrenamiento | 102,8 h en 48.154 clips (corpus completo KazakhTTS2: 5 hablantes, 269,9 h) |
| Tamano del repo | 0,7 GB |
| Fecha de creacion | 2026-07-28 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento
El modelo se construye sobre Kokoro-82M, una arquitectura TTS compacta de 82 millones de parámetros, y se entrena con la canalización de dos etapas de StyleTTS2 implementada en el proyecto kikiri-tts. El proceso incluye una etapa acústica y otra adversaria con pérdida PL-BERT y pérdida de estilo, con `joint_epoch = 2` como punto de activación obligatorio para evitar el colapso del codificador de estilo.

La configuración de entrenamiento fue: batch size 12, optimizador AdamW (betas 0,0/0,99, eps 1e-9, weight decay 1e-4), tasas de aprendizaje 1e-4 para el bloque acústico y 1e-5 para PL-BERT, 5 épocas en cada etapa y un tiempo total aproximado de 52 horas (13 h en etapa 1 y 38,6 h en etapa 2). El entrenamiento se realizó específicamente con el hablante `km_m1` del corpus ISSAI KazakhTTS2, un conjunto multihablante de 269,9 horas en total, del que se extrajeron 102,8 horas y 48.154 clips para esta voz.

Un detalle técnico destacable: el checkpoint final fue seleccionado mediante evaluación de WER sobre 20 frases de validación retenidas, usando un modelo Whisper afinado en kazajo y la librería `jiwer`. El resultado (16,4 % de WER) se comparó con otros candidatos del mismo entrenamiento que mostraron colapsos (131,3 % y 217,4 %), lo que documenta el problema de colapso silencioso típico de los entrenamientos GAN de StyleTTS2 y la estrategia para mitigarlo.

## Capacidades
- Síntesis de voz en kazajo con una única voz masculina (`km_m1`).
- Razonado como TTS de texto a audio con 24 kHz de frecuencia de muestreo.
- Fonemización IPA en kazajo mediante espeak-ng y misaki.
- Control de velocidad de habla (`speed=1.0` en la API de inferencia).
- Inferencia en CPU sin GPU, con RTF por debajo de 1 incluso en un hilo.
- Integración directa con la librería Kokoro y Torch; no requiere tool calling ni agentes porque es un modelo de audio, no de razonamiento.
- Capacidades multilingües: no, solo kazajo.
- Capacidades especiales: ninguna documentada adicional a la síntesis de voz; no es un modelo de texto generativo.

## Casos de uso
- **Locución de contenidos en kazajo**: el modelo permite generar narraciones o podcast en kazajo sin grabar voz humana, con una voz masculina natural y sin necesidad de GPU.
- **Atención telefónica y chatbots de voz**: se puede integrar como capa TTS de un asistente en kazajo; su bajo consumo de RAM (≈1,4 GB) y RTF de 0,39 en 6 hilos de CPU lo hacen viable en servidores modestos.
- **Accesibilidad y lectores de pantalla**: al fonemizar correctamente texto en kazajo y generar audio a 24 kHz, puede alimentar aplicaciones de lectura en voz alta para personas con discapacidad visual.
- **Sistemas de navegación y avisos automáticos**: avisos de transporte, conducción o alarma en kazajo generados en tiempo real sobre CPU, con latencias compatibles con la respuesta humana.
- **Producción de contenido educativo**: síntesis de lecciones, definiciones y diccionarios audio para plataformas de aprendizaje del idioma kazajo.
- **Prototipado rápido de productos de voz**: al ser un checkpoint ligero con API de Kokoro, permite validar integraciones de voz antes de invertir en modelos más grandes.
- **Investigación en TTS de lenguas de bajos recursos**: el checkpoint y su pipeline (kikiri-tts) sirven como punto de partida reproducible para experimentos con otros idiomas y corpus.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de texto. La model card sí ofrece dos métricas propias: WER sobre validación y latencia en CPU.

| Metrica | Valor | Notas |
|---|---|---|
| WER en validación (20 frases retenidas) | 16,4 % | Medido con Whisper afinado en kazajo + `jiwer`; candidato `final` |
| WER candidato `epoch4_good` | 131,3 % | Audio corrupto, repetitivo |
| WER candidato `epoch9_collapsed` | 217,4 % | Colapso del codificador de estilo |
| Perdida de validación etapa 2 | 0,402 → 0,385 | Descenso monotónico en 5 épocas |

Rendimiento en CPU (AMD Ryzen 5 5500U, 6 núcleos físicos, sin GPU, 3 frases, 22,45 s de audio):

| Hilos CPU | Tiempo de síntesis | Factor tiempo real (RTF) | Velocidad vs tiempo real | RAM pico |
|---|---|---|---|---|
| 1 | 20,9 s | 0,93 | 1,1× | 1,46 GB |
| 2 | 13,1 s | 0,58 | 1,7× | 1,46 GB |
| 3 | 11,0 s | 0,49 | 2,0× | 1,39 GB |
| 4 | 9,5 s | 0,42 | 2,4× | 1,41 GB |
| 5 | 9,1 s | 0,41 | 2,5× | 1,41 GB |
| 6 | 8,7 s | 0,39 | 2,6× (pico) | 1,41 GB |
| 8 | 9,7 s | 0,43 | 2,3× | 1,42 GB |
| 10 | 9,7 s | 0,43 | 2,3× | 1,42 GB |
| 12 | 10,1 s | 0,45 | 2,2× | 1,39 GB |

## Requisitos de hardware
- VRAM estimada para inferencia: 0 GB (funciona en CPU); RAM pico alrededor de 1,4 GB.
- GPU recomendadas: no se requiere GPU. Si se usa, cualquier GPU con soporte PyTorch sirve, pero no hay datos de rendimiento GPU en la información disponible.
- Cabe en cualquier equipo consumer, incluso portátiles sin GPU dedicada (medido en Ryzen 5 5500U).
- Opciones de despliegue: PyTorch + librería `kokoro` + `misaki[kk]` (según la model card); `huggingface_hub` para descarga. No se documentan vLLM, llama.cpp ni Ollama porque no son aplicables a este formato.
- Latencia y throughput: RTF 0,93 con 1 hilo hasta 0,39 con 6 hilos; un solo hilo ya supera el tiempo real. El rendimiento empeora ligeramente por encima de los núcleos físicos por sobrecarga de planificación SMT.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Voces | Licencia | Notas |
|---|---|---|---|---|---|
| Kokoro TTS Kazakh (`km_m1`) | 82M | kazajo | 1 masculina | Apache 2.0 | Este checkpoint; RTF 0,39 en CPU |
| Kokoro-82M base (hexgrad) | 82M | múltiple | múltiples | Apache 2.0 | Modelo base del que se parte; no afinado en kazajo |
| Pocket TTS KZ (TilLabs) | no disponible | kazajo | masculina y femenina, 6 emociones | no disponible | Modelo más nuevo recomendado por el autor; más rápido en CPU |
| KazakhTTS2 (ISSAI) | no disponible | kazajo | 5 hablantes | no disponible | Corpus de 269,9 h; base de entrenamiento |

## Limitaciones y advertencias
- Es un modelo de voz única (masculina, `km_m1`); no soporta múltiples hablantes ni control de emociones.
- Solo cubre kazajo; otras lenguas no están soportadas.
- Riesgo de colapso del codificador de estilo documentado en el propio entrenamiento; conviene seleccionar checkpoints por WER y no por nombre o época.
- La model card advierte de un problema de compatibilidad de claves `weight_norm` (`weight_g`/`weight_v` frente a `parametrizations.weight.original0`/`original1`): si no coinciden, `load_state_dict` omite pesos silenciosamente y el audio sale como ruido.
- El WER de validación del 16,4 % indica una calidad razonable pero no perfecta; conviene revisar audios antes de producción.
- Licencia Apache 2.0 heredada de Kokoro-82M y kikiri-tts; no se documentan restricciones adicionales de uso comercial.
- El proyecto está marcado como reemplazado por Pocket TTS KZ, por lo que podría no recibir mantenimiento futuro.
- La info de la model card contradice el ID del repo en nombres de ficheros (`TilLabs/kokoro-tts-kazakh` frente a `AnuarSv/kokoro-tts-kazakh`); verificar la ruta de descarga.

## Enlaces
- Hugging Face: https://huggingface.co/AnuarSv/kokoro-tts-kazakh
- Kokoro-82M base: https://huggingface.co/hexgrad/Kokoro-82M
- Corpus KazakhTTS2 (ISSAI): https://github.com/IS2AI/Kazakh_TTS
- Pipeline StyleTTS2: https://github.com/yl4579/StyleTTS2
- kikiri-tts (framework de entrenamiento): https://github.com/semidark/kikiri-tts
- misaki (fonemización): https://github.com/hexgrad/misaki
- Pocket TTS KZ (modelo sucesor): https://huggingface.co/TilLabs/pocket-tts-kz
- Muestras de audio: https://huggingface.co/TilLabs/kokoro-tts-kazakh/resolve/main/samples/demo_1.wav (y `demo_2.wav`, `demo_3.wav`)
