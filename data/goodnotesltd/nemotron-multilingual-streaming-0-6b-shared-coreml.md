# GoodnotesLtd/nemotron-multilingual-streaming-0.6b-shared-coreml

## Resumen

`GoodnotesLtd/nemotron-multilingual-streaming-0.6b-shared-coreml` es un paquete de modelos Core ML para macOS y Apple silicon que agrupa tres reconocedores de voz en streaming de la familia Nemotron 3.5 ASR de NVIDIA, convertidos desde el modelo `nvidia/nemotron-3.5-asr-streaming-0.6b` de 0,6B de parámetros. La particularidad del repositorio es que los tres grafos (dos variantes del reconocedor multilingüe, una con ventana de 560 ms y otra de 1120 ms, y un modelo multihablante que transcribe al hablante seleccionado) comparten un único fichero de pesos de 615.822.592 bytes, de modo que el conjunto completo ocupa 784 MB frente a los 2.225 MB de los modelos separados.

Lo desarrolla Goodnotes Ltd para su aplicación de reuniones Goodmeet; NVIDIA y FluidInference no han participado, revisado ni respaldado esta conversión. La relevancia radica en dos aspectos: la reducción de huella en disco para ASR en streaming local sobre Neural Engine, y el modelo multihablante "joined", que añade una capa de selección de hablante sobre el mismo encoder multilingüe.

No se ha reentrenado ningún peso: los cambios respecto a las conversiones originales son de empaquetado y de compartición de pesos (147 tensores del modelo multihablante pasan a leerse desde el fichero común con 6 o 16 bits en lugar de 8 bits). La model card no documenta la arquitectura interna ni el número de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Nemotron 3.5 ASR streaming de 0,6B, convertido a Core ML; encoder y decoder/joint separados) |
| Parametros totales | 0,6B (según el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; ventanas de audio de 560 ms y 1120 ms en streaming |
| Tipos de cuantizacion | pesos compartidos con mezcla de 6, 8 y 16 bits (128 tensores a 6 bits, 19 a 16 bits, el resto según la conversión de FluidInference); `joined_int8.mlmodelc/weights/weight.bin` a 8 bits |
| Idiomas soportados | no disponibles (probado en mandarín, francés, neerlandés, finés, vietnamita, alemán, español e inglés) |
| Licencia | openmdw-1.1-and-nvidia-open-model-license |
| Formato de pesos | Core ML (`.mlmodelc`, ficheros `encoder.bin`, `decoder.bin`, `weight.bin`); sin safetensors ni GGUF |

Estructura del repositorio (0,8 GB totales):

| Carpeta | Contenido | Bytes |
|---|---|---:|
| `pair/shared` | Pesos comunes: `encoder.bin` y `decoder.bin` | 615.822.592 |
| `pair/560ms` | Grafos del reconocedor multilingüe con ventana de 560 ms | 1.321.571 |
| `pair/1120ms` | Grafos del mismo reconocedor con ventana de 1.120 ms | 1.328.484 |
| `joined` | Grafos y pesos propios del modelo que transcribe a un hablante concreto | 165.344.930 |

## Arquitectura y entrenamiento

El modelo `pair` es una conversión Core ML de FluidInference (revisión `1a41b75758b0337ff67db7d5408280aaaf23074e`, carpetas `multilingual/560ms` y `multilingual/1120ms`) del modelo NVIDIA `nvidia/nemotron-3.5-asr-streaming-0.6b`. Goodnotes solo modificó el empaquetado: unió los pesos de ambos encoders en un único fichero almacenando cada peso una sola vez, con los mismos bits que la conversión original, y reescribió las rutas a los tensores en los grafos. Se eliminaron los grafos `decoder`, `joint` y `preprocessor` (una aplicación necesita `decoder_joint` y su propio espectrograma mel) y se añadió `decoder_joint_argmax`, que es `decoder_joint` con un paso final de selección del token más probable. La model card no detalla la arquitectura interna (tipo de encoder, atención, mecanismo de streaming) ni los datos de entrenamiento de NVIDIA.

El modelo `joined` deriva del modelo multihablante de Goodnotes (`GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml`, revisión `3a3bedeb39d42670dc15b4ef11712dfd079b547d`). Comparte las capas 7 a 24 del encoder multilingüe con `pair`, además de las seis primeras para los tramos sin voz, y añade seis capas multihablantes con un adaptador entrenado, capas para los tiempos de hablante y una capa lineal. En la versión compartida, 147 pesos de esas capas se leen desde `pair` (128 con 6 bits y 19 con 16 bits en lugar de 8 bits), con diferencias de 0,8 a 3,5 por ciento respecto a su forma de 8 bits; 467 pesos más, ya idénticos bit a bit, dejan de duplicarse. Los pesos propios de Goodnotes ocupan 163.700.096 bytes y son idénticos a la versión anterior. No se reentrenó nada, por lo que no se documenta RLHF, DPO ni datos de entrenamiento adicionales.

Los conjuntos de datos listados en la model card (edinburghcstr/ami, microsoft/NOTSOFAR, google/fleurs) corresponden al modelo multihablante de origen y a sus pruebas, no a un proceso de entrenamiento descrito en esta ficha.

## Capacidades

- Reconocimiento automático del habla en streaming con ventanas de 560 ms y 1.120 ms, pensado para baja latencia en conversaciones en vivo.
- Transcripción multilingüe: la model card reporta pruebas en mandarín, francés, neerlandés, finés, vietnamita, alemán, español e inglés, con detección de idioma ("language readings").
- Separación y asignación de hablante: el modelo `joined` transcribe únicamente las palabras del hablante seleccionado, usando marcas temporales de hablante como entrada.
- Salida con probabilidades de token y marcas de tiempo, verificado como idéntico al de los modelos separados en las pruebas de la model card.
- Grafos `decoder_joint` y `decoder_joint_argmax` para obtener directamente el token más probable.
- Ejecución en Neural Engine de Apple silicon (macOS 26.7.3 en las pruebas), con carga inicial de 11 a 19 s y posteriores de 0,13 a 0,16 s.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción en directo de reuniones en macOS: los grafos de 560 ms permiten emitir texto parcial con unos 0,5 s de retardo, y los de 1.120 ms ofrecen a la aplicación la opción de mayor precisión a cambio de más latencia.
- Aplicaciones de notas y actas que deben funcionar sin conexión: el conjunto completo ocupa 784 MB en disco, frente a 2.225 MB de los modelos separados, lo que reduce el tamaño del instalador y el almacenamiento del paquete de la app.
- Diarización selectiva en llamadas y reuniones: el modelo `joined` permite transcribir solo al hablante activo o al seleccionado, útil para actas por participante o para subtítulos de una voz concreta.
- Subtitulado multilingüe local en videollamadas: el reconocedor `pair` cubre varios idiomas con un único fichero de pesos y salida con marcas de tiempo, adecuado para sincronizar subtítulos.
- Dictado por voz en aplicaciones de escritorio: la inferencia en Neural Engine evita enviar audio a la nube y la carga en caliente (0,13-0,16 s) hace viable abrir y cerrar el reconocedor bajo demanda.
- Archivado y búsqueda de reuniones: el modelo `joined` procesa grabaciones largas; la model card indica que las pruebas de grabaciones largas se hicieron con el modelo situado al principio y al final de la reunión, lo que hace factible transcribir en varios tramos.
- Herramientas de accesibilidad para sordera parcial: transcripción en vivo de conversaciones en Mac con latencia de ventana de 560 ms y funcionamiento completamente local.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval, GSM8K ni cifras absolutas de WER. Solo aporta diferencias de tasa de error de caracteres (CER) del modelo `joined` compartido respecto al modelo separado de 8 bits, con las mismas marcas de hablante e idiomas (menos de 0 significa menos errores en la versión compartida):

| Pruebas | Número | Diferencia (puntos) | Intervalo 95 % |
|---|---:|---:|---|
| Conversaciones en mandarín | 8 | -0,11 | -0,25 a 0,02 |
| Conversaciones en francés | 5 | 0,03 | -0,17 a 0,16 |
| Conversaciones en neerlandés | 4 | -0,02 | -0,11 a 0,15 |
| Finés, dos voces leídas | 406 | -0,11 | -0,50 a 0,18 |
| Vietnamita, dos voces leídas | 344 | -0,08 | -0,32 a 0,16 |
| Alemán, dos voces leídas | 331 | 0,05 | -0,23 a 0,34 |
| Español, dos voces leídas | 392 | 0,00 | -0,08 a 0,08 |
| Inglés, dos voces leídas | 378 | -0,19 | -0,99 a 0,39 |
| Finés, una voz leída | 410 | 0,01 | -0,05 a 0,07 |
| Vietnamita, una voz leída | 352 | 0,13 | 0,01 a 0,25 |

Media de los ocho idiomas: 0,05 puntos menos de error, que la model card interpreta como ausencia de pérdida, no como mejora. Frente a la variante con pesos de 16 bits, la diferencia máxima es de 0,45 puntos (mandarín).

Pruebas de ejecución en Mac con M3 Max y macOS 26.7.3: 300 s de audio en francés y 300 s en inglés; `pair` produjo el mismo texto, probabilidades de token, detección de idioma y marcas de tiempo que los modelos separados con ambos grafos de decoder; `joined` produjo los mismos tokens y tiempos que la forma usada para las pruebas de calidad.

No se han publicado resultados de benchmarks absolutos (WER/CER) en la información disponible.

## Requisitos de hardware

- Peso en disco: 784 MB para el conjunto completo (`pair` 617 MB y `joined` 165 MB); `pair` funciona solo si no se necesita diarización selectiva.
- Plataforma: exclusivamente Apple silicon con Core ML y Neural Engine; la model card cita un Mac con M3 Max y macOS 26.7.3. No se documenta soporte en GPU NVIDIA, AMD ni CPU x86.
- VRAM: no aplica (memoria unificada). La model card no indica el consumo de memoria en ejecución.
- Carga del modelo: 11 a 19 s la primera vez (macOS prepara el modelo para Neural Engine) y 0,13 a 0,16 s en cargas posteriores. No se especifica si el paquete se recompila o se cachea entre procesos.
- Despliegue: solo mediante Core ML; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Disposición en disco: obligatoria. `pair` debe estar en una carpeta llamada `nemotron-apple-coreml-streaming-multilingual-0.6b-shared-64267e38888c` y `joined` en `nemotron-multitalker-apple-coreml-streaming-multilingual-0.6b-shared-64267e38888c`, hermanas entre sí; `64267e38888c` es un digest de los ficheros de `pair`, de modo que un `joined` de otra versión no puede leer pesos incorrectos.
- Integridad: `FILES.sha256` permite validar todos los ficheros con `shasum -a 256 -c FILES.sha256`.
- Latencia y throughput: determinados por las ventanas de 560 ms y 1.120 ms; no se publican medidas de throughput ni de consumo energético.

## Comparativa con modelos similares

| Modelo | Parámetros | Ventana / contexto | Plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| GoodnotesLtd/nemotron-multilingual-streaming-0.6b-shared-coreml (este) | 0,6B | 560 ms y 1.120 ms en streaming | Core ML, Apple silicon | OpenMDW 1.1 + NVIDIA Open Model License | 784 MB; tres modelos con pesos compartidos; añade modelo multihablante |
| FluidInference/Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-CoreML | 0,6B | 560 ms y 1.120 ms | Core ML, Apple silicon | no disponible | Conversión de referencia de NVIDIA; sin modelo multihablante; más peso en disco al incluir grafos `decoder`, `joint` y `preprocessor` |
| GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml | 0,6B | streaming multihablante | Core ML, Apple silicon | no disponible | Modelo multihablante original del que deriva `joined`, con 147 pesos en 8 bits que aquí se leen del fichero común |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | streaming | PyTorch / NeMo (no Core ML) | NVIDIA Open Model License / OpenMDW 1.1 | Fuente original de los pesos; requiere GPU o CPU, no está optimizado para Neural Engine |

No se han encontrado en la información proporcionada comparaciones de precisión absoluta frente a otros reconocedores Core ML de tamaño similar.

## Limitaciones y advertencias

- Licencia dual `openmdw-1.1-and-nvidia-open-model-license`: hay que revisar `LICENSES.md` del repositorio antes de uso comercial; al derivar de pesos de NVIDIA se aplican sus condiciones, no una licencia permisiva genérica.
- No es un modelo oficial de NVIDIA: Goodnotes lo empaquetó para Goodmeet y NVIDIA y FluidInference no lo han revisado ni lo respaldan.
- El modelo `joined` no funciona sin `pair` ni con la estructura de carpetas corta de la documentación; un despliegue mal organizado fallará al cargar pesos.
- El texto no es idéntico entre el modelo compartido y su versión de 8 bits: en conversaciones difiere el 2 a 4 por ciento de los caracteres.
- Pequeño descenso de calidad en vietnamita con una sola voz: 0,13 puntos de CER, con intervalo de confianza que no toca cero.
- La versión compartida omite algo más de texto que la variante de 16 bits, con una diferencia máxima de 0,45 puntos en mandarín.
- La lista de idiomas no está publicada; el soporte se infiere de las pruebas realizadas en ocho lenguas y no hay cifras de CER absolutas para ninguna de ellas.
- Las grabaciones largas se validaron con el modelo situado al principio y al final de la reunión, lo que sugiere posibles pérdidas o degradación en tramos extensos sin esa cobertura.
- Riesgo de alucinación y sesgos: la model card no documenta análisis de sesgos ni comportamiento en audio ruidoso, con música o con solapamiento de voces más allá de la selección de hablante.
- Dependencia de plataforma: solo Apple silicon y Core ML; no existe ruta documentada para servidores GPU o entornos Linux.
- Sin resultados de benchmarks públicos comparables: no se puede estimar la calidad respecto a Whisper u otros ASR sin evaluaciones propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GoodnotesLtd/nemotron-multilingual-streaming-0.6b-shared-coreml
- Fichero de licencias: https://huggingface.co/GoodnotesLtd/nemotron-multilingual-streaming-0.6b-shared-coreml/blob/main/LICENSES.md
- Conversión Core ML de referencia: https://huggingface.co/FluidInference/Nemotron-3.5-ASR-Streaming-Multilingual-0.6b-CoreML
- Modelo multihablante original de Goodnotes: https://huggingface.co/GoodnotesLtd/nemotron-multilingual-multitalker-streaming-0.6b-coreml
- Modelo NVIDIA de origen: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
