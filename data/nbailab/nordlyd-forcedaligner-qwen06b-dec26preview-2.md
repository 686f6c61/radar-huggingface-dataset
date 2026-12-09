# NbAiLab/nordlyd-forcedaligner-qwen06b-dec26preview

## Resumen

Nordlyd Forced Aligner Qwen 0.6b (preview de diciembre de 2026) es un modelo de alineamiento forzado de audio y transcripcion para noruego, desarrollado por la Biblioteca Nacional de Noruega (NbAiLab) dentro de la familia de modelos de voz Nordlyd. Su funcion es tomar una grabacion de audio junto con la transcripcion correspondiente y devolver los tiempos exactos de inicio y fin de cada palabra, es decir, la alineacion a nivel de palabra. Se construye mediante fine-tuning del modelo base Qwen/Qwen3-ForcedAligner-0.6B, un transformer de 0,6 mil millones de parametros con una resolucion de trama de 80 ms y un clasificador de 5000 clases.

El modelo resuelve un problema clasico en pipelines de transcripcion: obtener marcas temporales precisas por palabra para subtitulado, analisis fonetico o inspeccion en herramientas como Praat. Ademas incorpora deteccion de alucinaciones mediante marcas de duracion cero (cuando `start_time == end_time` indica una palabra no alineada o alucinada) y un decodificador Viterbi monotono opcional que impone que los tiempos no decrezcan globalmente.

Es relevante ahora porque es una version preview (etiquetada explicitamente como no apta para produccion) que amplia la ventana de entrenamiento hasta 300 segundos nativos y mejora de forma sustancial la alineacion en grabaciones de 3 a 5 minutos, ademas de robustecer el alineamiento frente a variantes morfologicas del noruego. Esta pensado para revisores e investigadores, no para despliegues productivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning de Qwen3-ForcedAligner-0.6B, tarea de clasificacion de alineamiento con resolucion de trama de 80 ms) |
| Parametros totales | 917.728.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana nativa de audio entrenada hasta 300 s; techo duro del clasificador 399,92 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; evaluado con cuantizacion de 80 ms por trama, no de pesos) |
| Idiomas soportados | Noruego (`no`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `qwen-asr`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-ForcedAligner-0.6B, un transformer de aproximadamente 918 millones de parametros que formula el alineamiento forzado como una tarea de clasificacion sobre tramas de audio de 80 ms, con un clasificador de 5000 clases (`classify_num = 5000`) y un techo duro de 399,92 segundos. La entrada es audio mono a 16 kHz (ruta, URL o tupla `(waveform, sr)`) junto con la transcripcion noruega correspondiente; la salida son intervalos por palabra con `start_time` y `end_time` en segundos.

El fine-tuning por parte de NbAiLab amplia la duracion de entrenamiento de 180 a 300 segundos (5 minutos), lo que segun la model card eleva la precision exacta en grabaciones de 3 a 5 minutos de 46,58 % a 67,66 % con `argmax` y a 68,37 % con Viterbi. Ademas se entrena con variantes morfologicas noruegas estrictas 1 a 1 (por ejemplo, *jenta/jenten*, *kasta/kastet*) para reducir falsos descartes de palabras cuando la ortografia del transcriptor difiere de la inflexion hablada. Incluye un decodificador Viterbi monotono opcional (`viterbi_decode.py`) que se aplica con un parche de una linea (`enable_viterbi(aligner)`) y garantiza marcas temporales globalmente no decrecientes. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Alineamiento forzado de audio y transcripcion a nivel de palabra para noruego, con tiempos de inicio y fin en segundos.
- Deteccion de alucinaciones y palabras no alineadas mediante marcas de duracion cero (`start_time == end_time`).
- Decodificacion `argmax` estandar con `qwen-asr` sin codigo personalizado, o decodificacion Viterbi monotona exacta mediante el modulo incluido.
- Procesamiento de grabaciones de hasta 300 segundos de forma nativa y de grabaciones mas largas mediante troceado (chunking).
- Robustez ante variantes morfologicas del noruego en la transcripcion de entrada.
- Integracion con el modelo de reconocimiento de voz Nordlyd (Transformers o vLLM) para anadir marcas temporales a un pipeline de transcripcion.
- Soporte de audio mono a 16 kHz como entrada (ruta, URL o forma de onda con frecuencia de muestreo).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling; es un modelo especializado en alineamiento.

## Casos de uso

- Subtitulado y sincronizacion de transcripciones: dado un audio y su transcripcion noruega, el modelo devuelve los tiempos de inicio y fin de cada palabra, lo que permite generar subtitulos con marcas temporales precisas a nivel de palabra.
- Analisis fonetico y linguistico: los intervalos por palabra se pueden exportar e inspeccionar en Praat, lo que facilita estudios de duracion, pausas y segmentacion en corpus de habla noruega.
- Enriquecimiento de pipelines de ASR: combinado con Nordlyd speech recognition, anade marcas temporales a transcripciones ya generadas, tanto en Transformers como en vLLM.
- Control de calidad de transcripciones: las marcas de duracion cero permiten detectar palabras alucinadas o no alineadas en una transcripcion, util para auditar la salida de un sistema de reconocimiento.
- Procesamiento de grabaciones largas: con la ventana nativa de 300 segundos y el troceado para audio mas largo, se pueden alinear entrevistas, sesiones parlamentarias o programas de radio de varios minutos.
- Investigacion en alineamiento forzado: la version preview, con sus suites de evaluacion sinteticas de errores de ASR, sirve para comparar estrategias de decodificacion (`argmax` frente a Viterbi) y estudiar robustez morfologica.
- Archivado y busqueda en colecciones orales: la Biblioteca Nacional de Noruega puede usar el alineamiento para indexar y navegar grabaciones por palabra, aunque en esta version preview solo con fines de revision.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion sobre el dataset `NbAiLab/nb-asr-forced-alignment-evaluation` (499 clips de habla leida verificados en `nbtale_test`, 500 clips parlamentarios y de difusion en `rundkast_test`, 464 clips de difusion ruidosa en `whisperx_test_clean464`, 1.463 clips limpios en total) y suites sinteticas de errores de ASR (7.389 inserciones de una palabra, 3.000 inserciones de rafagas de 2 a 3 palabras, 1.500 omisiones de una palabra) y 19 grabaciones empalmadas de 3 a 5 minutos (180 a 280 s) con 17.024 huecos de frontera. La informacion disponible solo detalla de forma completa la comparacion con la version `nov26preview`; se recogen a continuacion los datos explicitos.

| Metrica | nov26preview | dec26preview (argmax) | dec26preview + Viterbi |
|---|---|---|---|
| Precision exacta en bin de 80 ms, audio 180-300 s | 46,58 % | 67,66 % | 68,37 % |
| Precision dentro de +-80 ms, audio 180-300 s | 71,80 % | 95,91 % | no disponible |
| Error absoluto medio (bins), audio 180-300 s | 7,400 | 0,400 | no disponible |
| Falsos descartes de palabras reales, audio 180-300 s | 15,17 % | 1,01 % | no disponible |
| Precision exacta de frontera en NB Tale (<30 s) | 64,61 % | 70,15 % | 70,00 % |
| Precision exacta de frontera en Rundkast (<30 s) | no disponible | 73,71 % | 73,67 % |
| Fronteras dentro de +-80 ms en NB Tale/Rundkast | no disponible | 95,3 %-96,4 % | no disponible |
| Falsos descartes de palabras reales en NB Tale | no disponible | 0,26 % | no disponible |
| Falsos descartes de palabras reales en Rundkast | no disponible | 0,46 % | no disponible |
| F1 de insercion de alucinacion de 1 palabra | 83,49 % | 91,07 % | no disponible |
| F1 de rafaga de alucinacion de 2-3 palabras | 85,67 % | 96,96 % | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no es de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 917,7 millones de parametros en safetensors (repo de 3,7 GB), la inferencia en precision nativa requiere aproximadamente 2 GB de VRAM para los pesos; el audio de entrada a 16 kHz y las estructuras de decodificacion anaden una cantidad modesta adicional.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM deberia poder ejecutar el modelo; para lotes grandes o audio de hasta 300 s conviene una GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con VRAM suficiente.
- Opciones de despliegue: la libreria `qwen-asr` (modo `argmax` estandar) y el modulo incluido `viterbi_decode.py` para decodificacion Viterbi; la model card menciona integracion con Transformers y vLLM para el modelo de reconocimiento Nordlyd, pero no detalla el despliegue del alineador en vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nordlyd Forced Aligner Qwen 0.6b dec26preview | 917,7 M | 300 s nativos (399,92 s de techo) | Alineamiento forzado noruego con Viterbi opcional | Apache 2.0 | Preview privada (requiere `hf auth login`) |
| Nordlyd Forced Aligner Qwen 0.6b nov26preview | no disponible | 180 s nativos | Alineamiento forzado noruego | Apache 2.0 | Preview |
| Qwen/Qwen3-ForcedAligner-0.6B (modelo base) | ~0,6 B | no disponible | Alineamiento forzado generico | no disponible | Publico en Hugging Face |
| Nordlyd speech recognition Qwen 0.6B dec26preview | no disponible | no disponible | Reconocimiento de voz noruego | no disponible | Preview |

No se dispone en la informacion proporcionada de comparaciones con otros alineadores forzados de la misma categoria (por ejemplo, Montreal Forced Aligner o WhisperX) en cuanto a parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Version preview: la model card indica explicitamente que el modelo es solo para revision y que nunca debe usarse en produccion.
- Acceso restringido: es una preview privada que requiere autenticacion (`hf auth login`) para miembros autorizados del equipo.
- Solo noruego: el argumento de idioma es `Norwegian`; no se documenta soporte multilingue.
- Riesgo de alucinacion: el modelo puede insertar palabras o marcas temporales erroneas; las marcas de duracion cero ayudan a detectarlas, pero no eliminan el problema.
- Dependencia de la transcripcion: la calidad del alineamiento depende de que la transcripcion de entrada coincida con el audio; aunque se entrena con variantes morfologicas, discrepancias grandes pueden degradar el resultado.
- Limite de duracion: la ventana nativa es de 300 s y el techo duro del clasificador es de 399,92 s; el audio mas largo requiere troceado, lo que puede introducir errores en las fronteras entre fragmentos.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero la advertencia de preview desaconseja su uso en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Sin datos de latencia ni throughput: no se pueden garantizar requisitos de rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-forcedaligner-qwen06b-dec26preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6b
- Modelo de reconocimiento Nordlyd: https://huggingface.co/NbAiLab/nordlyd-asr-qwen06B-dec26preview
- Version anterior (nov26preview): https://huggingface.co/NbAiLab/nordlyd-forcedaligner-qwen06b-nov26preview
- Dataset de evaluacion: https://huggingface.co/datasets/NbAiLab/nb-asr-forced-alignment-evaluation
- Demo interactiva: https://ai.nb.no/asr-demo
- Repositorio de codigo del decodificador Viterbi: `viterbi_decode.py` incluido en el repositorio del modelo
