# jwlipfert/wav2vec2-ainu-kimura

## Resumen

wav2vec2-ainu-kimura es un modelo de reconocimiento automatico del habla (ASR) obtenido mediante fine-tuning de facebook/wav2vec2-base sobre un corpus de ainu, una lengua minoritaria del norte de Japon practicamente sin recursos digitales. Lo publica el usuario jwlipfert en Hugging Face bajo licencia Apache 2.0. El modelo parte de la arquitectura wav2vec2, un transformer convolucional-recurrente de 94,4 millones de parametros que aprende representaciones directamente de la forma de onda de audio sin necesidad de transcripciones foneticas.

El interes del modelo es doble. Por un lado, aborda una lengua de bajos recursos para la que existen muy pocos sistemas ASR publicos, y lo hace con un WER de 0,3979 en el conjunto de evaluacion, un resultado modesto pero funcional para un dominio tan limitado. Por otro, sirve como ejemplo reproducible de adaptacion de un modelo preentrenado grande (wav2vec2-base, entrenado originalmente sobre miles de horas de ingles) a un idioma con datos escasos mediante fine-tuning supervisado.

La model card es practicamente automatica (generada por el Trainer de Hugging Face) y no documenta el dataset de entrenamiento, los idiomas cubiertos ni los usos previstos. Esa opacidad es la principal advertencia para quien quiera usarlo en produccion. El modelo es relevante ahora como referencia para investigacion en ASR de lenguas minoritarias y como punto de partida para quien quiera replicar el pipeline con otros corpus de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (CNN feature extractor + transformer encoder) |
| Parametros totales | 94.393.244 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; wav2vec2-base acepta segmentos de varios segundos, tipicamente hasta ~30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (por el nombre y el corpus, presumiblemente ainu; no declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

wav2vec2-base es un modelo de ASR end-to-end que combina un extractor de caracteristicas convolucional (varias capas de convolucion 1D sobre la forma de onda cruda) con un encoder transformer de 12 capas y dimension oculta 768. El preentrenamiento original de Facebook se hizo con aprendizaje contrastivo auto-supervisado sobre audio sin etiquetar, y la cabeza de clasificacion CTC se anade en el fine-tuning supervisado. El resultado es un modelo que emite directamente tokens de caracteres o subpalabras alineados con el audio.

El fine-tuning documentado en la model card usa los siguientes hiperparametros: learning rate 1e-4, batch efectivo de 32 (8 por dispositivo con 4 pasos de acumulacion), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 1000 pasos de warmup, 5000 pasos de entrenamiento totales, semilla 42 y precision mixta nativa (AMP). No se especifica el numero de tokens de audio, la composicion del dataset ni si hubo data augmentation. El entrenamiento se realizo con Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se menciona RLHF, DPO ni ninguna innovacion adicional de decodificacion.

## Capacidades

- Reconocimiento automatico del habla (transcripcion audio a texto) sobre el dominio y la lengua del corpus de fine-tuning.
- Salida CTC a nivel de caracteres o subpalabras, segun el tokenizer heredado de wav2vec2-base.
- Procesamiento de audio de entrada en formato de forma de onda mono, tipicamente a 16 kHz (configuracion estandar de wav2vec2).
- No soporta tool calling, function calling ni uso como agente.
- No soporta vision, audio generativo ni modos de razonamiento explicito (no hay etiquetas think).
- Capacidades multilingues: no declaradas; el modelo esta especializado en el corpus de fine-tuning.
- No dispone de modo de pensamiento ni de decodificacion especulativa documentada.

## Casos de uso

- Transcripcion de grabaciones de campo en ainu: el modelo puede convertir entrevistas o corpus orales en texto para proyectos de documentacion linguistica, siempre que el audio se parezca al dominio de entrenamiento.
- Investigacion en ASR de bajos recursos: sirve como baseline reproducible para comparar tecnicas de fine-tuning sobre lenguas minoritarias con pocos datos.
- Prototipado de herramientas de preservacion cultural: integrable en aplicaciones que digitalizan y transcriben material oral de comunidades ainu.
- Evaluacion de tecnicas de adaptacion de dominio: util para medir como se comporta un modelo preentrenado en ingles al transferirse a una lengua no relacionada.
- Generacion de transcripciones aproximadas para anotacion asistida: un humano puede corregir la salida del modelo en lugar de transcribir desde cero, reduciendo el coste de anotacion.
- Educacion y divulgacion: permite demostrar en un cuaderno o demo el flujo completo de un pipeline ASR con wav2vec2 sobre una lengua poco representada.
- Base para fine-tuning adicional: al estar en safetensors y con licencia Apache 2.0, puede reentrenarse sobre otros corpus ainu o lenguas cercanas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del conjunto de evaluacion declarados por el autor en la model card. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a ASR) ni comparaciones con otros sistemas.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 1,6571 |
| WER (evaluacion) | 0,3979 |

Evolucion del WER durante el entrenamiento (seleccion de pasos):

| Paso | Epoch | Validation loss | WER |
|---|---|---|---|
| 500 | 3,40 | 2,0689 | 1,0000 |
| 1000 | 6,81 | 1,1509 | 0,5869 |
| 2000 | 13,61 | 1,3310 | 0,4382 |
| 3000 | 20,41 | 1,4579 | 0,4243 |
| 4000 | 27,21 | 1,6369 | 0,4064 |
| 5000 | 34,01 | 1,6571 | 0,3979 |

El WER mejora de forma monotona aunque el validation loss repunta a partir del paso 2000, lo que sugiere cierto sobreajuste y que la metrica CTC no sigue exactamente la perdida.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB solo para pesos (94,4 M de parametros), mas overhead de activaciones y del feature extractor; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- En fp16 o bf16 el modelo ocupa alrededor de 0,2 GB de pesos, por lo que es viable incluso en GPUs integradas o en CPU para audios cortos.
- GPUs recomendadas: cualquier RTX 3060 o superior sobra; A100/H100 no son necesarias salvo para procesar lotes grandes en batch.
- Cabe en GPU consumer: si, practicamente cualquier modelo con 4 GB de VRAM o mas.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), vLLM no aplica (no es un modelo de lenguaje generativo), llama.cpp no soporta wav2vec2 de forma nativa, TGI no esta pensado para ASR CTC. La via recomendada es transformers con PyTorch o un servidor propio con FastAPI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-ainu-kimura | 94,4 M | audio de varios segundos | 0,3979 (evaluacion propia) | apache-2.0 | Hugging Face |
| facebook/wav2vec2-base | 94,4 M | audio de varios segundos | no disponible (modelo base) | apache-2.0 | Hugging Face |
| Otros fine-tunes de wav2vec2 para lenguas minoritarias | ~94 M | audio de varios segundos | variable, no comparable | variable | Hugging Face |

No se dispone de comparaciones directas con sistemas ASR especificos de ainu en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es automatica y no documenta el dataset de entrenamiento, los idiomas cubiertos ni los usos previstos; el autor indica explicitamente "More information needed" en varias secciones.
- WER de 0,3979 en evaluacion: casi el 40 % de las palabras se transcriben mal, lo que limita su uso sin revision humana.
- Riesgo de alucinacion y de sustituciones foneticas: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas, especialmente en audio ruidoso o fuera del dominio.
- Sesgos desconocidos: al no documentarse la composicion del corpus, no se puede evaluar el sesgo de hablantes, dialectos o genero.
- Limitaciones de contexto: wav2vec2-base esta pensado para segmentos cortos; audios largos requieren troceado y pueden degradar la coherencia entre segmentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base facebook/wav2vec2-base tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat para produccion: el repo ocupa 18,9 GB, probablemente por checkpoints intermedios; conviene descargar solo los pesos finales.
- No hay garantia de que el modelo funcione fuera del dominio exacto de entrenamiento; para otros corpus ainu habria que validar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwlipfert/wav2vec2-ainu-kimura
- Modelo base: https://huggingface.co/facebook/wav2vec2-base
- Documentacion de wav2vec2 en transformers: https://huggingface.co/docs/transformers/model_doc/wav2vec2
- Paper original de wav2vec2 (Baevski et al., 2020): https://arxiv.org/abs/2006.11477
