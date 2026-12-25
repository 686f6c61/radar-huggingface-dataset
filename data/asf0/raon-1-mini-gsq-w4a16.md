# asf0/Raon-1-mini-GSQ-W4A16

## Resumen

Raon-1-mini-GSQ-W4A16 es una cuantizacion mixta de precision del modelo KRAFTON/Raon-1-mini, publicada por el usuario asf0 en Hugging Face. Se trata de un derivado cuantizado en formato `compressed-tensors` (`pack-quantized`) compatible con vLLM estandar, que reduce el checkpoint nativo MXFP8 de 33 GB a 18 GB (17,02 GiB de pesos empaquetados), permitiendo su despliegue en una unica GPU de 24 GB.

El modelo base es un transformer MoE hibrido con 25 capas: 18 capas de Recurrent Delta Attention (RDA) y 7 capas de atencion completa, 128 expertos enrutados mas un experto compartido, y conexiones residuales mHC de 4 flujos. La cuantizacion aplica W4A16 con grupo 32 en la mayoria de proyecciones densas y expertos, promoviendo un 15% del presupuesto extra a W8A16 con grupo 128 en las 36 proyecciones mas sensibles, y mantiene en FP32 los parametros de estado y steering (A_log, dt_bias, raon_mhc, e_score_correction_bias, reasoning_effort_steering) de forma bit-exacta.

Su relevancia radica en que ofrece una alternativa practica para servir el modelo base en hardware consumer de gama alta sin requerir kernels personalizados, con una degradacion medida de 0,0504 BOS-KLD a 1k y 93,16% de acuerdo top-1 frente al checkpoint MXFP8 nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 25 capas (18 RDA + 7 atencion completa), 128 expertos enrutados + 1 compartido, residual mHC de 4 flujos |
| Parametros totales | no disponible (el recuento no esta verificado en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de despliegue con `--max-model-len`) |
| Tipos de cuantizacion | W4A16 grupo 32 (uint4b8) y W8A16 grupo 128 (uint8b128), simetrica, formato `compressed-tensors` pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini emplea una arquitectura hibrida que combina 18 capas de Recurrent Delta Attention (RDA) con 7 capas de atencion completa, sobre un esquema MoE con 128 expertos enrutados y un experto compartido. Las conexiones residuales utilizan el esquema mHC de 4 flujos. El checkpoint nativo se distribuye en MXFP8 con un tamano de 33 GB.

La cuantizacion de asf0 se desarrolla en tres etapas. La primera aplica Gradient-Steered Quantization (GSQ) con 150 pasos sobre 64 secuencias de 1.024 tokens de dominios diversos (WikiText-103, codigo Python, GSM8K, Wikipedia en frances y espanol) para las proyecciones densas, y Act-Order GPTQ con Hessianos de contraccion Empirical Bayes sobre 256 secuencias para los 24 x 128 expertos enrutados. La segunda etapa promueve el 15% superior del presupuesto extra a W8A16-g128 en 36 proyecciones densas, respetando fronteras de modulos fusionados. La tercera etapa realiza un ajuste KL-QAD de 160 pasos sobre 63,77 millones de escalas densas, pesos RMSNorm y escalas factorizadas de expertos, contra logprobs top-64 del profesor MXFP8, reduciendo el `val_kl` retenido de 0,06499 a 0,03250. Las escalas se pliegan en tensores BF16 `weight_scale` en la exportacion, sin bytes adicionales.

## Capacidades

- Generacion de texto conversacional en el pipeline `text-generation`.
- Razonamiento con modo de esfuerzo configurable mediante el parametro `reasoning_effort_steering` (preservado en FP32).
- Soporte de contexto largo de hasta 262.144 tokens segun la configuracion de despliegue proporcionada.
- Compatibilidad con vLLM estandar mediante `--trust-remote-code` y el formato `compressed-tensors`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU consumer de 24 GB: el checkpoint empaquetado ocupa 17,02 GiB, lo que permite servir el modelo completo en una unica RTX 4090 o similar, algo inviable con el checkpoint MXFP8 nativo de 33 GB.
- Servicio de chat conversacional con contexto largo: la ventana de 262.144 tokens y la configuracion de generacion recomendada (temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.5) lo hacen adecuado para asistentes con historial extenso.
- Inferencia en produccion con vLLM: al usar `compressed-tensors` pack-quantized sin kernels personalizados, se integra en despliegues vLLM existentes sin cambios en el stack de inferencia.
- Razonamiento con esfuerzo ajustable: el parametro `reasoning_effort_steering` permite modular el coste computacional segun la tarea, util en pipelines donde se alternan consultas simples y complejas.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo sirve como referencia reproducible de GSQ + Act-Order GPTQ + KL-QAD sobre un MoE hibrido, con metricas KLD y acuerdo top-1 publicadas.
- Investigacion sobre arquitecturas hibridas RDA + atencion completa: al preservar bit-exactos los parametros de estado (A_log, dt_bias) y las conexiones mHC, permite estudiar el comportamiento de la atencion recurrente bajo cuantizacion.

## Benchmarks y rendimiento

Evaluacion en PyTorch exacto (solver RDA chunked WY) frente al checkpoint MXFP8 nativo de KRAFTON/Raon-1-mini sobre WikiText-2 retenido:

| Ventana de evaluacion | Disco | Pesos empaquetados | BOS-KLD vs. MXFP8 nativo | p95 KLD | Acuerdo top-1 | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| WikiText-2 retenido (`pos 512..1023`) | 18 GB | 17,02 GiB | 0,0504 | — | 93,16% | — |
| WikiText-2 retenido (`depth=2048`, `tail=512`) | 18 GB | 17,02 GiB | 0,13115 | 0,540 | 85,84% | +0,44% (−0,40% all-tok) |
| Validacion multi-dominio retenida (2048 tok, 16 seqs) | 18 GB | 17,02 GiB | 0,05617 | — | 91,92% | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,02 GiB de pesos empaquetados mas overhead de KV cache y activaciones; cabe en una GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) o superior para el checkpoint completo; A100 y H100 para mayor throughput y contexto largo.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 4090.
- Opciones de despliegue: vLLM estandar con `--trust-remote-code` y soporte de `raon1_mini` en la build de Transformers/vLLM; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asf0/Raon-1-mini-GSQ-W4A16 | no disponible (checkpoint de 18 GB) | 262.144 tokens | 0,0504 BOS-KLD @ 1k, 93,16% top-1 vs. MXFP8 nativo | Apache 2.0 | Hugging Face |
| KRAFTON/Raon-1-mini (MXFP8 nativo) | no disponible (checkpoint de 33 GB) | no disponible | Referencia de la cuantizacion | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos cuantizados de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion introduce una degradacion medible (0,0504 BOS-KLD a 1k, 0,13115 a 2k) que puede aumentar en contextos largos.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; la calibracion incluyo WikiText-103, codigo Python, GSM8K y Wikipedia en frances y espanol, por lo que el comportamiento fuera de esos dominios no esta verificado.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; permite uso comercial con atribucion.
- Requiere `--trust-remote-code` y una build de vLLM/Transformers con soporte para la arquitectura personalizada `Raon1MiniForCausalLM`.
- El recuento de parametros no esta verificado; no debe inferirse el tamano del modelo a partir del tamano del repo.
- El modelo fue creado el 2026-12-25 y no registra descargas ni likes en el momento de la consulta, por lo que su validacion en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/Raon-1-mini-GSQ-W4A16
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
