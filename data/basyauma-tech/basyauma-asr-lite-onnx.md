# basyauma-tech/Basyauma-ASR-Lite-ONNX

## Resumen

Basyauma-ASR Lite (ONNX) es la exportacion a ONNX Runtime de Basyauma-ASR-Lite, un sistema de reconocimiento automatico del habla para japones desarrollado por basyauma-tech. El modelo transcribe reuniones y voz leida localmente sobre CPU, sin GPU y sin conexion a red una vez descargados los pesos. Resuelve el caso de uso de generar actas o notas de reunion con un despliegue ligero y offline, reduciendo muletillas y repeticiones mecanicas de decodificacion en lugar de producir transcripciones literales.

Tecnicamente es un transductor autoregresivo (arquitectura encoder-decoder de tipo RNN-Transducer) con 557.409.094 parametros y un peso en disco de 467,2 MB. El modelo se distribuye en dos grafos ONNX, `encoder.onnx` y `decoder.onnx`, en opset 18; las principales matrices acusticas estan almacenadas en un formato de 6 bits con escala cada 128 coeficientes y se expanden a punto flotante al arrancar, ejecutandose la inferencia en precision simple sobre CPU.

Su relevancia actual es practica: frente a la version original en PyTorch, la exportacion ONNX reduce el tiempo de procesamiento en CPU de 1678,38 s a 681,43 s sobre el mismo conjunto de evaluacion (2,5 veces mas rapido) manteniendo identico el CER, lo que habilita transcripcion de audio japones en portatiles y servidores sin acelerador. La licencia Apache-2.0 y el despliegue puramente local lo hacen atractivo para entornos con requisitos de privacidad o sin acceso a APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor autoregresivo (encoder-decoder) con atencion sobre historial de texto; exportado a dos grafos ONNX (encoder y decoder), opset 18 |
| Parametros totales | 557.409.094 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto textual: entrada de audio en ventanas de hasta 30 s, divididas en fragmentos de 24-29 s; historial de texto de 4 pasos |
| Tipos de cuantizacion | Matrices acusticas principales almacenadas en 6 bits (escala por cada 128 coeficientes), expandidas a float32 en tiempo de ejecucion; el resto de pesos en el formato del grafo ONNX |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`, opset 18); existe tambien version PyTorch y version MLX |

## Arquitectura y entrenamiento

El modelo es un transductor autoregresivo para senal de voz. El bloque acustico tiene 24 capas de anchura 1.024: las caracteristicas espectrales se desplazan aproximadamente 10 ms y se procesan con los mismos coeficientes hasta la capa 8, y las dos salidas resultantes se promedian; las 16 capas restantes se calculan una sola vez. De las matrices acusticas principales, 193 se almacenan en el formato de 6 bits con escala cada 128 coeficientes. El estado del historial de texto tiene anchura 1.152 e incorpora los 4 instantes de historial mas recientes; las caracteristicas acusticas y el historial se combinan en una proyeccion de anchura 640, y un decodificador autoregresivo elige sobre un vocabulario de 3.072 simbolos y sobre un paso de avance temporal. Durante la inferencia se combinan deteccion de silencio, limite de pasos de decodificacion sin avance temporal y re-reconocimiento de fragmentos repetidos.

El entrenamiento empleo voz leida y frases cortas en japones de fuentes publicas, combinaciones de estas y ruido sintetizado. La model card declara que se usaron representaciones intermedias de un modelo maestro (teacher) y las probabilidades del siguiente caracter y del avance temporal como senal de aprendizaje, incluyendo un maestro interno ajustado con audio no publico, por lo que el conocimiento de ese maestro se refleja de forma indirecta. No se distribuyen las fuentes de audio, las transcripciones de referencia ni los pesos del maestro. La exportacion a ONNX no conlleva reentrenamiento: parte del commit del repositorio PyTorch con SHA-256 `69acf51ee033a180e8f5eb0cf6956e2d38c41ae55ea8a8cf3b6884986192064d` y el paquete incluye `SHA256SUMS` y un fichero `NOTICE` con el origen y los cambios.

## Capacidades

- Reconocimiento automatico del habla en japones para audio de reunion y voz leida, con salida en texto japones o cadena vacia si no se detecta voz.
- Entrada por fichero de audio o por array `numpy.float32` mono a 16 kHz con amplitudes en torno a -1 a 1; mezcla de canales y remuestreo a 16 kHz automatizados por el ejecutor incluido.
- Segmentacion interna de audios de mas de 30 s buscando zonas de bajo volumen entre 24 y 29 s.
- Procesamiento por lotes (`transcribe_batch`) con control de `--batch-size`, y control de hilos (`--threads`, por defecto 4).
- Modo con locutores y segmentos conocidos (`transcribe_segments`): acepta inicio y fin en segundos y etiqueta de speaker (cadena no vacia o entero), agrupa segmentos proximos del mismo locutor y devuelve el texto por linea. La deteccion de voz y la diarizacion deben hacerse fuera del modelo.
- Reduccion de muletillas y repeticiones mecanicas, orientada a legibilidad de actas mas que a transcripcion literal.
- Inferencia completamente offline sobre CPU con ONNX Runtime tras la descarga del paquete.
- No soporta tool calling, razonamiento multi-paso, vision ni audio generativo; tampoco generacion de texto libre fuera de la transcripcion.

## Casos de uso

- Actas de reunion offline en portatiles: el modelo procesa audios de 30 s o mas troceando por zonas de bajo volumen y devuelve texto japones legible con muletillas reducidas; la combinacion de ONNX Runtime sobre CPU y 4,65 GiB de uso maximo de memoria lo hace viable en equipos sin GPU.
- Reuniones con diarizacion previa: si un sistema externo de segmentacion y diarizacion aporta inicio, fin y locutor, `transcribe_segments` agrupa segmentos proximos del mismo speaker y asigna el texto a cada intervencion, reduciendo el trabajo posterior de reconstruccion del dialogo.
- Notas y resumentes de grabaciones de campo: con 21,0 veces de factor de tiempo real en CPU (4 nucleos, DGX Spark) sobre 14.279,17 s de audio de reunion, se pueden transcribir colecciones de grabaciones en minutos en lugar de horas, habilitando pipelines de postprocesado (resumen, busqueda) para entornos sin nube.
- Transcripcion de voz leida y locucion tecnica: sobre FLEURS japones (266 elementos, 3.389,52 s por condicion) obtiene CER de 2,609% en condiciones normales y 3,147% con ruido blanco a 10 dB, lo que lo hace adecuado para subtitulado interno o indexado de audios narrados cuyo texto luego se revisa.
- Despliegues en entornos con privacidad estricta: al funcionar tras la descarga sin conexion y bajo Apache-2.0, es aplicable a grabaciones que no pueden salir de la red corporativa o de un equipo personal, con verificacion de integridad mediante `SHA256SUMS`.
- Transcripcion por lotes integrada en una cadena de herramientas Python: el ejecutor y la clase `BasyaumaASRLiteONNX` permiten cargar el modelo una vez y llamar a `transcribe` o `transcribe_batch` sobre multiples ficheros wav y flac, ajustando `batch_size` y `threads` segun la memoria disponible (uso maximo medido de ~5,9 GiB en evaluacion de reunion y ~4,65 GiB en voz leida).
- Sistemas de accesibilidad y toma de notas para personas con dificultad para el habla pero que escriben o leen japones: al admitir arrays `numpy` de 16 kHz, puede conectarse a un flujo de captura que alimente el modelo de forma continua con segmentos cortos.

## Benchmarks y rendimiento

Evaluacion en reuniones internas japonesas (9 grabaciones, 2.493 fragmentos, 46.640 caracteres de referencia; 6 grabaciones con ruido de cafeteria a SNR 10 dB, 853 fragmentos, 20.614 caracteres; longitud total 14.279,17 s). Medicion en DGX Spark (HP ZGX Nano G1n AI Station, NVIDIA GB10), 4 nucleos de CPU; mediana de 3 ejecuciones por grabacion sumada, sin incluir carga de modelo, lectura de ficheros, diarizacion ni red.

| Entrada y modelo | CER normal (%) | CER con ruido (%) | CER medio (%) | Segundos de proceso | Factor de tiempo real |
|---|---:|---:|---:|---:|---:|
| Modelo de comparacion, CUDA | 20,943 | 24,833 | 22,888 | 16,73 | 853,5 |
| Version PyTorch, CUDA | 18,973 | 23,654 | 21,313 | 14,72 | 969,9 |
| Version PyTorch, CPU | 18,964 | 23,693 | 21,329 | 1678,38 | 8,5 |
| ONNX, CPU | 18,964 | 23,693 | 21,329 | 681,43 | 21,0 |

Evaluacion en FLEURS japones (266 elementos separados de entrenamiento y desarrollo, 3.389,52 s por condicion), ejecucion en CPU de 4 nucleos, lotes de 8 y mediana de 3 pasadas:

| Entorno | CER normal (%) | Factor de tiempo real normal | CER con ruido (%) | Factor de tiempo real con ruido |
|---|---:|---:|---:|---:|
| ONNX, CPU | 2,609 | 20,6 | 3,147 | 20,7 |

Comparacion adicional de la version PyTorch sobre dos conjuntos publicos de voz leida (ejecucion en CUDA en DGX Spark, con exclusion de elementos cuyo enunciado coincide con los catalogos de entrenamiento y desarrollo tras normalizacion):

| Modelo | CER en 236 enunciados cortos (%) | CER en 650 enunciados distintos (%) |
|---|---:|---:|
| Modelo de comparacion | 9,8156 | 3,5075 |
| Lite | 10,9105 | 3,2565 |

Ademas, el modelo de comparacion medido sobre los mismos 266 elementos de FLEURS en lotes de 8 obtiene 2,531% en normal y 3,154% con ruido blanco. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un sistema ASR.

## Requisitos de hardware

- Memoria: el repo ocupa 0,5 GB y los pesos 467,2 MB, pero la ejecucion requiere mas memoria que el tamano del fichero. Uso maximo de memoria residente medido en DGX Spark con el ejecutor incluido: ~5,9 GiB en la evaluacion de reunion y ~4,65 GiB en voz leida.
- GPU: no necesita GPU. La model card solo aporta resultados de referencia en CUDA ejecutados sobre NVIDIA GB10 (DGX Spark) para la version PyTorch. No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- GPU de consumo: el despliegue previsto es CPU, por lo que cabe en cualquier equipo con suficiente RAM; no se documenta ruta GPU para los grafos ONNX.
- Despliegue: ONNX Runtime sobre CPU, con el ejecutor `basyauma_asr_lite_onnx.py` y la clase `BasyaumaASRLiteONNX`; el script carga el grafo acustico con `onnx` e inicializa dos etapas cada vez para limitar el pico de memoria. Ajuste de memoria con `--batch-size 1` y de paralelismo con `--threads`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no estan pensados para este tipo de modelo.
- Latencia y throughput: factor de tiempo real de 21,0 en CPU (4 nucleos) sobre el conjunto de reunion y de 20,6-20,7 sobre FLEURS; frente a 8,5 de la version PyTorch en la misma CPU. La model card advierte que estos valores no equivalen a la latencia de un audio corto individual.
- Reproducibilidad: fijar `--revision` al descargar y validar con `sha256sum -c SHA256SUMS` (Linux) o `shasum -a 256 -c SHA256SUMS` (macOS). Las diferencias de redondeo por entorno y tamano de lote pueden cambiar la cadena de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER reunion (%) | Licencia | Formato | Disposicion |
|---|---|---|---|---|---|---|
| Basyauma-ASR-Lite (ONNX, este modelo) | 557,4 M | Audio en ventanas de 30 s, historial de texto de 4 pasos | 21,329 (medio, CPU) | Apache-2.0 | ONNX | HF, CPU |
| Basyauma-ASR-Lite (PyTorch original) | 557,4 M | Igual | 21,329 (medio, CPU) / 21,313 (CUDA) | Apache-2.0 | PyTorch | HF |
| Basyauma-ASR-Lite (MLX) | 557,4 M | Igual | No disponible en la informacion | Apache-2.0 | MLX | HF |
| Modelo de comparacion (maestro interno, pesos publicos referidos en NOTICE) | No disponible | Procesado en lotes de hasta 32 fragmentos | 22,888 (medio, CUDA) | No disponible | No disponible | Publicado por el autor |

Frente a la version PyTorch el ONNX consigue 2,5 veces mas velocidad en CPU con CER identico; frente al modelo de comparacion, el Lite obtiene CER medio algo mejor en reuniones (21,313 frente a 22,888 en CUDA), peor en los 236 enunciados cortos (10,9105 frente a 9,8156) y mejor en los 650 enunciados (3,2565 frente a 3,5075). No se dispone de comparativas con otras familias ASR japonesas publicas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y dominio: el modelo esta ajustado para reuniones y voz leida en japones. No se garantiza el mismo rendimiento con otros locutores, microfonos o dominios; la evaluacion de reunion es interna y ademas se selecciono la version publicada tras repetir las comparaciones sobre las mismas cuatro fuentes de grabacion.
- Supresion de contenido: se eliminan muletillas, asentimientos, respuestas breves afirmativas, reformulaciones y repeticiones reales. En una comprobacion auxiliar con la version PyTorch en CUDA, de 1.464 puntos con una frase de respuesta concreta de menos de 2 s, solo 4 coincidieron en la comparacion de la cadena completa de la grabacion. No es apto para transcripcion literal ni para detectar la presencia de respuestas.
- Riesgo de alucinacion y errores: pueden aparecer fallos con solapamiento de locutores, silencios largos, ruido fuerte, terminologia tecnica, nombres propios, cifras y negaciones. Debe verificarse contra el audio original para decisiones, importes y datos criticos.
- Fronteras de segmento: al transcribir por segmentos de locutor, en habla simultanea o cerca de los limites del segmento el texto puede desplazarse entre intervenciones adyacentes.
- Robustez de decodificacion: la combinacion de deteccion de silencio, limite de pasos sin avance y re-reconocimiento de repeticiones no garantiza la ausencia total de salidas erroneas.
- Determinismo: el redondeo numerico puede variar segun el entorno y el tamano de lote, alterando la cadena de salida.
- Licencia: Apache-2.0 permite uso comercial, pero el fichero `NOTICE` debe revisarse por el origen y los cambios; el entrenamiento incorpora un maestro interno no publicado, de modo que la trazabilidad completa de los datos no es publica.
- Idioma: solo japones; no hay soporte multilingue.
- Cambio de API: el ejecutor incluido requiere Python 3.12 recomendado y sus propios ficheros de configuracion y pesos descargados juntos; no se documenta uso con `transformers` ni `optimum`.

## Enlaces

- Modelo en Hugging Face (ONNX): https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-ONNX
- Modelo base en PyTorch: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite
- Version MLX: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-MLX
- Licencia: https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-ONNX/blob/main/LICENSE
- Aviso de origen y modificaciones (NOTICE): https://huggingface.co/basyauma-tech/Basyauma-ASR-Lite-ONNX/blob/main/NOTICE
- Dataset FLEURS (Google): https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0 (Fixie AI): https://huggingface.co/datasets/fixie-ai/common_voice_17_0
