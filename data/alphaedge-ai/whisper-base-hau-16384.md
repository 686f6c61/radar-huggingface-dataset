# alphaedge-ai/whisper-base-hau-16384

## Resumen

`alphaedge-ai/whisper-base-hau-16384` es una version recortada (*trimmed*) de `openai/whisper-base`, el modelo de reconocimiento automatico del habla (ASR) de OpenAI publicado en 2022. El autor, alphaedge-ai, ha aplicado la tecnica de *trimming* de vocabulario para especializar el modelo en hausa (`ha`), reduciendo el vocabulario de 51.865 a 16.384 tokens y el numero de parametros de 72,6 M a 54,4 M (un 25,02 % menos).

El modelo mantiene la arquitectura encoder-decoder Transformer de Whisper y la licencia Apache 2.0 del original. Su relevancia practica es directa: ocupa menos memoria y es mas ligero de desplegar que el `whisper-base` completo, a costa de perder cobertura en idiomas distintos del hausa. Es un caso de estudio de como el recorte de vocabulario permite adaptar modelos ASR multilingues a un idioma concreto sin reentrenar los pesos del encoder ni del decoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 54.427.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hausa (`ha`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-base`: un encoder convolucional seguido de un transformer encoder y un transformer decoder con atencion cruzada, entrenado originalmente por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356). El proceso de *trimming* no reentrena los pesos del modelo base; lo que hace es eliminar del vocabulario los tokens poco frecuentes en hausa y quedarse con 16.384 entradas, lo que reduce la matriz de embeddings y la proyeccion de salida del decoder.

La seleccion de tokens se realizo con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, segun indica la model card. La reduccion de vocabulario es del 68,41 % (de 51.865 a 16.384 tokens) y la reduccion de parametros totales del 25,02 %. No se documenta en la informacion disponible ningun ajuste fino adicional, RLHF ni datos de audio etiquetados en hausa.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en hausa.
- Traduccion de audio a texto en el formato estandar de Whisper (tarea `transcribe`; la tarea `translate` no se menciona en la model card).
- Procesamiento de audio a 16 kHz, con ventanas de 30 segundos propias de Whisper.
- Integracion directa con `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline("automatic-speech-recognition")`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones y entrevistas en hausa: el modelo convierte audio de 16 kHz en texto con un pipeline de `transformers`, adecuado para generar actas o subtitulos en entornos con recursos limitados.
- Subtitulado de contenido audiovisual en hausa: al ser un modelo de 54 M de parametros, puede ejecutarse en CPU o GPU de gama baja para generar subtitulos en lotes.
- Procesamiento de llamadas de atencion al cliente: integrado en un backend que recibe audio telefónico resampleado a 16 kHz y devuelve la transcripcion para analisis posterior.
- Archivado y busqueda de audio historico en hausa: transcripcion masiva de grabaciones para indexar y permitir busqueda por texto.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones de referencia para estudios de hausa o para ampliar datasets de ASR de bajos recursos.
- Despliegue en el borde (edge): al ocupar aproximadamente 0,1 GB en el repositorio, es viable en dispositivos con poca memoria o en contenedores pequenos dentro de pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia comportarse de forma similar al original" y que puede no funcionar bien en otros idiomas, pero no aporta cifras de WER, MMLU ni de ningun otro conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 54,4 M de parametros en fp32 el modelo ocupa aproximadamente 0,22 GB de pesos, y en fp16 alrededor de 0,11 GB, mas el overhead de activaciones y del pipeline.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM.
- Opciones de despliegue: `transformers` (pipeline oficial), endpoints de Hugging Face; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-base-hau-16384` | 54,4 M | Ventanas de 30 s (Whisper) | Hausa | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | 72,6 M | Ventanas de 30 s | Multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 244 M | Ventanas de 30 s | Multilingue | Apache 2.0 | Hugging Face |

Frente a `openai/whisper-base`, el modelo recortado reduce parametros un 25,02 % y vocabulario un 68,41 %, pero pierde cobertura multilingue. Frente a `openai/whisper-small`, es aproximadamente 4,5 veces mas pequeno, aunque tambien con menor capacidad y sin evaluacion comparativa publicada. No se dispone de datos de rendimiento (WER) para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en hausa, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- No hay benchmarks publicados que confirmen que el rendimiento en hausa iguale al de `whisper-base`; la model card solo lo sugiere.
- Riesgo de alucinacion propio de Whisper en audio ruidoso, silencios largos o dominios no vistos.
- La seleccion de tokens se baso en texto (fineweb-2), no en audio etiquetado en hausa; puede haber desajuste entre el vocabulario recortado y la distribucion real del habla.
- No se documenta cuantizacion ni soporte para motores de inferencia alternativos (llama.cpp, vLLM, Ollama).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de *mining*.
- El modelo no esta evaluado para tareas distintas de ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-hau-16384
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
