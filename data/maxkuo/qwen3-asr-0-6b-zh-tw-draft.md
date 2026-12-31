# Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft

## Resumen

EchoDraft para Qwen3-ASR-0.6B-zh-TW es un modelo borrador (draft model) de 21 millones de parametros desarrollado por Maxkuo para acelerar la decodificacion del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un ajuste fino de Qwen3-ASR especializado en mandarin de Taiwan. No es un modelo de transcripcion autonomo: su unica funcion es proponer tokens candidatos que el modelo principal verifica en una sola pasada dentro de un esquema de decodificacion especulativa, de modo que Qwen sigue decidiendo cada token final.

La relevancia tecnica del modelo radica en su arquitectura minimalista y en el mecanismo EchoDraft: un unico bloque sin self-attention y sin cache que crece durante la decodificacion, que atiende a los estados que la capa 21 de las 28 del decoder de Qwen deja en las posiciones de audio. Segun el autor, esto produce una aceleracion de 3,0x en la decodificacion de mandarin de Taiwan y de 2,57x de media en otros seis conjuntos de ingles y mandarin, medidos en una RTX 3060 Ti con 5 conjeturas por ronda.

El modelo se publica bajo licencia CC BY-SA 4.0, con pesos en safetensors y soporte tanto para PyTorch como para MLX (Apple Silicon), y esta disenado exclusivamente para funcionar con el ajuste fino zh-TW en precision completa o en su variante MLX de 8 bits. Su interes actual para desarrolladores es que permite reducir la latencia de transcripcion en hardware de consumo sin degradar significativamente la salida del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque unico tipo draft sin self-attention, con atencion a estados de audio de Qwen y capa feed-forward; lleva un estado recurrente normalizado entre pasos |
| Parametros totales | 21.008.640 (21,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana independiente; opera sobre el contexto del modelo principal Qwen3-ASR-0.6B-zh-TW |
| Tipos de cuantizacion | Pesos en precision completa (entrenamiento/inferencia en PyTorch bfloat16 con CUDA Graphs); el modelo acompanante existe tambien en 8-bit MLX |
| Idiomas soportados | zh (mandarin de Taiwan y mandarin continental), en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (libreria pytorch); mismo conjunto de pesos ejecutable en PyTorch y MLX |

## Arquitectura y entrenamiento

El borrador es un unico bloque sin self-attention y sin cache que crezca durante la decodificacion. En Qwen3-ASR el audio forma parte de la entrada del decoder y atraviesa todas sus capas. El draft model atiende a los estados que la capa 21 de las 28 del decoder de Qwen deja en las posiciones de audio, estados que Qwen ya calcula. Para cada conjetura, el bloque combina el token anterior con un estado que arrastra de la conjetura previa, atiende a esos estados de audio y aplica una capa feed-forward. El estado arrastrado se inicializa a partir del estado oculto final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de propagarse. Las conjeturas se puntuan con la propia matriz de embeddings de Qwen sobre los 32.768 tokens mas frecuentes en las transcripciones de entrenamiento de la version anterior.

Durante el entrenamiento Qwen permanecio congelado y el borrador aprendio a predecir lo que Qwen escribe, por lo que no se usaron transcripciones humanas. Los datos proceden de 223 horas de mandarin de Taiwan, mandarin continental e ingles extraidas de nueve corpus publicos (el texto de la model card se interrumpe en "127.948 segment"), y se alojan en el dataset Maxkuo/Qwen3-ASR-zh-TW-draft-train. No se documenta uso de RLHF ni de DPO. El metodo completo y los experimentos se describen en el informe tecnico "EchoDraft: Where Should the Draft Listen?".

## Capacidades

- Prediccion de tokens candidatos para decodificacion especulativa sobre Qwen3-ASR-0.6B-zh-TW (no transcribe por si solo).
- Aceleracion de la decodificacion: 3,0x en mandarin de Taiwan y 2,57x de media en ingles y mandarin, con 5 conjeturas por ronda.
- Aceptacion media de 4,18 tokens por ronda en mandarin de Taiwan y 3,59 en el resto de conjuntos con 5 conjeturas (frente a 1 sin borrador).
- Funcionamiento con numero variable de conjeturas (1, 2, 3, 5 y 8 documentadas).
- Compatibilidad con PyTorch (GPU NVIDIA, bfloat16 y CUDA Graphs) y con MLX (Apple Silicon) usando los mismos pesos.
- Integracion mediante la libreria qwen3-asr-draft (version 0.2.0 o superior) y la funcion `decode_chunk` del repositorio.
- Soporta audio en chino (mandarin de Taiwan, mandarin continental y reuniones) e ingles; el texto generado lo decide siempre el modelo principal.
- No es un `assistant_model` compatible con transformers o vLLM.

## Casos de uso

- Transcripcion de audio en tiempo casi real en equipos con GPU de consumo: usar el par Qwen3-ASR-0.6B-zh-TW + este borrador con 5 conjeturas permite ganar en torno a 1,7x–1,8x de extremo a extremo (encoder de audio y prompt incluidos) en una RTX 3060 Ti, suficiente para dictado o subtitulado local.
- Procesado por lotes de grabaciones largas de mandarin de Taiwan: con decodificacion de un segmento cada vez se obtiene la mayor aceleracion (3,0x en decodificacion), reduciendo el tiempo total de transcripcion de cursos o conferencias.
- Despliegue local en Mac con Apple Silicon: gracias a la variante MLX de 8 bits y a los mismos pesos del borrador, se puede montar un pipeline de ASR privado sin GPU NVIDIA.
- Reconocimiento de clases y conferencias con terminos en ingles: el borrador fue evaluado en NTUML2021 (mandarin de Taiwan con terminos en ingles) con 4,38 tokens por ronda a 5 conjeturas, adecuado para material academico bilingue.
- Transcripcion de reuniones multihablante en mandarin e ingles: los conjuntos AliMeeting, AISHELL-4 y AMI muestran aceleraciones de 2,23x–2,57x en decodificacion, utiles para diarizacion seguida de ASR en servidores modestos.
- Pruebas de investigacion sobre decodificacion especulativa en modelos de audio: el diseno sin self-attention ni cache creciente y la dependencia de estados intermedios del decoder lo convierten en un caso reproducible para experimentar con el numero de conjeturas y el numero de capas participantes.
- Integracion en herramientas de linea de comandos: el flujo `qwen3-asr-draft try` decodifica dos veces (con y sin borrador) y compara tiempos, tokens por ronda y fragmentos identicos, util para validar despliegues antes de llevarlos a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (WER, MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos publicados miden eficiencia de decodificacion especulativa.

Tokens por ronda (medidos offline en todos los segmentos de cada conjunto; 100 segmentos de NTUML2021 y las primeras 300 frases de Common Voice):

| Conjunto de test | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas | 8 conjeturas |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test (mandarin de Taiwan, leido) | 1,85 | 2,53 | 3,13 | 3,97 | 4,94 |
| NTUML2021 test (clases de mandarin de Taiwan con terminos en ingles) | 1,88 | 2,60 | 3,29 | 4,38 | 5,50 |
| LibriSpeech test-clean (ingles, leido) | 1,84 | 2,54 | 3,14 | 4,04 | 4,94 |
| LibriSpeech test-other (ingles, leido) | 1,81 | 2,46 | 3,00 | 3,79 | 4,50 |
| AISHELL-1 test (mandarin, leido) | 1,78 | 2,38 | 2,88 | 3,55 | 4,02 |
| AliMeeting (reuniones en mandarin) | 1,76 | 2,37 | 2,81 | 3,41 | 3,89 |
| AISHELL-4 test (reunion en mandarin) | 1,76 | 2,37 | 2,78 | 3,42 | 3,88 |
| AMI (reuniones en ingles) | 1,75 | 2,35 | 2,76 | 3,35 | 3,81 |

Velocidad en RTX 3060 Ti (PyTorch con CUDA Graphs en bfloat16, 5 conjeturas por ronda, un segmento cada vez; 100 segmentos en los dos conjuntos de mandarin de Taiwan cronometrados 5 veces y 40 segmentos en el resto cronometrados 3 veces):

| Conjunto de test | Solo decodificacion | Incluyendo encoder de audio y prompt |
|---|---|---|
| Common Voice 19 zh-TW test | 2,88x | 1,71x |
| NTUML2021 test | 3,11x | 1,80x |
| LibriSpeech test-clean | 2,85x | 2,17x |
| LibriSpeech test-other | 2,77x | 2,06x |
| AISHELL-1 test | 2,61x | 1,76x |
| AliMeeting | 2,39x | 1,77x |
| AISHELL-4 test | 2,57x | 2,09x |
| AMI | 2,23x | 1,68x |
| Media, mandarin de Taiwan | 3,00x | 1,75x |
| Media, otros seis conjuntos | 2,57x | 1,92x |

## Requisitos de hardware

- VRAM del borrador: con 21,0 M de parametros en bfloat16 ocupa aproximadamente 42 MB de pesos, mas el estado recurrente y las estructuras de atencion sobre los estados de audio; la mayor parte del consumo lo determina el modelo principal Qwen3-ASR-0.6B-zh-TW.
- GPU recomendadas: el autor reporta mediciones en una NVIDIA RTX 3060 Ti; por tamano, cualquier GPU NVIDIA con soporte de bfloat16 y CUDA Graphs es suficiente para el borrador. No se han publicado mediciones en A100, H100 ni en otras tarjetas.
- Cabe en GPU de consumo: si, al ser un modelo de 21,0 M de parametros; el limite practico lo marca el modelo base de 0,6 B.
- Opciones de despliegue: PyTorch con CUDA (paquete qwen3-asr-draft, instalable con `uv pip install "qwen3-asr-draft[vad] @ git+https://github.com/maxkuo-gc/echodraft"`) y MLX en Apple Silicon (ejemplo `examples/mlx_try.py` con el modelo MLX q8). No es compatible como `assistant_model` directo con transformers ni vLLM.
- Latencia y throughput: 3,0x de aceleracion en decodificacion y 1,75x de extremo a extremo en mandarin de Taiwan, con 4,18 tokens por ronda; en el resto de conjuntos, 2,57x en decodificacion, 1,92x extremo a extremo y 3,59 tokens por ronda. Con varios segmentos decodificados a la vez la ganancia es menor. No se publican valores absolutos de latencia ni de RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Contexto / idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft (este) | 21,0 M | Borrador de decodificacion especulativa para Qwen3-ASR-0.6B-zh-TW | Depende del modelo base; zh (Taiwan y continental) y en | cc-by-sa-4.0 | Hugging Face, 245 descargas |
| Maxkuo/Qwen3-ASR-0.6B-EchoDraft | no disponible | Borrador equivalente para el modelo oficial Qwen3-ASR-0.6B | Depende del modelo base | no disponible en la informacion proporcionada | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW | 0,6 B (modelo base) | Modelo ASR completo de mandarin de Taiwan | zh, en | no disponible en la informacion proporcionada | Hugging Face, version completa y version MLX q8 |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8 | 0,6 B cuantizado a 8 bits | Variante MLX del modelo base para Apple Silicon | zh, en | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos comparativos de rendimiento con otros borradores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: no puede transcribir por si solo y solo funciona emparejado con Qwen3-ASR-0.6B-zh-TW en precision completa o con su variante MLX de 8 bits.
- No es un `assistant_model` utilizable directamente en transformers ni en vLLM; requiere la libreria qwen3-asr-draft (version 0.2.0 o superior) y el bucle de decodificacion del repositorio.
- El texto puede diferir ligeramente respecto a la decodificacion sin borrador: verificar varios tokens a la vez redondea de forma distinta los numeros y puede intercambiar dos opciones casi empatadas; 4 de los 200 segmentos cronometrados de mandarin de Taiwan difirieron.
- La aceleracion depende del hardware y del modo de ejecucion: las cifras de 3,0x se midieron en una RTX 3060 Ti con CUDA Graphs, bfloat16 y un segmento cada vez; con varios segmentos simultaneos la ganancia disminuye.
- Cobertura de idiomas limitada a zh y en; no hay informacion sobre otros idiomas.
- Algunos conjuntos de evaluacion (Common Voice zh-TW y NTUML2021) tienen grabaciones del mismo corpus en los datos de entrenamiento, aunque los segmentos concretos de test no estan en el entrenamiento.
- Licencia CC BY-SA 4.0: permite uso comercial y modificacion, pero obliga a reconocimiento y a compartir las obras derivadas bajo la misma licencia; conviene revisar las implicaciones antes de integrar los pesos en productos cerrados.
- No se documentan evaluaciones de sesgo, tasas de alucinacion ni comportamiento en audio ruidoso fuera de los conjuntos reportados.
- La model card aparece incompleta en la informacion disponible (numero de segmentos de entrenamiento cortado) y no se detalla la composicion exacta de los nueve corpus utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Variante MLX 8-bit del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Borrador para el modelo oficial: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-EchoDraft
- Repositorio del metodo y la libreria: https://github.com/maxkuo-gc/echodraft
- Informe tecnico (PDF): https://github.com/maxkuo-gc/echodraft/blob/main/docs/EchoDraft-report.pdf
- Dataset de entrenamiento: Maxkuo/Qwen3-ASR-zh-TW-draft-train (referenciado en los metadatos del modelo)
