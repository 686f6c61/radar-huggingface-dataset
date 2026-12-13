# jeanjean38/qwen4-35b-heretic-gguf-t2-q4km

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t2-q4km` es una exportación GGUF cuantizada en Q4_K_M de un checkpoint «heretic-abliterated» derivado de `Qwen/Qwen4-35B-A3B`. El autor (jeanjean38) lo publica como artefacto de investigación dentro de un estudio denominado ARA, en el que se comparan distintas direcciones de ablación (trial T2 y T8) y varios niveles de cuantización (f16, q5km, q4km, q3km, q2k, q4_0-pleq1_0). La ablación reduce el comportamiento de rechazo del modelo base, y este repositorio concreto alberga únicamente la variante `q4km` del trial T2.

El modelo base es un Qwen4-35B-A3B, es decir, un transformer con arquitectura MoE (mezcla de expertos) de 35B parámetros nominales y 3B activos por token, según la nomenclatura del propio identificador. El checkpoint real empaquetado en safetensors declara 55.518.065.792 parámetros totales, un dato que conviene tener en cuenta porque difiere del «35B» del nombre. El contexto, los idiomas y otras especificaciones del modelo base no se detallan en la información disponible.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de cuantización Q4_K_M con protección de tensores sensibles en bf16 (atención híbrida, SSM, capas PLE, proyecciones de salida) y su impacto medido en drift KL y en benchmarks estándar; por otro, advierte de que se trata de un modelo abliterado, es decir, con los rechazos reducidos artificialmente, y por tanto no apto para despliegue en producción tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según nomenclatura del modelo base Qwen4-35B-A3B; incluye componentes híbridos (atención hc_attn, SSM, capas PLE) según los patrones de tensores protegidos en la cuantización |
| Parametros totales | 55.518.065.792 (dato real de safetensors del modelo base); el identificador comercial indica 35B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (este repo); la familia incluye f16, q5km, q4km, q4km-imatrix, q3km, q2k y q4_0-pleq1_0 |
| Idiomas soportados | en (inglés), según la model card y los tags |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `qwen4-35b-heretic-t2-q4km.gguf`, 34,8 GiB, 5,38 BPW); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos. Los patrones de tensores que el autor protege en bf16 durante la cuantización (`blk.*hc_attn_*`, `hc_ffn_*`, `output_hc_*`, `ssm_*`, `attn_qkv_gate*`, `ple_*`) sugieren una arquitectura híbrida que combina atención con componentes de espacio de estados (SSM) y capas de tipo PLE (probablemente «parallel layer experts» o similar), además de proyecciones de atención y FFN específicas. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Sobre el proceso de ablación: el checkpoint «heretic-abliterated» (trial T2) parte de un anclaje de 3/100 rechazos y un drift KL de 0,0928 respecto al base, según la model card. La exportación a GGUF se hizo en f16 y después se cuantizó con `llama-quantize Q4_K_M`, con un fichero de tipos de tensor que mantiene en bf16 nueve grupos de patrones (atención híbrida, FFN híbrida, salida híbrida, SSM, qkv-gate y PLE); de 882 tensores, solo 1 cayó a Q4. La evaluación se realizó con llama.cpp CUDA (pin `74e7f4465`, `n_vocab` 248320, eos 248046, offload completo sobre H200 de 143,8 GB). El drift KL se mide sobre las distribuciones del primer token en `mlabonne/harmless_alpaca`, comparando la versión q4km con su gemela f16 en el mismo backend, lo que aísla la deriva atribuible solo a la cuantización.

## Capacidades

- Generación de texto en inglés, con pipeline `text-generation`.
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Comportamiento de rechazo reducido por ablación: 8/100 rechazos en `mlabonne/harmful_behaviors` (test[:100]) frente a 4/100 de su gemelo f16.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp / `llama-cpp-python` como backend de inferencia.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: solo se declara inglés.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo sirve para estudiar cómo varía la tasa de rechazo y el drift KL entre trials de ablación (T2 frente a T8) y entre niveles de cuantización, usando los datos ya publicados en la model card como línea base.
- Evaluación de impacto de cuantización: comparar q4km, q5km, q3km y q2k sobre los mismos prompts permite medir la degradación de precisión (PIQA, ARC-Easy, HellaSwag, WinoGrande) y el aumento de drift KL a medida que baja el BPW.
- Despliegue local en hardware de gama alta para pruebas: con 34,8 GiB en Q4_K_M, el modelo cabe en una GPU de 48 GB (A6000, L40S) o en dos de 24 GB, y permite iterar con llama.cpp sin infraestructura de datacenter.
- Generación de texto en pipelines de investigación que requieran un modelo con ventana de contexto amplia (si el base la ofrece; no confirmada aquí) y bajo coste de inferencia por token gracias a los 3B activos del MoE.
- Reproducción de experimentos de cuantización con protección de tensores: el fichero de tipos de tensor y los patrones protegidos en bf16 son un caso de estudio replicable para quien quiera cuantizar modelos híbridos similares.
- Fine-tuning o adaptación posterior sobre GGUF: aunque el formato limita el entrenamiento directo, puede servir como base para destilación o para generar datos sintéticos en inglés en entornos controlados de laboratorio.

## Benchmarks y rendimiento

Resultados publicados en la model card para este GGUF (q4km, trial T2) frente a su gemelo f16, medidos con llama.cpp CUDA sobre H200:

| Metrica | f16 gemelo | este GGUF (q4km) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 4/100 | 8/100 | +4 |
| KL vs base | 0,2782 | 0,3687 | +0,0905 |
| KL vs gemelo f16 | 0,0000 | 0,1946 | +0,1946 |
| PIQA | 0,8156 | 0,8226 | +0,0071 |
| ARC-Easy | 0,7938 | 0,7934 | -0,0004 |
| HellaSwag | 0,8289 | 0,8231 | -0,0058 |
| WinoGrande | 0,6914 | 0,6969 | +0,0055 |
| Tamano aproximado | 103,5 GiB | 34,8 GiB | 2,97x |

Media de delta de precisión frente al gemelo f16: +0,0016. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento o código en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 34,8 GiB de pesos en Q4_K_M, más overhead de contexto y caché KV; con offload completo se necesitan al menos 40-48 GB de VRAM para contextos moderados.
- GPU recomendadas: H200 (usada en la evaluación del autor, 143,8 GB), H100, A100 80 GB; en gama profesional, A6000 48 GB o L40S 48 GB.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con offload parcial) o en una RTX 4090 con offload de capas a CPU, a costa de latencia.
- Opciones de despliegue: llama.cpp (backend de referencia en la model card), `llama-cpp-python`, Ollama (importando el GGUF), y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo reporta el backend y el pin de llama.cpp usados.

## Comparativa con modelos similares

Comparación dentro de la propia familia de variantes publicadas por el mismo autor (todas con licencia apache-2.0 y formato GGUF):

| Variante | dtype | Rechazos /100 | KL vs base | KL vs f16 gemelo | Tamano | BPW |
|---|---|---|---|---|---|---|
| t2-f16 | f16 | 4 | 0,2782 | — | 103,5 GiB | 16,0 |
| t2-q4km (este) | q4km | 8 | 0,3687 | 0,1946 | 34,8 GiB | 5,38 |
| t8-f16 | f16 | 7 | 0,1714 | — | 103,5 GiB | 16,0 |
| t8-q4km | q4km | 5 | 0,2829 | 0,2362 | 34,8 GiB | 5,38 |
| t8-q5km | q5km | 5 | 0,1997 | 0,1346 | 39,2 GiB | 6,07 |
| t8-q3km | q3km | 4 | 0,5936 | 0,5492 | 28,4 GiB | 4,40 |
| t8-q2k | q2k | 7 | 0,5617 | 0,6013 | 24,9 GiB | 3,85 |

Frente a modelos de otras familias del mismo tamaño o tarea: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la reducción de rechazos es deliberada y el propio autor advierte de que es un artefacto de investigación, no apto para despliegue tal cual, y que no debe usarse para generar contenido dañino.
- La cuantización Q4_K_M incrementa los rechazos de 4/100 a 8/100 y eleva el drift KL frente al base de 0,2782 a 0,3687, además de un KL de 0,1946 frente al gemelo f16; es una degradación medible que afecta a la fidelidad respecto al checkpoint original.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, existe, y la cuantización agresiva puede agravarlo.
- Idiomas: solo se declara inglés; no hay soporte multilingüe documentado.
- Longitud de contexto: no disponible; conviene verificarla en el modelo base antes de usarlo en tareas de contexto largo.
- Licencia apache-2.0: permite uso comercial, pero el propio carácter abliterado y la falta de garantías del autor desaconsejan producción sin auditoría adicional.
- El checkpoint base tiene 55.518.065.792 parámetros reales, no 35B; el etiquetado «35B» del nombre puede inducir a error al planificar recursos.
- Sin datos de benchmarks de razonamiento, código o matemáticas; la evaluación publicada se limita a PIQA, ARC-Easy, HellaSwag y WinoGrande.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante f16 del mismo trial: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Variantes del trial T8 (f16, q4km, q5km, q4km-imatrix, q3km, q2k): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16, https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km, https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km, https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix, https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km, https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Variante q4_0-pleq1_0 del trial T9: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de drift KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp (backend de inferencia y cuantización): https://github.com/ggml-org/llama.cpp
