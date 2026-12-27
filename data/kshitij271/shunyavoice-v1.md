# Kshitij271/ShunyaVoice-v1

## Resumen

ShunyaVoice v1 es un modelo de síntesis de voz (text-to-speech) multilingüe desarrollado por el usuario Kshitij271 y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un sistema ligero de aproximadamente 42 millones de parámetros (unos 83 MB en FP16) entrenado desde cero con datasets considerados comercialmente seguros (`CC-BY-4.0` y `ODbL 1.0`), sin pesos preentrenados de terceros. Cubre tres idiomas (inglés, hindi y maratí) con voces masculina y femenina en cada uno, lo que suma seis voces.

La propuesta diferencial es que funciona íntegramente en CPU con PyTorch puro, sin necesidad de GPU, lo que lo hace relevante para despliegues en entornos con recursos limitados, aplicaciones de escritorio y sistemas embebidos. Combina un generador acústico de flow-matching condicional (79 fonemas, 29,6M de parámetros), un vocodificador iSTFT ConvNeXt a 24 kHz (11,3M de parámetros) y un módulo ligero de melodía y timing (2,2M de parámetros).

Su rasgo más llamativo es el soporte de etiquetas en línea para mezclar emociones y voces dentro de una misma frase (`[happy]`, `[sad]`, `[whisper]`, `[male]`, `[female]`, etc.), algo poco común en modelos de este tamaño y orientados a CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Condicional flow-matching mel generator + vocoder iSTFT ConvNeXt + add-on de prosodia (flow-matching) |
| Parámetros totales | ~42M (29,6M + 11,3M + 2,2M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (pesos publicados); INT8 ONNX planificado para v1.2 |
| Idiomas soportados | Inglés (`en`), hindi (`hi`), maratí (`mr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`voice.pt` 59 MB, `vocoder.pt` 22 MB, `melody.pt` 4,2 MB) |

## Arquitectura y entrenamiento

El modelo se descompone en tres módulos independientes. `AcousticFlowV1` (29,6M parámetros) es un generador de mels condicional basado en flow-matching con un inventario de 79 fonemas compartido entre los tres idiomas. `Vocos37V5` (11,3M parámetros) es un vocodificador iSTFT con bloques ConvNeXt y periodicidad 4×-COLA que sintetiza audio a 24 kHz. `ProsodyFlowV1` (2,2M parámetros) añade melodía y timing mediante flow-matching ligero.

Según la model card, el entrenamiento se realizó desde cero ("clean-room") exclusivamente sobre datasets con licencias comerciales permisivas (`CC-BY-4.0` y `ODbL 1.0`), sin pesos preentrenados de terceros ni datasets con cláusulas NC. No se detalla el número de horas de audio, la composición exacta del dataset ni si hubo etapas de ajuste por preferencias. La síntesis utiliza integración ODE con un modo rápido de 8 pasos en CPU.

## Capacidades

- Síntesis de voz multilingüe en inglés, hindi y maratí, con voces masculina y femenina por idioma.
- Control de emoción en línea mediante etiquetas: `[neutral]`, `[happy]`, `[very happy]`, `[excited]`, `[sad]`, `[tearful]`, `[angry]`, `[fearful]`, `[disgusted]`, `[surprised]`, `[worried]`, `[tender]`, `[thoughtful]`, `[curious]`, `[confident]`, `[embarrassed]`, `[nervous]`.
- Etiquetas de entrega y locutor: `[whisper]`, `[normal]`, `[breath]`, `[pause]`, `[stammering]`, `[male]`, `[female]`, permitiendo cambiar de voz y de estado emocional dentro de una misma frase.
- Modo rápido en CPU con 8 pasos ODE.
- Inferencia íntegra en CPU con PyTorch, sin dependencia de CUDA.
- API de Python (`shunya.Shunya()`, `tts.say(...)`, `shunya.save(...)`) e interfaz de línea de comandos (`shunya.py`).
- Soporte de carga desde repositorio de Hugging Face (`hf_repo="USERNAME/ShunyaVoice-v1"`).
- No soporta tool calling, agentes, visión ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Atención al cliente en hindi y maratí: el modelo sintetiza respuestas en los idiomas locales con voces masculina y femenina, permitiendo asignar un locutor coherente por canal y cambiar a tono empático con `[tender]` o `[worried]` según el contexto de la conversación.
- Sistemas de megafonía y avisos públicos en la India: al ejecutarse en CPU sin GPU, puede desplegarse en hardware de bajo coste para anuncios en estaciones, aeropuertos o comercios, con conmutación de idioma entre inglés, hindi y maratí.
- Audiolibros y narración expresiva: las etiquetas en línea permiten alternar emociones y voces por frase, lo que resulta adecuado para contenido narrativo con diálogos entre personajes.
- Accesibilidad y lectores de pantalla: el bajo consumo de recursos permite integrarlo en aplicaciones de escritorio o móviles para lectura de texto en voz alta sin depender de servicios en la nube.
- Prototipado rápido de asistentes de voz: la API de Python y el modo rápido de 8 pasos ODE facilitan iterar sobre guiones de voz antes de llevar el sistema a producción.
- Generación de locuciones para e-learning: permite producir material formativo en los tres idiomas con control de ritmo mediante `[pause]` y énfasis emocional con etiquetas como `[confident]` o `[curious]`.
- Evaluación de pipelines de TTS en entornos sin GPU: al tener licencia Apache-2.0 y pesos limpios, es adecuado como componente base en investigaciones que requieran trazabilidad de licencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; con ~83 MB de pesos en FP16, el consumo de memoria en CPU es muy bajo (por debajo de 1 GB en la práctica, dato no confirmado en la model card).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. En caso de usar GPU, cualquier tarjeta con soporte PyTorch sería suficiente (no se especifican requisitos).
- Cabe en cualquier consumer GPU por tamaño, aunque el diseño apunta a ejecución en CPU.
- Opciones de despliegue: PyTorch puro (CPU), CLI (`shunya.py`) y API de Python. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI. La model card planifica para v1.2 exportación a ONNX INT8 y WASM para navegador.
- Latencia y throughput: no se publican cifras concretas; el modo `--fast` con 8 pasos ODE se presenta como opción rápida en CPU, pero sin valores de tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Ejecución en CPU | Notas |
|---|---|---|---|---|---|
| ShunyaVoice v1 | ~42M | en, hi, mr | Apache-2.0 | Sí (PyTorch CPU) | Etiquetas de emoción en línea, entrenamiento clean-room |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos alternativos en la información disponible |

## Limitaciones y advertencias

- El modelo se publica con 0 descargas y 0 likes, y fue creado el 27 de diciembre de 2026; no hay evidencia pública de uso en producción ni validación independiente.
- No se han publicado benchmarks objetivos de calidad (MOS, WER, similitud de altavoz), por lo que el rendimiento real es desconocido.
- Solo cubre tres idiomas; fuera de inglés, hindi y maratí no hay soporte garantizado.
- La model card reconoce un "vocoder sheen" (brillo o artefacto del vocodificador) que se corregirá en v1.1, lo que indica limitaciones conocidas de calidad en la versión actual.
- El control de emociones mediante etiquetas es una innovación declarada por el autor sin evaluación publicada de su fidelidad.
- Riesgo de alucinación fonética o prosódica en texto fuera de dominio; no se documentan límites de longitud de entrada.
- Aunque la licencia Apache-2.0 permite uso comercial, la composición exacta de los datasets no se detalla más allá de las menciones a `CC-BY-4.0` y `ODbL 1.0`, por lo que conviene auditar las obligaciones de atribución de esas licencias antes de un despliegue comercial.
- No soporta clonación de voz, tool calling ni entrada de audio; es únicamente un modelo de texto a voz.

## Enlaces

- Hugging Face: https://huggingface.co/Kshitij271/ShunyaVoice-v1
