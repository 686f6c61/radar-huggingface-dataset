# mutaician/dj-afro-tts-asr

## Resumen

DJ Afro TTS ASR es un modelo de reconocimiento automatico del habla (ASR) publicado por el usuario mutaician, resultado de un ajuste fino del checkpoint Sauti NeMo TDT 0.6B de MsingiAI, que a su vez adapta NVIDIA Parakeet TDT 0.6B v3. El modelo esta especializado en transcribir narracion en suajili de Kenia con presencia de sheng (jerga urbana de Nairobi) y cambios de codigo hacia el ingles. Su proposito original fue generar transcripciones preliminares dentro del pipeline de construccion del dataset DJ Afro TTS.

Tecnicamente emplea la arquitectura Token-and-Duration Transducer (TDT), una variante de los transductores recurrentes que predice conjuntamente tokens y duraciones, implementada sobre la libreria NeMo de NVIDIA. Con 0,6 mil millones de parametros, esta disenado para inferencia eficiente en un solo dispositivo y para audio de 16 kHz mono. El ajuste fino se realizo sobre un conjunto muy reducido de 440 clips corregidos manualmente, lo que condiciona su alcance y su robustez.

El modelo es relevante por su caracter bilingue y code-switching en un dominio linguistico poco cubierto (suajili keniano con sheng) y por su licencia permisiva CC BY 4.0, que facilita su reutilizacion. No obstante, su benchmark se limita a 41 clips de un unico narrador, por lo que debe tratarse como un componente experimental mas que como un sistema ASR de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), encoder-decoder con red conjunta |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos de audio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | suajili (sw) e ingles (en), con sheng y code-switching |
| Licencia | CC BY 4.0 |
| Formato de pesos | archivo `.nemo` (checkpoint NeMo; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA Parakeet TDT 0.6B v3, un transductor TDT que combina un encoder convolucional-recurrente con un decoder y una red conjunta que predice simultaneamente el token y su duracion. Sobre esa base, MsingiAI produjo la adaptacion Sauti NeMo TDT 0.6B y, posteriormente, mutaician realizo un ajuste fino adicional en el que se entrenaron las cuatro capas superiores del encoder, el decoder y la red conjunta. El resto de los pesos permanecio congelado.

El conjunto de entrenamiento consistio en 440 clips con correccion manual, y la seleccion de la epoca (18) se realizo mediante tasa de error de caracteres (CER) sobre una particion de desarrollo independiente de 48 clips. El pipeline de datos del dataset DJ Afro TTS conservaba una transcripcion automatica cuando un segundo modelo ASR coincidia dentro de un umbral configurado y aplicaba correcciones manuales cuando estaban disponibles. No se indica el numero de tokens ni la composicion completa del corpus, ni si hubo entrenamiento con RLHF o DPO (no aplicable en ASR).

## Capacidades

- Transcripcion de voz a texto en suajili keniano con presencia de sheng.
- Manejo de code-switching suajili-ingles dentro de un mismo enunciado.
- Procesamiento de audio de 16 kHz mono, por lotes mediante `batch_size`.
- Emision de texto normalizado con puntuacion limitada.
- Integracion con NeMo Toolkit 3.0.0 y PyTorch 2.13 en Linux con CUDA.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de narracion y locucion en suajili: el modelo esta afinado sobre narracion de un unico locutor, por lo que encaja en la transcripcion de contenido hablado de estilo similar con audio limpio a 16 kHz.
- Generacion de transcripciones preliminares en pipelines de datasets: puede producir borradores que luego se corrigen manualmente, reduciendo el coste de anotacion, tal como se uso en el dataset DJ Afro TTS.
- Investigacion sobre code-switching suajili-ingles: sirve como punto de partida para estudiar el rendimiento de transductores TDT en entornos bilingues con sheng.
- Prototipos de subtitulado para contenido de creadores kenianos: util para generar subtitulos en entornos controlados con revision posterior.
- Ajuste fino adicional: al estar liberado bajo CC BY 4.0, puede servir de base para adaptaciones a otros locutores o dominios con datos propios.
- Evaluacion comparativa de ASR de bajo coste: con 0,6B parametros puede ejecutarse en un solo dispositivo y emplearse como linea base en experimentos academicos.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | DJ Afro TTS ASR | Sauti base |
|---|---|---|---|
| 41 clips, 3,3 minutos, un narrador | CER | 12,2 % | 15,3 % |
| 41 clips, 3,3 minutos, un narrador | WER | 34,0 % | 42,2 % |

Los resultados corresponden a un benchmark pequeno de un unico narrador con la misma normalizacion de texto. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,6B parametros el checkpoint en precision original ocupa en torno a 2,5 GB, por lo que cabe con holgura en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos unos pocos GB de VRAM; el ejemplo se valido en Linux con CUDA.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: NeMo Toolkit 3.0.0 (`ASRModel.restore_from` + `transcribe`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DJ Afro TTS ASR | 0,6B | no disponible | 12,2 % CER / 34,0 % WER | CC BY 4.0 | Hugging Face (NeMo) |
| Sauti NeMo TDT 0.6B (MsingiAI) | 0,6B | no disponible | 15,3 % CER / 42,2 % WER | no disponible en la informacion | Hugging Face (NeMo) |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6B | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (NeMo) |

## Limitaciones y advertencias

- Benchmark muy reducido: 41 clips y 3,3 minutos de un unico narrador; los resultados no son extrapolables a otros hablantes ni a audio ruidoso.
- Riesgo de errores de transcripcion y de alucinacion en segmentos ambiguos o con solapamiento de idiomas.
- Puntuacion limitada y texto normalizado, lo que puede requerir postprocesado para subtitulos o documentos.
- Posibles sesgos derivados de un corpus de un solo locutor y de un dominio concreto (narracion y contenido musical).
- Licencia CC BY 4.0: permite uso comercial con atribucion a NVIDIA, MsingiAI y mutaician; es necesario conservar los avisos de licencia y atribucion.
- Requiere NeMo Toolkit y un entorno Python/CUDA especifico (Python 3.12, NeMo 3.0.0, PyTorch 2.13), lo que limita su portabilidad frente a formatos GGUF u ONNX.
- No apto como sistema ASR de proposito general sin validacion previa en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mutaician/dj-afro-tts-asr
- Dataset DJ Afro TTS: https://huggingface.co/datasets/mutaician/dj-afro-tts-dataset
- Codigo de entrenamiento y evaluacion: https://github.com/mutaician/dj-afro-tts
- Modelo base Sauti NeMo TDT 0.6B: https://huggingface.co/msingiai/sauti-nemo-tdt-0.6b
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
