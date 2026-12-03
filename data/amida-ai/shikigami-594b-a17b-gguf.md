# Amida-AI/Shikigami-594B-A17B-GGUF

## Resumen

Shikigami-594B-A17B-GGUF es una distribucion no oficial de cuantizaciones GGUF del modelo Inkling 2 Small de Thinking Machines, un transformer de tipo mezcla de expertos (MoE) con 594.000 millones de parametros totales y 17.000 millones activos. Lo publica el usuario Amida-AI bajo licencia Apache 2.0, aplicando un esquema propio de cuantizacion mixta denominado Trellis, con cuatro variantes: TQ1T, TQ1T-Looped, TQ2T y TQ2T-Looped.

El interes de esta ficha no esta en el modelo base, sino en la ingenieria de cuantizacion y en el ecosistema de herramientas que la acompana. El autor incluye adaptadores nativos de bucle (inkling2_loop) que reejecutan las 12 capas centrales en dos pasadas, un proyector de vision en BF16 y dos drafters de decodificacion especulativa (DSpark) afinados para japones y codigo. Todo ello empaquetado en ficheros que ocupan entre 58 y 79 GB, lo que permite ejecutar un modelo de casi 600.000 millones de parametros en hardware de gama alta para consumidor o en estaciones de trabajo con GPU unica.

La relevancia actual es doble: por un lado, demuestra que las tecnicas de cuantizacion extrema (1-2 bits por peso en promedio) con correccion selectiva pueden mantener una fidelidad razonable frente al BF16 de referencia; por otro, expone las limitaciones del ecosistema estandar, ya que estos ficheros no cargan en llama.cpp, Ollama ni LM Studio oficiales y requieren forks especificos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con soporte de bucle de capas (inkling2_loop) |
| Parametros totales | 58.859.369.578 (segun safetensors del modelo base; la model card indica 594B) |
| Parametros activos | 17B (segun model card) |
| Longitud de contexto | no disponible (los benchmarks se ejecutan a 16K y 32K, pero no se declara el maximo) |
| Tipos de cuantizacion | TQ1T, TQ1T-Looped, TQ2T, TQ2T-Looped (esquema Trellis mixto) |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en ingles y japones) |
| Licencia | Apache 2.0, sujeta ademas a la Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (multishard, con SHA256SUMS por carpeta) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Small de Thinking Machines, una arquitectura MoE con 594.000 millones de parametros totales y 17.000 millones activos por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce aqui.

La innovacion tecnica de esta distribucion es el esquema Trellis de cuantizacion mixta, que asigna precision de forma no uniforme entre capas y expertos. Las variantes Looped anaden un adaptador BF16 de 108,9 MiB que reejecuta las 12 capas centrales (rango [24, 36)) en dos pasadas, simulando 60 capas efectivas sin reentrenar el modelo. Segun el autor, este bucle mejora la KL divergencia frente al BF16 en 13 de 14 suites para TQ2T-Looped y en las 14 de 14 para TQ1T-Looped. Ademas se incluye un drafter DSpark de 1,24 GB, destilado sobre salidas del propio TQ1T con taps ocultos de 8 capas, especializado en japones y codigo, que acelera la decodificacion especulativa entre un 6% y un 127% segun la tarea.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno, con modo de pensamiento (etiquetas think) configurable mediante reasoning_effort.
- Generacion y edicion de codigo, incluida edicion de ficheros existentes en japones e ingles.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Entrada de imagenes mediante el proyector de vision mmproj-BF16.gguf (655 MB), cargado con la opcion --mmproj del fork de llama.cpp.
- Soporte de function calling, evaluado en las suites de KL y en los benchmarks del autor.
- Capacidades multilingues con enfasis en ingles y japones; el resto de idiomas no esta documentado.
- Decodificacion especulativa mediante drafters DSpark, con tipos --spec-type draft-dspark.
- Perfilado de expertos para cache dinamica en GPUs de 48 GB (Strata, fichero expert-profile.bin).

## Casos de uso

- Asistente conversacional de largo contexto: el modelo puede mantener dialogos multi-turno con historial extenso, aunque el maximo de contexto no este declarado; en la practica los benchmarks se han validado a 16K y 32K tokens.
- Edicion de codigo en produccion: el drafter DSpark especializado en codigo alcanza 38,3 tok/s en ingles y 32,7 tok/s en edicion de codigo japones sobre GB10, lo que lo hace viable para asistentes de IDE con latencia interactiva.
- Razonamiento con modo thinking: util para tareas de analisis que requieren cadenas de razonamiento largas, con la posibilidad de desactivar el modo para reducir latencia (reasoning_effort=none).
- Procesamiento de documentos con imagenes: el proyector de vision permite tareas de OCR, descripcion de graficos o analisis de capturas dentro de un pipeline multimodal.
- Atencion al cliente en japones: el modelo muestra un rendimiento solido en las suites ja_mc y ja_sa (58,5% y 27,5% en TQ1T-Looped sobre KQA 600), adecuado para despliegues en ese idioma.
- Evaluacion e investigacion de cuantizacion: los ficheros incluyen checksums SHA-256 y perfiles de expertos, lo que facilita reproducir experimentos de compresion extrema en entornos de investigacion.
- Despliegue en estaciones de trabajo con GPU unica de 48 GB: mediante Strata y su cache dinamica de expertos, el modelo TQ1T (58 GB) puede ejecutarse en una sola GPU de 48 GB con degradacion controlada.

## Benchmarks y rendimiento

Resultados de divergencia KL frente a BF16 de Inkling 2 Small (14 suites, 105.398 tokens):

| Cuantizacion | KL plano (14 suites) | KL ponderado | KL nucleo (5 areas) | Code | Math | Function calling | Ingles | Japones |
|---|---|---|---|---|---|---|---|---|
| TQ2T-Looped | 0,1161 (-7,7%) | 0,1182 (-6,7%) | 0,0607 (-11,2%) | 0,0318 | 0,0320 | 0,0754 | 0,0784 | 0,0858 |
| TQ2T | 0,1258 | 0,1268 | 0,0683 | 0,0357 | 0,0346 | 0,0906 | 0,0948 | 0,0859 |
| TQ1T-Looped | 0,1760 (-13,4%) | 0,1777 (-12,9%) | 0,0891 (-18,3%) | 0,0506 | 0,0543 | 0,0869 | 0,1423 | 0,1250 |
| TQ1T | 0,2031 | 0,2040 | 0,1089 | 0,0585 | 0,0596 | 0,1149 | 0,1947 | 0,1319 |

Precision y velocidad en GB10 (KQA 600, temperatura 0,0):

| Cuantizacion | KQA 600 total | en_sa (200) | ja_mc (200) | ja_sa (200) | Velocidad (16K ctx, sin drafter) |
|---|---|---|---|---|---|
| TQ1T-Looped | 321/600 (53,5%) | 149/200 (74,5%) | 117/200 (58,5%) | 55/200 (27,5%) | 16,7-17,0 tok/s |
| TQ1T | 317/600 (52,8%) | 146/200 (73,0%) | 111/200 (55,5%) | 60/200 (30,0%) | 22,3-22,9 tok/s |

Velocidad con drafter DSpark sobre TQ1T-Looped en GB10:

| Tarea | Decode | Wall | Tasa de aceptacion | Mejora vs sin drafter |
|---|---|---|---|---|
| Japones sin thinking | 20,3 tok/s | 19,1 tok/s | 59,4% | +20% |
| Edicion de codigo japones | 24,8 tok/s | 23,7 tok/s | 71,0% | +47% |
| Japones con thinking | 29,9 tok/s | 28,4 tok/s | 77,1% | +77% |
| Codigo en ingles | 38,3 tok/s | 36,5 tok/s | 89,0% | +127% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 58 GB para TQ1T y TQ1T-Looped, y unos 79 GB para TQ2T y TQ2T-Looped, mas overhead de contexto y cache KV.
- GPU recomendadas: NVIDIA GB10 (validada por el autor), A100 80 GB, H100 80 GB, y GPUs de 48 GB mediante Strata con cache dinamica de expertos.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en ninguna de las variantes; requiere al menos 48 GB o reparto en multiples GPU.
- Soporte para Intel Arc mediante el fork XeStrata (SYCL).
- Opciones de despliegue: exclusivamente forks del autor, ya que llama.cpp, Ollama y LM Studio oficiales no cargan estos ficheros. Concretamente: Amida-AI/TensorFold (rama inkling2-tq-small), Amida-AI/Strata, Amida-AI/XeStrata y Amida-AI/llama.cpp (rama ink2v).
- Throughput medido en GB10: 16,7-22,9 tok/s sin drafter y hasta 38,3 tok/s con DSpark en codigo ingles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| Shikigami-594B-A17B (este) | 594B / 17B | no disponible | Apache 2.0 + AUP | GGUF Trellis | Forks de Amida-AI |
| Inkling 2 Small (base) | 594B / 17B | no disponible | Apache 2.0 + AUP | safetensors BF16 | Ecosistema estandar |
| Otras cuantizaciones GGUF de Inkling 2 Small | 594B / 17B | no disponible | Apache 2.0 + AUP | GGUF estandar | llama.cpp / Ollama oficiales |

No se dispone de datos publicos de benchmarks comparativos con modelos de la misma categoria mas alla de la referencia al BF16 del modelo base, por lo que la comparacion cuantitativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Distribucion no oficial: no cuenta con el respaldo de Thinking Machines y el uso esta sujeto a su Acceptable Use Policy ademas de la licencia Apache 2.0.
- Incompatibilidad con el ecosistema estandar: los ficheros no cargan en llama.cpp, Ollama ni LM Studio oficiales; dependen de forks mantenidos por un unico autor, con el riesgo de mantenimiento que ello implica.
- La cuantizacion a 1-2 bits introduce degradacion medible: la KL de TQ1T (0,2031) duplica aproximadamente la de TQ2T (0,1258), y el rendimiento en japones abierto (ja_sa) cae al 27,5% en TQ1T-Looped.
- El bucle de capas mejora la fidelidad pero reduce la velocidad: TQ1T-Looped corre a 16,7-17,0 tok/s frente a 22,3-22,9 tok/s de TQ1T sin drafter.
- Los drafters DSpark estan afinados para japones y codigo; su beneficio en otros idiomas o dominios no esta documentado.
- No se declaran sesgos conocidos, idiomas soportados oficialmente ni longitud maxima de contexto; estos datos deben consultarse en la model card del modelo base.
- Riesgo de alucinacion inherente al modelo base, agravado potencialmente por la cuantizacion extrema en tareas de razonamiento abierto.
- El rendimiento medido procede de una unica plataforma (NVIDIA GB10 con CUDA y TensorFold); no hay datos de latencia en A100, H100 ni Intel Arc.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amida-AI/Shikigami-594B-A17B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fork TensorFold: https://github.com/Amida-AI/TensorFold/tree/inkling2-tq-small
- Fork Strata: https://github.com/Amida-AI/Strata
- Fork XeStrata: https://github.com/Amida-AI/XeStrata
- Fork llama.cpp (rama ink2v): https://github.com/Amida-AI/llama.cpp/tree/ink2v
