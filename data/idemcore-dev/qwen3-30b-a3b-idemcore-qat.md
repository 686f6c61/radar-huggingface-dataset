# idemcore-dev/Qwen3-30B-A3B-Idemcore-QAT

## Resumen

Qwen3-30B-A3B-Idemcore-QAT es una version cuantizada mediante QAT (quantization-aware training) del modelo MoE Qwen3-30B-A3B de Alibaba Qwen, publicada por idemcore-dev. Mantiene la arquitectura original de mezcla de expertos con 30,5 mil millones de parametros totales y 3,3 mil millones activos, orientada a generacion de texto conversacional y razonamiento.

El valor diferencial de esta ficha no es tanto la compresion como el objetivo declarado de inferencia determinista entre proveedores: el autor afirma que el modelo produce salidas bit-identicas (0-ULP) en AMD Instinct MI300X y NVIDIA L40S dentro de su motor de servicio propietario Idemcore N3, junto con recibos criptograficos publicos de verificacion.

Es relevante ahora porque propone un formato auditable para reproducibilidad bit-a-bit en inferencia y entrenamiento entre hardware de distintos fabricantes, aunque con una advertencia importante: los pesos abiertos se distribuyen en BF16 estandar (61,06 GB en 16 shards) y las cifras de compresion (14,85 GB) y 0-ULP corresponden al motor cerrado del autor, no a vLLM ni a Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts Qwen3MoeForCausalLM, 48 capas, 128 expertos, top-8 activos |
| Parametros totales | 30.532.122.624 (aprox. 30,5 B) |
| Parametros activos | 3,3 B |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos usan max-model-len 8192) |
| Tipos de cuantizacion | QAT (quantization-aware training) segun el autor; los pesos publicados se sirven en BF16 safetensors |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-30B-A3B) |
| Formato de pesos | safetensors (16 shards, 18.867 tensores, 61,06 GB en BF16) + config.json + tokenizer |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-30B-A3B, un transformer MoE de 48 capas con 128 expertos y enrutamiento top-8, que activa 3,3 B de parametros por token sobre un total de 30,5 B. La variante Idemcore se ha obtenido mediante quantization-aware training, es decir, el autor integra la cuantizacion durante el entrenamiento para reducir la perdida de calidad respecto al modelo BF16 de referencia.

La model card menciona un informe Proof-of-Training con DOI 10.5281/zenodo.25773216 y un verificador publico en GitHub, que declara verificar intercambio de checkpoints a mitad de entrenamiento entre proveedores de GPU y ejecucion bit-identica 0-ULP en MI300X y L40S. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO adicionales sobre el modelo base. Tampoco se detalla el esquema concreto de cuantizacion (numero de bits, granularidad de escalas o formatos enteros).

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen3 y modo de pensamiento desactivable (etiquetas think).
- Razonamiento y resolucion de problemas matematicos, evaluado con GSM8K.
- Generacion de codigo, evaluada con HumanEval.
- Conocimiento general y respuesta a preguntas, evaluado con MMLU-Pro.
- Soporte multilingue segun los metadatos, con ingles como idioma principal documentado.
- Compatibilidad declarada con transformers, vLLM y SGLang mediante pesos safetensors estandar.
- Capacidad adicional declarada de inferencia determinista bit-identica entre MI300X y L40S, limitada al motor Idemcore N3.
- No se documentan capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Reproducibilidad cientifica en inferencia: usar el modelo y los recibos publicados para auditar que dos ejecuciones sobre hardware de distinto fabricante producen exactamente los mismos tokens, util en validacion de resultados experimentales.
- Servicios de generacion de codigo asistida: el modelo alcanza 90,85 % en HumanEval (pass@1) en la evaluacion del autor, lo que permite integrarlo como backend de autocompletado o revision de codigo con decodificacion greedy.
- Razonamiento matematico en pipelines educativos o de analisis: 96,0 % en GSM8K con decodificacion greedy permite generar explicaciones paso a paso para problemas de aritmetica de primaria y secundaria.
- Atencion al cliente automatizada en ingles: el formato conversacional y el modo de pensamiento desactivable reducen latencia en respuestas de chat multi-turno dentro de un contexto de 8192 tokens configurado en los ejemplos.
- Evaluacion y benchmarking de infraestructura GPU: comparar el comportamiento del mismo modelo en MI300X y L40S sirve para validar stacks de inferencia deterministas antes de desplegar en produccion.
- Auditoria de modelos en entornos regulados: los recibos criptograficos y el manifiesto de verificacion SHA-256 permiten demostrar integridad de pesos y trazabilidad del proceso de entrenamiento.
- Investigacion sobre cuantizacion: al mantener la calidad del BF16 de referencia (caida maxima de 1,22 puntos en HumanEval), el modelo sirve como linea base para estudiar tecnicas QAT en arquitecturas MoE.

## Benchmarks y rendimiento

Evaluacion independiente del autor con decodificacion greedy, plantilla de chat Qwen3 con pensamiento desactivado, sobre AMD Instinct MI300X. La puerta de aceptacion admite una caida maxima de 2,0 puntos porcentuales respecto al BF16 de referencia.

| Benchmark | Items | BF16 de referencia | Idemcore QAT-Compressed | Delta | Veredicto |
|---|---:|---:|---:|---:|---|
| HumanEval (pass@1) | 164 | 92,07 % (151/164) | 90,85 % (149/164) | -1,22 pp | PASS |
| GSM8K | 100 | 95,0 % (95/100) | 96,0 % (96/100) | +1,0 pp | PASS |
| MMLU-Pro | 200 | 64,5 % (129/200) | 66,0 % (132/200) | +1,5 pp | PASS |
| WikiText-2 PPL (8192 tokens) | 8192 tok | 10,3981 | 10,0287 | -0,3694 | Registrado |

## Requisitos de hardware

- VRAM para pesos en BF16: 61,06 GB, mas el KV cache; con una longitud de contexto de 8192 tokens en vLLM se recomienda al menos 80 GB por GPU o repartir entre dos GPU.
- Configuracion documentada en la model card: vLLM con `--dtype bfloat16 --tensor-parallel-size 2 --max-model-len 8192`, que requiere dos GPU capaces de alojar el reparto de 61 GB en BF16 (por ejemplo, dos MI300X de 192 GB o dos L40S de 48 GB ajustando el KV cache).
- GPU recomendadas por el autor: AMD Instinct MI300X y NVIDIA L40S, entorno en el que se midio el 0-ULP.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en BF16; no se proporcionan datos de cuantizacion GGUF ni de ejecucion en llama.cpp.
- Opciones de despliegue: vLLM, transformers (>= 4.51.0 con torch y accelerate) y SGLang segun la model card; Ollama, llama.cpp y TGI no estan documentados.
- Latencia y throughput: no disponibles; la tabla de velocidad relativa de la model card esta incompleta en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (total / activo) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-Idemcore-QAT | 30,5 B / 3,3 B | No disponible (8192 en ejemplos) | HumanEval 90,85 %, GSM8K 96,0 %, MMLU-Pro 66,0 % | Apache 2.0 | Hugging Face, safetensors, 61,06 GB |
| Qwen/Qwen3-30B-A3B (base BF16) | 30,5 B / 3,3 B | No disponible | HumanEval 92,07 %, GSM8K 95,0 %, MMLU-Pro 64,5 % | Apache 2.0 | Hugging Face |
| Alternativas MoE de ~30 B (p. ej. Mixtral 8x7B) | 47 B / 13 B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Las cifras de 0-ULP y de huella comprimida de 14,85 GB corresponden al motor propietario Idemcore N3; el autor indica explicitamente que no son una afirmacion sobre vLLM ni sobre Transformers.
- Los pesos publicos en BF16 ocupan 61,06 GB y no ofrecen la compresion del 75,7 %; los requisitos de memoria en frameworks de codigo abierto son los del modelo base.
- Los benchmarks proceden del autor, con muestras parciales (100 items en GSM8K, 200 en MMLU-Pro, 164 en HumanEval) y decodificacion greedy, por lo que no son directamente comparables con evaluaciones estandar de mayor tamano.
- Riesgo de alucinacion y sesgos: no hay evaluacion de seguridad, sesgo o toxicidad documentada en la informacion proporcionada.
- Cobertura idiomatica: solo se declara ingles y multilingue, sin detalle por idioma ni evaluacion en castellano.
- La etiqueta arxiv:2612.12468 aparece en los metadatos del Hub, pero la referencia documentada en la model card es el DOI de Zenodo 10.5281/zenodo.25773216.
- Uso comercial permitido por licencia Apache 2.0, pero las garantias de determinismo bit-a-bit dependen de un componente cerrado no incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idemcore-dev/Qwen3-30B-A3B-Idemcore-QAT
- Manifiesto de verificacion: https://huggingface.co/idemcore-dev/Qwen3-30B-A3B-Idemcore-QAT/blob/main/verification_manifest.json
- Script de verificacion de release: https://huggingface.co/idemcore-dev/Qwen3-30B-A3B-Idemcore-QAT/blob/main/verify_release.sh
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Preprint (DOI): https://doi.org/10.5281/zenodo.25773216
- Registro Zenodo: https://zenodo.org/records/25773216
- Verificador publico: https://github.com/idemcore/idemcore-verifier
- Recibos Proof-of-Training: https://github.com/idemcore/idemcore-verifier/tree/main/proof-of-training
- Coleccion de pesos abiertos: https://huggingface.co/collections/idemcore-dev/idemcore-verifiable-0-ulp-open-weights-6b34e152d01a649fa489d5d3
