# AnuarSv/kokoro-tts-kazakh

## Resumen

Kokoro TTS Kazakh (`km_m1`) es un modelo de síntesis de voz (text-to-speech) de un solo hablante para kazajo, publicado por AnuarSv. Se trata de un ajuste fino de Kokoro-82M, una arquitectura de 82 millones de parámetros entrenada originalmente por hexgrad, sobre el corpus ISSAI KazakhTTS2 (269,9 horas totales en cinco hablantes) mediante un pipeline de entrenamiento basado en StyleTTS2 (kikiri-tts).

El checkpoint concreto liberado (`km_m1`) corresponde a una voz masculina entrenada con 102,8 horas de audio distribuidas en 48.154 clips, con fonemización en IPA a través de espeak-ng y misaki. Su principal atractivo es la eficiencia: al tratarse de un modelo de 82M de parámetros, la inferencia se ejecuta en tiempo real sobre CPU convencional sin necesidad de GPU, con un factor de tiempo real (RTF) de 0,39× en un AMD Ryzen 5 5500U a seis hilos.

Es relevante ahora porque cubre una lengua de bajos recursos como el kazajo con un modelo ligero, desplegable en entornos sin aceleradores y con licencia Apache 2.0, lo que facilita su integración en aplicaciones de accesibilidad, lectura de contenidos y asistentes de voz en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro-82M (family StyleTTS2, decoder acustico + predictor de estilo) |
| Parametros totales | 82 millones (modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; procesa fonemas, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos `.pth` en precision de entrenamiento; sin cuantizaciones publicadas) |
| Idiomas soportados | kazajo (`kk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pth` (`kokoro_kazakh.pth`) + voicepack `km_m1.pt`; repositorio de 0,7 GB |

Otros datos de la ficha: pipeline `text-to-speech`, hablante `km_m1` (masculino, un solo hablante), frecuencia de muestreo 24.000 Hz, 80 bandas mel, fonemización IPA con espeak-ng vía misaki.

## Arquitectura y entrenamiento

El modelo parte de Kokoro-82M, una arquitectura de 82M de parámetros inspirada en StyleTTS2, que combina un módulo acústico, un predictor de estilo y un decodificador que genera audio a 24 kHz con 80 bandas mel. El ajuste fino se realizó con el framework kikiri-tts, aplicando las etapas Stage 1 y Stage 2 de StyleTTS2 sobre el corpus ISSAI KazakhTTS2, restringido al hablante `km_m1` (102,8 horas, 48.154 clips).

La configuración de entrenamiento publicada incluye batch size 12, optimizador AdamW (betas 0,0/0,99, epsilon 1e-9, weight decay 1e-4), tasas de aprendizaje de 1e-4 para el módulo acústico y 1e-5 para PL-BERT, cinco épocas por etapa y `joint_epoch` 2 para iniciar las pérdidas adversarial y SLM sin colapso del codificador de estilo. El tiempo total de entrenamiento fue de aproximadamente 52 horas (13 h Stage 1 y 38,6 h Stage 2).

Un aspecto técnico destacable es la selección de checkpoint: como el entrenamiento estilo GAN puede colapsar silenciosamente el codificador de estilo, los autores evaluaron varios candidatos sintetizando 20 frases de validación y midiendo WER con un Whisper ajustado a kazajo. El checkpoint `final` obtuvo un 16,4 % de WER, frente al 131,3 % de `epoch4_good` y al 217,4 % de `epoch9_collapsed`, confirmando la elección del release. Además, los pesos se exportan con el formato heredado `weight_norm` (`weight_g`/`weight_v`) para cargar correctamente con versiones actuales de `torch` y `kokoro`.

## Capacidades

- Síntesis de voz en kazajo para texto escrito, con salida de audio a 24 kHz.
- Fonemización en IPA mediante espeak-ng a través de misaki (`misaki[kk]`).
- Voz de un solo hablante (`km_m1`, masculino) con voicepack dedicado.
- Control de velocidad de síntesis mediante el parámetro `speed`.
- Inferencia en CPU sin GPU, apta para entornos embebidos o servidores sin acelerador.
- Integración programática con la librería `kokoro` de Python (`KModel`) y descarga vía `huggingface_hub`.
- No dispone de tool calling, agentes ni razonamiento multi-paso; es un modelo puramente TTS.
- No incluye capacidades de visión, audio de entrada ni generación de texto.

## Casos de uso

- Lectura de contenidos en kazajo para accesibilidad: el modelo convierte artículos, noticias o textos educativos a audio en tiempo real sobre CPU, lo que permite desplegarlo en servidores modestos o dispositivos sin GPU.
- Asistentes de voz y navegación hablada en kazajo: la latencia de 8,7 s para 22,45 s de audio en un CPU de seis núcleos permite respuestas habladas en aplicaciones de conducción o movilidad.
- Sistemas de anuncios y megafonía pública: al tener una voz masculina consistente y una tasa de error de transcripción del 16,4 %, es adecuado para avisos repetitivos en estaciones, aeropuertos o comercios.
- Audiolibros y podcast sintéticos: el control de velocidad y la calidad de fonemización permiten generar narraciones largas por lotes, procesando horas de texto con memoria estable en torno a 1,4 GB.
- Localización de aplicaciones: traducción de interfaz y contenidos al kazajo con salida de voz para asistentes, guías turísticas o sistemas educativos en línea.
- Pruebas de regresión de ASR en kazajo: el modelo genera audio sintético etiquetado que puede utilizarse para evaluar o aumentar datasets de reconocimiento de voz en esa lengua.
- Integración en pipelines de CI para validación de pronunciación: la fonemización IPA con espeak-ng permite comprobar automáticamente que el texto de entrada se convierte en fonemas válidos antes de sintetizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible sobre MMLU, HumanEval o similares (no son aplicables a un modelo TTS). Los únicos datos cuantitativos disponibles son el WER del checkpoint y las métricas de CPU:

| Metric | Valor |
|---|---|
| WER en validación (20 frases, ASR Whisper ajustado a kazajo) | 16,4 % |
| WER de `epoch4_good` | 131,3 % |
| WER de `epoch9_collapsed` | 217,4 % |
| Pérdida de validación Stage 2 (epoch 1 → 5) | 0,402 → 0,385 |

Rendimiento en CPU (AMD Ryzen 5 5500U, 6 núcleos físicos, 22,45 s de audio en 3 frases):

| Hilos | Tiempo de síntesis | RTF | Velocidad vs. tiempo real | RAM pico |
|---|---|---|---|---|
| 1 | 20,9 s | 0,93× | 1,1× | 1,46 GB |
| 2 | 13,1 s | 0,58× | 1,7× | 1,46 GB |
| 3 | 11,0 s | 0,49× | 2,0× | 1,39 GB |
| 4 | 9,5 s | 0,42× | 2,4× | 1,41 GB |
| 5 | 9,1 s | 0,41× | 2,5× | 1,41 GB |
| 6 | 8,7 s | 0,39× | 2,6× | 1,41 GB |
| 8 | 9,7 s | 0,43× | 2,3× | 1,42 GB |
| 10 | 9,7 s | 0,43× | 2,3× | 1,42 GB |
| 12 | 10,1 s | 0,45× | 2,2× | 1,39 GB |

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. Un solo núcleo ya supera el tiempo real (RTF 0,93× en el equipo de referencia).
- Memoria RAM: pico estable de aproximadamente 1,4 GB independientemente del número de hilos.
- Rendimiento óptimo con 6 hilos (núcleos físicos del equipo de prueba); más hilos SMT introducen sobrecarga y degradan ligeramente el tiempo (RTF 0,45× con 12 hilos).
- Compatible con cualquier GPU, aunque no es necesaria; el modelo base Kokoro-82M está pensado para ejecutarse en CPU.
- Despliegue mediante Python con `torch`, `kokoro` y `misaki[kk]`, o directamente con el script `inference_kazakh.py` de kikiri-tts.
- Descarga de pesos con `huggingface_hub.snapshot_download` (repositorio de 0,7 GB).
- No se han publicado datos de throughput por lotes en la información disponible; la tabla disponible mide latencia por solicitud única.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos TTS en kazajo o con otros ajustes de Kokoro-82M, por lo que no se pueden ofrecer cifras de parámetros, contexto, rendimiento o licencia frente a alternativas concretas.

| Modelo | Parametros | Contexto | WER kazajo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro TTS Kazakh (`km_m1`) | 82M | no disponible | 16,4 % | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Un solo hablante: la voz liberada es únicamente `km_m1` (masculina); las otras voces del corpus KazakhTTS2 (5 hablantes en total) no están incluidas en este checkpoint.
- Idioma restringido al kazajo: no se ha validado para ruso ni para otras lenguas, y el espeak-ng puede producir fonemas incorrectos en texto mixto o extranjerismos.
- WER de 16,4 % en validación: implica errores de inteligibilidad medibles; no es una calidad de locutor profesional.
- Riesgo de repetición o bucle en entradas atípicas: los checkpoints descartados del mismo entrenamiento mostraban este fallo, aunque `final` se validó sin él.
- Sensibilidad al formato de pesos: un `weight_g`/`weight_v` incorrecto provoca que `load_state_dict` omita pesos del decoder sin lanzar excepción y genere ruido en lugar de voz.
- Requiere dependencias específicas (`kokoro`, `misaki[kk]`, `espeak-ng`) y no se ha publicado una integración con vLLM, llama.cpp ni Ollama, que no soportan este formato.
- No se han publicado cuantizaciones ni versiones ONNX, por lo que no hay opciones de despliegue fuera de PyTorch.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe mantener el aviso de licencia y el fichero de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/AnuarSv/kokoro-tts-kazakh
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Corpus ISSAI KazakhTTS2: https://github.com/IS2AI/Kazakh_TTS
- Pipeline de entrenamiento StyleTTS2: https://github.com/yl4579/StyleTTS2
- Framework kikiri-tts: https://github.com/semidark/kikiri-tts
- Librería misaki (fonemización): https://github.com/hexgrad/misaki
- Demos de audio: https://huggingface.co/TilLabs/kokoro-tts-kazakh/resolve/main/samples/demo_1.wav
- Demos de audio: https://huggingface.co/TilLabs/kokoro-tts-kazakh/resolve/main/samples/demo_2.wav
- Demos de audio: https://huggingface.co/TilLabs/kokoro-tts-kazakh/resolve/main/samples/demo_3.wav
