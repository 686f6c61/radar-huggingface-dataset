# Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft

## Resumen
EchoDraft para Qwen3-ASR-0.6B-zh-TW es un modelo borrador (draft model) de 21,0 M de parametros disenado para acelerar la decodificacion del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW mediante decodificacion especulativa. Lo desarrolla el usuario Maxkuo y se publica bajo licencia CC-BY-SA-4.0. No es un modelo de ASR por si mismo: predice los siguientes tokens para que el modelo base los verifique en una sola pasada, manteniendo la salida final controlada por Qwen3-ASR.

La relevancia de este modelo radica en que ofrece una aceleracion de hasta 3,0x en la decodificacion de mandarin taiwanes y 2,57x de media en otros seis conjuntos en ingles y mandarin sobre una RTX 3060 Ti con 5 conjeturas por ronda. Al tratarse de un unico bloque sin self-attention y sin cache creciente, su coste computacional es muy bajo y los mismos pesos funcionan en PyTorch y MLX.

El modelo esta restringido exclusivamente a Qwen3-ASR-0.6B-zh-TW (version de precision completa o su variante MLX de 8 bits) y no es un `assistant_model` compatible con transformers ni vLLM.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Bloque unico tipo EchoDraft (sin self-attention, sin cache creciente), entrenado como draft model para decodificacion especulativa |
| Parametros totales | 21.008.640 (21,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (atende a los estados de audio de la capa 21 de 28 del modelo base) |
| Tipos de cuantizacion | No disponible; el autor menciona ejecucion en precision completa (PyTorch) y en MLX 8-bit junto al modelo base |
| Idiomas soportados | zh (mandarin taiwanes y mandarin continental), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (libreria pytorch), con soporte MLX |

## Arquitectura y entrenamiento
El draft model consta de un unico bloque sin self-attention y sin cache que crece durante la decodificacion. Qwen3-ASR introduce el audio como parte de la entrada del decodificador y este atraviesa todas las capas; EchoDraft atiende a los estados que la capa 21 de 28 deja en las posiciones de audio, estados que Qwen ya calcula. Para cada conjetura, el bloque combina el token anterior con un estado que arrastra de la conjetura previa, atiende a esos estados de audio y aplica una capa feed-forward. El estado arrastrado parte del estado oculto final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de propagarse. Las conjeturas se puntuan con la propia matriz de embeddings de Qwen sobre los 32.768 tokens mas frecuentes en las transcripciones de entrenamiento de la version anterior.

Qwen permanecio congelado durante el entrenamiento y el draft model aprendio a predecir lo que Qwen escribe, sin utilizar transcripciones humanas. Los datos de entrenamiento ascienden a 223 horas de mandarin taiwanes, mandarin continental e ingles procedentes de nueve fuentes publicas, y el dataset asociado es Maxkuo/Qwen3-ASR-zh-TW-draft-train. La descripcion del entrenamiento se detalla en el informe tecnico "EchoDraft: Where Should the Draft Listen?".

## Capacidades
- Prediccion de tokens para decodificacion especulativa junto a Qwen3-ASR-0.6B-zh-TW (no transcribe por si solo).
- Generacion de hasta 5 conjeturas por ronda con 4,18 tokens por ronda en mandarin taiwanes y 3,59 en los otros seis conjuntos.
- Ejecucion en PyTorch con CUDA Graphs en bfloat16 y en MLX sobre Apple Silicon con el modelo base en 8-bit.
- Soporte de mandarin taiwanes, mandarin continental e ingles, con textos que incluyen terminos en ingles en el mandarin taiwanes.
- No soporta tool calling, agentes, vision ni audio directo: es exclusivamente un modelo borrador.
- No es un `assistant_model` utilizable de forma directa en transformers ni vLLM.

## Casos de uso
- Transcripcion de audio en tiempo real en aplicaciones de mandarin taiwanes: al reducir la latencia de decodificacion (hasta 3,0x), el draft model permite procesar segmentos con menor tiempo de espera en interfaces conversacionales.
- Procesamiento por lotes de corpus academicos en mandarin taiwanes (por ejemplo, grabaciones tipo NTUML2021): con 4,38 tokens por ronda se acelera el pipeline de transcripcion sin cambiar la salida final de Qwen.
- Servicios de subtitulado y actas de reuniones en mandarin con vocabulario tecnico en ingles: util para reuniones tipo AliMeeting o AISHELL-4, donde el ratio de aceptacion es de 3,41-3,42 tokens por ronda.
- Despliegue en hardware de consumo: usuarios con una RTX 3060 Ti u GPUs similares pueden obtener ganancias de 2,23x-3,11x en decodificacion sin cambiar la arquitectura del modelo base.
- Ejecucion local en Apple Silicon: la misma pareja MLX (modelo base 8-bit + draft) permite transcripcion rapida en portatiles con chip M.
- Integracion en pipelines personalizados de ASR: el paquete `qwen3-asr-draft` (version 0.2.0 o superior) expone `decode_chunk` para incorporar la decodificacion especulativa en bucles propios.

## Benchmarks y rendimiento
El autor proporciona metricas de tokens por ronda (medidas offline) y de velocidad de decodificacion. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de ASR como WER.

| Test set | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas | 8 conjeturas |
|---|---:|---:|---:|---:|---:|
| Common Voice 19 zh-TW test (mandarin taiwanes, lectura) | 1,85 | 2,53 | 3,13 | 3,97 | 4,94 |
| NTUML2021 test (clases en mandarin taiwanes con terminos en ingles) | 1,88 | 2,60 | 3,29 | 4,38 | 5,50 |
| LibriSpeech test-clean (ingles, lectura) | 1,84 | 2,54 | 3,14 | 4,04 | 4,94 |
| LibriSpeech test-other (ingles, lectura) | 1,81 | 2,46 | 3,00 | 3,79 | 4,50 |
| AISHELL-1 test (mandarin, lectura) | 1,78 | 2,38 | 2,88 | 3,55 | 4,02 |
| AliMeeting (reuniones en mandarin) | 1,76 | 2,37 | 2,81 | 3,41 | 3,89 |
| AISHELL-4 test (reunion en mandarin) | 1,76 | 2,37 | 2,78 | 3,42 | 3,88 |
| AMI (reuniones en ingles) | 1,75 | 2,35 | 2,76 | 3,35 | 3,81 |

Velocidad en RTX 3060 Ti (PyTorch, CUDA Graphs, bfloat16, 5 conjeturas por ronda, un segmento a la vez):

| Test set | Solo decodificacion | Incluyendo codificador de audio y prompt |
|---|---:|---:|
| Common Voice 19 zh-TW test | 2,88x | 1,71x |
| NTUML2021 test | 3,11x | 1,80x |
| LibriSpeech test-clean | 2,85x | 2,17x |
| LibriSpeech test-other | 2,77x | 2,06x |
| AISHELL-1 test | 2,61x | 1,76x |
| AliMeeting | 2,39x | 1,77x |
| AISHELL-4 test | 2,57x | 2,09x |
| AMI | 2,23x | 1,68x |
| Media mandarin taiwanes | 3,00x | 1,75x |
| Media otros seis conjuntos | 2,57x | 1,92x |

## Requisitos de hardware
- El draft model ocupa aproximadamente 0,3 GB (en el repo completo conviven los pesos PyTorch y la conversion MLX); su VRAM adicional respecto al modelo base es minima.
- GPU evaluada por el autor: NVIDIA RTX 3060 Ti, con dos conjuntos de mandarin taiwanes (100 segmentos, 5 repeticiones de medida) y 40 segmentos por conjunto para el resto (3 repeticiones).
- Cabe en GPUs de consumo de gama media como la RTX 3060 Ti; los requisitos del modelo base Qwen3-ASR-0.6B son los que dominan el consumo total de VRAM.
- Despliegue: paquete `qwen3-asr-draft` (version >= 0.2.0) sobre PyTorch con CUDA Graphs y bfloat16; en Apple Silicon mediante `mlx-qwen3-asr` con el modelo base en 8-bit.
- Latencia y velocidad: 3,00x de media en decodificacion de mandarin taiwanes y 2,57x en los otros seis conjuntos (5 conjeturas). Con varios segmentos decodificados a la vez la ganancia es menor.
- No es compatible con transformers ni vLLM como `assistant_model`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft | 21,0 M | No disponible | 3,0x/2,57x de aceleracion en decodificacion; 4,18/3,59 tokens por ronda | cc-by-sa-4.0 | Solo con Qwen3-ASR-0.6B-zh-TW |
| Maxkuo/Qwen3-ASR-0.6B-EchoDraft | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion | Con el modelo oficial Qwen3-ASR-0.6B |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8 | No disponible | No disponible | Modelo base en MLX 8-bit (sin draft) | No disponible en la informacion | Apple Silicon |

No se proporcionan datos suficientes para comparar con otros draft models genericos (por ejemplo, EAGLE o Medusa) del ecosistema Qwen.

## Limitaciones y advertencias
- No es un modelo de ASR: no puede transcribir por si solo y solo funciona junto a Qwen3-ASR-0.6B-zh-TW (version completa o MLX 8-bit).
- No es un `assistant_model` de transformadores ni de vLLM; requiere el paquete `qwen3-asr-draft` (>= 0.2.0) y su bucle de decodificacion.
- El texto puede diferir ligeramente del decoding sin draft: al comprobar varios tokens a la vez el redondeo cambia y dos elecciones casi empatadas pueden intercambiarse. Segun el autor, 4 de 200 segmentos cronometrados de mandarin taiwanes difirieron.
- La ganancia de velocidad se reduce al decodificar varios segmentos en paralelo.
- Restriccion de licencia: CC-BY-SA-4.0 exige atribucion y compartir igual, lo que puede afectar a productos comerciales cerrados que incorporen la obra derivada.
- Los conjuntos de evaluacion no estan en los datos de entrenamiento, pero otras grabaciones de Common Voice zh-TW y otras clases de NTUML2021 si lo estan, lo que puede sobreestimar el rendimiento en ese dominio.
- No se han publicado evaluaciones de sesgos, alucinacion o degradacion de WER al usar speculative decoding.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft
- Modelo base (precision completa): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Modelo base MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Version oficial del draft: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
- Repositorio del paquete: https://github.com/maxkuo-gc/qwen3-asr-draft
- Informe tecnico (PDF): https://github.com/maxkuo-gc/qwen3-asr-draft/blob/main/docs/EchoDraft-report.pdf
