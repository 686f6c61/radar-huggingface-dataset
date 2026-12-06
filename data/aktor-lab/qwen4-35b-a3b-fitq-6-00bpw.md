# aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-6.00bpw es una cuantización de 6.00 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, publicada por el colectivo aktor-lab. Se trata de una variante MoE (Mixture of Experts) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, comprimida mediante el formato FITQ (trellis) desarrollado por el propio laboratorio y servida a través del motor TensorFold. El objetivo es ofrecer la máxima fidelidad respecto al checkpoint BF16 original manteniendo el modelo desplegable en GPUs de consumo y estaciones de trabajo con memoria limitada.

La relevancia de esta ficha radica en su enfoque de cuantización orientada a calidad: según la model card, la variante de 6.00 bpw alcanza una divergencia KL forward de 0.02479 nats/token frente a BF16, un 95,03 % de coincidencia top-1 y solo 8 flips de alta confianza sobre 65.504 predicciones. La perplejidad se mantiene en 3.808 frente a 3.804 del modelo original. Es, por tanto, la opción recomendada cuando la fidelidad importa más que el ahorro de bytes, especialmente en tarjetas de 96 GB como la RTX PRO 6000 o en DGX Spark.

El modelo está pensado para GPUs NVIDIA Blackwell (sm_120 y sm_121) y requiere el motor TensorFold fijado a un commit concreto. Para decodificación especulativa se recomienda emparejarlo con el drafter Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw. La licencia es Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 147.456 tokens en RTX 5090 con drafter; 8.192 tokens en RTX PRO 4500 sin drafter; no se especifica el maximo nativo del modelo base |
| Tipos de cuantizacion | FITQ (trellis) a 6.00 bpw; existen variantes a 5.00, 4.00 y 3.50 bpw |
| Idiomas soportados | No disponible (la model card menciona dominio multilingue en la evaluacion, pero no lista idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato propietario TensorFold), 48.431.239.424 bytes |
| Tamano del repo | 48,4 GB |
| Motor de inferencia | TensorFold (commit 0892d1ae) |
| Hardware objetivo | NVIDIA Blackwell sm_120 (RTX PRO 6000, RTX PRO 4500, RTX 50-series) y sm_121 (DGX Spark) |
| Residente en tarjeta (trunk de texto) | 25,30 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: 35.000 millones de parametros totales de los cuales aproximadamente 3.000 millones se activan por token. Esta ficha no documenta los detalles del entrenamiento original (numero de tokens, composicion del dataset, si hubo RLHF o DPO), ya que la model card se centra exclusivamente en el proceso de cuantizacion.

La innovacion tecnica principal de esta publicacion es el formato FITQ (trellis) con empaquetado r4096: cada bloque de entrada Hadamard es de como maximo 4.096 elementos y es aceptado por TensorFold sin modificaciones. La cuantizacion se valido con `fitq verify` sobre 32.196 tensores con todos los hashes de payload correctos, y el motor admitio 205 grupos sin rechazar ninguno. El modulo MTP (Multi-Token Prediction) se omite deliberadamente y los ajustes del cuantizador se mantienen privados; para decodificacion especulativa se debe usar el drafter DFlash2 companion. La evaluacion de fidelidad se realizo con ruta de activacion A8 sobre un corpus held-out de 6 dominios (chat, codigo, matematicas, multilingue, estructurado, herramientas) con 32 x 2.048 = 65.504 predicciones.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, segun el pipeline declarado (text-generation).
- Razonamiento y codigo: el corpus de evaluacion incluye dominios especificos de codigo y matematicas, lo que indica capacidad entrenada para estas tareas.
- Soporte de tool calling: el corpus de evaluacion incluye un dominio de "tools", lo que sugiere capacidad para function calling.
- Capacidades multilingues: se evalua un dominio multilingue especifico, aunque es el mas debil en todas las variantes de cuantizacion.
- Salidas estructuradas: dominio "structured" presente en la evaluacion.
- Decodificacion especulativa: compatible con el drafter DFlash2 para acelerar la generacion.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con RTX PRO 6000 (96 GB): el modelo cabe residente en tarjeta (25,30 GiB de trunk) y ofrece la maxima fidelidad de la familia FITQ, adecuado para entornos donde la calidad de generacion es prioritaria sobre el throughput.
- Inferencia en DGX Spark: validado con 234/234 streams identicos al modelo de referencia, permite ejecutar un MoE de 35B en un dispositivo de escritorio con fidelidad practicamente identica a BF16.
- Generacion de codigo en produccion: el dominio de codigo esta cubierto en la evaluacion y el modelo soporta tool calling, por lo que puede integrarse en pipelines de asistencia a programadores o generacion automatizada de parches.
- Atencion al cliente automatizada: la ventana de contexto de hasta 147.456 tokens en RTX 5090 con drafter permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos.
- Procesamiento de documentos estructurados: el dominio "structured" de la evaluacion sugiere buen rendimiento en extraccion y generacion de JSON, tablas u otros formatos reglados.
- Razonamiento matematico asistido: el dominio de matematicas del corpus de evaluacion respalda su uso en tutoria o resolucion de problemas paso a paso.
- Experimentacion en investigacion: al ser Apache-2.0 y estar disponible en Hugging Face, sirve como base para estudios de cuantizacion, comparativas de fidelidad o ajuste fino sobre el modelo cuantizado.
- Servicio con decodificacion especulativa: emparejado con el drafter DFlash2, permite reducir latencia en despliegues interactivos manteniendo la paridad greedy (6/6 en las pruebas de release gate).

## Benchmarks y rendimiento

| Metrica | 6.00 bpw | 5.00 bpw + MTP | 4.00 bpw | 3.50 bpw + MTP |
|---|---:|---:|---:|---:|
| Tamano | 48,43 GB | 44,17 GB | 40,01 GB | 37,93 GB |
| Forward KL (nats/token) | 0,02479 | 0,03065 | 0,03695 | 0,05186 |
| Top-1 | 95,03 % | 94,37 % | 93,97 % | 92,76 % |
| Top-5 | 99,87 % | 99,80 % | 99,71 % | 99,58 % |
| Flips alta confianza (p >= 0,9) | 8 (0,024 %) | 0,039 % | 25 (0,075 %) | 44 (0,133 %) |
| Perplejidad FITQ vs BF16 | 3,808 vs 3,804 | 3,804 vs 3,812 | 3,807 vs 3,813 | 3,799 vs 3,809 |
| Residente en tarjeta | 25,30 GiB | 21,35 GiB | 17,05 GiB | 15,12 GiB |

KL multilingue por variante: 0,069 (6.00 bpw), 0,082 (5.00 bpw), 0,105 (4.00 bpw), 0,143 (3.50 bpw). El dominio multilingue es el mas debil en todas las variantes; a 3.50 bpw el top-1 multilingue cae al 83,6 %. La perplejidad se mantiene dentro de +/-0,3 % de BF16 en todas las variantes.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 25,30 GiB de trunk residente en tarjeta con `--card-cap 96` o `--card-cap 32`; el archivo completo ocupa 48,43 GB en disco.
- GPUs recomendadas: RTX PRO 6000 (96 GB) y DGX Spark como objetivos principales; RTX 5090 y RTX PRO 4500 como opciones con limitaciones de contexto.
- RTX 5090 (32 GB): funciona con drafter a una ventana de 147.456 tokens.
- RTX PRO 4500 (32 GB): funciona a 8.192 tokens, una peticion a la vez, sin drafter.
- Cabe en GPU de consumo: si, en RTX 5090 y RTX PRO 4500 con las restricciones indicadas; requiere arquitectura Blackwell (sm_120/sm_121).
- Opciones de despliegue: exclusivamente el motor TensorFold en el commit 0892d1ae; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card incluye tablas de velocidad (tok/s en dominios code/prose/structured) para RTX PRO 6000, DGX Spark, RTX 5090 y RTX PRO 4500, pero los valores numericos no se reproducen en la informacion disponible. Las pruebas se hicieron con greedy, KV en FP8, cache de prompt desactivada y prompts calibrados de 8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-6.00bpw (este) | 35B totales / 3B activos | Hasta 147.456 tokens (RTX 5090 con drafter) | Apache-2.0 | Hugging Face, motor TensorFold | Maxima fidelidad de la familia FITQ (KL 0,02479) |
| Qwen4-35B-A3B-FITQ-5.00bpw | 35B / 3B | No disponible | Apache-2.0 | Hugging Face | Con MTP; 44,17 GB; KL 0,03065 |
| Qwen4-35B-A3B-FITQ-4.00bpw | 35B / 3B | No disponible | Apache-2.0 | Hugging Face | 40,01 GB; KL 0,03695; menor huella (17,05 GiB) |
| Qwen4-35B-A3B-FITQ-3.50bpw | 35B / 3B | No disponible | Apache-2.0 | Hugging Face | Con MTP; 37,93 GB; KL 0,05186; peor multilingue |

No se dispone de datos de benchmarks estandar para comparar con modelos de otros laboratorios (por ejemplo, variantes de otros formatos de cuantizacion del mismo Qwen4-35B-A3B), por lo que la comparativa se limita a las variantes publicadas por el mismo autor.

## Limitaciones y advertencias

- Dependencia de hardware especifico: requiere GPUs NVIDIA Blackwell (sm_120 o sm_121); no funciona en arquitecturas anteriores como Ampere o Hopper segun la informacion disponible.
- Dependencia de motor propietario: solo se sirve con TensorFold en un commit concreto (0892d1ae); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes del cuantizador privados: el proceso de cuantizacion no es reproducible de forma independiente con la informacion publicada.
- Modulo MTP omitido: la decodificacion especulativa requiere el drafter DFlash2 separado.
- Dominio multilingue debil: es el peor dominio en todas las variantes (KL 0,069 a 6.00 bpw; top-1 83,6 % a 3.50 bpw), por lo que no es recomendable para cargas multilingues exigentes.
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica de veracidad o alucinacion; como todo modelo generativo, presenta este riesgo.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Restricciones de contexto en GPUs de 32 GB: en RTX PRO 4500 el contexto se limita a 8.192 tokens y una peticion simultanea; en RTX 5090 se requiere el drafter para alcanzar 147.456 tokens.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que conviene verificar.
- Modelo recien publicado: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-6.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 companion: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Variante 5.00 bpw: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw
- Repositorio de recetas y recibos: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit del motor: https://github.com/aktor-lab/TensorFold/commit/0892d1ae13a19aee11027afffa2ae30029421f54
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
- Recibo DGX Spark: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n1-cell1-speed-20261206/README.md
- Recibo RTX PRO 6000: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtxpro6000-fitq-6p00-0892d1ae-cell2-20261206/README.md
- Recibo RTX 5090: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtx5090-fitq-6p00-0892d1ae-cell3-20261206/README.md
- Recibo RTX PRO 4500: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtxpro4500-cell6-speed-20261206/README.md
- Recibo de evaluacion KL: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/qwen4-35b-a3b-fitq-6p0-96gb-kl-gb10-n4.md
- Recibo de release gate: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n6-fitq-6p00-r4096-20261205/README.md
- Perfil de Lasse (Maxrio9): https://x.com/lasse_ai
- Perfil de Niklas Lenz (Nipale-ai): https://x.com/niklaslenz_ai
