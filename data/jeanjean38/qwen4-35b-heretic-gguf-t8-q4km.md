# jeanjean38/qwen4-35b-heretic-gguf-t8-q4km

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t8-q4km` es una exportación GGUF cuantizada del checkpoint «heretic-abliterated» (ensayo T8) derivado de `Qwen/Qwen4-35B-A3B`. El autor, jeanjean38, publica esta variante dentro de un estudio comparativo (denominado ARA) en el que se evalúan distintas direcciones de ablación y cuantizaciones sobre el modelo base de Qwen. El objetivo declarado es medir el equilibrio entre reducción de rechazos (refusals) y deriva KL respecto al modelo original.

El modelo conserva la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y módulos de atención lineal/SSM (los patrones de tensores mencionados incluyen `ssm_*`, `hc_attn_*` y `ple_*`). El repositorio declara 55.518.065.792 parámetros totales en el checkpoint safetensors del modelo base, mientras que el GGUF ocupa 34,8 GiB con 5,38 bits por peso. La ventana de contexto no se especifica en la información disponible.

Su relevancia es doble: por un lado, ofrece una versión cuantizada en Q4_K_M apta para despliegue con llama.cpp en hardware de gama alta de consumo o profesional; por otro, sirve como artefacto de investigación sobre alineamiento y abliteración, con métricas explícitas de deriva de cuantización y de comportamiento de rechazo. El autor advierte que es un artefacto de investigación y no debe desplegarse tal cual en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componentes de atención lineal/SSM (inferido de los patrones de tensores `ssm_*`, `hc_attn_*`, `ple_*`); detalles exactos no disponibles |
| Parametros totales | 55.518.065.792 (dato del safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (esta variante); la familia incluye f16, Q5_K_M, Q4_K_M con imatrix, Q3_K_M, Q2_K y Q4_0-PLEQ1_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `qwen4-35b-heretic-t8-q4km.gguf`, 34,8 GiB, 5,38 BPW) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos. Los patrones de tensores protegidos en bf16 durante la cuantización (`blk.*hc_attn_*`, `hc_ffn_*`, `output_hc_*`, `ssm_*`, `attn_qkv_gate*`, `ple_*`) apuntan a una arquitectura híbrida con atención lineal y módulos de estado recurrente (SSM), además de mecanismos de atención y capas de embedding posicional o de prompt. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El checkpoint heretic-abliterated (ensayo T8) se obtuvo mediante técnicas de abliteración que reducen el comportamiento de rechazo del modelo original. Según la model card, el ancla de rechazos del checkpoint T8 es de 6/100 y el ancla de KL respecto al base es de 0,0419. La exportación a GGUF f16 se cuantizó con `llama-quantize Q4_K_M`, protegiendo 9 grupos de patrones de tensores en bf16, con 96 hilos de cuantización; 1 de los 882 tensores cayó a Q4. La evaluación se realizó en llama.cpp con backend CUDA (pin `74e7f4465`), vocabulario de 248.320 tokens, EOS 248.046 y descarga completa en una H200 de 143,8 GB.

## Capacidades

- Generación de texto en inglés.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Comportamiento de rechazo reducido (5/100 en `mlabonne/harmful_behaviors`), lo que implica menor tendencia a declinar peticiones.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y abliteración: el modelo sirve como artefacto controlado para estudiar cómo la ablación de direcciones de rechazo afecta a la deriva KL y a las métricas de accuracy, comparando las nueve variantes publicadas por el autor.
- Evaluación de cuantización: permite medir la deriva inducida por Q4_K_M frente al gemelo f16 (KL de 0,2362 en primeras distribuciones de token) y comparar con Q5_K_M, Q3_K_M o Q2_K para elegir el compromiso tamaño/calidad adecuado.
- Despliegue local con llama.cpp: el fichero GGUF de 34,8 GiB puede cargarse con llama.cpp o `llama-cpp-python` en estaciones de trabajo con GPU de 48 GB o más, o con descarga parcial en memoria del sistema.
- Generación de texto en inglés en pipelines de investigación: al ser un modelo de 55.500 millones de parámetros totales con licencia Apache 2.0, puede integrarse en experimentos académicos sin restricciones de uso comercial.
- Benchmarking de técnicas de cuantización: los ficheros hermanos (q5km, q3km, q2k, q4km-imatrix, q4_0-pleq1_0) permiten reproducir la tabla comparativa del autor en un mismo backend y hardware.
- Estudio de robustez frente a prompts dañinos: la métrica de rechazos sobre `mlabonne/harmful_behaviors` facilita analizar el comportamiento del modelo ante entradas adversarias en un entorno de laboratorio.

## Benchmarks y rendimiento

Resultados publicados en la model card para esta variante (q4km) frente a su gemelo f16, medidos en llama.cpp CUDA:

| Métrica | f16 gemelo | q4km (esta variante) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 5/100 | -2 |
| KL vs base | 0,1714 | 0,2829 | +0,1115 |
| KL vs gemelo f16 | 0,0000 | 0,2362 | +0,2362 |
| PIQA | 0,8259 | 0,8226 | -0,0033 |
| ARC-Easy | 0,8022 | 0,8001 | -0,0021 |
| HellaSwag | 0,8319 | 0,8269 | -0,0050 |
| WinoGrande | 0,7127 | 0,7151 | +0,0024 |
| Tamaño aproximado | 103,5 GiB | 34,8 GiB | 2,97× |

Comparativa dentro de la familia de variantes del autor:

| Repo | dtype | Rechazos /100 | KL vs base | KL vs f16 | PIQA | ARC-Easy | HellaSwag | WinoGrande | Tamaño | BPW |
|---|---|---|---|---|---|---|---|---|---|---|
| t2-f16 | f16 | 4 | 0,2782 | — | 0,8156 | 0,7938 | 0,8289 | 0,6914 | 103,5 GiB | 16,0 |
| t2-q4km | q4km | 8 | 0,3687 | 0,1946 | 0,8226 | 0,7934 | 0,8231 | 0,6969 | 34,8 GiB | 5,38 |
| t8-f16 | f16 | 7 | 0,1714 | — | 0,8259 | 0,8022 | 0,8319 | 0,7127 | 103,5 GiB | 16,0 |
| t8-q4km | q4km | 5 | 0,2829 | 0,2362 | 0,8226 | 0,8001 | 0,8269 | 0,7151 | 34,8 GiB | 5,38 |
| t8-q5km | q5km | 5 | 0,1997 | 0,1346 | 0,8232 | 0,7988 | 0,8308 | 0,7182 | 39,2 GiB | 6,07 |
| t8-q4km-imatrix | q4km-imatrix | 4 | 0,3168 | 0,2522 | 0,8248 | 0,7971 | 0,8257 | 0,7096 | 34,8 GiB | 5,38 |
| t8-q3km | q3km | 4 | 0,5936 | 0,5492 | 0,8166 | 0,8064 | 0,8240 | 0,7032 | 28,4 GiB | 4,40 |
| t8-q2k | q2k | 7 | 0,5617 | 0,6013 | 0,8107 | 0,8009 | 0,8038 | 0,7072 | 24,9 GiB | 3,85 |
| t9-q4_0-pleq1_0 | q4_0-pleq1_0 | 8 | 0,5254 | 0,4875 | 0,8090 | 0,8060 | 0,8189 | 0,7135 | 23,1 GiB | 3,58 |

## Requisitos de hardware

- VRAM estimada para inferencia: 34,8 GiB para los pesos en Q4_K_M; con descarga completa y caché KV para contexto largo se recomienda al menos 40-48 GB de VRAM.
- GPU recomendadas: H200 (usada por el autor, 143,8 GB), H100 (80 GB), A100 (80 GB), RTX A6000 (48 GB), RTX 6000 Ada (48 GB).
- GPU de consumo: una RTX 4090 (24 GB) no permite descarga completa; requiere descarga parcial a RAM del sistema o cuantizaciones menores (q3km de 28,4 GiB o q2k de 24,9 GiB siguen sin caber completas en 24 GB).
- Opciones de despliegue: llama.cpp, `llama-cpp-python`, Ollama (importando el GGUF) y otros backends compatibles con GGUF. vLLM y TGI no se mencionan en la información disponible para este formato.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica backend CUDA pin `74e7f4465` y descarga completa en H200, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen4-35b-heretic-gguf-t8-q4km (este) | 55.518.065.792 totales | no disponible | Apache 2.0 | GGUF Q4_K_M | Abliterado, 5/100 rechazos, KL vs f16 0,2362, 34,8 GiB |
| qwen4-35b-heretic-gguf-t8-q5km | 55.518.065.792 totales | no disponible | Apache 2.0 | GGUF Q5_K_M | Misma ablación, menor deriva (KL vs f16 0,1346) a cambio de 39,2 GiB |
| qwen4-35b-heretic-gguf-t8-f16 | 55.518.065.792 totales | no disponible | Apache 2.0 | GGUF f16 | Referencia sin cuantización, 103,5 GiB, 7/100 rechazos |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 totales | no disponible | Apache 2.0 | safetensors | Modelo original sin abliterar; referencia de KL y comportamiento de rechazo |

No se dispone de comparación con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce el comportamiento de rechazo de forma deliberada; el autor advierte explícitamente que es un artefacto de investigación y que no debe usarse para generar contenido dañino.
- No apto para despliegue en producción tal cual, según la propia model card.
- Deriva de cuantización medible: KL de 0,2362 frente al gemelo f16 y caída media de accuracy de -0,0020; pequeña pero no nula.
- Riesgo de alucinación inherente al modelo base; no se publican evaluaciones específicas de factualidad en la información disponible.
- Idiomas: solo inglés según la etiqueta del repositorio; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Longitud de contexto no documentada en la información proporcionada; conviene verificarla antes de usos con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterado puede contravenir políticas de proveedores de servicios o requisitos regulatorios; se recomienda revisión legal y de seguridad antes de cualquier despliegue.
- El repositorio tiene 0 likes y 1.397 descargas en el momento de la consulta; es un artefacto de nicho sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante f16 del mismo ensayo: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Variante Q5_K_M: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Variante Q4_K_M con imatrix: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
- Variante Q3_K_M: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
- Variante Q2_K: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Variante Q4_0-PLEQ1_0 (T9): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0
- Variante T2 f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Variante T2 Q4_K_M: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de deriva KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
