# Mia-AiLab/NemoChonk-Flash-422B-A24B-Derisked-FITQ2-3.5bpw

## Resumen

NemoChonk-Flash-422B-A24B-Derisked-FITQ2-3.5bpw es una cuantizacion de 3.5 bits por peso (bpw) en formato FITQ 2.0 del modelo base Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked, que a su vez deriva de mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo de arquitectura Mixture of Experts (MoE) multimodal desarrollado por Mistral AI junto con NVIDIA a traves de la Nemotron Coalition. La cuantizacion la publica Mia-AiLab y utiliza el convertidor FITQ 2.0 de Morrowmake.

El modelo resuelve el problema de desplegar un MoE de escala grande (422B parametros totales, 24B activos segun la nomenclatura del ID) en hardware de gama alta pero no de datacenter masivo: el checkpoint ocupa 169,95 GiB (182,51 GB) en 36 shards safetensors y esta dimensionado para encajar en 2x NVIDIA RTX PRO 6000 Blackwell (192 GiB de VRAM) o 2x NVIDIA DGX Spark (256 GiB de memoria unificada) con compatibilidad nativa de Tensor Parallel.

Es relevante ahora porque permite ejecutar un modelo multimodal con torre de vision intacta y un drafter MoE MTP nativo (decodificacion especulativa de 3 tokens) sin perdida apreciable de calidad frente a la referencia MXFP4: la evaluacion del autor sobre 204 conversaciones held-out reporta un KL medio de 0,00152 con activaciones A8 y una variacion de perplejidad de +0,060%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, con decodificacion especulativa MTP nativa y atencion Sparse-DSA en contexto largo |
| Parametros totales | 422B (segun nomenclatura del modelo); metadatos del Hub: 51.556.447.493 parametros de pesos |
| Parametros activos | 24B (segun nomenclatura del modelo; no detallado en la model card) |
| Longitud de contexto | No disponible explicitamente; la evaluacion reporta conversaciones de hasta 8.192 tokens y una configuracion Sparse-DSA para contexto largo (>2.048 tokens) |
| Tipos de cuantizacion | FITQ 2.0 a 3.5 bpw con activaciones dinamicas INT8 por bloque de 128 (A8); variante de referencia A16 (FP16/BF16); la torre de vision y el drafter MTP se mantienen sin cuantizar (BF16/MXFP4) |
| Idiomas soportados | No disponibles |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license_name: mistral-5-ecosystem-open-weight-license; aviso de atribucion: "2026 - Mistral") |
| Formato de pesos | Safetensors particionado en 36 shards (59.305 tensores) con fitq_manifest.json; libreria fitq |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion, no un entrenamiento nuevo. La arquitectura subyacente es un MoE multimodal: backbone de texto, torre de vision con proyector multimodal y un drafter MoE MTP de 3 tokens para decodificacion especulativa. El reparto de peso del checkpoint es: backbone de texto 160,69 GiB (FITQ 2.0 a 3.5 bpw), torre de vision y proyector 3,16 GiB en BF16 sin perdida (276 tensores) y drafter MTP nativo 6,07 GiB en MXFP4/BF16 (2.072 tensores).

El formato FITQ 2.0 (container v2) usa safetensors particionados con un manifiesto y activaciones dinamicas INT8 por bloque de 128, y se declara seguro para Tensor Parallel nativo. El modelo base inmediato, NemoChonk-Flash-422B-A24B-Derisked, se describe como un ajuste "Curvature-Weighted DWM" de Blackfrost Research sobre el preview de Mistral AI y NVIDIA. No se proporcionan datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. La integridad del checkpoint se verifica con `fitq verify`, con SHA-256 de pesos `5bb6cc2b075b9dc9d9525cf1245e22614cecc675ffa1ef77060a1782a8a68afd`.

## Capacidades

- Generacion de texto y razonamiento general (la evaluacion cubre dominios de chat general, matematicas y razonamiento sobre codigo).
- Razonamiento matemático: dominio evaluado con 139.033 tokens de asistente y KL medio de 0,00104 en A8.
- Generacion y edicion de codigo: dominios "Code Reasoning" y "Code Edit" evaluados, con top-1 del 99,02% y 98,93% respectivamente.
- Agentic SWE y razonamiento multi-paso: la evaluacion incluye "Agentic SWE (8K)" y "Tools (Multi-Step)".
- Tool calling y function calling: dominio "Tools (Hermes)" evaluado con top-1 del 99,37%.
- Multimodalidad: torre de vision y proyector incluidos sin cuantizar en el checkpoint.
- Contexto largo: atencion Sparse-DSA para secuencias por encima de 2.048 tokens, evaluada sobre 112 filas y 273.052 tokens de asistente.
- Decodificacion especulativa: drafter MoE MTP de 3 tokens incluido en el paquete.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su configuracion Sparse-DSA para secuencias superiores a 2.048 tokens, con una degradacion de perplejidad medida de solo +0,049% en esa regimen.
- Generacion de codigo en produccion: al soportar tool calling con un top-1 del 99,37% en el dominio Tools (Hermes), puede integrarse en pipelines de CI/CD para generar parches, revisar cambios o invocar herramientas de build.
- Agentes de ingenieria de software (SWE): el dominio Agentic SWE evaluado hasta 8K tokens sugiere adecuacion para tareas multi-paso de localizacion y modificacion de codigo en repositorios.
- Edicion de codigo asistida: el dominio Code Edit (18.699 tokens de asistente, top-1 del 98,93%) indica uso para refactorizaciones y cambios acotados sobre ficheros existentes.
- Razonamiento matematico en asistentes tecnicos: el dominio Math Reasoning se evaluo con 139.033 tokens y un KL medio de 0,00104, adecuado para tutoria o resolucion de problemas paso a paso.
- Analisis de documentos con imagen: gracias a la torre de vision sin cuantizar (3,16 GiB en BF16), sirve para extraer informacion de capturas, diagramas o paginas escaneadas dentro de flujos de chat o extraccion estructurada.
- Despliegue en nodos de 2x RTX PRO 6000 o 2x DGX Spark: al estar dimensionado para 192-256 GiB con Tensor Parallel nativo, es viable en entornos on-premise de gama alta sin cluster de datacenter completo.
- Servicio de chat con baja latencia: el drafter MTP de 3 tokens incluido permite decodificacion especulativa para aumentar el throughput en produccion.

## Benchmarks y rendimiento

Evaluacion de calidad frente a la referencia MXFP4 del modelo derisked, sobre 204 conversaciones held-out de multiples dominios de hasta 8.192 tokens (747.569 tokens totales, 441.573 tokens de asistente, 110.425 posiciones KL exactas sobre vocabulario de 262.144).

Normativa FITQ 2.0 A8 (activaciones INT8 dinamicas por bloque de 128):

| Dominio | Filas | Tokens asst. | KL medio | Mediana KL fila | Top-1 Match | Ref Top-1 en Top-5 | PPL (MXFP4 -> FITQ 2.0) | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tools (Hermes) | 28 | 13.993 | 0,00077 | 0,00077 | 99,37% | 100,00% | 1,594 -> 1,592 | -0,10% |
| Code Reasoning | 28 | 118.196 | 0,00089 | 0,00085 | 99,02% | 100,00% | 1,674 -> 1,675 | +0,02% |
| Math Reasoning | 28 | 139.033 | 0,00104 | 0,00099 | 99,15% | 100,00% | 1,451 -> 1,451 | +0,02% |
| Agentic SWE (8K) | 30 | 49.349 | 0,00151 | 0,00140 | 99,25% | 100,00% | 1,377 -> 1,379 | +0,14% |
| Code Edit | 30 | 18.699 | 0,00187 | 0,00155 | 98,93% | 99,99% | 1,678 -> 1,678 | -0,04% |
| Tools (Multi-Step) | 30 | 76.005 | 0,00289 | 0,00330 | 98,14% | 100,00% | 2,365 -> 2,370 | +0,19% |
| General Chat | 30 | 26.298 | 0,00309 | 0,00272 | 97,95% | 99,99% | 2,623 -> 2,626 | +0,10% |
| Overall (204 filas) | 204 | 441.573 | 0,00152 | 0,00128 | 98,88% | 100,00% | 1,7045 -> 1,7055 | +0,060% |

Contexto largo Sparse-DSA (>2.048 tokens, 112 filas, 273.052 tokens de asistente), A8: KL medio 0,00130 (p50 0,00002, p95 0,00625), top-1 99,01%, Ref Top-1 en Top-5 100,00%, PPL 1,5936 -> 1,5944 (+0,049% Delta PPL).

Referencia A16 (activaciones dequantizadas FP16/BF16): Overall 204 filas con KL medio 0,00147 (mediana 0,00126, p95 0,00687), top-1 98,89%, Ref Top-1 en Top-5 100,00%, PPL 1,7045 -> 1,7052 (+0,041%); contexto largo Sparse-DSA con KL medio 0,00127 (p50 0,00002, p95 0,00599), top-1 99,03%, +0,032% Delta PPL.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden fidelidad de la cuantizacion frente al modelo de referencia, no capacidad absoluta.

## Requisitos de hardware

- VRAM estimada: 170,0 GiB totales del checkpoint (160,69 GiB backbone de texto + 3,16 GiB vision + 6,07 GiB drafter). El repo ocupa 182,6 GB en disco.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell (192 GiB de VRAM) o 2x NVIDIA DGX Spark (256 GiB de memoria unificada), segun el autor. Requiere Tensor Parallel nativo (preferiblemente 2 GPUs en vez de 1).
- Consumer GPU: no cabe en una unica GPU consumer de 24 GB (RTX 4090, RTX 5090) ni en una de 48 GB. El tamaño del checkpoint (169,95 GiB) supera incluso configuraciones de 4x 48 GB sin descarga de pesos por capas.
- Opciones de despliegue: no se especifican frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible. El formato es FITQ 2.0 con safetensors particionados y manifiesto; requiere soporte nativo del cargador FITQ. La compatibilidad con Tensor Parallel esta declarada.
- Latencia y throughput: no disponibles. El drafter MTP de 3 tokens puede mejorar el rendimiento de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Mia-AiLab/NemoChonk-Flash-422B-A24B-Derisked-FITQ2-3.5bpw (este) | 422B / 24B activos | no disponible (eval hasta 8K; Sparse-DSA >2K) | FITQ 2.0 3.5 bpw, 169,95 GiB | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas, 1 like |
| Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked | 422B / 24B activos | no disponible | MXFP4 de referencia | Requiere consultar model card del base | Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | no disponible | pesos originales (tamano no especificado) | Requiere consultar model card original | Hugging Face (Mistral AI) |

No se dispone de comparativa con otros modelos de categoria similar fuera de la familia NemoChonk en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser una cuantizacion de un modelo de terceros, hereda los sesgos del modelo base NemoChonk-Flash-422B-A24B-Derisked.
- Riesgo de alucinación: no se cuantifica en la model card; la evaluacion de calidad solo mide fidelidad a la referencia MXFP4, no la tasa de alucinación absoluta.
- Limitaciones de contexto o idioma: la longitud de contexto maxima no esta documentada; los idiomas soportados no estan disponibles. La evaluacion se limita a secuencias de hasta 8.192 tokens para el regimen "long-context Sparse-DSA", lo que no garantiza calidad mas alla de ese limite.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License ("other"), con aviso de atribucion obligatorio ("2026 - Mistral"). Es necesario revisar LICENSE.md antes de uso comercial; no se puede asumir permisividad tipo Apache-2.0.
- Trazabilidad: el checkpoint es una cuantizacion de segunda capa (Mistral AI/NVIDIA -> Blackfrost DWM -> Mia-AiLab FITQ 2.0), de modo que los cambios de seguridad o rendimiento del modelo base se propagan sin control desde este repositorio.
- Estado de despliegue: 0 descargas y 1 like en el Hub; la verificacion de integridad (`fitq verify` PASS) y el SHA-256 de pesos estan documentados, pero el soporte de frameworks de inferencia no se aclara.
- El drafter MTP y la torre de vision se incluyen sin cuantizar, por lo que el consumo real de memoria puede superar las estimaciones basadas solo en el backbone de texto.
- El tamaño del repo (182,6 GB) exige almacenamiento y ancho de banda considerables para su descarga y carga en memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Derisked-FITQ2-3.5bpw
- Modelo base derisked: https://huggingface.co/Blackfrost-Research/NemoChonk-Flash-422B-A24B-Derisked
- Modelo pretrained original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Organizacion Blackfrost Research: https://huggingface.co/Blackfrost-Research
- Organizacion Mistral AI: https://huggingface.co/mistralai
- Organizacion NVIDIA: https://huggingface.co/nvidia
- Organizacion Mia-AiLab: https://huggingface.co/Mia-AiLab
- Convertidor y formato FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Perfil de Morrowmake: https://github.com/Morrowmake
- Licencia: archivada en el repositorio como LICENSE.md
- Metricas de evaluacion KL por fila: archivadas en el repositorio como eval_kl_fitq2_350_v4.json
