# nagisanzeninz/Qwen3-1.7B-SHq-OPKL-Balanced-v2-3.125bpw

## Resumen

Qwen3-1.7B-SHq-OPKL-Balanced-v2-3.125bpw es un checkpoint cuantizado a 3,125 bits por peso (bpw) del modelo base Qwen/Qwen3-1.7B, publicado por el usuario nagisanzeninz como parte del proyecto SHq-OPKL (v0.2.0). El objetivo es demostrar que una cuantizacion de 3 bits puede preservar capacidades de razonamiento matematico y generacion de JSON estricto si se combina una unica tabla de consulta (LUT) de 16 bytes por capa con destilacion on-policy, en lugar de recurrir a PTQ de 4 bits.

El checkpoint almacena la representacion FP16 plegada ortogonalmente (transformada de Hadamard por bloques de 128x128) de los pesos cuantizados, de modo que puede cargarse directamente en transformers, vLLM o SGLang sin kernels personalizados. Para obtener el ahorro real de VRAM (reduccion lineal de 4,89x-4,93x) y las aceleraciones de decodificacion con CUDA Graphs (1,44x-3,13x) es necesario usar el kernel Triton W3A16 incluido en el repositorio del proyecto.

Es relevante porque el autor publica resultados comparativos frente a FP16, IQ3_XXS de llama.cpp y PTQ de 4 bits, mostrando que el modelo a 3,125 bpw iguala o supera al PTQ de 4 bits en GSM8K y MATH-500, con un 100% de acierto en JSON estricto (200/200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos plegados con transformada Block-Hadamard 128x128 |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 3,125 bpw (K=1, LUT unica de 16 bytes por capa, g=128); checkpoint almacenado como FP16 plegado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1,72 mil millones de parametros. La cuantizacion SHq-OPKL aplica una transformada ortogonal Block-Hadamard de 128x128 (Q) sobre los pesos antes de cuantizar, con un error de divergencia KL documentado de |ΔKL| = 7,15e-6 (teoremas 2-7 en `formal/UniLUT3_Proofs.lean`). El esquema de cuantizacion usa una unica LUT de 16 bytes por capa con grupo g=128, lo que da 3,125 bpw efectivos.

El proceso de entrenamiento combina post-training quantization (PTQ) con destilacion on-policy: se realizan 160 pasos con tasa de aprendizaje 7e-4 sobre datos generados por el propio modelo (on-policy), y se compara con un control iso-paso e iso-LR entrenado con FineWeb. El autor reporta que la destilacion on-policy mejora al control en +6,56 puntos porcentuales de media en matematicas y reduce la tasa de bucles del 7,20% al 4,07%. El proyecto incluye 30 teoremas formalizados en Lean 4 sin `sorry`.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (idiomas no listados en la ficha).
- Razonamiento matematico: GSM8K (72,55%) y MATH-500 (48,00%) en modo `enable_thinking=False` con decodificacion greedy.
- Generacion de JSON estricto: 100% de acierto (200/200) en el conjunto de evaluacion del autor.
- Soporte de etiquetas think del modelo base Qwen3 (modo thinking desactivado en los benchmarks reportados).
- Generacion de codigo: evaluado mediante Code KL frente al profesor FP16.
- Conversacional: etiquetado como `conversational` en los tags del Hub.
- Compatible con text-generation-inference y endpoints de Hugging Face.

## Casos de uso

- Evaluacion reproducible de cuantizacion: cargar el checkpoint en transformers con `torch_dtype=torch.float16` para verificar bit a bit los resultados de GSM8K, MATH-500 y JSON estricto sin necesidad de kernels personalizados.
- Despliegue en GPU de gama media con el kernel Triton W3A16: permite reducir el uso de VRAM lineal en ~4,9x respecto a FP16 y acelerar la decodificacion con CUDA Graphs entre 1,44x y 3,13x, adecuado para servir Qwen3-1.7B en tarjetas consumer.
- Generacion de JSON estructurado en pipelines de datos: el 100% de acierto en JSON estricto lo hace apto para extraccion de campos y salidas parseables en produccion.
- Razonamiento matematico de bajo coste: con 60,28% de media en GSM8K+MATH-500, puede usarse en tutoria automatica o resolucion de problemas paso a paso donde el presupuesto de VRAM es limitado.
- Investigacion en cuantizacion de 3 bits: sirve como referencia para comparar tecnicas PTQ (IQ3_XXS, SHq g=16) frente a destilacion on-policy.
- Prototipado de agentes conversacionales: al ser compatible con transformers y TGI, puede integrarse en flujos con tool calling del modelo base Qwen3.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre Qwen/Qwen3-1.7B, greedy `temp=0`, `enable_thinking=False`:

| Metodo | bpw lineal | C4 KL ↓ | Code KL ↓ | Math KL ↓ | GSM8K ↑ | MATH-500 ↑ | Media Math ↑ | Strict JSON ↑ | Bucles % ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| FP16 Teacher | 16,000 | 0,0000 | 0,0000 | 0,0000 | 78,54% | 59,00% | 68,77% | 100,0% | 2,50% |
| llama.cpp IQ3_XXS (+imatrix) | ~3,06 (3,47) | — | — | — | 56,71% | 32,80% | 44,76% | 100,0% | — |
| SHq g=16 (PTQ 4 bits) | 4,000 | 0,1213 | 0,1872 | 0,1672 | 72,86% | 47,40% | 60,13% | — | — |
| FineWeb Iso-Control (160st, 7e-4) | 3,125 | 0,1240 | 0,2081 | 0,1872 | 67,63% | 39,80% | 53,72% | 75,0% | 7,20% |
| SHq-OPKL-Balanced v2 (este modelo) | 3,125 | 0,1349 | 0,1668 | 0,1080 | 72,55% | 48,00% | 60,28% | 100,0% | 4,07% |

Evaluacion sobre 1.319 ejemplos de GSM8K, 500 de MATH-500 y 200 de Strict JSON, con verificacion de no solapamiento entre test y plantillas (`results/gate1b_1p7b_controls.json`).

## Requisitos de hardware

- VRAM estimada: en FP16 plegado, ~3,5 GB de pesos (tamano del repo 3,5 GB) mas overhead de activaciones y KV cache. Con el kernel W3A16 y almacenamiento real de 3,125 bpw, el autor reporta una reduccion lineal de VRAM de 4,89x-4,93x, lo que situa los pesos en torno a 0,7 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en cualquier GPU consumer con 8 GB o mas en FP16, y en GPUs de 4-6 GB usando el kernel Triton.
- Cabe en GPU consumer: si, incluidas RTX 3060/4060 y superiores en FP16; con el kernel W3A16 tambien en tarjetas de 4 GB.
- Opciones de despliegue: transformers (carga directa), vLLM, SGLang, text-generation-inference; el kernel Triton W3A16 esta en `shq_opkl/triton_kernel.py` del repositorio del proyecto.
- Latencia y throughput: el autor reporta aceleraciones de decodificacion con CUDA Graphs de 1,44x-3,13x frente a FP16 dequantizado, con `max_abs_diff <= 0,0078`. No se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SHq-OPKL-Balanced v2 (3,125 bpw) | 1,72B | no disponible | 72,55% | 48,00% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (FP16) | 1,72B | no disponible | 78,54% | 59,00% | Apache 2.0 | Hugging Face |
| SHq g=16 (PTQ 4 bits) | 1,72B | no disponible | 72,86% | 47,40% | no disponible | proyecto SHq-OPKL |
| llama.cpp IQ3_XXS (+imatrix) | 1,72B | no disponible | 56,71% | 32,80% | Apache 2.0 (base) | llama.cpp |

## Limitaciones y advertencias

- El checkpoint almacena pesos FP16 plegados, no pesos de 3 bits reales: sin el kernel Triton W3A16 no se obtiene el ahorro de VRAM ni la aceleracion anunciados.
- Perdida de precision frente al profesor FP16: -6,0 pp en GSM8K, -11,0 pp en MATH-500 y -8,5 pp en media matematica.
- Tasa de bucles del 4,07% en generacion greedy, superior al 2,50% del profesor FP16.
- Los benchmarks se han realizado con `enable_thinking=False`; el rendimiento en modo thinking no esta documentado.
- Idiomas soportados no disponibles en la informacion proporcionada; el modelo base Qwen3 es multilingue, pero no se han validado capacidades fuera del ingles en esta cuantizacion.
- Longitud de contexto no disponible en la ficha; debe consultarse la del modelo base Qwen3-1.7B.
- Riesgo de alucinacion inherente a modelos de 1,7B, agravado por la cuantizacion agresiva a 3,125 bpw.
- El proyecto esta en version v0.2.0 y el checkpoint tiene 0 descargas y 0 likes en el Hub, sin validacion independiente de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de la licencia del modelo base Qwen3-1.7B.

## Enlaces

- Hugging Face: https://huggingface.co/nagisanzeninz/Qwen3-1.7B-SHq-OPKL-Balanced-v2-3.125bpw
- Repositorio del proyecto (codigo, kernel Triton y pruebas Lean 4): https://github.com/nagisanzenin/shq-opkl
- Blog tecnico (post-mortem de ingenieria): https://nagisanzenin.github.io/shq-opkl/
- DOI Zenodo: https://doi.org/10.5281/zenodo.25540637
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
