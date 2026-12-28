# basyauma-tech/Basyauma-ASR-Lite-ONNX

## Resumen

Basyauma-ASR-Lite-ONNX es la conversión a ONNX Runtime de Basyauma-ASR-Lite, un modelo de reconocimiento automático del habla (ASR) en japonés desarrollado por basyauma-tech. Su objetivo es transcribir reuniones y lectura en voz alta en local, sobre CPU, sin necesidad de conexión de red ni de modelos auxiliares externos durante la inferencia.

El modelo tiene 557.409.094 parámetros y un peso empaquetado de 467,2 MB, resultado de almacenar las principales matrices acústicas en formato de 6 bits con escalas cada 128 coeficientes. La conversión a ONNX, con opset 18, no incluye reentrenamiento: la precisión medida en CPU coincide exactamente con la del original en PyTorch (CER medio del 21,329 % en el conjunto interno de reuniones), pero el tiempo de procesado se reduce de 1.678,38 s a 681,43 s en el mismo hardware de 4 núcleos.

Es relevante ahora porque demuestra que un modelo de ASR de más de 500 millones de parámetros puede ejecutarse íntegramente en CPU con un factor de tiempo real de 21,0 sobre audio de reunión y de 20,6–20,7 sobre FLEURS, lo que lo hace apto para despliegues locales con requisitos de privacidad o sin GPU. Su licencia Apache-2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor acústico autoregrevio con atención (24 etapas de anchura 1.024 en el codificador; estado de historial de caracteres de anchura 1.152) |
| Parametros totales | 557.409.094 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el audio se divide en tramos de 24–29 s buscando zonas de bajo volumen en audios de más de 30 s. Historial de caracteres de 4 instantes previos |
| Tipos de cuantizacion | 6 bits con escalas cada 128 coeficientes para las 193 matrices acústicas principales; ejecución en coma flotante de precisión simple en CPU (descompresión en tiempo de carga) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 18). Dos grafos: `encoder.onnx` y `decoder.onnx`. Peso total empaquetado de 467,2 MB |

## Arquitectura y entrenamiento

El codificador acústico tiene 24 etapas de anchura 1.024. Procesa las características espectrales desplazadas en el tiempo aproximadamente 10 ms entre sí, con los mismos coeficientes, hasta la octava etapa, y promedia las dos salidas; las 16 etapas restantes se calculan una sola vez. El estado del historial de caracteres tiene anchura 1.152 y utiliza los 4 instantes inmediatamente anteriores. Las características acústicas y el historial se combinan en una proyección de anchura 640 que alimenta una cabecera de transductor autoregrevio sobre un vocabulario de 3.072 tokens de carácter y de avance temporal sobre el audio.

El entrenamiento se hizo con voz leída y frases cortas en japonés, audiovisuales de dominio público, combinaciones de ambas y ruido sintético. Se usó destilación desde un modelo profesor: las representaciones intermedias del profesor y las probabilidades del siguiente carácter y del avance temporal se emplean como objetivo de aprendizaje. El profesor interno se ajustó con audio privado, de modo que parte de su conocimiento está reflejado indirectamente. Los conjuntos declarados en la ficha son `google/fleurs` y `fixie-ai/common_voice_17_0`. No se distribuyen fuentes de audio, transcripciones de referencia ni pesos del profesor. No se realizada reentrenamiento durante la conversión a ONNX; la versión PyTorch fuente está fijada por SHA-256 de `SHA256SUMS`.

## Capacidades

- Transcripción de voz en japonés a texto desde archivo de audio o desde un array `numpy.float32` de una dimensión a 16 kHz con amplitud aproximada entre −1 y 1.
- Mezcla automática de múltiples canales a mono y remuestreo a 16 kHz si es necesario.
- Segmentación de audios de más de 30 s en cortes de 24–29 s seleccionados en zonas de bajo volumen.
- Procesamiento por lotes de varios archivos en orden de entrada, con tamaño de lote configurable.
- Transcripción con bloques de hablante y marcas de inicio y fin en segundos (`transcribe_segments`), agrupando segmentos cercanos del mismo hablante y devolviendo el texto en cada fila. La estimación de hablantes y de marcas temporales corre a cargo de quien llama.
- Detección de ausencia de habla: devuelve cadena vacía cuando no detecta voz.
- Salida pensada para actas legibles: tiende a eliminar muletillas, titubeos, asentimientos breves y repeticiones mecánicas.
- Inferencia completamente offline con el runtime de Python incluido en el repositorio; requiere `onnxruntime` en CPU.
- Control del número de hilos de cómputo (4 por defecto, configurable por parámetro).
- Verificación de integridad de los archivos mediante `SHA256SUMS`.
- No dispone de tool calling, capacidades de agente, multimodalidad, visión ni razonamiento multi-paso.

## Casos de uso

- Actas de reuniones internas en japonés: el modelo está entrenado y evaluado específicamente sobre habla de reunión, transcribe tramos por hablante mediante `transcribe_segments` y ejecuta en CPU con un factor de tiempo real de 21,0, lo que permite procesar una reunión de una hora en algo menos de tres minutos en 4 núcleos.
- Transcripción en equipos sin GPU: el despliegue usa ONNX Runtime en CPU con una huella de memoria pico de unos 5,9 GiB durante la evaluación por lotes y unos 4,65 GiB en audio de lectura, por lo que cabe en equipos estándar de oficina.
- Flujos con requisitos de privacidad: no requiere red ni modelos externos en inferencia, de modo que el audio y las transcripciones permanecen en la máquina del usuario.
- Procesamiento por lotes de archivos: `transcribe_batch` admite lotes de 8 archivos (empleado en las mediciones de FLEURS) y permite convertir archivos WAV y FLAC de varios canales en un único paso.
- Complemento de sistemas de reunión o pizarras de voz: el modelo consume segmentos con hablante y marcas temporales producidos por un diarizador o por un VAD externo, y devuelve la misma estructura añadiendo el campo `text`, lo que encaja en pipelines ya existentes.
- Evaluación comparativa de ASR japonés: las métricas publicadas (CER con y sin ruido, factor de tiempo real) y el formato ONNX estándar permiten reproducir los resultados y comparar frente a otros sistemas en el mismo hardware.
- Transcripción de contenido de lectura en voz alta con ruido ambiental moderado: sobre FLEURS japonés obtiene un CER del 2,609 % en condiciones normales y del 3,147 % con ruido blanco a 10 dB, adecuado para generar subtítulos o notas de audio narrado.
- Ejecución de referencia reproducible: el repositorio incluye sumas SHA-256, versiones fijadas de los archivos y scripts de comprobación (`sha256sum` en Linux, `shasum` en macOS), lo que facilita integrar el modelo en validaciones de CI.

## Benchmarks y rendimiento

Reuniones internas en japonés (CER, pureza/normalización común; 9 grabaciones normales con 2.493 segmentos y 46.640 caracteres; 6 grabaciones parcialmente con ruido de café a SNR 10 dB, 853 segmentos y 20.614 caracteres; longitud total acumulada de 14.279,17 s). Medición con GB10 de DGX, 4 núcleos, tres repeticiones por grabación y valor mediano:

| Entrada y modelo | CER normal (%) | CER con ruido (%) | CER medio (%) | Tiempo (s) | Factor tiempo real |
|---|---:|---:|---:|---:|---:|
| Modelo comparativo sin ajuste · CUDA | 20,943 | 24,833 | 22,888 | 16,73 | 853,5 |
| Original PyTorch · CUDA | 18,973 | 23,654 | 21,313 | 14,72 | 969,9 |
| Original PyTorch · CPU | 18,964 | 23,693 | 21,329 | 1.678,38 | 8,5 |
| ONNX · CPU | 18,964 | 23,693 | 21,329 | 681,43 | 21,0 |

FLEURS japonés, 266 transcripciones (3.389,52 s por condición), lotes de 8, tres ejecuciones, mediana, DGX con 4 núcleos:

| Entorno | CER normal (%) | Factor tiempo real normal | CER con ruido (%) | Factor tiempo real con ruido |
|---|---:|---:|---:|---:|
| ONNX · CPU | 2,609 | 20,6 | 3,147 | 20,7 |

Comparación adicional del original PyTorch en CUDA sobre audio de lectura:

| Modelo | CER en lectura corta, 236 muestras (%) | CER en lectura independiente, 650 muestras (%) |
|---|---:|---:|
| Modelo comparativo sin ajuste | 9,8156 | 3,5075 |
| Lite primera versión | 11,7172 | 4,4012 |
| Lite versión reuniones | 10,9105 | 3,2565 |

Referencia adicional: el modelo comparativo sin ajuste en las mismas 266 muestras con lotes de 8 obtuvo 2,531 % en normal y 3,154 % con ruido blanco. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de razonamiento o código, que no aplican a un modelo de ASR.

## Requisitos de hardware

- VRAM estimada: no aplica; el repositorio está pensado para CPU mediante ONNX Runtime. Las mediciones del original en CUDA no incluyen requisitos de VRAM publicados.
- Memoria de proceso medida con el ejecutor incluido en DGX con CPU: máximo residente de aproximadamente 5,9 GiB en la evaluación de reuniones y aproximadamente 4,65 GiB en audio de lectura; el peso en disco es de 467,2 MB, pero la ejecución requiere más memoria que la de los archivos.
- CPU recomendadas: cualquier CPU con soporte de ONNX Runtime; los datos publicados usan 4 núcleos. Opciones con más núcleos pueden mejorar el throughput, aunque no se publican cifras.
- GPU recomendadas: no disponibles. El modelo se distribuye y mide sobre CPU; la comparación CUDA corresponde al modelo de origen y no al formato ONNX.
- Encaje en GPU de consumo: no se han publicado mediciones; al ejecutarse en CPU no es un requisito.
- Despliegue: ONNX Runtime con los archivos `encoder.onnx` y `decoder.onnx` y el script `basyauma_asr_lite_onnx.py` adjunto; el script instala dependencias con `requirements.txt` y descarga el modelo con `huggingface_hub`. No se ofrecen recetas de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real mediano de 20,6–20,7 en FLEURS (lotes de 8) y de 21,0 en reuniones, sobre 4 núcleos y audio acumulado de 14.279,17 s. La mediana corresponde al total de tres repeticiones por grabación, no a la latencia de un fragmento corto.
- Número de hilos por defecto: 4, configurable con `--threads` o el parámetro `threads`.
- Reducción de memoria: `--batch-size 1` para procesar de uno en uno; el cargador usa `onnx` para leer el grafo acústico e inicializa en dos pasos para no cargar el grafo completo en memoria.
- Reproducibilidad: fijar la revisión del repositorio con `--revision` al descargar y comprobar la integridad con `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Contexto / duración de audio | CER medio en reuniones internas (%) | Licencia | Distribución |
|---|---|---|---|---|---|---|
| Basyauma-ASR-Lite-ONNX | 557.409.094 | ONNX opset 18 (6 bits) | Tramos de 24–29 s para audios > 30 s | 21,329 (CPU) | Apache-2.0 | Hugging Face |
| Basyauma-ASR-Lite (PyTorch) | 557.409.094 | PyTorch | Idéntico | 21,329 (CPU) / 21,313 (CUDA) | Apache-2.0 | Hugging Face |
| Basyauma-ASR-Lite-MLX | No disponible | MLX | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Modelo comparativo sin ajuste (profesor inicial) | No disponible | No disponible | Lotes de hasta 32 segmentos | 22,888 (CUDA) | No disponible | No se distribuye |

Entre los tres formatos disponibles del mismo modelo (PyTorch, ONNX y MLX), el ONNX es el único con mediciones publicadas en CPU: iguala la precisión del PyTorch y reduce el tiempo de 1.678,38 s a 681,43 s en el mismo hardware de 4 núcleos. En lectura independiente de 650 muestras, la versión de reuniones obtiene 3,2565 % frente al 3,5075 % del modelo comparativo, mientras que en 236 muestras el modelo comparativo gana (9,8156 % frente a 10,9105 %). No se han publicado comparaciones con Whisper, Faster-Whisper ni otros ASR japoneses de terceros en la información disponible.

## Limitaciones y advertencias

- Diseñado para dejar actas legibles de reuniones: puede omitir titubeos, asentimientos, respuestas afirmativas breves, autocorrecciones y repeticiones reales.
- En una comprobación auxiliar con el original en CUDA, de 1.464 ocurrencias de determinadas respuestas de confirmación de menos de 2 s, solo 4 coincidieron en la comparación de la cadena completa de la grabación; para usos que exijan presencia de respuesta o transcripción literal hay que verificar contra el audio.
- El CER de reuniones excluye los asentimientos aislados, por lo que la cifra publicada no equivale a una transcripción literal.
- Error probable con hablantes que se solapan, silencios largos, ruido intenso, terminología técnica, nombres propios, cifras y negaciones; en especial, las decisiones y las cantidades económicas deben comprobarse con el audio original.
- El sistema combina detección de silencio, límite de pasos de decodificación sin avance temporal y re-reconocimiento de repeticiones; no garantiza la prevención completa de salidas erróneas.
- Las diferencias de redondeo según entorno y tamaño de lote pueden cambiar la cadena de salida.
- El conjunto de evaluación de reuniones es interno y no es público; se eligió la versión publicada tras consultar varias veces los resultados de las mismas cuatro fuentes de grabación. No hay garantía de igual precisión con otros hablantes, micrófonos o dominios.
- El modelo de referencia pertenece al dominio de reunión y lectura; extrapolar el CER de reuniones a otros usos no es válido, como muestra la comparación inversa entre las dos pruebas de lectura (236 y 650 muestras).
- El conocimiento del profesor interno, ajustado con audio privado, está incorporado de forma indirecta; no se distribuyen datos de entrenamiento, transcripciones ni pesos del profesor.
- La licencia Apache-2.0 permite uso comercial, pero hay que revisar `NOTICE` para la atribución y las modificaciones declaradas.
- No se ha publicado información sobre sesgos por acento, género, edad o variedad dialectal del japonés, ni sobre tasa de alucinación en audio largo con música.
- El modelo únicamente reconoce japonés; no se declara soporte de otros idiomas, traducción ni diarización propia.

## Enlaces

- Modelo ONNX en Hugging Face: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-ONNX
- Modelo base en PyTorch: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite
- Versión MLX: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-MLX
- Versión inicial de PyTorch fijada por revisión: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite/tree/45807d81d2a2ad8b96d5c5c85316782531eb6dfa
- Licencia del repositorio ONNX: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-ONNX/blob/main/LICENSE
- Aviso de procedencia y cambios: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-ONNX/blob/main/NOTICE
- Conjunto de datos google/fleurs: https://huggingface.co/datasets/google/fleurs
- Conjunto de datos fixie-ai/common_voice_17_0: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
