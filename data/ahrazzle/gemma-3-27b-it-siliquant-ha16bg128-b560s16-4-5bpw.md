# ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw

## Resumen

Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw es una cuantizacion experimental del modelo Gemma-3-27B-it de Google, publicada por el usuario ahrazzle (Moissanite Labs / Foundation-0). Se trata de un GGUF v3 en formato F16 "de evaluacion" que almacena los pesos reconstruidos a partir de una cuantizacion en red (lattice quantization) de 4,5018 bits por peso (bpw) modelados, aplicada sobre las 434 matrices lineales del backbone de texto (25.598.361.600 pesos cuantizados de los 27.009.346.304 totales). El objetivo es ofrecer una version mas ligera de Gemma-3-27B-it ejecutable en llama.cpp estandar sin necesidad de kernels personalizados.

La innovacion principal es el esquema SiliQuant `hA16BG128:b560s16`, que agrupa bloques de 128 pesos y los redondea conjuntamente al punto mas cercano de un codebook sobre la red Construction-A Extended Hamming $A_{16} = 2\mathbb{Z}^{16} + C_{[16,11,4]}$, con precondicionamiento por importancia (imatrix) y sin rotacion de Hadamard. Segun la model card, este brazo obtuvo el mejor KL de WikiText de los 13 probados en un barrido preregistrado de 26 filas frente a una referencia Q8_0.

Es relevante porque documenta un fallo de escalado de la red $E_8$ a 27B (colapso de las MLP gates por acoplamiento con el coset semi-entero) y propone $A_{16}$ como alternativa que lo evita. No obstante, el archivo publicado ocupa 49,09 GiB en disco porque los pesos estan almacenados como F16 reconstruidos, no empaquetados a 4,5 bpw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma-3-27B-it, backbone de texto; 62 capas de texto, 434 matrices lineales) |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | SiliQuant hA16BG128:b560s16 (4,5018 bpw modelados, almacenados como F16); referencia Q8_0 y control Q4_K_M-imat usados en la evaluacion |
| Idiomas soportados | en, multilingual (segun tags) |
| Licencia | Gemma Terms of Use (heredada de google/gemma-3-27b-it) |
| Formato de pesos | GGUF v3, tensores F16 (archivo de evaluacion de 49,09 GiB / 52.706.436.192 B) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del backbone de texto de `google/gemma-3-27b-it` (transformer denso de 27B parametros, 62 capas de texto). No se ha entrenado desde cero: los pesos provienen del modelo base de Google y han sido transformados mediante el cuantizador SiliQuant. La cuantizacion opera sobre 434 matrices lineales (atencion y MLP) que suman 25.598.361.600 pesos, agrupados en bloques de 128 pesos ("balls"). Cada bloque se redondea al punto mas cercano de un codebook de 560 bits (aproximadamente 4,375 bits por peso) mas una escala compartida de 16 bits por grupo, lo que da 4,5018 bpw modelados.

El codebook vive sobre la red $A_{16} = 2\mathbb{Z}^{16} + C_{[16,11,4]}$ (Construction-A Extended Hamming), que contiene directamente la palabra de codigo cero y mantiene separados los puntos legales cercanos. Antes del redondeo se aplica un precondicionamiento por importancia: cada columna se escala por la raiz cuarta de su importancia (derivada de una imatrix), se cuantiza y se reescala. No se aplica rotacion de Hadamard, para aislar el efecto de la red y del precondicionamiento. Segun la model card, el barrido mostro que $E_8$ con precondicionamiento diagonal colapsa las MLP gates de Gemma a 27B, mientras que $A_{16}$ escala limpio.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento, codigo y matematicas heredados del modelo base Gemma-3-27B-it (no se detallan en la informacion disponible).
- Capacidades multilingues segun los tags (`en`, `multilingual`), sin lista cerrada de idiomas.
- Compatible con endpoints (`endpoints_compatible`) y ejecutable en llama.cpp estandar.
- No incluye vision: el proyector de vision esta ausente aunque la config lo mencione.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Chat conversacional en local en equipos con 64 GB o mas de memoria unificada o de sistema: el GGUF F16 de evaluacion se carga directamente en llama.cpp sin kernels personalizados, util para validar la calidad de la cuantizacion frente al modelo base.
- Evaluacion de tecnicas de cuantizacion en red: investigadores que comparan esquemas $A_{16}$ frente a $E_8$ o Q4_K_M pueden reproducir el barrido con la metrica WikiText KL frente a Q8_0 documentada en la model card.
- Prototipado de asistentes de codigo o analisis de texto en entornos sin GPU de datacenter: el modelo hereda el rendimiento de Gemma-3-27B-it y puede ejecutarse con `--ngl` parcial en GPUs consumer si la memoria lo permite.
- Investigacion sobre precondicionamiento por importancia (imatrix): el checkpoint sirve para estudiar como el escalado por columna afecta a matrices con colas pesadas como las MLP gates de Gemma.
- Generacion de texto multilingue en pipelines de procesamiento por lotes: al ser un GGUF compatible con llama.cpp, puede integrarse en scripts de generacion offline.
- Referencia para desarrolladores de cuantizadores: el repositorio Moissanite-Labs/siliquant documenta el codebook y el registro publico del barrido, util como caso de estudio de Construction-A lattices aplicadas a LLM.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia / control | Diferencia |
|---|---|---|---|
| WikiText KL vs Q8_0 | 0,017873 ± 0,000603 | Q4_K_M-imat@16 (4,8060 bpw, --ngl 4): 0,031029 ± 0,001252 | -42,40% (-9,47 SE combinadas) |
| WikiText KL vs Q8_0 | 0,017873 ± 0,000603 | Q4_K_M-imat crudo (--ngl 20): 0,034581 ± 0,001272 | -48,32% (-11,87 SE combinadas) |
| WikiText KL vs Q8_0 | 0,017873 ± 0,000603 | hEBG128:b560s16 | -10,63% (-2,21 SE combinadas) |
| Python KL | dentro del ruido del control Q4_K_M | Q4_K_M-imat | sin diferencia significativa |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: al menos 64 GB de memoria de sistema o unificada, porque el archivo F16 publicado ocupa 49,09 GiB en disco.
- Un archivo empaquetado a bit (bit-packed) de los mismos pesos ocuparia aproximadamente 14,82 GiB (13,42 GiB de payload activo, 1,39 GiB de embeddings Q8_0 y 5,17 MiB de normas F32), pero no se distribuye en este repo.
- GPU recomendadas: no disponible en la informacion proporcionada. El control Q4_K_M-imat se evaluo con `--ngl 4` y `--ngl 20`, lo que sugiere offload parcial; el archivo F16 completo no cabe en GPUs consumer tipicas (RTX 4090, 24 GB) sin offload masivo a RAM.
- Cabe en consumer GPU: no en el formato F16 publicado; solo con offload parcial o usando una version bit-packed no incluida.
- Opciones de despliegue: llama.cpp (upstream, sin kernels personalizados); otros runners GGUF (Ollama, vLLM, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Calidad (WikiText KL vs Q8_0) | Licencia |
|---|---|---|---|---|---|
| Gemma-3-27B-it-Siliquant hA16BG128:b560s16 | 27,01B | no disponible | GGUF F16, 4,5018 bpw modelados | 0,017873 ± 0,000603 | Gemma Terms of Use |
| Gemma-3-27B-it Q4_K_M-imat@16 (control) | 27,01B | no disponible | GGUF, 4,8060 bpw | 0,031029 ± 0,001252 | Gemma Terms of Use |
| Gemma-3-27B-it Q4_K_M-imat crudo (control) | 27,01B | no disponible | GGUF, ~4,8 bpw | 0,034581 ± 0,001272 | Gemma Terms of Use |
| Gemma-3-27B-it hEBG128:b560s16 | 27,01B | no disponible | GGUF, ~4,5 bpw | ~10,63% peor que hA16BG128 | Gemma Terms of Use |

No se dispone de datos de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El archivo publicado es un GGUF F16 de evaluacion de 49,09 GiB, no un binario empaquetado a 4,5 bpw; el ahorro de memoria real solo se obtendria con el archivo bit-packed no distribuido aqui.
- Requiere al menos 64 GB de memoria de sistema o unificada, lo que excluye la mayoria de equipos consumer sin offload masivo.
- No incluye vision: el proyector esta ausente aunque la configuracion lo mencione.
- La calidad no es identica al modelo base: el KL de WikiText frente a Q8_0 es 0,017873, no cero.
- Licencia Gemma Terms of Use heredada: existen restricciones de uso comercial y de redistribucion segun los terminos de Google; hay que revisarlos antes de produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; hereda los del modelo base Gemma-3-27B-it.
- Idiomas: solo se indica `en` y `multilingual` en los tags; no hay lista verificada de idiomas soportados.
- Es una cuantizacion experimental de un autor individual (Moissanite Labs / Foundation-0), con 805 descargas y 0 likes en el momento de la consulta; no es un release oficial de Google.
- La ausencia de rotacion de Hadamard es una decision deliberada del experimento, no un defecto, pero implica que el esquema no se ha comparado aqui frente a variantes con rotacion.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio del cuantizador: https://github.com/Moissanite-Labs/siliquant
- Licencia (Gemma Terms of Use): https://ai.google.dev/gemma/terms
- Licencia en el repo: https://huggingface.co/ahrazzle/Gemma-3-27B-it-Siliquant-hA16BG128-b560s16-4.5bpw/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
