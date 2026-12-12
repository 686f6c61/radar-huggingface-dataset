# NbAiLab/nordlyd-forcedaligner-qwen06b-dec26preview

## Resumen

Nordlyd Forced Aligner Qwen 0.6b (preview de diciembre de 2026) es un modelo de alineamiento forzado de audio y transcripcion para noruego, desarrollado por la Biblioteca Nacional de Noruega (NbAiLab). Su funcion es tomar una grabacion de voz y una transcripcion ya existente y asignar a cada palabra su marca temporal exacta de inicio y fin. Se presenta como parte de la familia Nordlyd de modelos de voz del mismo organismo y se apoya en el modelo base Qwen/Qwen3-ForcedAligner-0.6B.

El modelo tiene 917.728.896 parametros almacenados en safetensors (aproximadamente 0,6 B en la nomenclatura comercial), un repositorio de 3,7 GB y una licencia Apache 2.0. Trabaja con audio mono a 16 kHz y resolucion de clasificacion de 80 ms por fotograma, con un techo nativo de 300 segundos por segmento y troceado para grabaciones mas largas. Esta etiquetado con el idioma noruego (`no`) y la libreria `qwen-asr`.

Es relevante porque cubre una tarea concreta y poco servida en el ecosistema abierto: el alineamiento a nivel de palabra para noruego con robustez frente a errores de transcripcion y variantes morfologicas. La model card lo marca explicitamente como version de revision, no apta para produccion, y ofrece dos modos de inferencia: el `argmax` estandar de `qwen-asr` o un decodificador Viterbi monotono incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ForcedAligner (clasificador por fotogramas sobre backbone tipo transformer; detalles completos no disponibles) |
| Parametros totales | 917.728.896 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; ventana nativa de audio de 300 s (techo del clasificador 399,92 s) |
| Tipos de cuantizacion | no disponible (repo en safetensors; la evaluacion usa cuantizacion temporal de 80 ms, no de pesos) |
| Idiomas soportados | Noruego (`no`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ForcedAligner-0.6B, un alineador que clasifica fotogramas de audio con una resolucion de 80 ms y `classify_num = 5000`. Sobre esa base, NbAiLab ha realizado un ajuste fino orientado a noruego, con entrenamiento extendido hasta los 300 segundos de audio por muestra (frente a los 180 s de la preview de noviembre de 2026), lo que mejora el alineamiento en grabaciones de 3 a 5 minutos. La model card menciona tambien entrenamiento con variantes morfologicas noruegas estrictas uno a uno (por ejemplo, formas como *jenta/jenten* o *kasta/kastet*) para reducir descartes falsos cuando la ortografia de la transcripcion no coincide con la inflexion hablada.

Como innovacion destacable, el repositorio incluye `viterbi_decode.py`, un decodificador de programacion dinamica exacto y monotono que se puede activar con un parche de una linea (`enable_viterbi(aligner)`) y que fuerza marcas temporales globalmente no decrecientes. El modelo tambien incorpora deteccion de alucinaciones mediante marcas de duracion cero (`start_time == end_time`), pensadas para senalar palabras no alineadas o insertadas por error. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Alineamiento forzado de palabras sobre una transcripcion noruega existente, devolviendo `start_time` y `end_time` en segundos.
- Procesamiento de audio mono a 16 kHz desde ruta local, URL o tupla `(waveform, sr)`.
- Alineamiento nativo de segmentos de hasta 300 segundos y troceado para grabaciones mas largas.
- Deteccion de alucinaciones y palabras no alineadas mediante marcas de duracion cero.
- Robustez ante errores de transcripcion del ASR: la evaluacion incluye suites sinteticas de inserciones de una palabra, rafagas de 2 a 3 palabras y omisiones.
- Robustez morfologica ante variantes ortograficas del noruego.
- Dos modos de decodificacion: `argmax` estandar de `qwen-asr` y Viterbi monotono exacto.
- Integracion con el ASR Nordlyd (Transformers o vLLM) para anadir marcas temporales a un pipeline de transcripcion.
- Capacidades de tool calling, agentes, vision o audio generativo: no disponibles; el modelo esta especializado exclusivamente en alineamiento.

## Casos de uso

- Subtitulado y transcripcion sincronizada: dado un audio noruego y su transcripcion, el modelo produce marcas de inicio y fin por palabra, lo que permite generar subtitulos con temporizacion precisa a partir de una transcripcion ya validada.
- Pipeline ASR mas alineamiento: combinado con Nordlyd ASR, se puede transcribir primero y alinear despues para obtener transcripciones con marcas temporales de nivel de palabra en una sola cadena de procesamiento.
- Analisis linguistico y corpus orales: la Biblioteca Nacional de Noruega y equipos de investigacion pueden alinear entrevistas o grabaciones de archivo para construir corpus con tiempos por palabra, utiles en fonetica y linguistica de corpus.
- Anotacion en herramientas como Praat: la model card describe la inspeccion de la salida en Praat, lo que encaja con flujos de trabajo de fonetica que necesitan limites de palabra para analisis acustico.
- Control de calidad de transcripciones: las marcas de duracion cero permiten detectar palabras alucinadas o no presentes en el audio, lo que sirve para auditar transcripciones automaticas antes de publicarlas.
- Investigacion sobre robustez del alineamiento: las suites sinteticas de errores (inserciones, rafagas y omisiones) hacen del modelo un banco de pruebas para estudiar como afectan los errores del ASR al alineamiento.
- Procesamiento de grabaciones largas: con troceado, se pueden alinear sesiones de 3 a 5 minutos o mas, como discursos parlamentarios o programas de radio, manteniendo la precision que la model card reporta para ese rango.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion sobre el dataset NbAiLab/nb-asr-forced-alignment-evaluation (`nbtale_test`, 499 clips de habla leida verificados por humanos; `rundkast_test`, 500 clips parlamentarios y de difusion; `whisperx_test_clean464`, 464 clips de difusion ruidosa) y suites sinteticas. La tabla completa de resultados no esta disponible en la informacion proporcionada; los datos citados en el texto de la model card son los siguientes.

| Metrica | Valor reportado |
|---|---|
| Precision exacta en bin de 80 ms, audio de 180-300 s (`argmax` / `+ Viterbi`) | 67,66 % / 68,37 % (frente a 46,58 % en nov26preview) |
| Precision dentro de ±80 ms, audio de 180-300 s | 95,91 % (frente a 71,80 %) |
| Error absoluto medio, audio de 180-300 s | 0,400 bins (frente a 7,400) |
| Descartes falsos de palabras reales, audio de 180-300 s | 1,01 % (frente a 15,17 %) |
| NB Tale, coincidencia exacta de limite (`argmax` / Viterbi) | 70,15 % / 70,00 % (frente a 64,61 %) |
| Rundkast, coincidencia exacta de limite (`argmax` / Viterbi) | 73,71 % / 73,67 % |
| Limites de palabra dentro de ±80 ms (NB Tale / Rundkast) | 95,3 %-96,4 % |
| Descartes falsos de palabras reales (NB Tale / Rundkast) | 0,26 % / 0,46 % |
| F1 de deteccion de alucinacion de 1 palabra insertada | 91,07 % (frente a 83,49 %) |
| F1 de rafagas de 2-3 palabras insertadas | 96,96 % (frente a 85,67 %) |

No se dispone de comparaciones con modelos de alineamiento de terceros en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 917,7 M de parametros, los pesos en precision completa rondan 1,8 GB en bf16/fp16 y alrededor de 0,5-0,9 GB en cuantizaciones de 4-8 bits; el repositorio ocupa 3,7 GB, por lo que conviene reservar espacio adicional para el runtime y el audio.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia bastar para inferencia en bf16; una RTX 4090 o A100/H100 ofrecen margen amplio y mejor throughput en lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se disponga de suficiente VRAM para el modelo y los buffers de audio.
- Opciones de despliegue: la libreria `qwen-asr` (modo `argmax` sin codigo adicional) y el decodificador Viterbi incluido; la model card menciona integracion con Transformers y vLLM para el ASR Nordlyd. Soporte explicito de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana de audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nordlyd Forced Aligner Qwen 0.6b (dec26preview) | 917,7 M | 300 s nativos, troceado para mas | Alineamiento forzado en noruego | Apache 2.0 | Publico en Hugging Face |
| Nordlyd Forced Aligner Qwen 0.6b (nov26preview) | 917,7 M (misma base) | 180 s nativos | Alineamiento forzado en noruego | Apache 2.0 | Publico en Hugging Face |
| Qwen/Qwen3-ForcedAligner-0.6B | 0,6 B | no disponible | Alineamiento forzado (multilingue segun modelo base) | no disponible en la informacion | Publico en Hugging Face |

La comparativa con alineadores de otros ecosistemas (por ejemplo, Montreal Forced Aligner o WhisperX) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Version de revision: la model card indica explicitamente que el modelo es solo para revision y que nunca debe usarse en produccion.
- Ambito linguistico limitado: solo noruego; no se han publicado capacidades para otras lenguas.
- Ventana nativa de 300 s: las grabaciones mas largas requieren troceado y las marcas temporales pueden degradarse en los extremos.
- Riesgo de alucinacion y de descartes falsos: aunque la preview reduce estos errores, siguen existiendo; las marcas de duracion cero deben interpretarse con cautela.
- Dependencia de la transcripcion: la calidad del alineamiento depende de que la transcripcion sea razonablemente fiel al audio; errores graves del ASR pueden propagarse.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos de la Biblioteca Nacional de Noruega, la cobertura de acentos y registros puede ser desigual.
- Licencia Apache 2.0: permite uso comercial, pero la advertencia de preview desaconseja su uso en produccion.
- Requiere audio mono a 16 kHz; otras frecuencias de muestreo o canales multiples necesitan preprocesado.
- No se dispone de informacion sobre latencia, throughput ni cuantizaciones de pesos soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-forcedaligner-qwen06b-dec26preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6b
- ASR Nordlyd: https://huggingface.co/NbAiLab/nordlyd-asr-qwen0.6b-dec26preview
- Demo interactiva: https://ai.nb.no/asr-demo
- Dataset de evaluacion: https://huggingface.co/datasets/NbAiLab/nb-asr-forced-alignment-evaluation
- Preview anterior: https://huggingface.co/NbAiLab/nordlyd-forcedaligner-qwen06b-nov26preview
