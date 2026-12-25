# axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX

## Resumen

Axiomorph-Whisper-Large-v3-Turbo-ONNX es una redistribución cuantizada del modelo de reconocimiento automático de voz `openai/whisper-large-v3-turbo` (809 millones de parámetros, licencia MIT) publicada por la organización `axiomorph-research`. El objetivo es ejecutar Whisper Large v3 Turbo íntegramente en CPU mediante `onnxruntime`, sin GPU ni runtime de PyTorch, manteniendo una precisión equivalente al modelo original en FP16 sobre GPU.

El paquete se distribuye en dos variantes ONNX estáticas y autocontenidas: `onnx_q4` (1.303,2 MB en tres ficheros `.onnx`) y `onnx_int8` (1.628,0 MB en tres ficheros `.onnx`), cada una con sus grafos `encoder_model.onnx`, `decoder_model.onnx` y `decoder_with_past_model.onnx`, además de los ficheros estándar de tokenizer, procesador y configuración de Whisper. El repositorio completo ocupa 3,1 GB.

Su relevancia radica en que permite desplegar transcripción multilingüe de alta calidad en servidores x86-64 sin acelerador gráfico y sin dependencias de PyTorch, con verificación de precisión en CPUs AMD EPYC e Intel Xeon. El modelo fue creado y actualizado el 25 de diciembre de 2026 y, en el momento de redactar esta ficha, registra 0 descargas y 0 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo), exportado a grafos ONNX estáticos |
| Parametros totales | 809 millones (modelo base `openai/whisper-large-v3-turbo`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como valor numérico; ventana de audio de 30 segundos por iteración de Whisper (hasta 4.480 tokens de posición en Whisper Large v3 Turbo) |
| Tipos de cuantizacion | INT8 (estática) e INT4/Q4 (estática); variantes `onnx_int8` y `onnx_q4` |
| Idiomas soportados | Inglés (en), español (es), francés (fr), alemán (de), japonés (ja) y multilingüe (detección automática de idioma verificada) |
| Licencia | MIT |
| Formato de pesos | ONNX (tres grafos por variante: `encoder_model.onnx`, `decoder_model.onnx`, `decoder_with_past_model.onnx`); sin ficheros `.data` externos |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper Large v3 Turbo: un transformer encoder-decoder con 809 millones de parámetros que procesa espectrogramas mel de 16 kHz en ventanas de 30 segundos y genera texto de forma autorregresiva. La variante Turbo del modelo original reduce el número de capas del decodificador respecto a Whisper Large v3, lo que disminuye la latencia de decodificación. Axiomorph no modifica la arquitectura: exporta los pesos del modelo base a grafos ONNX estáticos y aplica cuantización INT8 y Q4 para ejecución en CPU con `onnxruntime`.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre etapas de ajuste como RLHF o DPO; esos datos corresponden al modelo original de OpenAI y no se detallan en la model card de esta redistribución. La innovación técnica destacable de este paquete es el empaquetado: cada variante consta de tres grafos ONNX autocontenidos (encoder, decoder y decoder con caché de pasados) que no requieren ficheros de pesos externos ni código Python personalizado, y que funcionan indistintamente desde Python, Rust (`ort`) o C++. La evaluación reportada por el autor indica que la cuantización no degrada la precisión: en LibriSpeech, la variante `onnx_q4` en CPU Intel Xeon obtiene un WER medio de 3,32 %, idéntico al 3,32 % del modelo FP16 en GPU, y `onnx_int8` en AMD EPYC obtiene 3,31 %.

## Capacidades

- Reconocimiento automático de voz (ASR) con decodificación voraz (greedy) sobre audio de 16 kHz en ventanas de hasta 30 segundos.
- Detección automática de idioma con una precisión del 100,0 % reportada en la evaluación sobre Google FLEURS para en, es, fr, de y ja.
- Transcripción multilingüe en inglés, español, francés, alemán y japonés, con soporte multilingüe general heredado de Whisper.
- Ejecución en CPU pura mediante `onnxruntime` con el proveedor `CPUExecutionProvider`, sin GPU ni PyTorch.
- Integración con la librería `transformers` para el procesador y la configuración (`AutoProcessor`, `AutoConfig`) y con el tokenizer estándar de Whisper.
- Compatibilidad con múltiples lenguajes de programación a través de los bindings de ONNX Runtime (Python, Rust `ort`, C++).
- No se documentan capacidades de visión, audio más allá de ASR, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en servidores sin GPU: el modelo procesa audio de 16 kHz en ventanas de 30 segundos con la precisión del modelo FP16 en GPU (WER medio de 3,32 % en LibriSpeech), lo que permite desplegar ASR en infraestructura x86-64 convencional.
- Subtitulado y transcripción de contenido audiovisual multilingüe: la detección automática de idioma y el soporte de en, es, fr, de y ja permiten generar transcripciones y subtítulos en varios idiomas sin especificar el idioma de origen.
- Procesamiento por lotes en clústeres de CPU: la variante `onnx_int8` ofrece mayor rendimiento en CPUs AMD EPYC e Intel Xeon, adecuada para trabajos de transcripción masiva en pipelines nocturnos o de archivado.
- Despliegue en dispositivos de borde y escritorio: los paquetes autocontenidos de 1,30 GB (`onnx_q4`) y 1,63 GB (`onnx_int8`) no requieren GPU ni PyTorch y pueden integrarse en aplicaciones de escritorio mediante Rust `ort` o C++.
- Atención al cliente con transcripción de voz: el modelo puede transcribir grabaciones de llamadas o mensajes de voz en varios idiomas para alimentar sistemas de análisis de sentimiento o bases de conocimiento.
- Sistemas accesibles de dictado y entrada por voz: la ventana de 30 segundos y la detección de idioma permiten construir interfaces de dictado que funcionen sin acelerador gráfico en equipos de usuario o servidores pequeños.
- Cumplimiento normativo y archivo documental: la transcripción local en CPU evita enviar audio a servicios en la nube, lo que resulta útil en entornos con requisitos de privacidad o residencia de datos.

## Benchmarks y rendimiento

Evaluación sobre LibriSpeech (`openslr/librispeech_asr`), particiones completas `test.clean` (2.620 enunciados) y `test.other` (2.939 enunciados), 5.559 enunciados en total, decodificación greedy y normalización de texto en inglés:

| Variante | Tamano (ficheros) | Hardware | WER test.clean | WER test.other | WER medio |
|---|---|---|---|---|---|
| Upstream `openai/whisper-large-v3-turbo` (FP16) | 1.618 MB | GPU (FP16) | 2,30 % | 4,34 % | 3,32 % |
| `onnx_q4/` | 1.303,2 MB (3) | Intel Xeon CPU | 2,36 % | 4,28 % | 3,32 % |
| `onnx_int8/` | 1.628,0 MB (3) | AMD EPYC CPU | 2,22 % | 4,39 % | 3,31 % |
| `onnx_int8/` | 1.628,0 MB (3) | Intel Xeon CPU | 2,30 % | 4,42 % | 3,36 % |

Evaluación multilingüe sobre `google/fleurs` (20 enunciados por idioma, detección automática de idioma; WER reportado para idiomas separados por espacios):

| Variante | Hardware | Precision deteccion idioma | WER en | WER es | WER fr | WER de |
|---|---|---|---|---|---|---|
| Upstream `openai/whisper-large-v3-turbo` (FP16) | GPU (FP16) | no disponible | 4,08 % | 2,30 % | 9,47 % | 4,67 % |
| `onnx_q4/` | Intel Xeon CPU | 100,0 % | 4,31 % | 2,30 % | 10,80 % | 3,78 % |
| `onnx_int8/` | AMD EPYC CPU | 100,0 % | 4,31 % | 2,09 % | 10,96 % | 3,78 % |
| `onnx_int8/` | Intel Xeon CPU | 100,0 % | 4,54 % | 1,88 % | 9,97 % | 3,33 % |

No se han publicado resultados de benchmarks para MMLU, HumanEval, GSM8K ni otras tareas de texto en la información disponible. No se proporcionan datos de WER para japonés en FLEURS.

## Requisitos de hardware

- Memoria necesaria: el paquete `onnx_q4` ocupa 1.303,2 MB en disco y el `onnx_int8` 1.628,0 MB; la RAM requerida para inferencia será del orden del tamaño de los pesos más el espacio temporal de activaciones, que no se detalla en la información disponible.
- CPU: verificado en AMD EPYC e Intel Xeon; el modelo está orientado a CPUs x86-64 estándar mediante `onnxruntime`.
- GPU: no requerida; no se documenta soporte GPU para estas variantes ONNX, aunque ONNX Runtime dispone de proveedores de ejecución alternativos no evaluados por el autor.
- Cabe en hardware de consumo: no se proporcionan datos de consumo de VRAM ni de rendimiento en GPUs de consumo como RTX 4090, ya que el objetivo es la ejecución en CPU.
- Despliegue: `onnxruntime` con `CPUExecutionProvider` desde Python, Rust (`ort`) o C++; la configuración del ejemplo utiliza `intra_op_num_threads = 4`.
- Latencia y throughput: no disponibles; la model card menciona "mayor throughput en CPU" para la variante INT8 respecto a Q4, pero no cuantifica tiempos ni tasa de transcripción.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Hardware objetivo | WER medio LibriSpeech | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axiomorph-Whisper-Large-v3-Turbo-ONNX (`onnx_q4`) | 809 M | ONNX Q4 (1.303,2 MB) | CPU x86-64 | 3,32 % | MIT | Hugging Face |
| Axiomorph-Whisper-Large-v3-Turbo-ONNX (`onnx_int8`) | 809 M | ONNX INT8 (1.628,0 MB) | CPU x86-64 | 3,31 %–3,36 % | MIT | Hugging Face |
| `openai/whisper-large-v3-turbo` (FP16) | 809 M | PyTorch/Safetensors | GPU FP16 | 3,32 % | MIT | Hugging Face |
| Otras variantes cuantizadas de Whisper Large v3 Turbo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas cuantizadas de otros autores no está disponible en la información proporcionada. Frente al modelo base de OpenAI, la propuesta de Axiomorph mantiene la precisión reportada con una reducción del tamaño (1.303,2 MB frente a 1.618 MB en FP16) y elimina la dependencia de GPU y PyTorch.

## Limitaciones y advertencias

- La evaluación se limita a LibriSpeech y a 20 enunciados por idioma en FLEURS, con decodificación greedy; no se reportan resultados con beam search ni sobre dominios ruidosos, acentos no estándar o audio real de producción.
- El WER en francés (9,97 %–10,96 %) es notablemente superior al de inglés, español y alemán en la evaluación disponible, lo que indica un rendimiento desigual entre idiomas.
- No se proporcionan datos de WER para japonés pese a figurar entre los idiomas soportados.
- Capacidad de procesamiento de audio limitada a ventanas de 30 segundos por iteración, como en Whisper; los audios más largos requieren segmentación externa.
- Riesgo de alucinación y de transcripciones repetitivas inherente a los modelos Whisper en segmentos con silencio o ruido, no cuantificado en la información disponible.
- Compatibilidad verificada únicamente en CPUs AMD EPYC e Intel Xeon; no hay datos sobre ARM, Apple Silicon u otras arquitecturas.
- No se documenta el comportamiento con audio por debajo o por encima de 16 kHz; el ejemplo de uso requiere audio mono float32 a 16 kHz.
- La licencia MIT permite uso comercial y modificación, pero el modelo deriva de `openai/whisper-large-v3-turbo`, por lo que conviene conservar las atribuciones correspondientes.
- El repositorio tenía 0 descargas y 0 likes en el momento de redactar esta ficha, y la verificación de integridad se apoya en el fichero `SHA256SUMS.txt` incluido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Whisper-Large-v3-Turbo-ONNX
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks
- Contacto de evaluaciones: evals@axiomorph-research.org
- Conjunto de datos LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Conjunto de datos Google FLEURS: https://huggingface.co/datasets/google/fleurs
