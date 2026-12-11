# NbAiLab/nordlyd-forcedaligner-qwen06B-dec26preview

## Resumen

Nordlyd Forced Aligner Qwen 0.6B (preview de diciembre de 2026) es un modelo de alineamiento forzado de voz desarrollado por la Biblioteca Nacional de Noruega (NbAiLab). Su funcion es tomar un audio en noruego y una transcripcion ya existente y asignar a cada palabra su tiempo exacto de inicio y fin en la grabacion. Es la pieza complementaria del sistema de reconocimiento de voz Nordlyd: el ASR transcribe y este alineador anade marcas temporales a nivel de palabra.

El modelo parte de Qwen/Qwen3-ForcedAligner-0.6B y se ha ajustado especificamente para noruego. Internamente trabaja con una resolucion de 80 ms por fotograma y un clasificador de 5000 clases, y soporta de forma nativa audios de hasta 300 segundos, con troceado para grabaciones mas largas. El repositorio ocupa 3,7 GB y el checkpoint en safetensors declara 917.728.896 parametros.

Es relevante ahora porque mejora de forma sustancial la precision en grabaciones largas (3-5 minutos), reduce las caidas falsas de palabras y anade un decodificador Viterbi monotono opcional que impone timestamps no decrecientes. Se trata de una version de revision, no apta para produccion, con licencia Apache 2.0 y acceso publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3-ASR / Qwen3-ForcedAligner (clasificador de 5000 clases, resolucion de 80 ms) |
| Parametros totales | 917.728.896 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio nativo de hasta 300 s (techo duro del clasificador: 399,92 s); troceado para audios mayores |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Noruego (`no`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | qwen-asr |
| Entrada | Audio mono a 16 kHz (ruta, URL o tupla onda/frecuencia) y transcripcion noruega |
| Salida | Tramos por palabra con `start_time` y `end_time` en segundos; `start_time == end_time` marca palabra no alineada o alucinada |
| Modos de inferencia | `argmax` estandar de `qwen-asr` o DP monotono exacto con `viterbi_decode.py` |
| Modelo base | Qwen/Qwen3-ForcedAligner-0.6B |

## Arquitectura y entrenamiento

El modelo se construye sobre el alineador forzado de Qwen3 (0,6B), un transformer que formula el alineamiento como una clasificacion por fotogramas de 80 ms sobre 5000 clases. Sobre esa base se ha realizado un ajuste fino orientado a noruego, entrenado con un techo de duracion de 300 segundos, lo que amplia la ventana nativa respecto a la version de noviembre de 2026 (que llegaba a 180 s). El ajuste incorpora variantes morfologicas noruegas estrictas uno a uno (por ejemplo, *jenta/jenten* o *kasta/kastet*) para que el alineador tolere diferencias entre la ortografia de la transcripcion y la inflexion realmente pronunciada.

La innovacion tecnica mas destacable es el decodificador Viterbi monotono opcional incluido en `viterbi_decode.py`, que se activa con un parche de una linea (`enable_viterbi(aligner)`) sobre `qwen-asr` sin modificar. Este decodificador impone globalmente timestamps no decrecientes y reduce aproximadamente a la mitad las caidas falsas residuales de palabras. Ademas, el modelo incorpora deteccion de alucinaciones mediante tramos de duracion cero, pensada para rechazar palabras insertadas por el ASR que no existen en el audio.

## Capacidades

- Alineamiento forzado de voz en noruego: asigna inicio y fin a cada palabra de una transcripcion dada.
- Salida con marcas temporales a nivel de palabra en segundos.
- Marca de palabras no alineadas o alucinadas mediante tramos de duracion cero (`start_time == end_time`).
- Deteccion de inserciones de una palabra y de rafagas de 2-3 palabras procedentes de errores del ASR.
- Robustez ante variantes morfologicas noruegas (inflexiones distintas a la ortografia de la transcripcion).
- Procesamiento de audios de hasta 5 minutos de forma nativa y de grabaciones mas largas mediante troceado.
- Dos modos de decodificacion: `argmax` estandar y Viterbi monotono exacto.
- Integracion con el sistema de reconocimiento Nordlyd para anadir timestamps a un pipeline de transcripcion.
- No soporta tool calling, agentes ni vision: es un modelo especializado exclusivamente en alineamiento de audio y texto.

## Casos de uso

- Subtitulado y sincronizacion de transcripciones: dado un audio noruego y su transcripcion, el modelo produce los tiempos de cada palabra para generar subtitulos con marcas precisas, gracias a su resolucion de 80 ms.
- Analisis linguistico y corpus orales: investigadores pueden alinear grabaciones con transcripciones para estudiar duraciones, pausas y ritmo del habla en noruego con marcas por palabra.
- Archivado y documentacion en bibliotecas: la Biblioteca Nacional de Noruega puede enriquecer materiales audiovisuales con marcas temporales que faciliten la busqueda y navegacion dentro del audio.
- Control de calidad de pipelines ASR: al comparar la transcripcion con los tramos alineados, las palabras con duracion cero senalan posibles alucinaciones o inserciones del reconocedor, lo que permite filtrarlas antes de publicar.
- Investigacion fonetica y prosodica: la salida de inicio y fin por palabra, junto con el modo Viterbi que garantiza monotonia, sirve para medir duraciones y detectar solapamientos anomalos.
- Integracion en flujos de transcripcion con Nordlyd ASR: el alineador se usa junto al modelo de reconocimiento (Transformers o vLLM) para pasar de una transcripcion plana a una transcripcion con timestamps, sin cambiar el resto del pipeline.
- Inspeccion manual en Praat: la model card describe la exportacion de la salida para revisar los limites de palabra en esta herramienta de analisis fonetico.

## Benchmarks y rendimiento

La model card incluye resultados de evaluacion sobre el conjunto `NbAiLab/nb-asr-forced-alignment-evaluation` (499 clips de lectura verificados de NB Tale, 500 clips parlamentarios y de emision de Rundkast, y 464 clips de emision ruidosa de WhisperX, 1.463 clips limpios en total), ademas de suites sinteticas de errores ASR y 19 grabaciones empalmadas de 3-5 minutos. Los datos publicados en la informacion disponible son los siguientes:

| Metrica | nov26preview | dec26preview (argmax) | dec26preview (+ Viterbi) |
|---|---|---|---|
| Precision exacta en bin de 80 ms, audio de 180-300 s | 46,58 % | 67,66 % | 68,37 % |
| Precision dentro de ±80 ms, audio de 180-300 s | 71,80 % | 95,91 % | no disponible |
| Error absoluto medio (bins), audio de 180-300 s | 7,400 | 0,400 | no disponible |
| Caidas falsas de palabras reales, audio de 180-300 s | 15,17 % | 1,01 % | no disponible |
| Precision exacta de limites, NB Tale (<30 s) | 64,61 % | 70,15 % | 70,00 % |
| Precision exacta de limites, Rundkast (<30 s) | 66,60 % (inferido de +7,11 pp) | 73,71 % | 73,67 % |
| Limites dentro de ±80 ms, NB Tale y Rundkast | no disponible | 95,3 %-96,4 % | no disponible |
| Caidas falsas de palabras reales, NB Tale | no disponible | 0,26 % | no disponible |
| Caidas falsas de palabras reales, Rundkast | no disponible | 0,46 % | no disponible |
| F1 de deteccion de alucinacion de 1 palabra insertada | 83,49 % | 91,07 % | no disponible |
| F1 de deteccion de rafagas de 2-3 palabras insertadas | 85,67 % | 96,96 % | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 917,7 millones de parametros, en FP16 el peso ronda los 1,8 GB y en FP32 unos 3,7 GB, a lo que hay que sumar memoria para el audio y las activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque la model card no lo confirma ni especifica modelos concretos.
- Opciones de despliegue: libreria `qwen-asr` (modo `argmax` estandar) y decodificador Viterbi incluido en `viterbi_decode.py`; la model card menciona el uso conjunto con Nordlyd ASR en Transformers o vLLM.
- Latencia y throughput: no disponible.
- Demo en linea alojada por la Biblioteca Nacional de Noruega, sin instalacion local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idioma | Licencia | Estado |
|---|---|---|---|---|---|
| Nordlyd Forced Aligner Qwen 0.6B (dec26preview) | 917,7 M | 300 s nativo (399,92 s techo) | Noruego | Apache 2.0 | Preview publica |
| Nordlyd Forced Aligner Qwen 0.6B (nov26preview) | no disponible | 180 s nativo | Noruego | Apache 2.0 | Preview anterior |
| Qwen/Qwen3-ForcedAligner-0.6B | 0,6B (nominal) | no disponible | Multilingue (base) | no disponible | Modelo base publico |

No se dispone en la informacion proporcionada de otros alineadores forzados comparables con especificaciones detalladas.

## Limitaciones y advertencias

- Version de revision: la model card indica explicitamente que el modelo esta destinado unicamente a revision y que no debe usarse en produccion.
- Solo noruego: el argumento de idioma es `Norwegian` y no se declaran otros idiomas.
- Requiere transcripcion previa: no transcribe por si mismo; necesita un texto de entrada que coincida con el audio.
- Techo de duracion nativa de 300 s (5 minutos); las grabaciones mas largas deben trocearse, lo que puede introducir errores en las fronteras entre fragmentos.
- Riesgo de alucinacion: el modelo puede marcar palabras no presentes en el audio; la propia model card incluye deteccion de alucinaciones, lo que implica que el fenomeno existe.
- Diferencias ortograficas: aunque se entrena con variantes morfologicas uno a uno, transcripciones con ortografia muy divergente de lo pronunciado pueden aumentar las caidas falsas.
- El modo `argmax` estandar puede producir timestamps no monotonos; el Viterbi monotono es una mejora opcional que requiere aplicar un parche.
- Sin datos publicados de cuantizacion, latencia, throughput ni requisitos de GPU en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero la advertencia de preview desaconseja su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NbAiLab/nordlyd-forcedaligner-qwen06B-dec26preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6b
- Modelo de reconocimiento Nordlyd ASR: https://huggingface.co/NbAiLab/nordlyd-asr-qwen0.6b-dec26preview
- Version anterior (nov26preview): https://huggingface.co/NbAiLab/nordlyd-forcedaligner-qwen06b-nov26preview
- Conjunto de evaluacion: https://huggingface.co/datasets/NbAiLab/nb-asr-forced-alignment-evaluation
- Demo interactiva: https://ai.nb.no/asr-demo
- Decodificador Viterbi incluido en el repositorio: `viterbi_decode.py`
