# idemcore-dev/Mistral-5-Nano-95B-A7B-Idemcore-QAT

## Resumen

Mistral-5-Nano-95B-A7B-Idemcore-QAT es una release derivada y comprimida mediante Quantization-Aware Training (QAT) del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por `idemcore-dev`. Se trata de un Mixture-of-Experts (MoE) de 95,2B parametros totales y 6,7B activos por token, orientado a generacion de texto y a inferencia verificable. La release cubre unicamente el text backbone: quedan excluidos vision, MTP (multi-token prediction) y el indexer DSA del modelo original.

El objetivo tecnico de esta variante es reducir la huella de pesos un 21,0% (de 57,89 GB a 45,74 GB) manteniendo la calidad dentro de un margen de 2 puntos porcentuales respecto al modelo de referencia, de modo que el modelo pueda residir en una unica GPU de 48 GB en contextos cortos. Ademas, el autor documenta una verificacion criptografica de inferencia bit-identica (0-ULP) entre AMD Instinct MI300X y NVIDIA L40S, con digests SHA-256 y raices de Merkle coincidentes, como parte de su informe Proof-of-Training.

La relevancia actual del modelo es doble: por un lado, demuestra QAT aplicado a un MoE de gran tamano con perdida minima de calidad; por otro, propone un esquema de reproducibilidad entre proveedores de GPU que resulta interesante para auditoria de modelos y para despliegues con requisitos de determinismo. La licencia heredada (Mistral 5 Ecosystem Open-Weight License) restringe el uso comercial y obliga a negociar una licencia aparte con Mistral AI en escenarios de MaaS o empresas con ingresos superiores a mil millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), derivada de `mistralai/NemoChonk-Nano-95B-A7B-Preview` |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | No disponible (la evaluacion se realizo con contexto limitado a 2.048 tokens; no se declara la ventana nativa) |
| Tipos de cuantizacion | QAT (quantization-aware training) con pesos publicados en BF16; cuantizaciones adicionales GGUF/AWQ/GPTQ no disponibles |
| Idiomas soportados | Ingles y multilingue (sin listado cerrado de idiomas) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (uso no comercial / investigacion y evaluacion; licencia comercial aparte con Mistral AI para MaaS o ingresos > 1.000 M USD) |
| Formato de pesos | Safetensors troceados en BF16 (text backbone) + `params.json`, `tekken.json` y `LICENSE.md` |
| Huella de pesos | 45,74 GB comprimido (referencia nativa: 57,89 GB; -21,0%) |
| Tamano del repositorio | 190,4 GB |
| Alcance | Solo text backbone (excluye vision, MTP y DSA indexer) |
| Biblioteca y pipeline | `transformers`, `text-generation` |
| Compatibilidad de despliegue | Etiquetado para `vllm`; endpoints compatibles |

## Arquitectura y entrenamiento

La arquitectura es un transformer disperso de tipo Mixture-of-Experts con 95,2B parametros totales y 6,7B activos por token, lo que situa el coste de inferencia en el rango de un modelo denso de ~7B pese a la capacidad total almacenada. Esta release no reentrena el modelo desde cero: parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y aplica QAT para comprimir los pesos reduciendo la huella en 45,74 GB frente a los 57,89 GB de la referencia nativa. El proceso de calibracion empleo, segun la model card, el dataset Nemotron-CrossThink, sujeto a sus propios terminos de licencia.

La innovacion tecnica destacada no es solo la compresion, sino la verificacion de determinismo entre proveedores: el autor reporta inferencia 0-ULP (bit-identica) entre AMD Instinct MI300X y NVIDIA L40S, con coincidencia de SHA-256 de pesos, raices de Merkle de pasos (batch 1 y batch 16) y logits de salida sobre WikiText-2. El preprint asociado describe entrenamiento bit-identico entre fabricantes de GPU y handoff de checkpoints intermedios entre proveedores. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles y multilingue.
- Razonamiento y resolucion de problemas matematicos (evaluado en GSM8K con 99,0%).
- Generacion de codigo (evaluado en HumanEval pass@1 con 96,34%).
- Conocimiento general y profesional (evaluado en MMLU-Pro).
- Inferencia determinista y reproducible entre hardware AMD y NVIDIA (0-ULP verificado).
- Compatibilidad con `vllm` y con endpoints de tipo OpenAI.
- Capacidades de vision, audio y multi-token prediction: no disponibles en esta release (excluidas del alcance).
- Soporte explicito de tool calling / function calling y de agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento configurable (`reasoning_effort=low` usado en las evaluaciones), sin detalle adicional sobre niveles superiores.

## Casos de uso

- Evaluacion comparativa de cuantizacion QAT en MoE: usar esta release frente al modelo base para medir la perdida real de calidad en tareas de codigo y matematicas, aprovechando que el autor publica gates de aceptacion y deltas por benchmark.
- Auditoria de reproducibilidad en produccion: desplegar el modelo en un cluster mixto AMD/NVIDIA y verificar que los hashes de salida coinciden, lo que es util en entornos regulados que exigen trazabilidad de inferencia.
- Servicio de generacion de codigo en un solo acelerador de 48 GB: con 45,74 GB de pesos, el modelo cabe en una GPU de 48 GB para contextos cortos, lo que permite ofrecer asistencia de codigo con HumanEval > 96% sin infraestructura multi-GPU.
- Asistente de razonamiento matematico en contextos acotados: con GSM8K al 99% y contexto de evaluacion de 2.048 tokens, es adecuado para resolucion de problemas paso a paso en dominios donde las consultas son cortas.
- Investigacion academica sobre verificacion criptografica de modelos: el bundle Proof-of-Training y el verificador publico permiten reproducir los receipts y estudiar tecnicas de atestiguacion de inferencia.
- Prototipado de aplicaciones multilingues de bajo coste computacional: al activar solo 6,7B parametros por token, el throughput es comparable al de un modelo denso de ~7B, adecuado para entornos de evaluacion con presupuesto limitado.
- Base para experimentos de destilacion o fine-tuning sobre el text backbone: al excluir vision y MTP, el checkpoint es mas ligero y sencillo de adaptar a tareas puramente textuales.

## Benchmarks y rendimiento

Evaluaciones realizadas con decodificacion greedy, `reasoning_effort=low` y contexto limitado a 2.048 tokens sobre AMD Instinct MI300X.

| Benchmark | Items | Referencia nativa | Idemcore QAT | Delta | Gate | Veredicto |
|---|---:|---:|---:|---:|---|---|
| GSM8K | 100 | 98,0% (98/100) | 99,0% (99/100) | +1,0 pp | >= 96,0% | PASS |
| HumanEval (pass@1) | 164 | 95,12% (156/164) | 96,34% (158/164) | +1,22 pp | >= 93,12% | PASS |
| MMLU-Pro (gate set) | 200 | 76,5% (153/200) | 77,0% (154/200) | +0,5 pp | >= 74,5% | PASS |
| MMLU-Pro (set disjunto independiente) | 400 | 82,75% (331/400) | 81,50% (326/400) | -1,25 pp | McNemar p = 0,40 | PASS |
| WikiText-2 PPL (8.192 tokens) | 8.192 tok | 7,8711 | 8,0105 | +1,8% | — | Registrado |

Rendimiento relativo (medido contra la implementacion de referencia del propio autor en MI300X, no frente a stacks de terceros):

| Metrica | Referencia nativa | Idemcore QAT | Ratio |
|---|---:|---:|---:|
| Huella de pesos | 57,89 GB | 45,74 GB | 1,27x menor (-21,0%) |
| Decode corto (batch 1) | 1,00x | 1,04x | 1,04x |
| Decode corto (batch 16) | 1,00x | 1,20x | 1,20x |

Verificacion criptografica cross-vendor: 96/96 pasos batch-1 y 256/256 tokens batch-16 coincidentes entre MI300X y L40S, con SHA-256 de pesos `b26651413ab88c96643b9e04752b7f8d5441d3bcf227f088874a8693a2327d0b` identico en ambos.

## Requisitos de hardware

- VRAM estimada: 45,74 GB solo para pesos en BF16; con cache KV y overhead de runtime, el modelo requiere una GPU de 48 GB o superior para contextos cortos.
- GPU recomendadas: AMD Instinct MI300X y NVIDIA L40S son las plataformas verificadas por el autor; cualquier GPU con >= 48 GB de VRAM (A100 80GB, H100, L40S) es candidata para inferencia en BF16.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en BF16; requeriria cuantizacion adicional no publicada en esta release.
- Opciones de despliegue: `vllm` (etiquetado en la model card), `transformers`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos; solo ratios relativos de decode (1,04x batch 1 y 1,20x batch 16 frente a la referencia nativa del autor).

## Comparativa con modelos similares

| Modelo | Parametros (total / activo) | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Idemcore-QAT | 95,2B / 6,7B | No disponible | Mistral 5 Ecosystem Open-Weight (no comercial) | QAT, 45,74 GB, 0-ULP cross-vendor |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B (segun nombre) | No disponible | Mistral 5 Ecosystem Open-Weight | Modelo base; 57,89 GB; incluye vision, MTP y DSA |
| Alternativas MoE de ~100B con ~7B activos | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia restrictiva: uso no comercial e investigacion/evaluacion; cualquier operador MaaS o entidad con ingresos superiores a 1.000 M USD debe obtener licencia comercial de Mistral AI.
- Alcance reducido: solo text backbone; sin vision, sin MTP y sin DSA indexer, por lo que no sirve para tareas multimodales.
- Contexto de evaluacion limitado a 2.048 tokens; no se declara la ventana nativa, lo que impide garantizar rendimiento en contextos largos.
- Los benchmarks se ejecutaron con decodificacion greedy y `reasoning_effort=low`; el rendimiento con otros modos de razonamiento no esta documentado.
- El set disjunto de MMLU-Pro muestra una caida de 1,25 pp (p = 0,40), dentro del margen pero indicativa de que la compresion introduce ruido.
- Perplejidad en WikiText-2 empeora un 1,8%, consistente con la compresion QAT.
- Riesgo de alucinacion no cuantificado en la model card; como cualquier LLM, requiere validacion en produccion.
- Sesgos: no se documentan analisis de sesgo ni evaluaciones de seguridad.
- La verificacion 0-ULP se realizo frente a la implementacion de referencia del propio autor, no frente a stacks de terceros; la reproducibilidad bit-identica puede no mantenerse en otros runtimes.
- Repositorio de 190,4 GB: el almacenamiento y la descarga son costosos pese a la reduccion de pesos.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/idemcore-dev/Mistral-5-Nano-95B-A7B-Idemcore-QAT
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Preprint (DOI): https://doi.org/10.5281/zenodo.25773216
- Registro Zenodo: https://zenodo.org/records/25773216
- Verificador publico y receipts: https://github.com/idemcore/idemcore-verifier/tree/main/proof-of-training
- Referencia arXiv citada en tags: arxiv:2612.12468
