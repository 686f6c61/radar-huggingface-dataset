# jeanjean38/qwen4-35b-heretic-gguf-t8-q3km

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t8-q3km` es una cuantizacion GGUF en formato Q3_K_M de un checkpoint "heretic-abliterated" derivado de `Qwen/Qwen4-35B-A3B`, un modelo de lenguaje de tipo Mixture-of-Experts con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token (segun la nomenclatura A3B del identificador). El autor, jeanjean38, lo publica como parte de un estudio interno denominado ARA sobre direcciones de ablacion Pareto-optimas, donde se busca reducir la tasa de rechazos (refusals) minimizando a la vez la deriva KL respecto al modelo base.

El artefacto concreto que nos ocupa es la variante cuantizada a 4,40 bits por peso (BPW), con un tamano de 28,43 GiB y un fichero GGUF de 30.523.263.520 bytes. Frente a su gemelo en f16 (103,46 GiB), comprime 3,64 veces y reduce los rechazos de 7/100 a 4/100 en el conjunto `mlabonne/harmful_behaviors`, a costa de una deriva KL de 0,5492 respecto al f16 y una perdida media de exactitud en benchmarks estandar de -0,0056 puntos.

La relevancia del modelo es doble: por un lado, demuestra el comportamiento de la cuantizacion Q3_K_M sobre un MoE grande con vocabulario de 248.320 tokens; por otro, documenta de forma cuantitativa el efecto de la abliteracion sobre la tasa de rechazos y la fidelidad distribucional. Se distribuye bajo licencia Apache 2.0 y esta pensado como artefacto de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub); 35B nominales en el identificador |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B); no disponible el desglose exacto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (este repo); hermanos en f16, Q4_K_M, Q5_K_M, Q4_K_M-imatrix, Q2_K y Q4_0-PLEQ1_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `qwen4-35b-heretic-t8-q3km.gguf`, 30.523.263.520 bytes, 4,40 BPW) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, segun se deduce del identificador `Qwen4-35B-A3B` y de los metadatos de pesos (55.518.065.792 parametros totales declarados por el Hub). El checkpoint publicado aqui no es un entrenamiento nuevo: es una exportacion GGUF f16 del checkpoint heretic-abliterated (ensayo T8) seguida de una cuantizacion con `llama-quantize Q3_K_M`. La abliteracion consiste en una edicion de pesos que elimina direcciones de activacion asociadas al comportamiento de rechazo; el autor selecciona la direccion T8 por ser una de las tres Pareto-optimas del estudio ARA, con anclas declaradas de 6/100 rechazos y 0,0419 de KL.

No se documentan en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion arquitectonica concreta del Qwen4 (atencion, decodificacion especulativa, etc.). Lo que si se documenta con rigor es la metodologia de evaluacion de la cuantizacion: backend llama.cpp CUDA con pin `74e7f4465`, `n_vocab` 248.320, token EOS 248.046, offload completo sobre una H200 de 143,8 GB, y calculo de KL sobre distribuciones de primer token en `mlabonne/harmless_alpaca`. La "twin leg" (KL entre el Q3_K_M y su gemelo f16 dentro del mismo backend) aisla la deriva puramente de cuantizacion, mientras que la "q4km leg" mide la distancia total frente al Q4_K_M ya publicado.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y conocimiento general: los benchmarks PIQA (0,8166), ARC-Easy (0,8064), HellaSwag (0,8240) y WinoGrande (0,7032) confirman competencia en tareas de sentido comun y comprension.
- Eficiencia computacional por token: al ser un MoE con aproximadamente 3B parametros activos, el coste de inferencia por token es mucho menor que el de un denso de 35B.
- Capacidad multilingue limitada: la model card solo declara ingles.
- Comportamiento de rechazo reducido: 4/100 en `mlabonne/harmful_behaviors`, frente a 7/100 del gemelo f16.
- Soporte de tool calling, function calling, agentes o modos de razonamiento extendido: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible; el pipeline declarado es `text-generation`.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: el modelo sirve como artefacto controlado para medir como varia la tasa de rechazo y la deriva KL al aplicar cuantizaciones agresivas sobre un checkpoint ablacionado, comparando las nueve variantes hermanas del estudio.
- Evaluacion de cuantizacion en MoE grandes: util para estudiar como Q3_K_M (4,40 BPW) afecta a un modelo con 248.320 tokens de vocabulario y 55,5B parametros totales, con datos de PIQA, ARC-Easy, HellaSwag y WinoGrande ya publicados.
- Despliegue en hardware de gama alta con VRAM limitada: con 28,43 GiB, el GGUF cabe en una unica GPU de 32 GB o en configuraciones multi-GPU consumer, permitiendo servir un MoE de 35B nominales donde el f16 (103,46 GiB) no cabria.
- Generacion de texto en ingles con llama.cpp o `llama-cpp-python`: el formato GGUF es agnostico al backend y se carga directamente en estas herramientas sin conversion adicional.
- Experimentos de destilacion o generacion de datos sinteticos: el modelo puede emplearse para producir corpus en ingles a bajo coste por token, dado su bajo numero de parametros activos.
- Analisis de robustez distribucional: la documentacion de las "legs" de KL permite reproducir estudios de drift entre cuantizaciones y verificar la fidelidad del Q3_K_M frente al f16 en dominios concretos.
- Comparacion de metodos de cuantizacion: junto a los hermanos Q4_K_M-imatrix y Q4_0-PLEQ1_0, permite contrastar tecnicas de cuantizacion con y sin matriz de importancia sobre el mismo checkpoint.

## Benchmarks y rendimiento

Resultados publicados por el autor para este GGUF frente a su gemelo f16 (backend llama.cpp CUDA, pin `74e7f4465`):

| Metrica | f16 gemelo | Q3_K_M (este repo) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 4/100 | -3 |
| KL vs base | 0,1714 | 0,5936 | +0,4222 |
| KL vs gemelo f16 | 0,0000 | 0,5492 | +0,5492 |
| KL vs Q4_K_M publicado | no disponible | 0,6423 | no disponible |
| PIQA | 0,8259 | 0,8166 | -0,0092 |
| ARC-Easy | 0,8022 | 0,8064 | +0,0042 |
| HellaSwag | 0,8319 | 0,8240 | -0,0079 |
| WinoGrande | 0,7127 | 0,7032 | -0,0095 |
| Tamano aproximado | 103,46 GiB | 28,43 GiB | 3,64x |

Resumen del autor: KL frente al gemelo f16 de 0,5492; delta medio de exactitud de -0,0056 (maximo +0,0042, minimo -0,0095); 3 rechazos menos que el f16. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28,43 GiB de pesos mas overhead de contexto y cache KV; con contexto largo puede requerir 30-32 GB o mas.
- GPU recomendadas: una unica H200 (usada por el autor, 143,8 GB) para offload completo con margen amplio; tambien valida en A100 40 GB y H100 80 GB.
- GPU consumer: cabe en RTX 5090 (32 GB) y en configuraciones multi-GPU como 2x RTX 4090 (48 GB combinados) o 2x RTX 3090. No cabe en una unica RTX 4090 (24 GB) sin offload parcial a CPU.
- Opciones de despliegue: llama.cpp y `llama-cpp-python` (soporte nativo GGUF); compatible con Ollama y con servidores basados en llama.cpp. vLLM y TGI requeririan conversion a otro formato.
- Latencia y throughput: no disponible. El autor no publica tokens por segundo; el bajo numero de parametros activos (aproximadamente 3B) sugiere throughput elevado por token, pero no se aportan cifras.

## Comparativa con modelos similares

Comparativa dentro de la propia familia de cuantizaciones del estudio T8, que es la referencia directa disponible:

| Modelo | Tipo | Rechazos /100 | KL vs f16 | PIQA | Tamano | BPW |
|---|---|---|---|---|---|---|
| t8-f16 | f16 | 7 | referencia | 0,8259 | 103,5 GiB | 16,0 |
| t8-q5km | Q5_K_M | 5 | 0,1346 | 0,8232 | 39,2 GiB | 6,07 |
| t8-q4km | Q4_K_M | 5 | 0,2362 | 0,8226 | 34,8 GiB | 5,38 |
| t8-q4km-imatrix | Q4_K_M imatrix | 4 | 0,2522 | 0,8248 | 34,8 GiB | 5,38 |
| t8-q3km (este) | Q3_K_M | 4 | 0,5492 | 0,8166 | 28,4 GiB | 4,40 |
| t8-q2k | Q2_K | 7 | 0,6013 | 0,8107 | 24,9 GiB | 3,85 |
| t9-q4_0-pleq1_0 | Q4_0-PLEQ1_0 | 8 | 0,4875 | 0,8090 | 23,1 GiB | 3,58 |

Frente a modelos de otras familias (Qwen3, Llama, Mistral, etc.) no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no debe desplegarse tal cual en produccion.
- Abliteracion intencionada: la reduccion de rechazos (4/100) implica que el modelo puede generar contenido que el base rechazaria; no debe usarse para producir material danino.
- Deriva de cuantizacion notable: la KL de 0,5492 frente al f16 es la mas alta de las variantes Q3/Q4 del estudio, lo que indica una degradacion distribucional apreciable pese a la estabilidad de los benchmarks.
- Perdida de exactitud: descensos medios de -0,0056 puntos en benchmarks estandar, con caidas de hasta -0,0095 en WinoGrande.
- Idioma: solo se declara ingles; el rendimiento en castellano u otras lenguas no esta documentado y probablemente sea inferior.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- Alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de tasa de alucinacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe el uso del artefacto a fines de investigacion por su naturaleza ablacionada.
- Fecha de publicacion futura (diciembre de 2026): verificar la vigencia de los pines de llama.cpp y de los conjuntos de evaluacion antes de reproducir resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q3km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano f16 T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-f16
- Hermano Q4_K_M T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km
- Hermano Q5_K_M T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q5km
- Hermano Q4_K_M-imatrix T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q4km-imatrix
- Hermano Q2_K T8: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t8-q2k
- Hermano Q4_0-PLEQ1_0 T9: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0
- Dataset de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Papers, blogs o demos adicionales: no disponible en la informacion proporcionada.
