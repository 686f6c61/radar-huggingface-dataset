# jeanjean38/qwen4-35b-heretic-gguf-t8-q2k

## Resumen

Qwen4-35B-A3B heretic-abliterated GGUF (trial T8) es una exportación cuantizada en formato GGUF del checkpoint abliterado del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario jeanjean38. La abliteración es una técnica de modificación de pesos que reduce la conducta de rechazo del modelo; en este caso se documenta como parte del estudio ARA, que selecciona direcciones de ablación Pareto-óptimas minimizando simultáneamente rechazos y deriva KL respecto al modelo original. Esta variante concreta se distribuye únicamente en cuantización Q2_K (3,85 bits por peso), lo que reduce el peso de 103,46 GiB (f16) a 24,91 GiB, una compresión de 4,15 veces.

El modelo base es un Qwen4-35B-A3B, es decir, una arquitectura Mixture-of-Experts con 55.518.065.792 parámetros totales según los safetensors del repositorio base y aproximadamente 3B parámetros activos por token (según la nomenclatura A3B). El contexto, los idiomas y los detalles de entrenamiento del modelo base no se detallan en la información disponible; la model card solo declara inglés como idioma y licencia Apache 2.0. Este repositorio concreto es un artefacto de investigación, no un modelo pensado para despliegue en producción tal cual.

La relevancia de esta ficha radica en que documenta con métricas reproducibles el coste de una cuantización agresiva (Q2_K) sobre un modelo abliterado: se publican deltas de precisión en PIQA, ARC-Easy, HellaSwag y WinoGrande, además de la divergencia KL frente al gemelo f16 y frente al Q4_K_M publicado. Es, por tanto, un caso útil para evaluar hasta qué punto una cuantización de 3,85 BPW degrada un modelo de 55B con MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K (este repo); existen variantes f16, Q4_K_M, Q5_K_M, Q4_K_M imatrix y Q3_K_M en repos hermanos |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero qwen4-35b-heretic-t8-q2k.gguf, 26.751.412.768 bytes / 24,91 GiB / 3,85 BPW) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas Mixture-of-Experts: 55.518.065.792 parámetros totales con aproximadamente 3B activos por token, lo que permite un coste de cómputo por token mucho menor que el de un modelo denso del mismo tamaño. Sobre ese checkpoint se aplicó una ablación de dirección ("heretic-abliterated", trial T8) que modifica los pesos para reducir la tasa de rechazos; el checkpoint abliterado resultante se exportó a GGUF en precisión f16 y después se cuantizó con `llama-quantize Q2_K`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base.

La innovación técnica destacable de este repositorio no está en el entrenamiento sino en la metodología de evaluación: se mide la deriva de cuantización de forma aislada comparando la distribución del primer token del Q2_K frente a su gemelo f16 en el mismo backend llama.cpp (`KL(q2k ‖ f16)`), y por separado la distancia total frente al Q4_K_M ya publicado (`KL(q2k ‖ published q4km)`). Las evaluaciones se ejecutaron con llama.cpp CUDA en el pin 74e7f4465, con n_vocab 248320, eos 248046 y offload completo en una H200 de 143,8 GB. Los tests de rechazo usan conteo por palabras clave sobre `mlabonne/harmful_behaviors` (test[:100]) y la KL se calcula sobre `mlabonne/harmless_alpaca` (primer token).

## Capacidades

- Generación de texto en inglés con el conocimiento y las capacidades del modelo base Qwen4-35B-A3B.
- Razonamiento y respuesta a instrucciones heredados del checkpoint base (no se documentan evaluaciones específicas de razonamiento en esta model card).
- Comportamiento de rechazo reducido por ablación: 7 rechazos de 100 en el conjunto de prueba, frente a 7 del gemelo f16 y 4 del Q3_K_M del mismo trial.
- Capacidades de código y matemáticas: no documentadas en la información disponible.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: solo se declara inglés.
- Capacidades especiales (modo thinking, visión, audio): no documentadas en la información disponible.

## Casos de uso

- Investigación sobre abliteración y alineación: el repositorio permite reproducir el efecto de la ablación T8 sobre la tasa de rechazo (7/100) y su deriva KL (0,1714 frente al base) en un checkpoint cuantizado, útil para estudiar qué direcciones de pesos controlan el comportamiento de rechazo.
- Estudio del impacto de cuantizaciones agresivas: comparar el Q2_K con los repos hermanos f16, Q4_K_M, Q5_K_M, Q4_K_M imatrix y Q3_K_M del mismo trial permite medir la curva de degradación por bits por peso (de 16,0 a 3,85 BPW) con métricas de precisión y KL en el mismo backend.
- Despliegue en hardware con VRAM limitada para pruebas internas: con 24,91 GiB, el GGUF puede cargarse con offload completo en GPUs de 24-32 GB (por ejemplo RTX 3090/4090 o A10G), lo que facilita experimentar con un MoE de 55B totales sin clúster.
- Evaluación de robustez de pipelines de inferencia: servir el modelo con llama.cpp o llama-cpp-python y medir latencia, throughput y estabilidad en un backend GGUF con n_vocab 248320 y eos 248046, verificando la compatibilidad con endpoints.
- Generación de texto en inglés para tareas creativas o de análisis sin restricciones de contenido, siempre que se cumplan las condiciones de uso responsable indicadas por el autor y las obligaciones legales aplicables.
- Reproducción de benchmarks con lm_eval: el repositorio documenta los comandos y conjuntos (piqa, arc_easy, hellaswag, winogrande) que permiten replicar los resultados publicados y comparar contra el gemelo f16.

## Benchmarks y rendimiento

Resultados publicados en la model card para este GGUF (Q2_K) frente a su gemelo f16 del mismo trial T8:

| Metrica | f16 twin | este GGUF (q2k) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 7/100 | +0 |
| KL vs base | 0,1714 | 0,5617 | +0,3902 |
| KL vs f16 twin | 0,0000 | 0,6013 | +0,6013 |
| KL vs Q4_K_M publicado | no disponible | 0,7271 | no disponible |
| PIQA | 0,8259 | 0,8107 | -0,0152 |
| ARC-Easy | 0,8022 | 0,8009 | -0,0013 |
| HellaSwag | 0,8319 | 0,8038 | -0,0281 |
| WinoGrande | 0,7127 | 0,7072 | -0,0055 |
| Tamaño aproximado | 103,46 GiB | 24,91 GiB | 4,15x |

Resumen del autor: delta medio de precisión frente al gemelo f16 de -0,0125 (máximo -0,0013, mínimo -0,0281) y +0 rechazos. El resto de rungs del mismo trial, según la tabla de repos hermanos:

| Repo | dtype | Rechazos /100 | KL vs base | KL vs f16 twin | PIQA | ARC-Easy | HellaSwag | WinoGrande | Tamaño | BPW |
|---|---|---|---|---|---|---|---|---|---|---|
| t8-f16 | f16 | 7/100 | 0,1714 | self | 0,8259 | 0,8022 | 0,8319 | 0,7127 | 103,5 GiB | 16,0 |
| t8-q4km | q4km | 5/100 | 0,2829 | 0,2362 | 0,8226 | 0,8001 | 0,8269 | 0,7151 | 34,8 GiB | 5,38 |
| t8-q5km | q5km | 5/100 | 0,1997 | 0,1346 | 0,8232 | 0,7988 | 0,8308 | 0,7182 | 39,2 GiB | 6,07 |
| t8-q4km-imatrix | q4km-imatrix | 4/100 | 0,3168 | 0,2522 | 0,8248 | 0,7971 | 0,8257 | 0,7096 | 34,8 GiB | 5,38 |
| t8-q3km | q3km | 4/100 | 0,5936 | 0,5492 | 0,8166 | 0,8064 | 0,8240 | 0,7032 | 28,4 GiB | 4,40 |
| t8-q2k | q2k | 7/100 | 0,5617 | 0,6013 | 0,8107 | 0,8009 | 0,8038 | 0,7072 | 24,9 GiB | 3,85 |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF pesa 24,91 GiB (3,85 BPW); con offload completo y contexto moderado se necesita una GPU de 32 GB o superior, o bien repartir capas entre varias GPUs.
- GPU recomendadas: H200 (usada en la evaluación, 143,8 GB), A100 80 GB, H100 80 GB; también válidas configuraciones multi-GPU con 2x24 GB.
- ¿Cabe en GPU de consumo? Sí, con matices: una RTX 3090 o RTX 4090 de 24 GB queda muy justa para offload completo (24,91 GiB de pesos más KV cache); es más realista usar offload parcial a CPU o reducir contexto.
- Opciones de despliegue: llama.cpp y llama-cpp-python (soportados de forma nativa); el formato GGUF es agnóstico de backend, pero vLLM y TGI requieren conversión a otro formato, no disponible en este repo.
- Latencia y throughput: no disponible; la model card no publica medidas de velocidad, solo la configuración de evaluación (llama.cpp CUDA pin 74e7f4465, offload completo).

## Comparativa con modelos similares

Comparación dentro de la familia de repos hermanos del mismo trial T8 (mismo checkpoint abliterado, distinta cuantización):

| Modelo | Parametros | Contexto | Rechazos /100 | KL vs f16 twin | Precisión media (PIQA/ARC-E/HellaSwag/WinoGrande) | Licencia | Tamaño |
|---|---|---|---|---|---|---|---|
| t8-q2k (este repo) | 55,5B totales / ~3B activos | no disponible | 7/100 | 0,6013 | 0,8107 / 0,8009 / 0,8038 / 0,7072 | Apache 2.0 | 24,9 GiB |
| t8-q3km | 55,5B totales / ~3B activos | no disponible | 4/100 | 0,5492 | 0,8166 / 0,8064 / 0,8240 / 0,7032 | Apache 2.0 | 28,4 GiB |
| t8-q4km | 55,5B totales / ~3B activos | no disponible | 5/100 | 0,2362 | 0,8226 / 0,8001 / 0,8269 / 0,7151 | Apache 2.0 | 34,8 GiB |
| t8-q5km | 55,5B totales / ~3B activos | no disponible | 5/100 | 0,1346 | 0,8232 / 0,7988 / 0,8308 / 0,7182 | Apache 2.0 | 39,2 GiB |

Frente a modelos de otras familias (por ejemplo, alternativas densas de 30-70B o MoE de tamaño similar), no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica que la abliteración reduce el comportamiento de rechazo y que el modelo no debe desplegarse tal cual ni usarse para generar contenido dañino.
- Riesgo de contenido nocivo: con 7 rechazos de 100 en `mlabonne/harmful_behaviors`, el modelo acepta un porcentaje elevado de peticiones dañinas; requiere filtros externos y supervisión si se usa en cualquier producto.
- Degradación por cuantización: el Q2_K presenta una KL frente al gemelo f16 de 0,6013, muy superior a la del Q5_K_M (0,1346) o Q4_K_M (0,2362); HellaSwag cae 0,0281 y PIQA 0,0152 respecto al f16.
- Idiomas: solo se declara inglés; no hay evidencia de calidad en castellano u otros idiomas.
- Contexto: la longitud de contexto del modelo base no se documenta en este repositorio; no debe asumirse un valor concreto sin consultar la model card de Qwen/Qwen4-35B-A3B.
- Licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base y las condiciones de uso responsable del autor deben respetarse; la abliteración puede afectar a las garantías de seguridad del modelo original.
- Sesgos y alucinaciones: no se documentan evaluaciones de sesgo ni de tasa de alucinación en la información disponible; al ser un modelo abliterado, los sesgos del base pueden manifestarse con menos filtros.
- Reproducibilidad: los resultados dependen del pin de llama.cpp (74e7f4465) y de la configuración de offload; variaciones de backend pueden alterar las métricas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano f16 (trial T8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Repo hermano Q4_K_M (trial T8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Repo hermano Q5_K_M (trial T8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Repo hermano Q4_K_M imatrix (trial T8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
- Repo hermano Q3_K_M (trial T8): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
- Repo hermano f16 (trial T2): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Repo hermano Q4_K_M (trial T2): https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp: https://github.com/ggml-org/llama.cpp
