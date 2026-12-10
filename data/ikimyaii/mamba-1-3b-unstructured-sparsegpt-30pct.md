# ikimyaii/Mamba-1.3B-unstructured-SparseGPT-30pct

## Resumen

Mamba-1.3B-unstructured-SparseGPT-30pct es una variante podada del modelo base fla-hub/mamba-1.3B-100B, un modelo de lenguaje de arquitectura Mamba (space state model, SSM) con 1.334.740.992 parametros. Lo publica el usuario ikimyaii en Hugging Face y su proposito es servir como linea base de modelos con dispersion no estructurada al 30%, generados con el codigo oficial de SparseGPT en modo one-shot, es decir, sin reentrenamiento posterior. El resultado es un checkpoint que conserva aproximadamente el 70% de los pesos de las capas lineales internas de cada bloque Mamba.

La relevancia de esta ficha es metodologica: demuestra que es posible aplicar poda no estructurada a una arquitectura SSM (no solo a transformers) manteniendo la calidad casi intacta. Segun los datos del autor, la perplejidad en WikiText-2 pasa de 10,03 a 10,35 y en C4 de 14,12 a 14,53, mientras la precision zero-shot media en lm-evaluation-harness apenas baja de 0,4350 a 0,4338. La dispersion medida sobre los pesos finales es de 0,2940.

El modelo esta pensado para investigadores que estudian compresion de modelos, comparativas de poda estructurada frente a no estructurada y el comportamiento de los SSM bajo regimenes de dispersion. No es un modelo de produccion: no tiene model card de uso, no declara licencia y acumula cero descargas, lo que refleja su caracter experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (space state model, SSM selectivo) |
| Parametros totales | 1.334.740.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base se entrena con secuencias de 2.048 tokens; el maximo no se declara) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 y safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (el modelo base se entrena sobre datos en ingles, principalmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dispersion | 30% no estructurada (medida real 0,2940) |
| Modelo base | fla-hub/mamba-1.3B-100B |
| Tamano del repo | 2,7 GB |

## Arquitectura y entrenamiento

El modelo base es un Mamba-1.3B entrenado sobre 100.000 millones de tokens (de ahi el sufijo 100B en el identificador) y publicado por el proyecto flash-linear-attention (fla-hub). Mamba sustituye la atencion por un SSM selectivo con estado recurrente, lo que da complejidad lineal en la longitud de secuencia frente a la cuadratica de los transformers. Cada bloque Mamba contiene proyecciones lineales (in_proj, x_proj, out_proj) ademas de dt_proj, conv1d, A_log y D.

La poda se aplica con el codigo oficial de SparseGPT (repositorio IST-DASLab/sparsegpt, commit 147d215, modo fasterprune), con bloques de 128 columnas y damping 0,01. El proceso es one-shot: no hay reentrenamiento ni ajuste fino posterior. La calibracion usa 128 secuencias de C4 de 2.048 tokens con semilla 0, y cada bloque se calibra sobre las salidas de los bloques ya podados anteriores, replicando el esquema de los drivers oficiales. El autor aporta codigo nuevo para recorrer las capas de Mamba, ya que los drivers oficiales solo cubren OPT y LLaMA; la matematica de poda es la oficial.

Se podan todas las capas lineales internas de los bloques (in_proj, x_proj, out_proj); dt_proj se mantiene densa (aproximadamente el 2% de los pesos lineales de cada bloque), igual que conv1d, A_log y D. Embeddings y lm_head permanecen densos. El umbral de poda es unico por bloque de 128 columnas, por lo que las filas acaban con distinto numero de valores no nulos: en las 192 capas podadas, la fila mas densa tiene de media 1,14 veces los no nulos de la fila media (peor capa: 1,37 veces). Los pesos se podan en bfloat16 y el proceso completo tarda 5,3 minutos en una A100 de 40 GB.

## Capacidades

- Generacion de texto autoregresiva: al ser una variante podada del modelo base, conserva la capacidad de continuar texto y responder prompts, aunque no se documentan capacidades especificas en la model card.
- Razonamiento y conocimiento general limitados: la precision zero-shot media en lm-evaluation-harness es de 0,4338, coherente con un modelo de 1,3B parametros entrenado sobre 100B tokens.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el entrenamiento del modelo base se centra en ingles.
- No dispone de modo thinking, vision ni audio.
- No es un modelo instruct ni chat: no se ha aplicado RLHF, DPO ni ajuste de instrucciones.

## Casos de uso

- Investigacion en compresion de modelos: sirve como referencia cuantitativa para medir el coste de la poda no estructurada al 30% en arquitecturas SSM, comparando perplejidad y tareas zero-shot frente al modelo denso.
- Estudio de la interaccion entre dispersion y arquitectura: permite analizar si los SSM toleran mejor la poda que los transformers equivalentes, dado que la caida de precision media es de solo 0,0012 puntos.
- Linea base para metodos de poda estructurada: el autor lo presenta explicitamente como baseline frente a los modelos EHWS de su misma cuenta, de modo que se puede comparar dispersion no estructurada contra estructurada con el mismo protocolo.
- Evaluacion de robustez de la calibracion: al usar 128 secuencias de C4 con semilla 0, es util para reproducir y contrastar variantes del algoritmo SparseGPT en capas Mamba.
- Analisis de desequilibrio de filas: la dispersion por fila no es uniforme (hasta 1,37 veces la media en la peor capa), lo que permite estudiar el impacto de este desequilibrio en el rendimiento y en posibles kernels de inferencia dispersa.
- Docencia y experimentacion en tecnicas de pruning: el proceso completo tarda 5,3 minutos en una A100 40 GB, lo que lo hace asequible para practicas de laboratorio sobre poda one-shot.
- Pruebas de pipelines de evaluacion: util para validar flujos con lm-evaluation-harness y ELSA sobre modelos SSM podados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Perplejidad con el protocolo de evaluacion de ELSA (conjuntos de test WikiText-2 y C4, formula propia), en bfloat16 porque Mamba desborda en fp16:

| Modelo | WikiText-2 | C4 |
|---|---|---|
| Denso (base) | 10,03 | 14,12 |
| Este modelo (30% podado) | 10,35 | 14,53 |

Precision zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2329 | 0,2381 |
| arc_easy | 0,5644 | 0,5572 |
| boolq | 0,6040 | 0,6058 |
| hellaswag | 0,3898 | 0,3853 |
| openbookqa | 0,1980 | 0,1960 |
| rte | 0,5343 | 0,5271 |
| winogrande | 0,5217 | 0,5272 |
| Media | 0,4350 | 0,4338 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,7 GB solo para pesos, mas estados de activacion y cache de estado recurrente; en la practica, entre 4 y 6 GB con batch pequeno.
- GPU recomendadas: A100 40 GB (usada por el autor para la poda), H100 y cualquier GPU con soporte bfloat16 (Ampere en adelante).
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 8 GB o mas en bfloat16; en fp16 puede haber desbordamiento segun el autor, por lo que conviene bfloat16.
- Opciones de despliegue: AutoModelForCausalLM.from_pretrained con la libreria flash-linear-attention instalada (import fla). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF, llama.cpp y Ollama no son viables sin conversion previa.
- Latencia y throughput: no disponibles. La complejidad lineal de Mamba sugiere buen escalado en secuencias largas, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Mamba-1.3B-unstructured-SparseGPT-30pct | 1.334.740.992 (30% disperso) | no disponible | no disponible | Experimental, 0 descargas |
| fla-hub/mamba-1.3B-100B (base denso) | 1.334.740.992 | no disponible | no disponible | Modelo de referencia del proyecto fla-hub |
| Modelos EHWS del mismo autor | no disponible | no disponible | no disponible | Baseline estructurado citado en la model card |
| Transformers densos de ~1,3B (p. ej. familia LLaMA pequena) | ~1,3B | 2.048-4.096+ | variable | Alternativa de arquitectura, no directamente comparable en rendimiento sin datos |

La comparacion cuantitativa solo es posible contra el modelo base denso, para el que se dispone de perplejidad y zero-shot. Para el resto de alternativas no hay datos publicados en la informacion disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el modelo base antes de cualquier despliegue.
- Modelo experimental sin model card de uso: no hay instrucciones de despliegue, limitaciones declaradas ni garantias de soporte.
- Sin ajuste de instrucciones ni RLHF: no es adecuado como asistente conversacional directo.
- Riesgo de alucinacion: inherente a un modelo de 1,3B entrenado sobre 100B tokens, agravado por la falta de evaluacion especifica de factualidad.
- Sesgos: no documentados; el modelo base se entrena sobre datos fundamentalmente en ingles y puede heredar sesgos de ese corpus.
- Idiomas: no se declara soporte multilingue; el rendimiento fuera del ingles es incierto.
- Contexto: no se declara la longitud maxima; el entrenamiento usa secuencias de 2.048 tokens, por lo que contextos mas largos pueden degradar la calidad.
- Dispersion no uniforme por fila: el umbral por bloque de 128 columnas produce filas con distinto numero de no nulos (hasta 1,37 veces la media en la peor capa), lo que complica el uso de kernels dispersos optimizados y puede generar desequilibrios de rendimiento.
- fp16 no recomendado: el autor indica que Mamba desborda en fp16; usar bfloat16.
- Requiere la libreria flash-linear-attention: sin ella, la carga con AutoModelForCausalLM puede fallar.
- Cero descargas y cero likes: no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/Mamba-1.3B-unstructured-SparseGPT-30pct
- Modelo base: https://huggingface.co/fla-hub/mamba-1.3B-100B
- Codigo oficial de SparseGPT: https://github.com/IST-DASLab/sparsegpt (commit 147d215)
- Proyecto flash-linear-attention: no disponible en la informacion proporcionada
- Protocolo de evaluacion ELSA: no disponible en la informacion proporcionada
