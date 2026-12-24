# MimicScribe/parakeet-ultra-spoken-coreml

## Resumen

`MimicScribe/parakeet-ultra-spoken-coreml` es un ajuste fino del modelo de reconocimiento automatico del habla Parakeet Ultra en formato Core ML, orientado a la transcripcion en ingles con numeros, importes, simbolos y abreviaturas escritos en forma hablada ("twenty five percent", "point nine", "three point one billion euros") en lugar de mezclar cifras y palabras. Lo desarrolla MimicScribe para su producto de transcripcion en directo, y se distribuye como sustituto directo (drop-in) del bundle `FluidInference/parakeet-ultra-coreml`: el preprocesador, el tokenizador y el contrato del bundle no cambian.

El modelo deriva de la linea NVIDIA Parakeet TDT 0.6B v3, pasada por un post-entrenamiento de Moondream y convertida a Core ML por FluidInference. La arquitectura subyacente es un codificador Transformer con decodificador TDT (token-and-duration transducer), pensada para inferencia local en Apple Silicon. El ajuste fino solo modifica las cuatro capas superiores del codificador (20 a 23, exportadas en FP16) y los pesos del decodificador y del modulo conjunto; las capas 0 a 19 permanecen congeladas en INT8.

Su relevancia practica radica en que MimicScribe transcribe ventanas de audio solapadas y las une: una forma escrita consistente para los numeros hace que los solapamientos coincidan, manteniendo alineados el resto del reconocimiento, la puntuacion y la precision multilingue respecto al modelo base. El repositorio ocupa 2,8 GB y la licencia es CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Transformer + decodificador TDT (token-and-duration transducer), convertida a Core ML |
| Parametros totales | 0,6 B (heredados de `nvidia/parakeet-tdt-0.6b-v3`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 en capas 0-19 del codificador; FP16 en capas 20-23, decodificador y joint |
| Idiomas soportados | Ingles (ajuste principal); multilingue heredado del modelo base (25 idiomas segun benchmarks del autor) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`, `weight.bin`, `model.mil`) |
| Tamano del repositorio | 2,8 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | coreml |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Parakeet Ultra, que a su vez parte de `nvidia/parakeet-tdt-0.6b-v3` (CC BY 4.0), con post-entrenamiento de Moondream y conversion a Core ML de FluidInference. La arquitectura es un transductor TDT: un codificador que procesa el audio y un decodificador que emite tokens junto con predicciones de duracion, lo que permite decodificacion no autorregresiva eficiente. El ajuste fino solo altera cuatro archivos del bundle: `Encoder.mlmodelc/model.mil`, `Encoder.mlmodelc/weights/weight.bin` (solo capas 20-23 en FP16), `Decoder.mlmodelc/weights/weight.bin` y `JointDecisionv3.mlmodelc/weights/weight.bin`.

El entrenamiento combina habla sintetica generada a partir de pasajes escritos con numeros, fechas, importes, codigos y abreviaturas, etiquetada en forma hablada, con habla real etiquetada en forma hablada y con destilacion hacia Parakeet Ultra original. Las fuentes de habla real incluyen Earnings-21 y Earnings-22 (Rev, CC BY-SA 4.0), AMI e ICSI Meeting Corpus (CC BY 4.0), LibriHeavy y LibriSpeech-PC (CC BY 4.0), YODAS-Granary (CC BY 3.0), VoxPopuli (CC0), FLEURS (CC BY 4.0), Mozilla Common Voice (CC0) y People's Speech. La destilacion hacia el modelo base mantiene anclados el reconocimiento, la puntuacion y los tiempos fuera de los numeros. La revision actual elimina destellos breves de cifras crudas durante las previsualizaciones en streaming en ingles, preservando la salida en cifras para idiomas no ingleses y codigos alfanumericos.

## Capacidades

- Reconocimiento automatico del habla en ingles con normalizacion de forma hablada de numeros, divisas, porcentajes, decimales, simbolos y abreviaturas.
- Transcripcion en streaming con previsualizacion en directo y gestion de ventanas de audio solapadas.
- Reconocimiento multilingue heredado del modelo base (25 idiomas segun los benchmarks del autor), con salida en cifras para idiomas no ingleses.
- Preservacion de codigos alfanumericos en formato de digitos.
- Puntuacion y deteccion de final de frase, con alineacion de tiempos.
- Ejecucion local en Apple Silicon mediante el runtime Core ML (FluidAudio).
- No dispone de tool calling, modo de razonamiento ni capacidades de vision o audio generativo: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas de resultados financieros: el modelo convierte importes, porcentajes y cifras en forma hablada consistente, lo que mejora la precision en dominios con alta densidad numerica (91,9 % de cifras correctas frente a 89,4 % del modelo base en llamadas de resultados no vistas).
- Subtitulado y transcripcion en directo en ingles: la revision actual elimina destellos de cifras crudas en las previsualizaciones en streaming, adecuada para aplicaciones de dictado y notas en tiempo real.
- Aplicaciones de notas de voz en macOS e iOS: al estar en Core ML y ejecutarse con FluidAudio, puede integrarse en apps nativas de Apple Silicon sin depender de la nube.
- Procesamiento de audio con ventanas solapadas: pensado para pipelines que trocean audio y unen transcripciones; la forma escrita uniforme de los numeros hace que los solapamientos coincidan.
- Analisis de llamadas de atencion al cliente con metricas: la preservacion de puntuacion y tiempos permite segmentar frases y extraer cifras citadas por el cliente.
- Transcripcion multilingue con salida numerica: para contenido en idiomas distintos del ingles, el modelo mantiene la salida en cifras del modelo base.
- Generacion de conjuntos de datos etiquetados en forma hablada: util para entrenar o evaluar otros sistemas ASR con normalizacion de numeros.

## Benchmarks y rendimiento

Comparativa de esta revision (`e2061ca2`) frente a Parakeet Ultra original (`95eaa59a`) en Core ML sobre Apple Silicon:

| Evaluacion | Parakeet Ultra original | Este modelo (`e2061ca2`) |
|---|---:|---:|
| Llamadas de resultados no vistas (10 llamadas Earnings-22 retenidas, 2.425 cifras): cifras correctas | 2.169 (89,4 %) | 2.228 (91,9 %, +59) |
| Llamadas no vistas (171 sitios de divisa): conservados / corruptos / solo inicial / sueltos | 141 / 0 / 26 / 0 | 146 / 0 / 0 / 0 |
| Llamadas no vistas (332 finales de frase): puntos perdidos tras numeros | 70 | 74 |
| Reuniones no vistas (46 reuniones AMI retenidas, ~282k palabras): WER bruto | 22,70 % | 22,10 % (−0,59 pp) |
| Casos limite en ingles retenidos (12 reuniones sinteticas de estres, 64 ...) | No disponible (dato truncado en la model card) | No disponible (dato truncado en la model card) |

Los datos completos, intervalos de confianza y metricas del pipeline de streaming estan en el repositorio `MimicScribe/benchmarks`.

## Requisitos de hardware

- Inferencia orientada a Apple Silicon mediante Core ML y el runtime FluidAudio; no esta pensado para CUDA.
- Tamano del bundle: 2,8 GB en disco; el modelo base de 0,6 B con capas superiores en FP16 e inferiores en INT8.
- VRAM/RAM estimada: no disponible de forma explicita; por el tamano del bundle, se espera que quepa en equipos Apple Silicon con 8 GB o mas de memoria unificada, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: chips Apple M-series (M1 en adelante); no se mencionan GPU NVIDIA ni AMD.
- Despliegue: Core ML con FluidAudio (Apache 2.0); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ASR en formato Core ML.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `MimicScribe/parakeet-ultra-spoken-coreml` (este) | 0,6 B | No disponible | 91,9 % cifras correctas en Earnings-22; WER 22,10 % en AMI | CC BY-SA 4.0 | Hugging Face (Core ML) |
| `FluidInference/parakeet-ultra-coreml` | 0,6 B | No disponible | 89,4 % cifras correctas en Earnings-22; WER 22,70 % en AMI | CC BY 4.0 | Hugging Face (Core ML) |
| `moondream/parakeet-ultra` | 0,6 B | No disponible | No disponible | CC BY 4.0 | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6 B | No disponible | No disponible | CC BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- El ajuste esta orientado al ingles; la salida en forma hablada de numeros solo aplica en ingles, mientras que en otros idiomas se mantiene la salida en cifras.
- La licencia CC BY-SA 4.0 es copyleft: obliga a atribucion y a compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- El modelo esta empaquetado en Core ML y depende de Apple Silicon y del runtime FluidAudio; no es portable directamente a entornos CUDA sin reconversion.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio con ruido, solapamientos de hablantes o acentos no representados en el entrenamiento.
- La model card menciona una ligera perdida adicional de puntos tras numeros en finales de frase (74 frente a 70 en el modelo base).
- Los datos de benchmarks estan parcialmente truncados en la model card; conviene consultar el repositorio de benchmarks para cifras completas y metodologia.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MimicScribe/parakeet-ultra-spoken-coreml
- Modelo base Core ML: https://huggingface.co/FluidInference/parakeet-ultra-coreml
- Linea NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Post-entrenamiento Moondream: https://huggingface.co/moondream/parakeet-ultra
- Blog del autor sobre el ajuste: https://mimicscribe.app/blog/spoken-form-parakeet
- Benchmarks de transcripcion en directo: https://github.com/MimicScribe/benchmarks/blob/main/live-transcription/results/RESULTS.md
- Benchmarks multilingues FLEURS: https://github.com/MimicScribe/benchmarks/blob/main/multilingual/RESULTS.md
- Repositorio complementario: https://github.com/MimicScribe/parakeet-spoken-form
- Runtime FluidAudio: https://github.com/FluidInference/FluidAudio
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Datasets Earnings: https://github.com/revdotcom/speech-datasets
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- ICSI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/icsi/
- LibriHeavy: https://github.com/k2-fsa/libriheavy
- LibriSpeech-PC: https://www.openslr.org/145/
- YODAS-Granary: https://huggingface.co/datasets/espnet/yodas-granary
- VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- FLEURS: https://huggingface.co/datasets/google/fleurs
- Mozilla Common Voice: https://commonvoice.mozilla.org/
- People's Speech: https://huggingface.co/datasets/MLCommons/peoples_speech
