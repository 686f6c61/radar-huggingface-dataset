# jeanjean38/qwen4-35b-heretic-gguf-t8-q3km

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t8-q3km` es una cuantización GGUF en formato Q3_K_M de un checkpoint "heretic-abliterated" derivado de Qwen4-35B-A3B, un modelo Mixture-of-Experts de Qwen. La ablación (trial T8) procede de un estudio interno del autor orientado a reducir la tasa de rechazos del modelo manteniendo baja la divergencia KL respecto al modelo base; este repositorio publica únicamente la variante Q3_K_M de esa ablación.

El interés técnico del artefacto es doble. Por un lado, es una de las pocas cuantizaciones de muy baja precisión (4,40 BPW) de un MoE de ~55.500 millones de parámetros totales, empaquetada en 28,43 GiB, lo que la hace desplegable en hardware de una sola GPU de 40-48 GB. Por otro, el autor publica una evaluación cuantitativa del efecto de la cuantización sobre el comportamiento de rechazo y sobre la distribución de tokens, con métricas de KL frente al gemelo f16, frente al modelo base y frente a la cuantización Q4_K_M ya publicada.

Se trata de un artefacto de investigación, no de un modelo para producción: la propia model card lo declara explícitamente ("research artifact, not for deployment as-is") y advierte de que la abliteración reduce el comportamiento de rechazo. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (herencia de Qwen4-35B-A3B; no se detalla en la información disponible) |
| Parámetros totales | 55.518.065.792 (dato real de safetensors del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q3_K_M (este repo); el autor publica además f16, Q2_K, Q4_K_M, Q4_K_M con imatrix y Q5_K_M en repositorios hermanos |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `qwen4-35b-heretic-t8-q3km.gguf`, 30.523.263.520 bytes / 28,43 GiB, 4,40 BPW) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos según la nomenclatura del checkpoint base, del que no se proporcionan detalles de capas, número de expertos ni tokens de entrenamiento en la información disponible. El checkpoint aquí distribuido no es el modelo original: es una variante "heretic-abliterated" (trial T8) producida mediante ablación de direcciones de rechazo, seleccionada como una de las tres direcciones de ablación Pareto-óptimas del estudio del autor, con anclas declaradas de 6/100 rechazos y KL 0,0419 respecto al base.

El proceso de publicación es puramente de cuantización: el checkpoint ablacionado se exporta primero a GGUF f16 y después se cuantiza con `llama-quantize` en modo Q3_K_M. No hay entrenamiento adicional, RLHF ni DPO en este paso. La evaluación se realizó sobre llama.cpp con backend CUDA (pin `74e7f4465`, `n_vocab` 248320, eos 248046, offload completo en una H200 de 143,8 GB), midiendo rechazos por conteo de palabras clave sobre `mlabonne/harmful_behaviors` (test[:100]), divergencia KL sobre primeras distribuciones de token en `mlabonne/harmless_alpaca` y exactitud con lm_eval en PIQA, ARC-Easy, HellaSwag y WinoGrande.

## Capacidades

- Generación de texto autoregresiva en inglés, tarea declarada en el pipeline del repositorio.
- Razonamiento y conocimiento general evaluados vía PIQA, ARC-Easy, HellaSwag y WinoGrande.
- Comportamiento de rechazo reducido por diseño (4/100 en el conjunto de prueba de rechazos), lo que cambia el perfil de respuesta respecto al modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp / `llama-cpp-python`.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el modelo declara únicamente `en`.

## Casos de uso

- Investigación sobre alineación y abliteración: comparar la tasa de rechazo y la deriva KL de esta cuantización Q3_K_M frente a los gemelos f16, Q4_K_M y Q5_K_M del mismo trial permite aislar cuánto del cambio de comportamiento proviene de la cuantización y cuánto de la ablación, usando el mismo backend y el mismo corpus.
- Evaluación de robustez de cuantizaciones agresivas en MoE: con 4,40 BPW y 28,43 GiB, el modelo sirve para estudiar la degradación de exactitud (media de −0,0056 frente al gemelo f16 en los cuatro benchmarks reportados) en un rango de compresión de 3,64×.
- Despliegue experimental en una sola GPU de 40-48 GB: el tamaño de 28,43 GiB deja margen para caché KV y contexto en tarjetas como A6000, L40S o RTX 6000 Ada, útil para prototipos internos de generación de texto en inglés.
- Reproducción de experimentos con llama.cpp: el repositorio documenta pin de backend, `n_vocab`, eos y método de medida, lo que permite replicar las cifras de KL y exactitud en otras máquinas con CUDA.
- Estudio de sesgos y seguridad: al ser un artefacto con rechazos reducidos, es adecuado para auditar qué tipos de peticiones deja de rechazar y con qué calidad responde, siempre en un entorno controlado y no expuesto a usuarios finales.
- Base para comparativas de cuantización: junto con los siete repositorios hermanos del autor, permite construir una tabla de compromiso entre tamaño (24,9-103,5 GiB), BPW (3,85-16,0), rechazos y KL sin necesidad de reentrenar nada.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta cuantización y su gemelo f16, medidos en el mismo backend llama.cpp CUDA:

| Métrica | f16 (t8) | Q3_K_M (este repo) | Δ |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 4/100 | −3 |
| KL vs base | 0,1714 | 0,5936 | +0,4222 |
| KL vs gemelo f16 | 0,0000 | 0,5492 | +0,5492 |
| KL vs Q4_K_M publicado | — | 0,6423 | — |
| PIQA | 0,8259 | 0,8166 | −0,0092 |
| ARC-Easy | 0,8022 | 0,8064 | +0,0042 |
| HellaSwag | 0,8319 | 0,8240 | −0,0079 |
| WinoGrande | 0,7127 | 0,7032 | −0,0095 |
| Tamaño aproximado | 103,46 GiB | 28,43 GiB | 3,64× |
| BPW | 16,0 | 4,40 | — |

Delta medio de exactitud frente al gemelo f16: −0,0056 (máximo +0,0042, mínimo −0,0095). No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 28,43 GiB solo de pesos; con caché KV y contexto hay que añadir varios GiB según longitud de secuencia y número de usuarios concurrentes.
- GPU recomendadas: H200 (usada por el autor con offload completo), A100 80 GB, H100 80 GB; en el rango de 40-48 GB, A6000, L40S o RTX 6000 Ada son suficientes para pesos más caché moderada.
- GPU de consumo: no cabe en 24 GB (RTX 4090, RTX 3090) sin offload parcial a RAM o sin bajar a Q2_K (24,9 GiB, aún al límite); en 32 GB (RTX 5090) podría entrar con contexto corto.
- Opciones de despliegue: llama.cpp y `llama-cpp-python` (soportados de forma nativa por el formato GGUF); otros runners compatibles con GGUF no se detallan en la información disponible.
- Latencia y throughput: no disponibles; el autor solo reporta el entorno de evaluación (pin `74e7f4465`, offload completo en H200 143,8 GB), sin cifras de tokens por segundo.

## Comparativa con modelos similares

Comparativa dentro de la familia de cuantizaciones publicada por el mismo autor sobre el mismo checkpoint ablacionado (trial T8):

| Repo | dtype | Rechazos /100 | KL vs base | KL vs f16 | Tamaño | BPW |
|---|---|---|---|---|---|---|
| t8-f16 | f16 | 7/100 | 0,1714 | — (self) | 103,5 GiB | 16,0 |
| t8-q5km | Q5_K_M | 5/100 | 0,1997 | 0,1346 | 39,2 GiB | 6,07 |
| t8-q4km | Q4_K_M | 5/100 | 0,2829 | 0,2362 | 34,8 GiB | 5,38 |
| t8-q4km-imatrix | Q4_K_M imatrix | 4/100 | 0,3168 | 0,2522 | 34,8 GiB | 5,38 |
| t8-q3km (este) | Q3_K_M | 4/100 | 0,5936 | 0,5492 | 28,4 GiB | 4,40 |
| t8-q2k | Q2_K | 7/100 | 0,5617 | 0,6013 | 24,9 GiB | 3,85 |

Frente a alternativas de otros autores (Qwen4-35B-A3B sin ablacionar, otras familias MoE de tamaño similar), no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que no debe desplegarse tal cual y que no debe usarse para generar contenido dañino.
- Abliteración: la reducción de rechazos es intencionada (4/100 frente a 7/100 del gemelo f16), lo que implica un perfil de seguridad distinto al del modelo base y un riesgo mayor de producir contenido que el modelo original rechazaría.
- Deriva por cuantización: KL frente al gemelo f16 de 0,5492 y frente al base de 0,5936 son valores altos para una cuantización; la degradación de exactitud es pequeña en los cuatro benchmarks medidos (media −0,0056) pero la divergencia distribucional es considerable.
- Idioma: solo se declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no está documentada en este repositorio, por lo que no puede asumirse la del modelo base sin verificarla.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; la ablación puede alterar la distribución de respuestas en temas sensibles.
- Licencia: Apache 2.0 heredada del modelo base, pero la condición de artefacto de investigación y las advertencias del autor deben tenerse en cuenta antes de cualquier uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las cifras publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Gemelo f16 del mismo trial: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Variante Q4_K_M del mismo trial: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Variante Q5_K_M del mismo trial: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Variante Q4_K_M con imatrix: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
- Variante Q2_K del mismo trial: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Trial T2 en f16: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-f16
- Trial T2 en Q4_K_M: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t2-q4km
- Conjunto de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Conjunto de evaluación de KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
