# ilynass01/rattil

## Resumen

`ilynass01/rattil` es una conversión a formato ggml del modelo `tarteel-ai/whisper-base-ar-quran`, un fine-tune de `openai/whisper-base` especializado en el reconocimiento automático de voz (ASR) de recitación del Corán en árabe. El repositorio no entrena ningún modelo nuevo: únicamente transforma los pesos originales a un único fichero ggml cuantizado en q5_1 de 59,7 MB, pensado para inferencia en dispositivo con `whisper.cpp` y sus bindings, como `whisper.rn` para React Native.

La relevancia práctica del artefacto es de despliegue: permite ejecutar ASR en árabe coránico sin GPU y sin conexión, con un peso de menos de 60 MB, lo que lo hace viable en móviles y sistemas embebidos. La arquitectura subyacente es la de Whisper base (encoder-decoder transformer con decoder autorregresivo), con una ventana de contexto de audio estándar de 30 segundos y una longitud máxima de decodificación de 448 posiciones. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper base (encoder-decoder transformer, decoder autorregresivo) |
| Parametros totales | Aproximadamente 74 millones (heredados de Whisper base; no se indica cifra exacta en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio de entrada; 448 posiciones máximas de decodificación (`max_target_positions`) |
| Tipos de cuantizacion | q5_1 (único fichero publicado) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (fichero `ggml-tarteel-base-ar-quran-q5_1.bin`, 59.707.625 bytes) |

## Arquitectura y entrenamiento

El modelo es una conversión de formato y precisión, no un entrenamiento nuevo. Los pesos provienen de `tarteel-ai/whisper-base-ar-quran`, un fine-tune de `openai/whisper-base` sobre recitación del Corán. Whisper base emplea un encoder que procesa espectrogramas log-Mel de 80 canales en ventanas de 30 segundos y un decoder transformer que genera tokens de texto de forma autorregresiva, con tokens especiales de idioma y tarea.

El proceso de conversión documentado consta de cuatro pasos: descarga de `pytorch_model.bin`, configuración y tokenizer del modelo original; ajuste en la copia local de `config.json` de `max_length` al valor de `max_target_positions` (448), ya que el valor original de 1024 se interpreta en el conversor de whisper.cpp como tamaño de contexto del decoder y provoca fallo de carga porque los pesos solo tienen 448 posiciones; conversión a ggml en f16 con `models/convert-h5-to-ggml.py` de whisper.cpp (commit `c331e9c`) usando los assets de tokenizer de `openai/whisper`; y cuantización a q5_1 con `whisper-quantize` del mismo commit. Los pesos no se modifican durante el proceso. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune original.

## Capacidades

- Reconocimiento automático de voz en árabe, orientado específicamente a recitación del Corán.
- Transcripción de audio de 16 kHz mono en formato WAV mediante `whisper-cli` de whisper.cpp.
- Integración en aplicaciones móviles vía `whisper.rn` (React Native) y otros bindings de whisper.cpp.
- Ejecución completamente en dispositivo (on-device), sin necesidad de GPU ni conexión de red.
- Detección y uso de idioma árabe mediante el parámetro `-l ar` o `language: 'ar'`; la model card indica que debe fijarse siempre el idioma a `ar`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio bidireccional ni modo de pensamiento.

## Casos de uso

- Aplicaciones móviles de seguimiento de recitación: integración con `whisper.rn` en React Native para transcribir en tiempo real la recitación del usuario en el dispositivo, sin enviar audio a servidores, gracias a un peso de 59,7 MB y a la ejecución con whisper.cpp.
- Herramientas de memorización (hifz) para estudiantes: transcripción de versos recitados para comparar con el texto esperado y detectar omisiones o sustituciones de palabras, aprovechando que el modelo está afinado sobre recitación coránica.
- Transcripción offline en dispositivos de bajo consumo: despliegue en Raspberry Pi, móviles de gama media o sistemas embebidos donde no hay GPU y el presupuesto de memoria es reducido.
- Procesamiento por lotes de grabaciones de recitadores: uso de `whisper-cli` en pipelines locales para transcribir archivos WAV de 16 kHz mono de recitaciones de referencia, como en la prueba de humo con Husary y Alafasy.
- Indexación y búsqueda de audio coránico: transcripción previa de archivos de audio para generar índices de texto buscables en aplicaciones de estudio o archivos de recitaciones.
- Verificación de contenido en plataformas de audio: transcripción automática de recitaciones subidas por usuarios para moderación o etiquetado, con la advertencia de que no evalúa tajwid.
- Prototipado y evaluación de ASR en árabe: base ligera para comparar cuantizaciones o para construir demostraciones de ASR en árabe sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card incluye únicamente una prueba de humo, que el propio autor califica como no evaluativa: 4 versos (Al-Baqarah 2:4 y Al-Qadr 97:1–3) de dos recitadores de EveryAyah, con el siguiente resultado:

| Recitador | Versos | Palabras reconocidas |
|---|---|---|
| Husary (ritmo de enseñanza) | 2:4, 97:1–3 | 28 / 28 |
| Alafasy | 2:4, 97:1–3 | 28 / 28 |

El autor advierte de que se espera menor precisión en recitaciones de aprendices, grabaciones ruidosas o con micrófonos de teléfono, y en versos fuera de esa pequeña muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ggml q5_1 ocupa 59,7 MB, por lo que la huella de memoria es del orden de decenas de MB más las estructuras de inferencia de whisper.cpp.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecución en CPU y en dispositivo.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del fichero; también en CPU y en dispositivos móviles.
- Opciones de despliegue: `whisper.cpp` (CLI `whisper-cli`), `whisper.rn` para React Native y otros bindings de whisper.cpp. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ilynass01/rattil` (este modelo) | ~74 M (Whisper base) | 30 s de audio; 448 posiciones de decoder | Prueba de humo 28/28 palabras en 4 versos; sin benchmarks | Apache 2.0 | Hugging Face, ggml q5_1, 59,7 MB |
| `tarteel-ai/whisper-base-ar-quran` | ~74 M (Whisper base) | 30 s de audio; 448 posiciones de decoder | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, pesos PyTorch |
| `openai/whisper-base` | ~74 M | 30 s de audio; 448 posiciones de decoder | No disponible en la información proporcionada | MIT | Hugging Face y repositorio de OpenAI |

La comparativa se limita a los modelos citados en la información disponible; no se han encontrado otros modelos comparables documentados en ella.

## Limitaciones y advertencias

- El modelo transcribe palabras, pero no evalúa tajwid: no puede determinar si se aplicó correctamente una regla como la longitud de madd o la ghunna.
- La cuantización q5_1 puede reducir la precisión respecto a los pesos originales en PyTorch.
- La precisión esperada es menor en recitaciones de aprendices, grabaciones ruidosas o con micrófonos de teléfono.
- La prueba de humo se limita a 4 versos y 2 recitadores; no constituye una evaluación representativa.
- El modelo está especializado en árabe coránico y debe fijarse el idioma a `ar`; no se documenta soporte para otros idiomas ni para árabe conversacional general.
- La conversión modifica `max_length` en la configuración local para que whisper.cpp cargue el fichero; los pesos no cambian, pero el fichero resultante no es directamente intercambiable con el formato PyTorch original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original de `tarteel-ai/whisper-base-ar-quran` para los datos de entrenamiento, el uso previsto y las limitaciones conocidas del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilynass01/rattil
- Modelo original: https://huggingface.co/tarteel-ai/whisper-base-ar-quran
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- whisper.rn: https://github.com/mybigday/whisper.rn
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Corpus de audio EveryAyah: https://everyayah.com
