# csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int4

## Resumen

`csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int4` es un paquete ONNX listo para `sherpa-onnx` que contiene una versión cuantizada a 4 bits del encoder de Parakeet Redux, un modelo de reconocimiento automático del habla (ASR) de tipo transducer TDT. Parakeet Redux es a su vez una versión de 1,58 bits de `nvidia/parakeet-tdt-0.6b-v3`, publicada por Moondream: misma arquitectura y mismo vocabulario de 8193 tokens, pero con los pesos lineales y de convolución puntual del encoder restringidos a valores ternarios (-1, 0, +1) con una escala por grupo de 128 columnas. El checkpoint original empaquetado ocupa 178 MB.

El problema que resuelve este export es de despliegue: ONNX Runtime no dispone de kernels ternarios, de modo que el autor descomprime el empaquetado ternario en un grafo denso y lo cuantiza. En este paquete concreto, los pesos MatMul constantes del encoder usan bloques de 4 bits de 128 valores; antes de cuantizar, las capas Conv1d puntuales sin agrupar, con stride 1 y sin padding se reescriben como operaciones MatMul equivalentes. Las convoluciones depthwise y de subsampling permanecen en float32, igual que el decoder, el joiner y las activaciones.

Es relevante porque permite ejecutar un modelo ASR multilingüe (25 idiomas) de 0,6 mil millones de parámetros en entornos con recursos limitados mediante `sherpa-onnx`, con un paquete de repositorio de 0,4 GB. El modelo es offline (transductor completo: encoder, decoder y joiner), acepta audio mono a 16 kHz y no está pensado como sustituto general de las variantes FP32 o INT8, sino como opción cuando importa el tamaño de descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT (encoder, decoder y joiner) sobre arquitectura NeMo Parakeet; encoder con capas Conv1d puntuales y depthwise |
| Parametros totales | 0,6 mil millones (modelo base `parakeet-tdt-0.6b-v3`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo offline por clips; se recomienda dividir en fragmentos de 15-20 s) |
| Tipos de cuantizacion | Encoder INT4 (bloques de 128 valores) en este paquete; el proyecto ofrece ademas FP32, INT8 y un paquete experimental con encoder INT2 y decoder/joiner INT8 |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (encoder.int4.onnx con pesos externos en `encoder.int4.weights`; decoder y joiner en FP32 ONNX) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un transducer TDT (Token-and-Duration Transducer) con encoder, decoder y joiner. Parakeet Redux, de Moondream, mantiene la misma arquitectura y el vocabulario de 8193 tokens, pero restringe los pesos lineales y de convolución puntual del encoder a valores ternarios (-1, 0, +1) con una escala por grupo de 128 columnas, lo que reduce el checkpoint empaquetado a 178 MB. El paquete de este repositorio no se obtiene cuantizando el modelo v3 en FP32, sino exportando los grafos tras cargar el checkpoint propio de Redux.

Sobre esa exportación se aplica la cuantización a 4 bits: los pesos MatMul constantes del encoder se agrupan en bloques de 128 valores y los bloques ternarios de Redux se empaquetan de forma exacta, mientras que el resto de pesos MatMul del encoder usan cuantización asimétrica de 4 bits. Las convoluciones depthwise y de subsampling, así como el decoder, el joiner y las activaciones, se mantienen en float32. La metadata del encoder incluye `tdt` en el campo `url`, de modo que `sherpa-onnx` carga el joiner como TDT y no como transducer simple. No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla offline en 25 idiomas europeos (incluido español) sobre audio mono a 16 kHz.
- Transcripción completa mediante un transductor TDT con encoder, decoder y joiner en un único flujo de decodificación.
- Vocabulario de 8193 tokens con `bpe.vocab` y `tokens.txt` incluidos en el paquete.
- Integración directa con `sherpa-onnx` mediante `OfflineRecognizer.from_transducer` y `model_type="nemo_transducer"`.
- Ejecución con ONNX Runtime, con `ort.config` incluido para desactivar el weight prepacking.
- No se documenta soporte de puntuación ni de mayúsculas en la evaluación (el propio banco de pruebas las elimina antes de medir), ni detección de idioma: el modelo transcribe pero no informa del idioma detectado.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz en español: el modelo cubre español entre sus 25 idiomas y funciona offline, por lo que se puede desplegar en local sin enviar audio a servicios externos; el audio debe trocearse en silencios en fragmentos de 15-20 s.
- Subtitulado y transcripción de contenido audiovisual multilingüe: al soportar 25 idiomas con un único paquete ONNX, se puede usar un solo pipeline para generar transcripciones en varios idiomas europeos.
- Asistentes de voz en dispositivos con recursos limitados: el paquete ocupa 0,4 GB y el encoder está cuantizado a 4 bits, lo que facilita su inclusión en aplicaciones de escritorio o embebidas que usen `sherpa-onnx`.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU, es adecuado para tareas de transcripción diferida donde no se requiere baja latencia.
- Indexación y búsqueda de archivos de audio: la transcripción permitiría alimentar un índice de texto sobre grabaciones, siempre que se trocee el audio por silencios para evitar la degradación documentada en clips largos.
- Aplicaciones de accesibilidad (transcripción en directo de conversaciones): el modelo es offline y ligero, lo que permite integrarlo en herramientas de apoyo a personas con discapacidad auditiva en varios idiomas.
- Evaluación comparativa de cuantización: el repositorio incluye resultados de WER en FLEURS para INT8, FP32, v3 y Ultra, lo que lo convierte en un punto de partida para estudios sobre el impacto de la cuantización en ASR.

## Benchmarks y rendimiento

Resultados propios del proyecto (no del autor del modelo) sobre el split de test de FLEURS, 300 clips deterministas por idioma, sin puntuación ni mayúsculas, decodificados con el mismo harness. WER en porcentaje:

| Idioma | Redux INT4 (paquete con encoder INT4) | Redux INT8 | Redux FP32 | v3 INT8 | Ultra INT8 |
|---|---|---|---|---|---|
| Ingles | No evaluado en la tabla del autor | 13,86 | 7,62 | 11,16 | 8,51 |
| Aleman | No evaluado | 11,00 | — | 6,84 | 5,20 |
| Frances | No evaluado | 10,97 | — | 8,69 | 7,48 |
| Espanol | No evaluado | 5,04 | — | 4,55 | 3,81 |
| Maltes | No evaluado | 39,74 | — | 56,41 | 44,74 |
| Griego | No evaluado | 49,46 | — | 46,64 | 45,19 |
| **Media de los seis** | **No evaluado** | **21,68** | — | **22,38** | **19,16** |

El paquete INT4 de este repositorio no está incluido en la tabla de evaluación: el autor advierte explícitamente de que requiere una evaluación separada de precisión y tiempo de ejecución. Los datos disponibles corresponden a la variante INT8 de Redux, que supera a v3 en maltés (16,7 puntos) y se queda por detrás en inglés, alemán, francés y griego, con una media ligeramente mejor que v3 y por detrás de Ultra en todos los idiomas salvo el maltés.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 0,4 GB y el paquete incluye encoder INT4, decoder y joiner en FP32; el consumo exacto en memoria de inferencia no se documenta.
- GPU recomendadas: no disponible. No se especifican GPU concretas en la información.
- Cabe en GPU de consumo: por el tamaño del package (0,4 GB) y la cuantización del encoder, es razonable esperar que quepa en GPUs de consumo, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: `sherpa-onnx` con ONNX Runtime mediante `OfflineRecognizer.from_transducer` y `model_type="nemo_transducer"`; el paquete incluye `ort.config` para desactivar el weight prepacking. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo ASR).
- Latencia y throughput: no disponibles. El autor indica que el paquete INT4 necesita evaluación de runtime y que el audio largo (un clip completo) degrada y aumenta el consumo de memoria, recomendando trocear por silencios en fragmentos de 15-20 s, nunca con ventanas fijas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Redux INT4 encoder) | 0,6 B | 25 | ONNX (encoder INT4, decoder/joiner FP32) | cc-by-4.0 | Hugging Face |
| Redux FP32 (`sherpa-onnx-nemo-parakeet-tdt-0.6b-redux`) | 0,6 B | 25 | ONNX FP32 | cc-by-4.0 | Hugging Face |
| Redux INT8 | 0,6 B | 25 | ONNX INT8 | cc-by-4.0 | Hugging Face |
| Redux INT2 (experimental) | 0,6 B | 25 | ONNX (encoder INT2, decoder/joiner INT8) | cc-by-4.0 | Hugging Face |
| NVIDIA `parakeet-tdt-0.6b-v3` | 0,6 B | 25 | NeMo / ONNX | No disponible en la información | Hugging Face |
| `parakeet-redux` (Moondream) | 0,6 B | 25 | Checkpoint empaquetado de 1,58 bits (178 MB) | No disponible en la información | Hugging Face |

En rendimiento, según los números propios del proyecto en FLEURS: Redux INT8 tiene una media de 21,68 % de WER en los seis idiomas evaluados, v3 INT8 obtiene 22,38 % y Ultra INT8 19,16 %. No hay datos publicados para este paquete INT4.

## Limitaciones y advertencias

- El paquete con encoder INT4 necesita una evaluación separada de precisión y tiempo de ejecución; conserva decoder y joiner en FP32 y no tiene el perfil de precisión documentado en la tabla del autor (que corresponde a INT8). Debe usarse FP32 o INT8 cuando se requiera esa precisión probada.
- El audio largo debe dividirse en silencios. Decodificar una grabación completa como un solo clip degrada la calidad y aumenta el uso de memoria; se recomienda trocear en fragmentos de 15-20 s, nunca con ventanas fijas. Esta limitación se hereda del decoder offline de v3.
- El modelo transcribe pero no informa del idioma detectado (la model card se corta en este punto).
- WER elevado en griego (49,46 %) y maltés (39,74 %) en la variante INT8 del proyecto; no hay datos del INT4.
- Los resultados de evaluación son del proyecto de exportación y no del autor del modelo, por lo que no son directamente comparables con benchmarks publicados.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene verificar los términos de las licencias de los modelos base (NVIDIA y Moondream), cuya licencia no se detalla en la información proporcionada.
- El paquete no mantiene el tamaño de 178 MB del checkpoint empaquetado de Redux: al descomprimir el empaquetado ternario, el archivo del repositorio crece hasta 0,4 GB.
- Riesgo de alucinación propio de los modelos ASR no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int4
- Modelo base Redux (Moondream): https://huggingface.co/moondream/parakeet-redux
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
