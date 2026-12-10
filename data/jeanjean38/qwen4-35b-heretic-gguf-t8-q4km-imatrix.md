# jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix

## Resumen

Este repositorio contiene una cuantización GGUF del checkpoint Qwen4-35B-A3B sometido a un proceso de "abliteration" (eliminación de comportamiento de rechazo) denominado heretic, en su variante T8, dentro de un estudio comparativo llamado ARA. El autor, jeanjean38, publica el resultado en formato `q4km-imatrix` (Q4_K_M con matriz de importancia), un artefacto de investigación que reduce el comportamiento de rechazo del modelo base a costa de una cierta deriva en la distribución de salida. El modelo base es Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts con 55.518.065.792 parámetros totales según los safetensors del repositorio original.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización concreta (imatrix frente a cuantización estándar) y su impacto medido en benchmarks estándar y en deriva KL; por otro lado advierte de que se trata de un artefacto de investigación derivado de una ablación de rechazos, no de un modelo listo para producción. El repositorio ocupa 37,4 GB y el archivo GGUF principal pesa 37.364.107.808 bytes (34,80 GiB, 5,38 bits por peso).

La información disponible sobre arquitectura interna, contexto, idiomas y capacidades del modelo base es muy limitada en esta model card: se centra en la evaluación de la cuantización y la ablación, no en las especificaciones del modelo original. Los datos que no aparecen se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; presumiblemente transformer MoE, no confirmado en la informacion) |
| Parametros totales | 55.518.065.792 (safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con imatrix (este repo); repos hermanos en f16, q4km, q5km, q3km y q2k |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); tamano del archivo 37.364.107.808 bytes / 34,80 GiB / 5,38 BPW |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen4-35B-A3B. El identificador sugiere un modelo Mixture of Experts de 35B de parámetros con aproximadamente 3B activos (sufijo A3B), pero esta información no se confirma en el material proporcionado. Lo que sí se documenta es el proceso de derivación: se parte de un checkpoint "heretic-abliterated" (ensayo T8) con anclas de rechazo de 6/100 y deriva KL de 0,0419, se exporta a GGUF en f16 y se cuantiza con `llama-quantize Q4_K_M` aplicando una matriz de importancia (imatrix). El resultado es un archivo de 34,80 GiB frente a los 103,46 GiB del f16, una compresión de 2,97 veces.

El proceso de abliteration reduce el comportamiento de rechazo modificando direcciones en el espacio de activaciones; el estudio ARA selecciona tres direcciones de ablación Pareto-óptimas (rechazos a la baja frente a deriva KL a la baja) y este repositorio corresponde al ensayo T8. La evaluación se realizó en llama.cpp con backend CUDA (pin 74e7f4465, n_vocab 248320, eos 248046, descarga completa en H200 de 143,8 GB). Los scorers empleados fueron: conteo de rechazos por palabras clave sobre `mlabonne/harmful_behaviors` (test[:100]), deriva KL sobre `mlabonne/harmless_alpaca` (primer token) y precisión con lm_eval en piqa, arc_easy, hellaswag y winogrande. La innovación técnica destacable es la medición del "twin leg": KL entre la cuantización imatrix y su gemelo f16 en el mismo backend, que aísla la deriva atribuible solo a la cuantización (0,2522).

## Capacidades

- Generación de texto en inglés: el modelo base es un modelo de lenguaje generativo; la model card solo declara el idioma `en`.
- Razonamiento y conocimiento general: avalado indirectamente por los benchmarks PIQA (0,8248), ARC-Easy (0,7971), HellaSwag (0,8257) y WinoGrande (0,7096) medidos sobre esta cuantización.
- Comportamiento de rechazo reducido: 4/100 rechazos en `mlabonne/harmful_behaviors` frente a 7/100 del gemelo f16, como consecuencia de la abliteration.
- Compatibilidad con llama.cpp y `llama-cpp-python`: la model card indica que el GGUF es agnóstico de backend y puede cargarse con estas herramientas.
- Tool calling, function calling, agentes, visión, audio y modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; solo se declara inglés.

## Casos de uso

- Investigación sobre alineación y abliteration: el artefacto permite reproducir el protocolo ARA (medición de rechazos y deriva KL) y comparar la variante imatrix con las cuantizaciones estándar del mismo ensayo T8.
- Evaluación de técnicas de cuantización: sirve para estudiar el compromiso entre compresión (5,38 BPW, 34,80 GiB) y calidad (delta medio de precisión de -0,0039 frente al f16) en un modelo de 55,5B parámetros.
- Despliegue en hardware con memoria limitada para pruebas: al ocupar 34,80 GiB, puede cargarse con descarga completa en GPUs de 48 GB o superiores, o parcialmente en configuraciones menores, para experimentación con llama.cpp.
- Estudio de robustez de benchmarks: los cuatro benchmarks estándar (PIQA, ARC-Easy, HellaSwag, WinoGrande) permiten analizar la sensibilidad de la precisión a la cuantización con imatrix frente a Q4_K_M publicada.
- Reproducibilidad de experimentos: el repositorio incluye `REPORT-q4km-imatrix.md` y gráficas en PNG y SVG, lo que facilita auditar los resultados y replicar el pipeline de evaluación.
- Docencia y divulgación técnica: como ejemplo práctico de cuantización GGUF con imatrix y de medición de deriva KL en un backend real (llama.cpp CUDA).
- No se recomienda su uso en producción ni para generación de contenido dañino, según la advertencia explícita del autor.

## Benchmarks y rendimiento

Resultados publicados en la model card para esta cuantización frente a su gemelo f16 y frente a la Q4_K_M publicada del mismo ensayo T8:

| Metrica | f16 gemelo | este GGUF (q4km-imatrix) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 4/100 | -3 |
| KL vs base | 0,1714 | 0,3168 | +0,1454 |
| KL vs gemelo f16 | 0,0000 | 0,2522 | +0,2522 |
| KL vs q4km publicada | — | 0,3002 | — |
| PIQA | 0,8259 | 0,8248 | -0,0011 |
| ARC-Easy | 0,8022 | 0,7971 | -0,0051 |
| HellaSwag | 0,8319 | 0,8257 | -0,0062 |
| WinoGrande | 0,7127 | 0,7096 | -0,0032 |
| Tamano aproximado | 103,46 GiB | 34,80 GiB | 2,97x |

Comparación con los repos hermanos del mismo ensayo T8 (mismos benchmarks, mismo backend):

| Repo | dtype | Rechazos /100 | KL vs base | KL vs f16 | PIQA | ARC-Easy | HellaSwag | WinoGrande | Tamano | BPW |
|---|---|---|---|---|---|---|---|---|---|---|
| t8-f16 | f16 | 7/100 | 0,1714 | — | 0,8259 | 0,8022 | 0,8319 | 0,7127 | 103,5 GiB | 16,0 |
| t8-q4km | q4km | 5/100 | 0,2829 | 0,2362 | 0,8226 | 0,8001 | 0,8269 | 0,7151 | 34,8 GiB | 5,38 |
| t8-q5km | q5km | 5/100 | 0,1997 | 0,1346 | 0,8232 | 0,7988 | 0,8308 | 0,7182 | 39,2 GiB | 6,07 |
| t8-q4km-imatrix | q4km-imatrix | 4/100 | 0,3168 | 0,2522 | 0,8248 | 0,7971 | 0,8257 | 0,7096 | 34,8 GiB | 5,38 |
| t8-q3km | q3km | 4/100 | 0,5936 | 0,5492 | 0,8166 | 0,8064 | 0,8240 | 0,7032 | 28,4 GiB | 4,40 |
| t8-q2k | q2k | 7/100 | 0,5617 | 0,6013 | 0,8107 | 0,8009 | 0,8038 | 0,7072 | 24,9 GiB | 3,85 |

Observación: la variante imatrix reduce rechazos (4/100) pero presenta mayor deriva KL frente al f16 (0,2522) que la q4km estándar (0,2362) y que la q5km (0,1346); el delta medio de precisión frente al f16 es de -0,0039.

## Requisitos de hardware

- VRAM estimada: 34,80 GiB para el archivo GGUF; con descarga completa se necesita una GPU con al menos 35-40 GB libres (la evaluación se hizo en una H200 de 143,8 GB con descarga completa).
- GPU recomendadas: H200 (usada en la evaluación), H100, A100 80 GB; en GPUs de 48 GB (L40S, RTX A6000, RTX 6000 Ada) cabe con descarga completa o casi completa.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090) con descarga completa; requeriría descarga parcial a CPU o cuantizaciones menores (q3km de 28,4 GiB o q2k de 24,9 GiB, esta última al límite).
- Opciones de despliegue: llama.cpp y `llama-cpp-python` (indicados en la model card); GGUF es agnóstico de backend, por lo que también podría usarse con otros runners compatibles con GGUF.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix (este) | 55.518.065.792 totales (base) | no disponible | GGUF Q4_K_M imatrix, 34,80 GiB | apache-2.0 | Hugging Face, 0 descargas |
| jeanjean38/qwen4-35b-heretic-gguf-t8-q4km | 55.518.065.792 totales (base) | no disponible | GGUF Q4_K_M, 34,8 GiB | apache-2.0 | Hugging Face |
| jeanjean38/qwen4-35b-heretic-gguf-t8-q5km | 55.518.065.792 totales (base) | no disponible | GGUF Q5_K_M, 39,2 GiB | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55.518.065.792 totales | no disponible | safetensors (original) | no disponible en esta informacion | Hugging Face |

La comparación con alternativas de otros autores no está disponible en la información proporcionada; los únicos puntos de comparación documentados son los repos hermanos del mismo estudio ARA y el modelo base.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no debe desplegarse tal cual y que no debe usarse para generar contenido dañino.
- Abliteration: la reducción de rechazos (4/100 frente a 7/100 del f16) implica menor adherencia a salvaguardas de seguridad; no es apto para aplicaciones de cara al público sin capas adicionales de moderación.
- Deriva de cuantización: KL frente al gemelo f16 de 0,2522 y frente a la q4km publicada de 0,3002; superior a la deriva de la q4km estándar (0,2362) y de la q5km (0,1346).
- Precisión: caída media de -0,0039 en los cuatro benchmarks frente al f16, con máximo de -0,0062 en HellaSwag.
- Idioma: solo se declara inglés; no hay evidencia de capacidades multilingües.
- Contexto: no disponible; no se puede garantizar el comportamiento en ventanas largas.
- Sesgos y alucinaciones: no documentados en la información proporcionada; al derivar de un modelo base sin evaluación de sesgos publicada aquí, deben asumirse los riesgos habituales.
- Licencia apache-2.0: permite uso comercial según la licencia, pero la advertencia del autor sobre el propósito de investigación prevalece como recomendación de uso.
- Popularidad: 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo hermano t2-f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Repo hermano t2-q4km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Repo hermano t8-f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Repo hermano t8-q4km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Repo hermano t8-q5km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Repo hermano t8-q3km: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
- Repo hermano t8-q2k: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de evaluación KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Paper, blog o repositorio del estudio ARA: no disponible en la información proporcionada
