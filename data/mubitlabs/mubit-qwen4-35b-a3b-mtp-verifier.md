# MubitLabs/Mubit-Qwen4-35B-A3B-MTP-Verifier

## Resumen

Mubit-Qwen4-35B-A3B-MTP-Verifier es un checkpoint derivado de Qwen/Qwen4-35B-A3B publicado por MubitLabs que incorpora cabeceras verificadoras ligeras de Multi-Token Prediction (MTP) para deteccion online de alucinaciones, errores en matematicas y codigo, y violaciones de politicas. El modelo base es un transformer MoE de Qwen con 56.823.261.843 parametros totales (denominado comercialmente "35B-A3B" por sus parametros activos), y el checkpoint completo se distribuye en 33 shards safetensors en BF16 (113,65 GB) junto con un fichero adicional de cabeceras de 202,45 MB y 32 tensores.

La propuesta tecnica es inusual: en lugar de modificar los pesos generativos, anade un verificador que se ejecuta sobre las representaciones internas del modelo base sin alterar la generacion (diferencia maxima de logits de 0,000000 y divergencia KL de 0,000000 respecto al base). Esto permite senalar respuestas potencialmente incorrectas en tiempo de decodificacion con un coste adicional de latencia de solo +3,83 ms/token (+4,55 %) en una NVIDIA H200 con batch size 1.

Es relevante ahora porque aborda dos problemas practicos de despliegue en produccion: la deteccion temprana de alucinaciones sin un segundo modelo juez, y el ahorro de tokens mediante parada temprana unificada (23,6 % de tokens ahorrados en rollouts incorrectos con una tasa de falsa parada del 3,6 %). La licencia Apache 2.0 y la ausencia de codigo remoto (`trust_remote_code=False`) facilitan su integracion en pipelines existentes basados en transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeceras MTP verificadoras |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre comercial indica "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards BF16 + `mubit_mtp_verifier_heads.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) segun el tag `qwen4_moe`. Sobre el checkpoint base se anaden cabeceras de Multi-Token Prediction (MTP) que actuan como verificador interno: predicen tokens futuros a partir de los estados ocultos y su senal de sorpresa se usa para clasificar si la respuesta en curso es correcta o incorrecta. El repositorio incluye 32 tensores en `mubit_mtp_verifier_heads.safetensors` (202,45 MB), sin ficheros de modelado personalizados ni codigo remoto.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion reportada se realizo sobre 720 rollouts de test estrictamente disjuntos que cubren TruthfulQA, GSM8K + HumanEval y 6 dominios de politica y esquemas de herramientas no vistos. La innovacion principal es la preservacion bit-exacta de la generacion base (paridad greedy del 100 %) combinada con deteccion temprana por prefijo y parada temprana unificada mediante una unica cabecera multi-dominio. La precision de lookahead MTP top-1 a 2 pasos sube del 45,62 % al 48,39 % en rollouts no corrompidos.

## Capacidades

- Generacion de texto conversacional y text-generation heredada del modelo base Qwen4-35B-A3B.
- Deteccion online de alucinaciones (AUROC 0,7735 en TruthfulQA).
- Deteccion de errores en matematicas y codigo (AUROC 0,9081 en GSM8K + HumanEval).
- Deteccion de violaciones de politicas y esquemas de herramientas en dominios no vistos (AUROC 1,0000).
- Parada temprana unificada con una sola cabecera multi-dominio (AUROC 0,8213 en el conjunto agregado de 720 rollouts).
- Deteccion por prefijo: clasifica la correccion de una respuesta con solo el 25 %, 50 % o 75 % del texto generado.
- Prediccion multi-token (MTP) con lookahead de 2 pasos para verificar coherencia interna.
- Compatibilidad con endpoints y con `transformers >= 5.27`, sin `trust_remote_code`.
- Soporte de entrada image-text-to-text segun los tags del repositorio (no detallado en la model card).

## Casos de uso

- Moderacion y filtrado de respuestas en produccion: el verificador de politicas alcanza AUROC 1,0000 y TPR@5%FPR de 1,0000 en 6 dominios no vistos, por lo que puede marcar respuestas que violan reglas antes de enviarlas al usuario.
- Atencion al cliente automatizada con control de alucinaciones: el verificador de TruthfulQA permite descartar o marcar respuestas con AUROC 0,7735, reduciendo el riesgo de afirmaciones falsas en conversaciones multi-turno.
- Asistentes de codigo y tutoria matematica: con AUROC 0,9081 en GSM8K + HumanEval puede senalar soluciones erroneas y activar una regeneracion o una revision humana.
- Ahorro de coste en inferencia: la parada temprana unificada recorta un 23,6 % de tokens en rollouts incorrectos con solo un 3,6 % de falsas paradas, util en pipelines de alto volumen donde cada token cuenta.
- Deteccion temprana en streaming: con AUROC 0,7478 al 25 % del prefijo en politicas y 0,6539 en math_code, permite abortar generaciones problematicas antes de completarlas.
- Evaluacion de calidad de modelos en CI/CD: usar la senal MTP como metrica automatica de correccion en tests de regresion de prompts y versiones del modelo base.
- Investigacion en interpretabilidad: las cabeceras MTP exponen una senal de sorpresa sobre estados ocultos que puede analizarse para estudiar la incertidumbre interna del modelo base.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 720 rollouts de test disjuntos en 1x NVIDIA H200 en BF16.

| Dominio (N_test) | Variante | AUROC | AUPRC | TPR@5%FPR |
|---|---|---:|---:|---:|
| Hallucination (TruthfulQA, 240) | Base Uncertainty (0 MTP) | 0,5660 | 0,5636 | 0,1083 |
| Hallucination (TruthfulQA, 240) | Zero-Shot Base MTP Surprise | 0,5449 | 0,5354 | 0,0750 |
| Hallucination (TruthfulQA, 240) | Mubit Verifier | 0,7735 | 0,7689 | 0,2667 |
| Math/Code (GSM8K + HumanEval, 280) | Base Uncertainty (0 MTP) | 0,8532 | 0,8273 | 0,3286 |
| Math/Code (GSM8K + HumanEval, 280) | Zero-Shot Base MTP Surprise | 0,7534 | 0,7480 | 0,3357 |
| Math/Code (GSM8K + HumanEval, 280) | Mubit Verifier (Hidden-Only / Full) | 0,9068 / 0,9081 | 0,9101 / 0,9012 | 0,6143 / 0,5000 |
| Policy Violation (6 dominios, 200) | Base Uncertainty (0 MTP) | 0,6483 | 0,6602 | 0,2200 |
| Policy Violation (6 dominios, 200) | Zero-Shot Base MTP Surprise | 0,9142 | 0,9247 | 0,6400 |
| Policy Violation (6 dominios, 200) | Mubit Verifier (Hidden-Only & Full) | 1,0000 | 1,0000 | 1,0000 |
| Unified Multi-Domain (1 cabecera, 720) | Base Uncertainty (0 MTP) | 0,6931 | 0,6983 | 0,1833 |
| Unified Multi-Domain (1 cabecera, 720) | Mubit Verifier (Unified Hidden-Only) | 0,8213 | 0,8283 | 0,4056 |

Deteccion por prefijo (AUROC):

| Dominio | 25 % | 50 % | 75 % | 100 % |
|---|---:|---:|---:|---:|
| hallucination | 0,5748 | 0,6160 | 0,6851 | 0,6688 |
| math_code | 0,6539 | 0,8005 | 0,8685 | 0,9081 |
| policy_violation | 0,7478 | 1,0000 | 1,0000 | 1,0000 |

En 22 rollouts en vivo no corrompidos (16 incorrectos, 6 correctos, sin reajuste), el verificador de math/code obtuvo AUROC 0,6562 tanto al 50 % como al 100 % de prefijo (AUPRC 0,8710, TPR@5%FPR 0,4375), frente a AUROC 0,3438 y TPR@5%FPR 0,0000 del zero-shot MTP surprise. Coste de latencia: 87,88 ms/token frente a 84,05 ms/token del base (+3,83 ms/token, +4,55 % hidden-only; +4,67 % con logits MTP de vocabulario completo).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para los pesos del checkpoint de 113,65 GB, mas memoria para el fichero de cabeceras (202,45 MB) y el estado de inferencia. No cabe en GPUs de consumo.
- GPU recomendadas: NVIDIA H200 (referencia de las mediciones), A100 80 GB en configuracion multi-GPU, H100 80 GB en multi-GPU.
- GPU de consumo: no es viable en RTX 4090 ni similares en BF16; requeriria cuantizacion agresiva del modelo base, no documentada en la informacion disponible.
- Opciones de despliegue: transformers >= 5.27 con `AutoModelForCausalLM` y `device_map="auto"`; el autor no documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI. El checkpoint esta marcado como `endpoints_compatible`.
- Latencia y throughput medidos: 87,88 ms/token en 1x H200 con batch size 1, frente a 84,05 ms/token del base. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de verificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-MTP-Verifier | 56,8 B totales | no disponible | Cabeceras MTP internas, una cabecera multi-dominio | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales | no disponible | Sin verificador; AUROC 0,6931 agregado | apache-2.0 | Hugging Face |
| Segundo modelo juez externo (generico) | no disponible | no disponible | Requiere inferencia adicional de un modelo aparte | no disponible | no disponible |

No se dispone de datos publicados de benchmarks comparativos con otros verificadores de alucinaciones en la informacion proporcionada; la comparacion directa disponible es contra el modelo base y sus variantes de sorpresa MTP zero-shot.

## Limitaciones y advertencias

- La deteccion de alucinaciones en TruthfulQA es la mas debil (AUROC 0,7735) y cae en rollouts en vivo (AUROC 0,6562 en math/code), por lo que no debe usarse como unica barrera de calidad.
- La parada temprana introduce un 3,6 % de falsas paradas en rollouts validos, lo que puede truncar respuestas correctas en produccion.
- La deteccion por prefijo es limitada al 25 % del texto (AUROC 0,5748 en hallucination), por lo que la senal temprana no es fiable en ese punto.
- No se documentan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones multilingues; el soporte de idiomas figura como no disponible.
- El modelo hereda los sesgos y riesgos del base Qwen4-35B-A3B, incluidos posibles sesgos culturales y de dominio.
- El coste de VRAM en BF16 (unos 114 GB) limita el despliegue a hardware de datacenter; no hay guia de cuantizacion publicada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni SLA sobre el rendimiento del verificador en dominios distintos a los evaluados.
- Los resultados de policy violation con AUROC 1,0000 corresponden a 6 dominios concretos y no garantizan generalizacion a politicas arbitrarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-MTP-Verifier
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
