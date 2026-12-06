# FermionResearch/Phonon-1-Big

## Resumen

Phonon-1 Big es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por FermionResearch, distribuido en formato MLX para Apple Silicon y derivado por cuantizacion del modelo base Qwen/Qwen3-ASR-0.6B. Se presenta como la variante de mayor tamano de la familia Phonon-1, con un peso de descarga de 581 MB y un enfoque explicito hacia la inferencia en dispositivo (on-device) y el procesamiento en streaming. El modelo resuelve el problema de transcribir audio a texto en ingles con un coste computacional bajo, manteniendo una calidad competitiva en benchmarks estandar de ASR.

La relevancia actual del modelo radica en su combinacion de tamano reducido, licencia Apache 2.0 y soporte para ejecucion en Mac, GPU NVIDIA o CPU convencional con los mismos pesos. Esto lo situa como una opcion practica para aplicaciones que necesitan transcripcion local sin depender de servicios en la nube, especialmente en entornos con requisitos de privacidad o latencia. El modelo se distribuye a traves de la libreria `fermion-research`, que ofrece tanto una interfaz de linea de comandos como un servidor compatible con la API de transcripciones de OpenAI.

La arquitectura subyacente corresponde al modelo base Qwen3-ASR-0.6B, un transformer especializado en ASR con aproximadamente 0,6 mil millones de parametros, cuantizado para su ejecucion eficiente en Apple Silicon mediante MLX. La informacion disponible no detalla la longitud de contexto de audio ni la composicion exacta del dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ASR (derivado de Qwen3-ASR-0.6B), cuantizado para MLX |
| Parametros totales | aproximadamente 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion MLX (el modelo se distribuye ya cuantizado; no se detallan los esquemas exactos) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (repo de 0,6 GB; descarga de 581 MB) |

## Arquitectura y entrenamiento

Phonon-1 Big es una compilacion cuantizada del modelo Qwen/Qwen3-ASR-0.6B, un sistema de reconocimiento automatico del habla basado en transformer con aproximadamente 600 millones de parametros. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion principal del artefacto distribuido es la adaptacion a MLX para ejecucion nativa en Apple Silicon, manteniendo los mismos pesos funcionales en GPU NVIDIA y CPU.

El modelo se presenta como parte de una familia (Phonon-1) con una variante "Big" de mayor tamano. La model card indica que los benchmarks se midieron con decodificacion greedy y el normalizador de texto en ingles de Whisper sobre los conjuntos de test completos, lo que proporciona una referencia metodologica clara para comparar los resultados de WER.

## Capacidades

- Transcripcion de voz a texto en ingles con salida de texto plano.
- Procesamiento en streaming, segun los tags del modelo (`streaming`).
- Ejecucion en dispositivo (on-device) en Apple Silicon mediante MLX, asi como en GPU NVIDIA y CPU.
- Servidor compatible con la API de transcripciones de OpenAI (`/v1/audio/transcriptions`), lo que facilita la integracion con clientes existentes.
- Interfaz de linea de comandos (`fermion transcribe`) para transcripcion de ficheros de audio.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Transcripcion local de reuniones y notas de voz: el modelo puede procesar grabaciones en ingles en un Mac con Apple Silicon sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad y para usuarios que necesitan transcripciones rapidas sin coste por API.
- Subtitulado de contenido audiovisual: con un WER de 2,667 en LibriSpeech test-clean, el modelo es adecuado para generar subtitulos en ingles de audio con buena calidad de grabacion, como podcasts o videos de estudio.
- Atencion al cliente con transcripcion de llamadas: el servidor compatible con la API de OpenAI permite integrar la transcripcion en pipelines existentes de analitica de llamadas, sustituyendo servicios cloud por inferencia local en GPU NVIDIA o CPU.
- Dictado y accesibilidad: la ejecucion on-device y el tamano reducido (581 MB) permiten incorporar dictado por voz en aplicaciones de escritorio para usuarios con movilidad reducida, sin dependencia de conectividad.
- Preprocesado de datos para entrenamiento de modelos: el modelo puede transcribir grandes volumenes de audio en ingles para generar corpus etiquetados, aprovechando su bajo coste computacional en CPU o GPU de gama media.
- Investigacion en ASR y evaluacion comparativa: al ser Apache 2.0 y estar basado en un modelo publico, sirve como linea base reproducible para experimentos de cuantizacion y despliegue en Apple Silicon, con benchmarks publicados sobre ocho conjuntos de test.
- Transcripcion de audio en entornos edge: el modelo puede desplegarse en dispositivos con recursos limitados para transcribir comandos de voz o audio de sensores en ingles, gracias a su tamano de 0,6 GB en disco.

## Benchmarks y rendimiento

Los resultados publicados por el autor, medidos con decodificacion greedy y el normalizador de texto en ingles de Whisper sobre los conjuntos de test completos, son los siguientes (WER, menor es mejor):

| Benchmark | Phonon-1 Big (581 MB) |
|---|---:|
| LibriSpeech test-clean | 2,667 |
| LibriSpeech test-other | 5,722 |
| TED-LIUM | 3,400 |
| SPGISpeech | 4,156 |
| VoxPopuli | 8,369 |
| GigaSpeech | 11,291 |
| Earnings-22 | 12,417 |
| AMI | 12,812 |
| Macro (ocho benchmarks) | 7,604 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 0,6 mil millones de parametros cuantizado, la huella de memoria es reducida; el repo ocupa 0,6 GB y la descarga 581 MB, por lo que se estima un uso de memoria en el rango de 1 a 2 GB incluyendo overhead del runtime, aunque no se dispone de cifras oficiales.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante MLX, GPU NVIDIA y CPU convencional, segun la model card.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo moderna con al menos 2-4 GB de memoria libre deberia poder ejecutarlo, aunque no se detallan requisitos minimos oficiales.
- Opciones de despliegue: libreria `fermion-research` (CLI `fermion transcribe` y servidor `fermion serve` con endpoint compatible con OpenAI). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada frente a alternativas de la misma categoria. Como referencia estructural, el modelo base Qwen/Qwen3-ASR-0.6B comparte arquitectura y licencia Apache 2.0, pero no se han publicado en esta ficha resultados de WER del modelo base para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phonon-1 Big | aproximadamente 0,6 mil millones | no disponible | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-ASR-0.6B (base) | aproximadamente 0,6 mil millones | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- El rendimiento cae notablemente en dominios dificiles: WER de 12,812 en AMI y 12,417 en Earnings-22, frente a 2,667 en LibriSpeech test-clean, lo que indica sensibilidad a ruido, solapamiento de hablantes y acentos.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido de fondo, musica o habla no nativa; no se documentan mecanismos de mitigacion.
- No se dispone de informacion sobre sesgos demograficos o acentuales del modelo base ni de evaluaciones de equidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-0.6B debe verificarse igualmente en su repositorio original para confirmar condiciones.
- La distribucion principal es MLX; aunque la model card afirma que los mismos pesos funcionan en NVIDIA y CPU, no se detallan los formatos alternativos ni el soporte oficial de esos backends.
- No se documentan requisitos minimos de hardware, latencia ni throughput, lo que limita la planificacion de despliegues en produccion.
- Los benchmarks han sido medidos por el propio autor, sin verificacion independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Phonon-1-Big
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Documentacion de la CLI y servidor: https://www.fermionresearch.com/docs/speech/
- Paquete Python: https://pypi.org/project/fermion-research/
