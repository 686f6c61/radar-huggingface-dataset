# Amjad-Hamidi/whisper-tiny-5accents-Amjad

## Resumen

Whisper-tiny-5accents-Amjad es un modelo de reconocimiento automatico del habla (ASR) obtenido mediante ajuste fino de `openai/whisper-tiny` sobre un corpus unificado de ingles con cinco acentos distintos. Lo desarrolla Amjad Hamidi en el marco de la asignatura EE5C04 (Foreign Accent English ASR) del Trinity College Dublin, y su proposito es mitigar el desajuste acustico y los fallos de deteccion automatica de idioma que los sistemas ASR preentrenados muestran ante habla con acento marcado.

El modelo emplea la arquitectura original de Whisper: un transformer encoder-decoder de tipo seq2seq con 37,7 millones de parametros, disenado para transcribir audio de 16 kHz en fragmentos de 30 segundos. El ajuste fino se realizo durante 2.000 pasos sobre 9.806 muestras de entrenamiento y 2.484 de test, cubriendo acentos nativos (canadiense, indio) y no nativos (espanol, portugues, ruso) del ingles.

Su relevancia practica radica en la mejora medida del WER: el modelo base pasa de errores superiores al 40 % en la mayoria de acentos (y del 126 % en el caso hispanohablante) a valores entre el 9,91 % y el 17,13 % tras el ajuste. Es, por tanto, una pieza util para prototipos de transcripcion de bajo coste en entornos con diversidad acentual, aunque su tamano reducido limita la calidad frente a variantes mayores de la familia Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por fragmento (arquitectura Whisper); longitud de texto de salida no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (con acentos canadiense, indio, espanol, portugues y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura de `openai/whisper-tiny`: un encoder que procesa espectrogramas mel de 80 canales sobre ventanas de 30 segundos y un decoder autorregresivo que genera tokens de transcripcion, con atencion cruzada entre ambos bloques. No se introducen modificaciones estructurales; el trabajo es exclusivamente de ajuste fino supervisado sobre el checkpoint preentrenado.

El entrenamiento se realizo durante 2.000 pasos con learning rate 1e-5, batch size 2 por dispositivo, acumulacion de gradiente de 1 paso, 500 pasos de warmup, optimizador AdamW y FP16 con gradient checkpointing. El dataset combina cinco subconjuntos de `naharte`: `canadian_english`, `indian_english`, `spanish_english`, `portuguese_english` y `russian_english`, sumando 9.806 muestras de entrenamiento y 2.484 de test. No se documenta el numero total de tokens de audio ni el uso de RLHF o DPO; se trata de aprendizaje supervisado clasico con etiquetas de transcripcion.

## Capacidades

- Transcripcion de voz a texto en ingles para habla con acento nativo y no nativo.
- Reconocimiento robusto en acentos que el modelo base fallaba gravemente (especialmente ingles con acento espanol).
- Generacion de transcripciones en formato texto plano mediante el pipeline `automatic-speech-recognition` de transformers.
- Procesamiento de audio en fragmentos de hasta 30 segundos por inferencia.
- Capacidad multilingue limitada: el ajuste se ha realizado solo sobre ingles acentuado; el resto de idiomas del modelo base no se ha validado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de entrada mas alla del ASR ni modos de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y entrevistas con participantes de distintos origenes: el ajuste reduce el WER en acentos no nativos del 126 % al 11,59 % en el caso hispanohablante, lo que permite usar el modelo en entornos laborales multiculturales donde el modelo base resultaba inutilizable.
- Subtitulado automatico de contenido audiovisual con hablantes de ingles indio o canadiense: el WER baja a 9,91 % y 17,13 % respectivamente, suficiente para generar subtitulos revisables en produccion de bajo coste.
- Prototipado rapido de asistentes de voz en dispositivos con recursos limitados: con 37,7 millones de parametros y pesos en safetensors de aproximadamente 0,6 GB, cabe en GPUs de consumo y en CPU para inferencia por lotes.
- Evaluacion academica de tecnicas de adaptacion de dominio en ASR: sirve como referencia reproducible de ajuste fino sobre corpus acentuados con hiperparametros documentados.
- Preprocesado de corpus de audio para entrenamiento de modelos mayores: transcripcion automatica de grabaciones con acentos diversos para generar pseudoetiquetas.
- Sistemas de atencion al cliente con hablantes no nativos: transcripcion de llamadas de soporte donde el acento del usuario degradaba el reconocimiento del modelo original.
- Investigacion sobre sesgo acentual en ASR: comparacion directa entre el modelo base y el ajustado con las mismas particiones de test.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Acento | Grupo | WER base (preentrenado) | WER ajustado (2.000 pasos) |
|---|---|---|---|
| Ingles canadiense | Nativo | 41,04 % | 17,13 % |
| Ingles indio | Nativo | 41,82 % | 9,91 % |
| Ingles espanol | No nativo | 126,27 % | 11,59 % |
| Ingles portugues | No nativo | 38,81 % | 11,97 % |
| Ingles ruso | No nativo | 41,29 % | 10,42 % |
| Agregado AESRC | — | no disponible | 11,90 % |

Evolucion del entrenamiento:

| Paso | Training loss | Validation loss | WER |
|---|---|---|---|
| 1.000 | 0,3542 | 0,2788 | 13,31 % |
| 2.000 | 0,3213 | 0,2493 | 11,90 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 100-150 MB para los pesos (37,7 M de parametros), mas overhead de activaciones y del procesador de audio; el repo completo ocupa 0,6 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia por lotes de baja latencia.
- GPU recomendadas para produccion: T4, L4 o A10 para throughput moderado; A100/H100 solo si se agrupan muchas peticiones concurrentes.
- Opciones de despliegue: transformers con `WhisperForConditionalGeneration`, pipeline `automatic-speech-recognition`, y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no se proporcionan en el repo); vLLM no soporta ASR de Whisper de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en decenas de milisegundos por fragmento de 30 segundos en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER (ingles acentuado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amjad-Hamidi/whisper-tiny-5accents-Amjad | 37,7 M | 30 s | 11,90 % (AESRC, declarado) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 37,7 M | 30 s | 38,81-126,27 % segun acento (linea base del autor) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | 30 s | no disponible en la informacion | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 30 s | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparacion con `whisper-base` y `whisper-small` no puede cuantificarse con los datos disponibles; en terminos de arquitectura y licencia son alternativas directas, pero no hay mediciones de WER sobre AESRC publicadas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de estudiante desarrollado para una asignatura; no ha pasado por un proceso de validacion industrial ni de red teaming.
- Los WER declarados no estan verificados de forma independiente (`verified: false` en el model-index).
- El ajuste cubre solo cinco acentos concretos del ingles; el rendimiento en otros acentos o en habla espontanea no esta documentado y puede degradarse.
- El modelo base `whisper-tiny` tiene una tasa de alucinacion conocida en audio con ruido o silencios largos; el ajuste fino no corrige este comportamiento.
- Riesgo de sesgo acentual residual: los acentos nativos (canadiense, indio) presentan WER mas alto que algunos no nativos, lo que sugiere un ajuste desigual entre subconjuntos.
- No se documentan limitaciones de contexto mas alla de la ventana de 30 segundos propia de Whisper; audios mas largos requieren segmentacion manual.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo con datos propios antes de desplegarlo en produccion.
- El corpus de entrenamiento (9.806 muestras) es pequeno, lo que aumenta el riesgo de sobreajuste a las condiciones acusticas de `naharte`.

## Enlaces

- Hugging Face: https://huggingface.co/Amjad-Hamidi/whisper-tiny-5accents-Amjad
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio de transformers: https://github.com/huggingface/transformers
- Dataset canadiense: https://huggingface.co/datasets/naharte/canadian_english
- Dataset indio: https://huggingface.co/datasets/naharte/indian_english
- Dataset espanol: https://huggingface.co/datasets/naharte/spanish_english
- Dataset portugues: https://huggingface.co/datasets/naharte/portuguese_english
- Dataset ruso: https://huggingface.co/datasets/naharte/russian_english
