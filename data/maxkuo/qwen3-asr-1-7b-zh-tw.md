# Maxkuo/Qwen3-ASR-1.7B-zh-TW

## Resumen

Qwen3-ASR-1.7B-zh-TW es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, desarrollado por el usuario Maxkuo. Su objetivo es mejorar la transcripcion de mandarin de Taiwan (caracteres tradicionales) y del habla con mezcla de codigos chino-ingles (code-switching), un escenario habitual en contextos academicos y profesionales taiwaneses donde se intercalan terminos tecnicos en ingles.

El modelo se construyo mediante un LoRA de rango 64 que posteriormente se fusiono en los pesos base, de modo que la arquitectura, el tamano y la ruta de inferencia son identicos a los del modelo original. Esto lo convierte en un reemplazo directo (drop-in replacement) en cualquier infraestructura que ya sirva Qwen3-ASR-1.7B, como vLLM o el paquete qwen-asr.

La relevancia actual del modelo radica en que demuestra que un ajuste fino cuidadoso puede mejorar el acento y el code-switching sin degradar las capacidades del modelo base en mandarin continental, reuniones o ingles, un problema frecuente en los fine-tunes especializados. Cuenta con 2.349.217.408 parametros reales segun los pesos en safetensors y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (Qwen3-ASR), con encoder de audio y decoder de texto de 28 capas |
| Parametros totales | 2.349.217.408 (pesos en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en los pesos publicados; el autor reporta inferencia con cuantizacion online fp8 en vLLM; no se listan otros formatos |
| Idiomas soportados | zh (mandarin de Taiwan en caracteres tradicionales, mandarin continental), en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico archivo `model.safetensors` de 4.698.521.680 bytes, SHA-256 `e0fc880e616a1bb48ef1277c74b1069d68518147e4f1624932907bf840496871`) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-ASR-1.7B original: un encoder de audio con proyecciones q/k/v/out y capas fc1/fc2, y un decoder de texto de 28 capas con proyecciones q/k/v/o y gate/up/down. El ajuste fino se realizo con un LoRA de rango 64 y alpha 128 aplicado tanto al decoder de texto como al encoder de audio, con una tasa de aprendizaje de 1e-4, schedule coseno, 3 % de warmup, 32 utterances por paso, precision bf16 y una sola epoca. El encoder utilizo un learning rate de 0,1x respecto al decoder.

Los datos de entrenamiento suman aproximadamente 69 horas: 28 h de Common Voice 19 zh-TW, 11 h de NTUML2021, 10 h de ASCEND (train y validacion), 20 frases grabadas de TaiMECS, mas datos de replay para evitar el olvido catastrofico (12 h de ventanas de reunion y segmentos de AISHELL-4, 5 h de Common Voice zh-CN y 3 h de Common Voice English). Las transcripciones se convirtieron a chino tradicional y se conservaron las muletillas tal como se pronuncian. La mitad de los enunciados incluyen una pista de vocabulario en el prompt para mantener el uso de terminos de contexto.

La innovacion tecnica principal esta en la fusion del LoRA: el encoder de audio se fusiona a escala s = 1,0, mientras que el decoder de texto se fusiona con escala reducida por tercios de sus 28 capas (0,7 para las capas 0-9, 0,1 para las 10-18 y 0,5 para las 19-27). Esta decision se basa en que las ganancias de acento residen sobre todo en el encoder y el olvido en el decoder. Ademas, se anadio un termino de unlikelihood de n-gramas y una perdida extra de fin de secuencia para evitar bucles de repeticion. El autor documenta tambien correcciones al script oficial de fine-tuning de Qwen3-ASR relacionadas con la mascara de respuesta, la acumulacion de gradiente y las ventanas de atencion de 8 segundos del encoder sin FlashAttention.

## Capacidades

- Transcripcion de voz a texto en mandarin de Taiwan con salida en caracteres tradicionales.
- Reconocimiento de habla con mezcla de codigos chino-ingles (code-switching), incluyendo terminos tecnicos en ingles dentro de frases en mandarin.
- Transcripcion de mandarin continental sin degradacion significativa respecto al modelo base.
- Transcripcion de reuniones multiparticipante (evaluado en AliMeeting y AISHELL-4).
- Reconocimiento de ingles, incluido ingles leido por hablantes nativos de mandarin (speechocean762) y utterances de reunion (AMI).
- Conservacion de muletillas y transcripcion literal del habla, sin eliminarlas.
- Uso de pistas de vocabulario en el prompt para sesgar el reconocimiento hacia terminos de contexto.
- Compatibilidad con la API de transcripciones de OpenAI a traves de vLLM.
- No se documentan capacidades de vision, audio generativo, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado de clases universitarias en Taiwan: el modelo esta entrenado con 11 h de clases de NTUML2021 y reduce el error del 8,87 % al 5,53 % en ese dominio, por lo que es adecuado para transcribir clases con terminologia tecnica en ingles.
- Transcripcion de sesiones parlamentarias y actos oficiales: evaluado en el corpus IVOD del Yuan Legislativo, mantiene un rendimiento competitivo (5,87 % frente a 5,85 % del base) y transcribe literalmente el habla, util para actas que requieren fidelidad.
- Actas de reuniones corporativas: con un CER medio del 23,45 % en cuatro sesiones de AliMeeting y AISHELL-4, es una opcion razonable para generar borradores de actas que luego se revisan manualmente.
- Atencion al cliente en call centers taiwaneses: el soporte de code-switching permite transcribir conversaciones donde el cliente mezcla mandarin y terminos en ingles, y la API compatible con OpenAI facilita la integracion en pipelines existentes.
- Generacion de subtitulos para contenido audiovisual taiwanes: la salida en caracteres tradicionales y la conservacion de muletillas permiten producir subtitulos fieles al habla original.
- Investigacion linguistica y creacion de corpus: el modelo puede usarse para transcribir grandes volumenes de audio en mandarin de Taiwan y alimentar estudios de variacion dialectal o entrenamiento de modelos posteriores.
- Despliegue como reemplazo directo en infraestructuras existentes: al mantener la misma ruta de inferencia que Qwen3-ASR-1.7B, se puede servir con vLLM sin cambios en el codigo de integracion, lo que reduce el coste de migracion.

## Benchmarks y rendimiento

Tasas de error en porcentaje (menor es mejor): CER para chino, WER para ingles. Ambos modelos servidos con la misma build de vLLM con cuantizacion online fp8, decodificacion greedy y la misma normalizacion (puntuacion y mayusculas ignoradas, numerales chinos normalizados, simplificado convertido a tradicional). Los intervalos son bootstrap pareado al 95 % con 2.000 remuestreos.

| Conjunto de prueba | Enunciados | Qwen3-ASR-1.7B | Este modelo | Diferencia (IC 95 %) |
|---|---|---|---|---|
| Common Voice 19 zh-TW test | 5.013 | 3,75 | 3,23 | −0,52 (−0,73 a −0,35) |
| NTUML2021 (mandarin de Taiwan + terminos en ingles) | 2.000 | 8,87 | 5,53 | −3,34 (−3,81 a −2,90) |
| IVOD Yuan Legislativo, sustituciones + eliminaciones | 947 | 5,85 | 5,87 | +0,02 (−0,11 a +0,15) |
| ASCEND test (code-switching) | 439 | 10,13 | 8,49 | −1,64 (−2,50 a −0,90) |
| GigaSpeechBench mandarin, 12 dominios | 5.222 | 3,93 | 3,94 | +0,02 (−0,07 a +0,11) |
| Reuniones, 4 sesiones (AliMeeting x3, AISHELL-4 x1), CER medio | no disponible | 23,63 | 23,45 | no disponible |
| Frases en ingles, media de 3 conjuntos | 2.513 | 16,16 | 14,59 | −1,57 (−2,40 a −0,89) |

Comparacion con TEA-ASR-1.1 (mismo tamano, tambien fine-tune de Qwen3-ASR-1.7B para mandarin de Taiwan), ambos en BF16 por el mismo pipeline:

| Conjunto de prueba | TEA-ASR-1.1 | Este modelo (BF16) | Diferencia (IC 95 %) |
|---|---|---|---|
| Common Voice 19 zh-TW | 3,65 | 3,15 | −0,49 (−0,67 a −0,32) |
| NTUML2021 | 6,49 | 5,48 | −1,01 (−1,32 a −0,69) |
| IVOD, sustituciones + eliminaciones | 6,84 | 5,84 | −1,00 (−1,50 a −0,54) |
| ASCEND | 9,44 | 8,31 | −1,13 (−1,79 a −0,51) |
| GigaSpeechBench mandarin | 5,04 | 3,91 | −1,13 (−1,52 a −0,80) |
| Reuniones, CER medio | 30,29 | 23,43 | no disponible |
| Frases en ingles, media | 26,27 | 14,50 | no disponible |

Segun el autor, la mejora frente a TEA-ASR-1.1 proviene principalmente de no olvidar: este modelo mantiene la precision del base en mandarin continental, reuniones e ingles, donde TEA-ASR-1.1 retrocede (6,8 puntos en reuniones respecto al base) y entra en bucles de repeticion con audio de reunion en ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos BF16 ocupa 4,7 GB, por lo que la inferencia en BF16 requiere aproximadamente 5-6 GB de VRAM considerando overhead; con cuantizacion fp8 en vLLM el consumo se reduce a la mitad aproximadamente.
- GPU recomendadas: A100, H100 o L40S para despliegues de produccion con vLLM; tambien funciona en GPUs de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores); con fp8 o cuantizaciones de menor precision cabria en GPUs de 6 GB.
- Opciones de despliegue: vLLM (con soporte de Qwen3-ASR) y el paquete qwen-asr; no se documentan otras opciones como llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW (este modelo) | 2.349.217.408 | no disponible | apache-2.0 | Hugging Face | Fine-tune de Qwen3-ASR-1.7B con LoRA fusionado; mejor CER en mandarin de Taiwan y code-switching |
| Qwen/Qwen3-ASR-1.7B | 2.349.217.408 (aproximado, segun base) | no disponible | no disponible en la informacion | Hugging Face | Modelo base; mejor en reuniones y mandarin continental que algunos fine-tunes especializados |
| TEA-ASR-1.1 | mismo tamano que el base | no disponible | no disponible en la informacion | Hugging Face | Fine-tune de Qwen3-ASR-1.7B para mandarin de Taiwan; retrocede en reuniones e ingles |

## Limitaciones y advertencias

- El modelo esta especializado en mandarin de Taiwan y code-switching chino-ingles; su rendimiento en otros idiomas o variantes dialectales no esta documentado.
- Riesgo de alucinacion y de bucles de repeticion: aunque se anadio un termino de unlikelihood y una perdida extra de fin de secuencia, el autor documenta que otros fine-tunes similares caen en bucles con audio de reunion en ingles; no se garantiza que este modelo este libre de ese problema en todos los dominios.
- El CER en reuniones es alto (23,45 % medio), lo que limita su uso directo en produccion sin revision humana para ese escenario.
- La evaluacion en IVOD se limita a sustituciones y eliminaciones porque las transcripciones humanas omiten muletillas y tartamudeos; la comparacion con otras metricas no es directa.
- El modelo conserva las muletillas y transcribe literalmente el habla, lo que puede no ser deseable en aplicaciones que requieren texto limpio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-ASR-1.7B puede tener condiciones adicionales que no se detallan en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que es un modelo exclusivamente ASR.
- La longitud de contexto no esta disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo comparable TEA-ASR-1.1: https://huggingface.co/JacobLinCool/TEA-ASR-1.1
- Dataset Common Voice 19 zh-TW: https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW
- Dataset NTUML2021: https://huggingface.co/datasets/ky552/ML2021_ASR_ST
- Dataset ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- Dataset TaiMECS: https://huggingface.co/datasets/JacobLinCool/TaiMECS
- Dataset Common Voice 16 zh-CN: https://huggingface.co/datasets/urarik/common_voice_16-zh-CN
- Dataset Taiwan Tongues ASR: https://huggingface.co/datasets/adi-gov-tw/Taiwan-Tongues-ASR-CE-dataset-en-sample
