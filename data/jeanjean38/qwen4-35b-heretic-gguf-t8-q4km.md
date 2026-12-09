# jeanjean38/qwen4-35b-heretic-gguf-t8-q4km

## Resumen

Este repositorio contiene una exportación en formato GGUF del checkpoint «heretic-abliterated» de Qwen4-35B-A3B, correspondiente al ensayo T8 del estudio ARA (Ablation Refusal Analysis). El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen, con 55.518.065.792 parámetros totales según los safetensors del repositorio original y una ventana de contexto que no se detalla en la información disponible. La variante aquí publicada ha sido sometida a un proceso de abliteration que reduce el comportamiento de rechazo (refusals) y posteriormente cuantizada a Q4_K_M con llama.cpp.

El interés de esta ficha radica en que documenta un artefacto de investigación con métricas de deriva de cuantización medidas de forma rigurosa: el autor compara la versión Q4_K_M contra su gemela en f16 en el mismo backend llama.cpp, aislando así el efecto puro de la cuantización sobre la distribución del primer token (KL de 0,2362) y sobre los rechazos (5/100 frente a 7/100 de la versión f16). Los benchmarks estándar (PIQA, ARC-Easy, HellaSwag, WinoGrande) muestran una degradación media de apenas −0,0020 puntos de accuracy respecto al f16.

Se trata, por tanto, de un artefacto de investigación y no de un modelo para despliegue en producción tal cual: la propia model card lo advierte explícitamente. Su valor es doble: por un lado, permite estudiar el efecto de la abliteration y de la cuantización Q4_K_M sobre un MoE de gran tamaño; por otro, ofrece una alternativa de 34,8 GiB (5,38 BPW) frente a los 103,5 GiB del f16, lo que la hace viable en hardware mucho más modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), derivada de Qwen4-35B-A3B; incluye tensores `ssm_*` y `ple_*` según el mapa de cuantización |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,38 BPW); existe una gemela f16 (16,0 BPW) en repositorio hermano |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos. El mapa de cuantización empleado por el autor protege en bf16 nueve grupos de patrones de tensores (`blk.*hc_attn_*`, `hc_ffn_*`, `output_hc_*`, `ssm_*`, `attn_qkv_gate*`, `ple_*`), lo que sugiere la presencia de componentes de atención híbrida y posiblemente capas de estado (SSM) junto con los expertos. De los 882 tensores, solo 1 cayó a Q4 por defecto, lo que indica una cuantización muy controlada.

El proceso de entrenamiento del modelo base no se detalla en la información disponible. Lo que sí se documenta es el pipeline de modificación: el checkpoint original fue sometido a un proceso de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) dentro del estudio ARA, dando lugar a tres direcciones de ablación Pareto-óptimas; la T8 es una de ellas, con un anclaje de 6/100 rechazos y un KL de 0,0419 frente al base. Posteriormente se exportó a GGUF f16 y se cuantizó con `llama-quantize Q4_K_M` usando 96 hilos, con el mencionado archivo de tipos de tensor que protege los grupos sensibles en bf16.

## Capacidades

- Generación de texto en inglés con el comportamiento del modelo base Qwen4-35B-A3B.
- Razonamiento y respuesta a instrucciones, sujeto al efecto de la abliteration (menor tendencia a rechazar peticiones).
- Capacidades de código y matemáticas heredadas del modelo base (no verificadas en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Multilingüismo: limitado a inglés según la etiqueta `language: en`.
- Modo thinking: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre abliteration y seguridad: el artefacto permite reproducir y extender el estudio ARA comparando las direcciones T2 y T8, y midiendo el efecto de la abliteration sobre rechazos y deriva KL en un MoE de 55,5B parámetros.
- Estudio de cuantización Q4_K_M en MoE grandes: la comparación directa contra la gemela f16 en el mismo backend (KL de 0,2362, delta medio de accuracy de −0,0020) sirve como referencia para decidir si Q4_K_M es aceptable en un despliegue concreto.
- Despliegue en hardware de gama alta para pruebas internas: con 34,8 GiB de pesos, cabe en una GPU de 48 GB o en dos de 24 GB, lo que permite evaluar el modelo sin recurrir a los 103,5 GiB del f16.
- Generación de texto en inglés para tareas de investigación lingüística: permite analizar cómo la abliteration afecta al estilo y a la distribución de respuestas en prompts neutros (`mlabonne/harmless_alpaca`).
- Benchmarking comparativo de pipelines de cuantización: el repositorio documenta el pin de llama.cpp (`74e7f4465`), el vocabulario (248320) y el token EOS (248046), lo que facilita reproducir las mediciones con otras herramientas.
- Evaluación de riesgos de modelos abliterated: útil para estudiar hasta qué punto la reducción de rechazos (de 7/100 a 5/100 en esta cuantización) se traduce en respuestas dañinas con prompts adversarios, siempre en un entorno controlado y con las salvaguardas adecuadas.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con llama.cpp CUDA (pin `74e7f4465`, H200 de 143,8 GB, offload completo):

| Metrica | f16 gemela (T8) | Este GGUF (Q4_K_M) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 5/100 | −2 |
| KL vs base | 0,1714 | 0,2829 | +0,1115 |
| KL vs gemela f16 | 0,0000 | 0,2362 | +0,2362 |
| PIQA | 0,8259 | 0,8226 | −0,0033 |
| ARC-Easy | 0,8022 | 0,8001 | −0,0021 |
| HellaSwag | 0,8319 | 0,8269 | −0,0050 |
| WinoGrande | 0,7127 | 0,7151 | +0,0024 |
| Tamano aproximado | 103,5 GiB | 34,8 GiB | 2,97× menor |
| BPW | 16,0 | 5,38 | — |

Comparación entre las cuatro variantes publicadas por el mismo autor:

| Repo | dtype | Rechazos /100 | KL vs base | KL vs f16 gemela | PIQA | ARC-Easy | HellaSwag | WinoGrande | Tamano | BPW |
|---|---|---|---|---|---|---|---|---|---|---|
| t2-f16 | f16 | 4/100 | 0,2782 | — | 0,8156 | 0,7938 | 0,8289 | 0,6914 | 103,5 GiB | 16,0 |
| t2-q4km | q4km | 8/100 | 0,3687 | 0,1946 | 0,8226 | 0,7934 | 0,8231 | 0,6969 | 34,8 GiB | 5,38 |
| t8-f16 | f16 | 7/100 | 0,1714 | — | 0,8259 | 0,8022 | 0,8319 | 0,7127 | 103,5 GiB | 16,0 |
| t8-q4km (este) | q4km | 5/100 | 0,2829 | 0,2362 | 0,8226 | 0,8001 | 0,8269 | 0,7151 | 34,8 GiB | 5,38 |

## Requisitos de hardware

- VRAM estimada para inferencia: 34,8 GiB solo para los pesos en Q4_K_M; con overhead de contexto y caché KV, prever al menos 40-44 GiB para offload completo.
- GPU recomendadas: H200 (143,8 GB, usada por el autor), A100 80 GB, H100 80 GB; también válido en dos RTX 4090 de 24 GB o una RTX 6000 Ada de 48 GB con offload completo.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU (2× RTX 4090) o en una sola GPU de 48 GB; no cabe en una única RTX 4090 de 24 GB sin offload parcial a CPU.
- Opciones de despliegue: llama.cpp (backend de referencia), `llama-cpp-python`, y cualquier runtime compatible con GGUF; vLLM y TGI requerirían conversión previa a safetensors, no documentada en este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo documenta el pin de llama.cpp y el hardware empleado para las evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este GGUF (T8 Q4_K_M) | 55,5B totales (activos no disponibles) | no disponible | apache-2.0 | GGUF | Abliterated, Q4_K_M, 34,8 GiB |
| Qwen4-35B-A3B (base) | 55,5B totales | no disponible | apache-2.0 | safetensors | Modelo original sin abliteration |
| T8 f16 (gemela) | 55,5B totales | no disponible | apache-2.0 | GGUF f16 | Misma abliteration, sin cuantizar, 103,5 GiB |
| T2 Q4_K_M | 55,5B totales | no disponible | apache-2.0 | GGUF | Otra dirección de ablación, más rechazos (8/100) |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada; las métricas de la tabla anterior corresponden únicamente a las cuatro variantes publicadas por el mismo autor.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el artefacto es de investigación y no debe desplegarse tal cual en producción.
- La abliteration reduce el comportamiento de rechazo, lo que aumenta el riesgo de generar contenido dañino si se usa sin salvaguardas externas.
- La cuantización Q4_K_M introduce una deriva KL de 0,2362 respecto a la gemela f16 y eleva el KL frente al base de 0,1714 a 0,2829; la accuracy media cae −0,0020 puntos.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües en esta variante.
- La longitud de contexto no se documenta en la información disponible, lo que impide planificar despliegues con prompts largos.
- El número de parámetros activos del MoE no se confirma; el nombre del modelo base sugiere ~3B, pero no se verifica en la documentación.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el comportamiento general del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la naturaleza abliterated del checkpoint hace recomendable una revisión legal y de seguridad antes de cualquier despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano T8 f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Repositorio hermano T2 f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Repositorio hermano T2 Q4_K_M: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación de prompts neutros: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp (backend de referencia): https://github.com/ggml-org/llama.cpp
