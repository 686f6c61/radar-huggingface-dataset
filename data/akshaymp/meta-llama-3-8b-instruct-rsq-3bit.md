# Akshaymp/Meta-Llama-3-8B-Instruct-RSQ-3bit

## Resumen

Meta-Llama-3-8B-Instruct-RSQ-3bit es un conjunto de checkpoints de cuantizacion de 3 bits (weight-only) del modelo meta-llama/Meta-Llama-3-8B-Instruct, generados por el autor Akshaymp mediante la tecnica RSQ (Rotate, Scale, and Quantize) con ponderacion de tokens por concentracion de atencion (attncon). El trabajo se enmarca en el NeurIPS 2026 ML Intern Paper Reproduction Challenge y busca reproducir los resultados de la Tabla 2 del articulo de RSQ (arXiv:2503.01820).

El modelo base es un transformer decoder-only de 8.000 millones de parametros desarrollado por Meta, con una ventana de contexto de 8.192 tokens y entrenado con datos multilingues. La contribucion de este repositorio no es un modelo nuevo, sino la verificacion empirica de que la cuantizacion RSQ a 3 bits preserva la calidad del modelo original con una perdida minima: la perplexity en WikiText-2 (2048) se situa en 9,037 frente a 9,046 reportada en el articulo, y la media de 10 tareas alcanza 65,09 % frente a 65,4 % del paper.

Es relevante porque demuestra la reproducibilidad de una tecnica de cuantizacion agresiva (3 bits) sobre un modelo ampliamente desplegado, con tres semillas independientes para medir la varianza. No obstante, los ficheros son checkpoints fake-quantized almacenados en FP16 (aproximadamente 16,07 GB cada uno), no kernels de inferencia empaquetados a 3 bits, por lo que su utilidad principal es la evaluacion y la reproducibilidad, no el despliegue directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (modelo base) |
| Tipos de cuantizacion | 3 bits weight-only, RSQ con attncon, min_value=0.005, nsamples=256, train_seqlen=4096, w_clip, add_until_fail |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | .pth (torch.save), fake-quantized FP16, aproximadamente 16,07 GB por checkpoint |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Llama 3 con 8.000 millones de parametros, atención causal estándar y una ventana de contexto de 8.192 tokens. Sobre él se aplica la cuantizacion RSQ, que combina una rotacion de Hadamard (para dispersar valores atipicos), escalado y cuantizacion a 3 bits de los pesos, con una ponderacion de tokens basada en la concentracion de atencion (attncon) y un umbral minimo de 0,005. El proceso se ejecuta con 256 muestras de calibracion y una longitud de secuencia de entrenamiento de 4.096 tokens, usando weight clipping y la estrategia add_until_fail.

Los checkpoints se generaron con el repositorio upstream ylsung/rsq (commit 1a7cf31d09ff69ac2c3c4c5e9da48d70aabd7996) sobre GPU NVIDIA L40S de 48 GB en Modal. Se publican tres semillas (0, 1 y 2) para evaluar la variabilidad del proceso. Es importante subrayar que los ficheros son simulaciones de cuantizacion guardadas en FP16, no pesos empaquetados a 3 bits, por lo que no reducen el uso de memoria en inferencia real y requieren el pipeline fake_quant/main.py para su evaluacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo Instruct base.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU 5-shot: 59,75 %).
- Razonamiento matematico con cadena de pensamiento (GSM8K CoT 8-shot: 62,88 %).
- Razonamiento de sentido comun (PIQA 76,82 %, HellaSwag 71,88 %, WinoGrande 70,66 %).
- Comprension lectora y modelado de lenguaje (LAMBADA OpenAI 70,69 %, LAMBADA Standard 62,25 %).
- Veracidad factual limitada (TruthfulQA MC2: 49,63 %).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de resultados academicos: el checkpoint permite verificar la Tabla 2 del paper de RSQ ejecutando el pipeline fake_quant/main.py con --load_qmodel_path, lo que facilita la validacion independiente de la tecnica de cuantizacion.
- Evaluacion comparativa de metodos de cuantizacion: al incluir tres semillas y resultados de QuaRot en la misma configuracion, sirve para estudios de robustez y varianza entre tecnicas de cuantizacion a 3 bits.
- Investigacion sobre cuantizacion extrema: util para analizar como afecta la cuantizacion a 3 bits a tareas especificas (MMLU, GSM8K) frente a la perplexity, identificando que tareas son mas sensibles.
- Desarrollo de kernels de inferencia: los checkpoints fake-quantized sirven como referencia de calibracion para implementar y validar kernels empaquetados a 3 bits en GPUs consumer.
- Docencia y formacion: permite ilustrar en cursos de compresion de modelos el flujo completo de rotacion, escalado y cuantizacion con datos reales y metricas reproducibles.
- Benchmarking de infraestructura: al ejecutarse sobre L40S de 48 GB, se puede usar para medir tiempos de carga y evaluacion en pipelines de lm-eval 0.4.5 con configuraciones de contexto variables (512, 2048, 8192).

## Benchmarks y rendimiento

| Metrica | RSQ (attncon, este repo) | RSQ (paper, Tabla 2) | QuaRot (este repo) | QuaRot (paper, Tabla 2) |
|---|---|---|---|---|
| WikiText-2 PPL (2048) | 9,037 ± 0,022 | 9,046 ± 0,01 | 9,465 ± 0,066 | 9,517 ± 0,11 |
| WikiText-2 PPL (512) | 11,972 ± 0,037 | No disponible | 12,566 ± 0,103 | No disponible |
| WikiText-2 PPL (8192) | 8,105 ± 0,025 | No disponible | 8,454 ± 0,056 | No disponible |
| PIQA (%) | 76,82 ± 0,29 | No disponible | 76,48 ± 0,23 | No disponible |
| HellaSwag (%) | 71,88 ± 0,27 | No disponible | 71,51 ± 0,56 | No disponible |
| ARC-Easy (%) | 76,12 ± 0,32 | No disponible | 76,36 ± 0,86 | No disponible |
| ARC-Challenge (%) | 50,26 ± 0,37 | No disponible | 50,32 ± 1,34 | No disponible |
| WinoGrande (%) | 70,66 ± 0,36 | No disponible | 69,77 ± 1,09 | No disponible |
| LAMBADA OpenAI (%) | 70,69 ± 0,03 | No disponible | 68,01 ± 0,91 | No disponible |
| LAMBADA Standard (%) | 62,25 ± 0,35 | No disponible | 59,87 ± 1,29 | No disponible |
| TruthfulQA MC2 (%) | 49,63 ± 2,12 | No disponible | 49,81 ± 0,35 | No disponible |
| MMLU (5-shot) (%) | 59,75 ± 0,60 | No disponible | 57,93 ± 0,28 | No disponible |
| GSM8K CoT (8-shot) (%) | 62,88 ± 2,94 | No disponible | 59,59 ± 2,77 | No disponible |
| Media 10 tareas (%) | 65,09 ± 0,18 | 65,4 ± 0,1 | 63,96 ± 0,34 | 63,8 ± 0,5 |

Desglose por semilla:

| Metodo y semilla | PPL (512) | PPL (2048) | PPL (8192) | Media 10 tareas (%) |
|---|---|---|---|---|
| RSQ seed 0 | 11,993 | 9,049 | 8,117 | 65,03 |
| RSQ seed 1 | 11,930 | 9,012 | 8,076 | 65,29 |
| RSQ seed 2 | 11,994 | 9,051 | 8,122 | 64,96 |
| QuaRot seed 0 | 12,626 | 9,528 | 8,519 | 64,00 |
| QuaRot seed 1 | 12,626 | 9,471 | 8,429 | 63,61 |
| QuaRot seed 2 | 12,447 | 9,396 | 8,415 | 64,28 |

## Requisitos de hardware

- VRAM estimada para inferencia: los checkpoints se almacenan en FP16 (aproximadamente 16,07 GB por fichero), por lo que requieren al menos 16 GB solo para los pesos; con activaciones y cache KV para contexto de 8.192 tokens se recomienda 24 GB o mas.
- GPU recomendadas: NVIDIA L40S de 48 GB (usada en la reproduccion), A100 de 40/80 GB, H100 de 80 GB.
- GPU consumer: cabe en RTX 4090 (24 GB) para los pesos en FP16, aunque con margen ajustado para contexto largo; no se beneficia de la reduccion de memoria de los 3 bits porque el almacenamiento es FP16.
- Opciones de despliegue: el pipeline oficial es ylsung/rsq con fake_quant/main.py y --load_qmodel_path, junto con fast-hadamard-transform, quiptools y lm-eval 0.4.5. No se proporcionan instrucciones para vLLM, llama.cpp, Ollama o TGI, ya que los ficheros no son kernels empaquetados a 3 bits.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Media 10 tareas (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Meta-Llama-3-8B-Instruct-RSQ-3bit | 8.000 M | 8.192 | 3 bits weight-only (RSQ) | 65,09 | llama3 | Hugging Face (Akshaymp) |
| Llama-3-8B-Instruct + QuaRot 3 bits | 8.000 M | 8.192 | 3 bits weight-only (QuaRot) | 63,96 | llama3 | Reproducido en el mismo estudio |
| Meta-Llama-3-8B-Instruct (FP16) | 8.000 M | 8.192 | Sin cuantizar | No disponible en la informacion | llama3 | Hugging Face (meta-llama) |

## Limitaciones y advertencias

- Los ficheros son fake-quantized en FP16, no pesos empaquetados a 3 bits: no reducen el uso de memoria ni aceleran la inferencia en produccion.
- Requieren el pipeline especifico de ylsung/rsq (fake_quant/main.py) y dependencias como fast-hadamard-transform y quiptools; no son compatibles directamente con vLLM, llama.cpp u Ollama.
- La cuantizacion a 3 bits introduce degradacion medible: MMLU cae a 59,75 % y GSM8K a 62,88 %, con varianza entre semillas de hasta 2,94 puntos en GSM8K.
- Riesgo de alucinacion inherente al modelo base Llama 3 8B Instruct, agravado por la cuantizacion en tareas de veracidad (TruthfulQA MC2 en torno al 49,6 %).
- Sesgos conocidos del modelo base no mitigados por la cuantizacion; no se documentan analisis de sesgo especificos en la informacion proporcionada.
- Idiomas soportados no especificados en la informacion disponible; se desconoce el impacto de la cuantizacion en idiomas distintos del ingles.
- Licencia llama3: el uso comercial esta sujeto a la Llama 3 Community License, con restricciones de atribucion y limites de usuarios mensuales para determinados supuestos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Akshaymp/Meta-Llama-3-8B-Instruct-RSQ-3bit
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Repositorio RSQ: https://github.com/ylsung/rsq
- Paper RSQ: https://arxiv.org/abs/2503.01820
- NeurIPS 2026 ML Intern Paper Reproduction Challenge: no disponible en la informacion proporcionada.
