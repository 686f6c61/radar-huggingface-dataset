# ghostwriter-app/parakeet-ctc-0.6b-gguf

## Resumen

`ghostwriter-app/parakeet-ctc-0.6b-gguf` es una conversion al formato GGUF del modelo de reconocimiento automatico del habla (ASR) `nvidia/parakeet-ctc-0.6b`, publicada por el usuario ghostwriter-app para su uso con la libreria `transcribe.cpp`. El modelo original fue desarrollado conjuntamente por los equipos de NVIDIA NeMo y Suno.ai, y esta pensado para transcripcion de voz en ingles en modo offline, con decodificacion CTC voraz y sin modelo de lenguaje externo.

Se trata de un FastConformer-Large de aproximadamente 608 millones de parametros con una cabeza CTC lineal, lo que lo convierte en el decodificador mas simple y rapido de la familia Parakeet. La relevancia de esta conversion GGUF radica en que permite ejecutar el modelo en CPU y en GPU de consumo mediante `transcribe.cpp`, con cuantizaciones que van desde F32 (2,44 GB) hasta Q4_K_M (469 MB), manteniendo un WER en LibriSpeech test-clean entre 1,84 % y 1,90 %.

El modelo esta limitado al idioma ingles, no soporta streaming, no traduce y no realiza deteccion de idioma. La salida es en minusculas y sin puntuacion. Su licencia es CC-BY-4.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-Large con cabeza CTC lineal |
| Parametros totales | 608.848.897 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de texto) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (para transcribe.cpp); pesos originales en NeMo/Transformers |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-Large, una variante eficiente del Conformer que reduce el coste computacional del encoder mediante subsampling y atencion con pooling, seguido de una cabeza CTC lineal que produce directamente la secuencia de tokens BPE sin decodificador autorregresivo. Esto elimina la necesidad de un modulo de atencion cruzada y de un modelo de lenguaje externo, lo que simplifica el grafo de inferencia y acelera la transcripcion.

El entrenamiento del modelo original fue realizado por NVIDIA NeMo y Suno.ai. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque el modelo esta disenado para transcribir voz en ingles en minusculas. La conversion GGUF se realizo a partir del commit `ad09ba1` del modelo upstream (fijado el 2026-05-10) y se valido contra la referencia NeMo en el commit `42528dd` de transcribe.cpp el 2026-05-10. La decodificacion es CTC voraz sin LM externo.

## Capacidades

- Transcripcion de voz a texto en ingles, offline, con salida en minusculas y sin puntuacion.
- Decodificacion CTC voraz, sin modelo de lenguaje externo, lo que reduce latencia y dependencias.
- Generacion de timestamps a nivel de token (campo `timestamps: token` en la metadata).
- Inferencia en CPU y GPU mediante `transcribe.cpp`, con soporte para backend Metal (Apple Silicon) y Vulkan.
- No soporta streaming (`streaming: false`).
- No soporta traduccion (`translate: false`).
- No realiza deteccion de idioma (`lang_detect: false`).
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM).
- No soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo procesa audio de 16 kHz mono WAV y genera texto en minusculas con timestamps a nivel de token, adecuado para actas y busquedas posteriores en ingles.
- Subtitulado offline de videos en ingles: al ser un modelo no streaming, se ejecuta sobre el archivo completo y produce una transcripcion alineada temporalmente por token, util para generar subtitulos en pipelines de postproduccion.
- Dictado por voz en aplicaciones de escritorio: la cuantizacion Q4_K_M (469 MB) permite integrar el modelo en herramientas locales que transcriben dictado sin conexion, con un WER de 1,90 % en LibriSpeech test-clean.
- Preprocesado de audio para pipelines de NLP: transcripcion de llamadas o podcasts en ingles antes de aplicar analisis de sentimiento, resumen o indexacion, aprovechando el bajo coste de la decodificacion CTC.
- Transcripcion en dispositivos con recursos limitados: la version Q5_K_M (533 MB) o Q4_K_M (469 MB) cabe en CPU y en GPU de consumo, con un RTF de 15,16 en CPU (Ryzen 4750U) y 28,6 en Vulkan sobre el mismo equipo.
- Validacion y comparacion de sistemas ASR: al estar validado contra la referencia NeMo, sirve como baseline reproducible para evaluar otras implementaciones o cuantizaciones en ingles.
- Investigacion en ASR con restricciones de licencia permisiva: la licencia CC-BY-4.0 permite uso comercial y modificacion con atribucion, adecuado para experimentos academicos y prototipos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LibriSpeech test-clean (F32) | WER | 1,87 % |
| LibriSpeech test-clean (F16) | WER | 1,87 % |
| LibriSpeech test-clean (Q8_0) | WER | 1,87 % |
| LibriSpeech test-clean (Q6_K) | WER | 1,84 % |
| LibriSpeech test-clean (Q5_K_M) | WER | 1,87 % |
| LibriSpeech test-clean (Q4_K_M) | WER | 1,90 % |
| FLEURS en (Q8_0) | WER | 5,53 % |
| Referencia NVIDIA (misma particion) | WER | 1,87 % |

| Rendimiento | Backend | RTF |
|---|---|---|
| Apple M4 Max | CPU | 39,5 |
| Apple M4 Max | Metal | 272,42 |
| AMD Ryzen 4750U | CPU | 15,16 |
| AMD Ryzen 4750U | Vulkan | 28,6 |

Los valores de WER en LibriSpeech test-clean corresponden a la particion completa (2.620 enunciados), batch size 1 y timestamps desactivados. El RTF se expresa como factor de tiempo real; valores mas altos indican mayor velocidad de procesamiento respecto a la duracion del audio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el tamano de los pesos GGUF va de 469 MB (Q4_K_M) a 2,44 GB (F32), por lo que la memoria necesaria es del orden del tamano del archivo mas overhead de runtime.
- GPU recomendadas: no se especifican modelos concretos; la model card reporta pruebas en Apple M4 Max con backend Metal y en AMD Ryzen 4750U con Vulkan.
- Cabe en GPU de consumo: si, dado que la cuantizacion Q4_K_M ocupa 469 MB y Q8_0 ocupa 722 MB.
- Opciones de despliegue: `transcribe.cpp` (CLI `transcribe-cli`), compilado desde fuente con CMake; el modelo original puede ejecutarse con NVIDIA NeMo o con Transformers.
- Latencia y throughput: RTF de 39,5 (CPU M4 Max), 272,42 (Metal M4 Max), 15,16 (CPU Ryzen 4750U) y 28,6 (Vulkan Ryzen 4750U). No se reportan valores de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-ctc-0.6b (este, GGUF) | 608,8 M | no aplica (ASR) | 1,87 % (F32) | CC-BY-4.0 | Hugging Face, transcribe.cpp |
| nvidia/parakeet-ctc-0.6b (original) | 608,8 M | no aplica (ASR) | 1,87 % | CC-BY-4.0 | Hugging Face, NeMo, Transformers |
| Otras variantes Parakeet (p. ej. con decodificador RNN-T) | no disponible | no aplica (ASR) | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de la misma categoria para una comparacion cuantitativa completa.

## Limitaciones y advertencias

- Solo soporta ingles; no transcribe otros idiomas ni detecta el idioma del audio.
- No es un modelo de streaming: requiere el audio completo o segmentos cerrados para transcribir.
- No traduce: la salida es unicamente la transcripcion en el idioma de entrada.
- La salida es en minusculas y sin puntuacion, lo que puede requerir postprocesado para textos publicables.
- No incorpora modelo de lenguaje externo, por lo que puede producir errores en palabras homofonas o nombres propios.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla no inglesa; no se reportan tasas especificas.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario conservar el aviso de licencia y el NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-10), por lo que su validacion en produccion es limitada.
- La model card advierte que las cifras sin commit se publicaron antes de registrar la procedencia; la validacion numerica se realizo contra NeMo en el commit `42528dd`.
- Requiere audio de entrada en 16 kHz mono WAV; es necesario convertir otros formatos con ffmpeg antes de la inferencia.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ghostwriter-app/parakeet-ctc-0.6b-gguf
- Modelo base en Hugging Face: https://huggingface.co/nvidia/parakeet-ctc-0.6b
- Commit del modelo base: https://huggingface.co/nvidia/parakeet-ctc-0.6b/commit/ad09ba1
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/42528dd
- Pagina del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-ctc-0.6b.md
- Documentacion de NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentacion de FastConformer en NeMo: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Paper de referencia (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Licencia en el repositorio: https://huggingface.co/handy-computer/parakeet-ctc-0.6b-gguf/blob/main/LICENSE
- NOTICE del repositorio: https://huggingface.co/handy-computer/parakeet-ctc-0.6b-gguf/blob/main/NOTICE
