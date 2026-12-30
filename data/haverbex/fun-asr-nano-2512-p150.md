# Haverbex/Fun-ASR-Nano-2512-P150

## Resumen
Haverbex/Fun-ASR-Nano-2512-P150 es un runtime experimental en Python que permite ejecutar el modelo de reconocimiento de voz Fun-ASR-Nano-2512 en un acelerador Tenstorrent Blackhole P150B, con un host CPU. No es un modelo entrenado nuevo: es una adaptación de inferencia que lee directamente los pesos GGUF originales (F16 o Q8_0) del modelo base FunAudioLLM/Fun-ASR-Nano-2512-GGUF, prepara las matrices en memoria con TT-NN y transcribe ficheros WAV mono de 16 kHz de entre 25 ms y 30 segundos.

El proyecto es relevante porque demuestra que un modelo ASR de aproximadamente 1,5-1,6 GB de matriz residente puede ejecutarse en silicio especializado de Tenstorrent sin reconvertir el checkpoint. En las pruebas del autor, la variante F16 en modo `fast` obtuvo un error de carácter del 8,79% en mandarín, 1,71% en inglés, 5,78-6,36% en japonés y 37,40% en cantonés, con un factor de tiempo real (RTF) de 0,383-0,542.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base ASR Fun-ASR-Nano; runtime sobre TT-NN para Tenstorrent Blackhole P150B) |
| Parametros totales | No disponible (tamano de fichero F16: 1.675.708.832 bytes; Q8_0: 1.045.334.432 bytes; 1.658 GB de matrices residentes en modo `fast`, 1.271 GB en modo `small`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (audio de entrada: 25 ms a 30 s; maximo 96 token IDs generados por defecto) |
| Tipos de cuantizacion | F16 (1.540 tensores F16) y Q8_0 (627 tensores Q8_0, 912 BF16 y 1 F16) |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja); evaluacion adicional con cantonés (37,40% CER) y coreano (rendimiento pobre, 207-255% CER) |
| Licencia | funasr-model-license-1.1 (licencia `other` en HF) |
| Formato de pesos | GGUF (consumidos directamente sin conversion previa a otro formato) |

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Fun-ASR-Nano-2512 de FunAudioLLM, orientada a reconocimiento automatico del habla multilingue, con pipeline `automatic-speech-recognition`. La model card disponible no detalla la arquitectura concreta del modelo (transformer, encoder-decoder, etc.) ni los datos de entrenamiento, salvo la referencia al dataset google/fleurs usado en la evaluacion fisica y la mencion en el README a un frontend de audio y formato de chat compartidos entre implementaciones.

La innovacion principal de este repositorio es de despliegue, no de entrenamiento: un runtime Python experimental que lee GGUF Q8_0 o F16 directamente, reconstruye los layouts de tensores en memoria con TT-NN (0.81.1) y ejecuta la inferencia en un Blackhole P150B. El decodificador aplica seleccion greedy y un límite por defecto de 96 token IDs, con seleccion automatica de idioma en el prompt por defecto. No se mencionan RLHF, DPO ni etapas de alineacion.

## Capacidades
- Transcripcion de voz a texto de un fichero WAV mono, 16 kHz, PCM16, de 25 ms a 30 segundos.
- Seleccion automatica de idioma en el prompt por defecto.
- Soporte de los idiomas chino, ingles y japones; evaluacion exploratoria en cantonés y coreano (con errores muy elevados en este ultimo).
- Decodificacion greedy con limite configurable de 96 token IDs y parada en EOS.
- Dos modos de memoria: `fast` (1.658 GB de matrices residentes) y `small` (1.271 GB, ahorro del 23,3%).
- Dos formatos de pesos soportados sin conversion: F16 y Q8_0.
- Salida opcional a fichero JSON con la transcripcion mediante `--report`.
- Verificaciones offline de integridad (`verify.py` y `--check`) que recomputan metricas y reconstruyen layouts sin abrir el dispositivo.
- No se mencionan capacidades de tool calling, agentes, vision, audio de entrada mayor de 30 s ni streaming.

## Casos de uso
- Transcripcion de notas de voz cortas en produccion: el modelo procesa WAV de hasta 30 segundos en un P150B con RTF de 0,383 (F16, `fast`), adecuado para ficheros de una sola locucion.
- Prototipado de ASR sobre silicio Tenstorrent: evaluar el rendimiento de Blackhole P150B con un modelo ASR real sin reconvertir checkpoints, gracias a la lectura directa de GGUF.
- Investigacion en inferencia heterogenea: comparar la fidelidad de una implementacion TT-NN frente a una referencia FP32 en CPU usando las metricas de coincidencia exacta de token IDs del repositorio.
- Despliegue con restricciones de memoria: el modo `small` reduce la asignacion a 1.271 GB, útil para entornos con presupuesto de memoria ajustado en el P150B.
- Pipeline offline de transcripcion de clips cortos: los comandos `verify.py` y `run.py` funcionan sin red tras la descarga, lo que permite auditorias reproducibles.
- Analisis de calidad multilingue en mandarin, ingles, japones y cantonés: los datos de CER por idioma del README permiten estimar la idoneidad por idioma antes de integrar el modelo.

## Benchmarks y rendimiento
Evaluacion fisica sobre 25 clips del test de google/fleurs (213,12 segundos en total), cinco por grupo: mandarín, inglés, japonés, cantonés (conjunto principal) y coreano (exploratorio).

| GGUF | Modo | Errores de caracter (principal) | IDs exactos (principal) | IDs exactos (todos) | Terminacion en EOS | RTF principal / total |
|---|---|---|---|---|---|---|
| Q8_0 | `fast` | 80/921 (8,69%) | 19/20 | 22/25 | 21/25 | 0,586 / 0,719 |
| Q8_0 | `small` | 80/921 (8,69%) | 19/20 | 21/25 | 22/25 | 0,490 / 0,623 |
| Q8_0 | Referencia CPU | 81/921 (8,79%) | — | — | 21/25 | — |
| F16 | `fast` | 81/921 (8,79%) | 20/20 | 24/25 | 21/25 | 0,383 / 0,542 |
| F16 | `small` | 80/921 (8,69%) | 19/20 | 21/25 | 21/25 | 0,391 / 0,581 |
| F16 | Referencia CPU | 81/921 (8,79%) | — | — | 21/25 | — |

Error de caracter por idioma (CER):

| GGUF | Modo | Mandarín | Inglés | Japonés | Cantonés | Coreano | Total 25 |
|---|---|---|---|---|---|---|---|
| Q8_0 | `fast` | 8,78% | 1,71% | 5,78% | 37,40% | 255,62% | 48,68% |
| Q8_0 | `small` | 8,78% | 1,71% | 5,78% | 37,40% | 216,29% | 42,31% |
| Q8_0 | Referencia CPU | 8,78% | 1,71% | 6,36% | 37,40% | 235,96% | 45,59% |
| F16 | `fast` | 8,78% | 1,71% | 6,36% | 37,40% | 212,92% | 41,86% |
| F16 | `small` | 8,78% | 1,71% | 5,78% | 37,40% | 243,26% | 46,68% |
| F16 | Referencia CPU | 8,78% | 1,71% | 6,36% | 37,40% | 207,87% | 41,04% |

El WER en inglés fue de 6/104 palabras (5,77%) en todas las filas. Las metricas se calculan sobre totales de edicion por corpus tras normalizacion Unicode NFKC, plegado de mayusculas y conversion de puntuacion a espacios.

## Requisitos de hardware
- Acelerador Tenstorrent Blackhole P150B obligatorio para la inferencia y un host CPU con Linux y TT-Metal operativo.
- Memoria residente en el dispositivo: 1.658 GB de matrices en modo `fast`; 1.271 GB en modo `small` (23,3% menos).
- Entorno probado: Python 3.10.19, TT-NN 0.81.1, PyTorch 2.11.0+cpu, tokenizers 0.22.2.
- Variables recomendadas: `OMP_NUM_THREADS=4`, `OPENBLAS_NUM_THREADS=1`, `TOKENIZERS_PARALLELISM=false`.
- No se describe despliegue en GPU consumer, vLLM, llama.cpp, Ollama ni TGI: el runtime es especifico de TT-NN.
- Latencia: RTF de 0,383 a 0,719 segun formato y modo (menor es mejor), medido sin carga de disco ni puntuacion.
- Almacenamiento: fichero F16 de 1.675.708.832 bytes o Q8_0 de 1.045.334.432 bytes, descargados aparte del repositorio (tamano del repo: 0,0 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haverbex/Fun-ASR-Nano-2512-P150 | No disponible (1.658 GB de matrices en `fast`) | Audio de 25 ms a 30 s | CER mandarín 8,78%, inglés 1,71%, japonés 5,78-6,36%, cantonés 37,40% | funasr-model-license-1.1 | Hugging Face, runtime Tenstorrent P150B |
| FunAudioLLM/Fun-ASR-Nano-2512-GGUF (base) | No disponible | No disponible | No disponible en esta informacion | funasr-model-license-1.1 | Hugging Face |
| FunAudioLLM/Fun-ASR-Nano-2512 | No disponible | No disponible | No disponible en esta informacion | No disponible en esta informacion | Hugging Face; remite a un checkpoint multilingue separado para coreano |

## Limitaciones y advertencias
- Rendimiento pobre en coreano: CER de 207,87% a 255,62%; la model card original recomienda un checkpoint multilingue separado para usuarios de coreano.
- Error alto en cantonés: 37,40% CER en todas las variantes.
- Entrada restringida a WAV mono de 16 kHz, PCM16, entre 25 ms y 30 segundos; no hay soporte de audio más largo ni de streaming.
- Limite de 96 token IDs por defecto: los clips que no alcanzan EOS quedan truncados y siguen contabilizandose en las metricas (4 de 25 en los casos medidos).
- Runtime experimental y de inferencia desactivada en el hub (`inference: false`); requiere TT-Metal y un P150B, no es portable a GPU convencional.
- El fichero JSON opcional de `--report` puede contener grabaciones personales; debe mantenerse privado.
- Licencia funasr-model-license-1.1: revisar las condiciones antes de uso comercial; los pesos fuente y el tokenizer deben descargarse por separado y cumplir su licencia.
- Las mediciones secuenciales del autor no aislan el efecto del formato de origen sobre la velocidad.
- No se dispone de datos sobre sesgos, alucinaciones fuera del dominio evaluado ni cobertura de idiomas adicionales.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Haverbex/Fun-ASR-Nano-2512-P150
- Modelo base GGUF: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-GGUF
- Revision fijada del base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-GGUF/tree/7e2d2983037df4c666c513b4cc58f833a767b6f1
- Licencia del base: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-GGUF/blob/7e2d2983037df4c666c513b4cc58f833a767b6f1/README.md#license
- Model card original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Dataset de evaluacion: https://huggingface.co/datasets/google/fleurs/tree/70bb2e84b976b7e960aa89f1c648e09c59f894dd
