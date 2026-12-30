# Kshitij271/ShunyaVoice-v1

## Resumen

ShunyaVoice-v1 es un modelo de síntesis de voz (text-to-speech) open source desarrollado por Kshitij271, entrenado desde cero en su mayor parte con Google Colab. Su objetivo es ofrecer una voz expresiva, multilingüe y muy ligera (aproximadamente 86 MB en total) que pueda ejecutarse en CPU en un ordenador convencional, sin necesidad de GPU. Soporta inglés, hindi y marathi, y permite cambiar la emoción, el estilo de locución y la voz (masculina o femenina) dentro de una misma línea mediante etiquetas de texto.

El sistema no es un transformer generativo de audio único, sino un pipeline de tres componentes: un modelo de flow matching para texto a espectrograma mel (AcousticFlowV1), un vocoder basado en Vocos que convierte el espectrograma en audio a 24 kHz (Vocos37V5) y un modelo pequeño de prosodia y ritmo (ProsodyFlowV1). Publicado el 27 de diciembre de 2026 bajo licencia Apache 2.0 con pesos en PyTorch, es relevante ahora por su tamaño mínimo, su soporte nativo de emociones controlables y su foco en lenguas indoarias poco cubiertas por sistemas TTS abiertos de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de flow matching (texto a mel) + vocoder Vocos + modelo de prosodia |
| Parámetros totales | ~43,1 M (29,6 M acoustic flow + 11,3 M vocoder + 2,2 M prosody) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en), hindi (hi), marathi (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`voice.pt`, `vocoder.pt`, `melody.pt`) |

## Arquitectura y entrenamiento

El modelo se descompone en tres módulos: `AcousticFlowV1` (29,6 M parámetros, 59 MB) genera el espectrograma mel mediante flow matching; `Vocos37V5` (11,3 M parámetros, 23 MB) actúa como vocoder para producir audio a 24 kHz; y `ProsodyFlowV1` (2,2 M parámetros, 4 MB) decide melodía y timing. El pipeline completo está pensado para inferencia en CPU, con una opción `--fast` que sacrifica algo de calidad para reducir el número de pasos.

El entrenamiento se realizó desde cero por el autor. Los datos de inglés provienen de HiFi-TTS, LibriTTS-R, VCTK (CC BY 4.0) y CREMA-D (ODbL 1.0); para hindi y marathi se usó el dataset Rasa de AI4Bharat (CC BY 4.0). El alineamiento temporal de los clips de hindi y marathi se obtuvo con el aligner MMS_FA de Meta (CC BY-NC 4.0). No se documentan fase de RLHF ni DPO, número de tokens de entrenamiento ni composición exacta de los splits.

## Capacidades

- Generación de voz a 24 kHz en inglés, hindi y marathi con voces masculina y femenina.
- Control emocional en mitad de una línea mediante etiquetas `[neutral]`, `[happy]`, `[excited]`, `[sad]`, `[tearful]`, `[angry]`, `[fearful]`, `[disgusted]`, `[surprised]`, `[worried]`, `[tender]`, `[thoughtful]`, `[curious]`, `[confident]`, `[embarrassed]` y `[nervous]`.
- Modificadores de intensidad (`[very happy]`, `[slightly sad]`) y de estilo de locución (`[whisper]`, `[slow]`, `[fast]`, `[soft]`, `[loud]`, `[stammering]`, `[normal]`).
- Control de pausas y respiraciones (`[breath]`, `[pause]`) y cambio de voz (`[male]`, `[female]`).
- Ejecución en CPU sin GPU, con opción `--fast` para mayor velocidad.
- No se documentan capacidades de tool calling, agentes, visión, audio-audio ni razonamiento multi-paso.

## Casos de uso

- Audiolibros y narración multilingüe: el control emocional por etiquetas permite alternar narración neutra y pasajes expresivos en inglés, hindi y marathi con un único modelo pequeño.
- Locución para contenidos en hindi y marathi: útil para medios, podcasts o vídeos donde el soporte abierto de estas lenguas es limitado.
- Sistemas de accesibilidad en CPU: avisos, lectores de pantalla y asistentes embebidos que requieren TTS sin hardware dedicado.
- Prototipado de asistentes conversacionales: generación rápida de audio para bots en hindi, marathi o inglés en entornos de desarrollo sin GPU.
- Doblaje y previsualizaciones de guion: los cambios de emoción dentro de una misma línea permiten ensayar el tono antes de una grabación real.
- Generación de datasets sintéticos: producción de pares texto-audio etiquetados con emoción para entrenar clasificadores de emoción o para aumentación de datos.
- Pruebas de UX y demos en Colab: el notebook gratuito con CPU es suficiente para generar muestras en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: insignificante; con ~43 M parámetros el modelo ocupa alrededor de 86 MB en disco y puede ejecutarse en RAM en CPU.
- GPU recomendadas: no requiere GPU; en caso de usarla, cualquier GPU consumer (por ejemplo RTX 3060 o superior) será ampliamente suficiente.
- Cabe en GPU consumer: sí, sin problema, y también en CPU y entornos Colab con runtime CPU gratuito.
- Opciones de despliegue: inferencia PyTorch mediante el script `shunya.py` o la clase `shunya.Shunya` del repositorio GitHub, y notebook de Colab oficial. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor menciona una opción `--fast` para acelerar la generación con menor calidad.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible; no obstante, se incluyen alternativas abiertas de la misma categoría sobre las que no hay datos comparativos publicados en la model card.

| Modelo | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| ShunyaVoice-v1 | ~43,1 M | en, hi, mr | Apache 2.0 (con caveat por MMS_FA) | Control emocional por etiquetas, ejecución en CPU |
| Coqui TTS (XTTS-v2) | No disponible | Multilingüe | No disponible | Referencia abierta popular; sin datos comparativos aquí |
| Piper | Decenas de millones por voz | Multilingüe | MIT (según voces) | Enfoque en voces fijas, sin control emocional documentado |
| Meta MMS | Cientos de millones | Muy multilingüe | No disponible | Aligner de MMS_FA usado en el entrenamiento, no comparativa directa |

## Limitaciones y advertencias

- Calidad de voz imperfecta: el autor reconoce un tono robótico en varias locuciones.
- Pronunciación errónea de nombres propios y palabras desconocidas (por ejemplo, "ChatGPT") y de neologismos.
- No puede reír, llorar ni cantar.
- Algunas emociones (worried, embarrassed) se obtienen mezclando estados básicos y suenan más toscas.
- Cobertura lingüística limitada a en, hi y mr; no hay datos sobre su comportamiento fuera de estas lenguas.
- Caveat de licencia relevante para uso comercial: el alineamiento de hindi y marathi se realizó con MMS_FA, bajo CC BY-NC 4.0 (no comercial). Aunque no está empaquetado en el modelo, el autor advierte que debe revisarse antes de usar ShunyaVoice en productos de pago.
- No se publican métricas de calidad (MOS, WER, similitud de locutor) ni la existencia de evaluaciones de sesgo.
- Modelo muy reciente con 0 descargas y 0 likes en el momento de redactar: madurez y soporte inciertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kshitij271/ShunyaVoice-v1
- Repositorio de código: https://github.com/Kshitij2703/Shunya-audio
- Notebook de demostración (Colab): https://colab.research.google.com/github/Kshitij2703/Shunya-audio/blob/main/demo_colab.ipynb
- Dataset HiFi-TTS: https://www.openslr.org/109/
- Dataset LibriTTS-R: https://www.openslr.org/141/
- Dataset VCTK: https://datashare.ed.ac.uk/handle/10283/3443
- Dataset CREMA-D: https://github.com/CheyneyComputerScience/CREMA-D
- Dataset Rasa (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Rasa
- Aligner MMS_FA: https://docs.pytorch.org/audio/2.8.0/generated/torchaudio.pipelines.MMS_FA.html
