# audeolabs/kea-b

## Resumen

Kea-B es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por Audeo Labs, que parte de NVIDIA Parakeet-TDT-0.6B-v2 y aplica cuantización binaria de 1 bit a las matrices grandes del codificador. Cada peso se almacena como +1 o -1 multiplicado por una escala por fila, lo que reduce el fichero de pesos de 2.472 MB a 105,3 MB, es decir, una compresión de aproximadamente 23,5 veces respecto al original. El modelo mantiene la arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer) del modelo base.

La propuesta de valor es clara: acercar un reconocedor de calidad competitiva a entornos con restricciones severas de memoria y consumo energético, a cambio de un incremento moderado del error. Según la model card, la tasa media de error de palabra (WER) en siete conjuntos de prueba del Open ASR Leaderboard pasa del 6,45 % del original en FP32 al 7,05 %, mientras que la latencia en un clip de 10 segundos baja de 5,81 ms a 3,88 ms y la energía aproximada por clip cae de 1,90 J a 1,20 J en una RTX 5090.

Es relevante ahora porque demuestra que la cuantización extrema (1 bit) con entrenamiento consciente de cuantización y destilación de conocimiento puede aplicarse a un sistema ASR de producción sin colapsar la precisión. Existe una variante hermana, Kea-T, con pesos ternarios (-1, 0, +1) y 180,8 MB, que obtiene un WER medio de 6,84 %. La versión actual de este repositorio es la 0.0; la más reciente publicada es Kea-B 0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer), codificador cuantizado a 1 bit |
| Parametros totales | no disponible (modelo base Parakeet-TDT-0.6B-v2, aproximadamente 0,6 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio dependiente de la implementacion) |
| Tipos de cuantizacion | Pesos binarios de 1 bit (+1/-1 con escala por fila) en las matrices grandes del codificador; activaciones INT8 en dos partes en el runtime nativo |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos propios del runtime de investigacion de 1 bit; fichero de 105,3 MB (el original .nemo pesa 2.472 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura FastConformer de Parakeet-TDT-0.6B-v2: un codificador convolucional-aumentado con atención, seguido de un decodificador TDT que predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y reducir el coste de decodificación. Sobre esta base, Audeo Labs sustituye las matrices grandes del codificador por pesos binarios de 1 bit, cada uno representado como +1 o -1 multiplicado por una escala por fila, y entrena el modelo resultante con cuantización consciente de entrenamiento (QAT) y destilación de conocimiento desde el modelo original.

Los datos de entrenamiento declarados incluyen espnet/yodas-granary, openslr/librispeech_asr, MLCommons/peoples_speech, facebook/voxpopuli y edinburghcstr/ami, todos ellos corpus en inglés. No se especifican en la información disponible el número exacto de horas de audio, la composición porcentual del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables habitualmente en ASR). La innovación técnica principal es el runtime nativo de 1 bit con activaciones INT8 en dos partes, empaquetado como kernels GPU en el repositorio kea-kernels, que es lo que permite obtener la latencia y el consumo energético reportados.

## Capacidades

- Transcripción de voz a texto en inglés con decodificación greedy.
- Reconocimiento robusto en dominios diversos: lectura limpia (LibriSpeech), reuniones (AMI), llamadas y audio financiero (SPGISpeech), discurso espontáneo (VoxPopuli), YouTube (GigaSpeech) y habla de usuarios (Common Voice).
- Decodificación TDT que emite tokens y duraciones de forma conjunta, con menor coste computacional por paso.
- Inferencia de baja latencia y bajo consumo energético gracias a los pesos binarios y al runtime especializado.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: con un fichero de pesos de 105,3 MB y una latencia de 3,88 ms por clip de 10 segundos en una RTX 5090, el modelo puede ejecutarse en sistemas embebidos o GPUs de gama baja para subtitulado en directo y asistentes de voz locales.
- Actas de reuniones y videoconferencias: el WER de 10,65 % en AMI lo hace adecuado para transcribir reuniones multihablante, con la ventaja de un consumo energético reducido en servidores que procesan muchas horas de audio.
- Análisis de llamadas de atención al cliente: el 3,01 % de WER en SPGISpeech indica buen rendimiento en audio telefónico y de centros de contacto, útil para generar transcripciones que alimenten analítica de calidad y detección de intenciones.
- Subtitulado de vídeo a gran escala: el 10,46 % en GigaSpeech y el 6,30 % en VoxPopuli permiten procesar contenido de YouTube y archivos parlamentarios con un coste de cómputo muy inferior al del modelo FP32.
- Investigación en cuantización extrema: sirve como referencia reproducible para estudiar el compromiso entre compresión de 1 bit, WER y latencia, con kernels abiertos en kea-kernels.
- Despliegue en entornos con presupuesto energético ajustado: la reducción aproximada del 37 % en energía por clip de 10 segundos (1,20 J frente a 1,90 J) lo hace atractivo para centros de datos con limitaciones térmicas o de potencia.
- Transcripción de audio de dominio público y corpus de investigación: el 13,42 % en Common Voice refleja el rendimiento esperado en habla de usuarios no profesionales, útil para proyectos de anotación automática de corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER en %, decodificación greedy, conjuntos de prueba del Open ASR Leaderboard):

| Modelo | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media de 7 | Common Voice |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Original FP32 (puntuación del autor) | 1,70 | 3,19 | 11,15 | 11,24 | 9,78 | 2,14 | 5,94 | 6,45 | 8,50 |
| Kea-T (ternario) | 2,05 | 4,20 | 10,42 | 11,72 | 10,35 | 2,94 | 6,19 | 6,84 | 12,56 |
| Kea-B (este modelo) | 2,20 | 4,56 | 10,65 | 12,17 | 10,46 | 3,01 | 6,30 | 7,05 | 13,42 |

Métricas de eficiencia declaradas por el autor (RTX 5090, límite de 400 W, batch uno, de onda a texto):

| Métrica | Kea-B | Original |
|---|---:|---:|
| Tamano del fichero de pesos | 105,3 MB | 2.472 MB |
| WER medio (7 conjuntos) | 7,05 % | 6,45 % |
| Latencia, clip de 10 s | 3,88 ms (33,3 % menos) | 5,81 ms |
| Energía GPU, clip de 10 s (aproximada) | 1,20 J (aproximadamente 37 % menos) | 1,90 J |

Nota: el autor indica que la latencia y la energía se midieron con su propio runtime de 1 bit y con una compilación BF16 optimizada propia del original, no con NeMo estándar, y que las cifras de energía son aproximadas (desviación de hasta el 8 % en mediciones repetidas de Kea-T).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero de pesos ocupa 105,3 MB, por lo que la huella de memoria es muy reducida en comparación con el original de 2.472 MB.
- GPU recomendadas: el autor reporta mediciones en una RTX 5090; por el tamaño del modelo, es razonable esperar compatibilidad con GPUs consumer de gama media y baja, aunque no se publican cifras para esos modelos.
- Cabe en GPU consumer: sí, dado el tamaño del fichero de pesos; no se especifican modelos concretos más allá de la RTX 5090.
- Opciones de despliegue: runtime nativo de 1 bit de Audeo Labs con kernels empaquetados en kea-kernels; el modelo se distribuye en formato NeMo (library_name: nemo), aunque el runtime de 1 bit es propio y no se indica compatibilidad directa con NeMo estándar, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,88 ms por clip de 10 segundos en RTX 5090 a 400 W; no se publican cifras de throughput agregado ni de latencia en otros hardwares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER medio (7 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kea-B | aprox. 0,6 mil millones (base) | no disponible | 7,05 % | CC-BY-4.0 | Hugging Face (audeolabs/kea-b) |
| Kea-T | aprox. 0,6 mil millones (base) | no disponible | 6,84 % | no disponible en la informacion | Hugging Face (audeolabs/kea-t) |
| Parakeet-TDT-0.6B-v2 (original) | aprox. 0,6 mil millones | no disponible | 6,45 % (según puntuación del autor) | no disponible en la informacion | Hugging Face (nvidia/parakeet-tdt-0.6b-v2) |

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran otros idiomas.
- El WER es sistemáticamente superior al del modelo original: la media sube de 6,45 % a 7,05 %, con degradaciones notables en Common Voice (8,50 % a 13,42 %) y en LibriSpeech test-other (3,19 % a 4,56 %).
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- Las mediciones de latencia y energía proceden de un runtime propio y de una compilación BF16 también propia del original, no de NeMo estándar, y no se midieron en la misma sesión; las cifras de energía son aproximadas.
- El runtime de 1 bit es un proyecto de investigación de Audeo Labs; no se garantiza compatibilidad con toolchains estándar de NeMo, lo que puede complicar el despliegue en producción.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acentos no nativos o solapamiento de hablantes, especialmente visible en AMI (10,65 %) y Earnings-22 (12,17 %).
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base NVIDIA y de los datasets utilizados.
- Esta es la versión 0.0; el autor recomienda la versión más reciente, Kea-B 0.1.
- No se dispone de información sobre sesgos demográficos o acústicos específicos más allá del rendimiento por conjunto de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/audeolabs/kea-b
- Versión más reciente Kea-B 0.1: https://huggingface.co/audeolabs/kea-b-0.1
- Variante ternaria Kea-T: https://huggingface.co/audeolabs/kea-t
- Modelo base NVIDIA Parakeet-TDT-0.6B-v2: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Kernels GPU del runtime de 1 bit: https://github.com/audeolabs/kea-kernels
- Sitio web de Audeo Labs: https://audeolabs.com
- Documento RUNTIME.md con metodología y mediciones: referenciado en la model card del repositorio
