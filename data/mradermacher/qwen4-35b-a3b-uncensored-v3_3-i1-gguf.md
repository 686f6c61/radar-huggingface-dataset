# mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-i1-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3-i1-GGUF es una cuantizacion GGUF del modelo InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3, un fine-tune sin censura (uncensored) de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de quants GGUF con metodologia imatrix, que ofrece este modelo en un amplio abanico de tipos de cuantizacion desde Q2_K hasta Q6_K.

El modelo base declara 56.376.690.560 parametros totales en safetensors (aproximadamente 56,4 mil millones), aunque su nombre comercial indica 35B-A3B, lo que sugiere una arquitectura MoE con unos 35 mil millones de parametros en el modelo y alrededor de 3 mil millones activos por token. Esta discrepancia entre el nombre y el recuento real de safetensors debe tenerse en cuenta al planificar el despliegue, ya que el peso real en disco y en memoria es considerablemente mayor que el que sugiere el nombre.

La relevancia de esta ficha radica en que combina dos factores poco habituales: por un lado, un modelo de gran tamano con arquitectura MoE eficiente en computo por token; por otro, una version sin censura que elimina las capas de rechazo del modelo original, lo que lo hace atractivo para investigacion sobre alineamiento, red teaming y generacion de contenido sin restricciones, pero tambien conlleva riesgos importantes que se detallan en la seccion de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun el nombre del modelo base (35B-A3B) |
| Parametros totales | 56.376.690.560 (~56,4 mil millones, segun safetensors) |
| Parametros activos | ~3 mil millones (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | ingles (segun la model card del base); no disponibles en la ficha del quant |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors/bf16 |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de la familia Qwen4 con arquitectura Mixture of Experts. El sufijo 35B-A3B del nombre indica que el modelo tiene aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token, lo que reduce el coste computacional por token en comparacion con un modelo denso del mismo tamano. No obstante, el recuento real de parametros en safetensors asciende a 56,4 mil millones, por lo que el nombre comercial no coincide con el total almacenado; esto es habitual en modelos MoE donde el nombre refleja una convencion del autor y no el recuento exacto de tensores.

La model card del quant no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo etapas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del fine-tune sin censura mas alla de su proposito declarado. El proceso de cuantizacion de mradermacher emplea imatrix (matriz de importancia) para mejorar la calidad de los quants de baja precision, y ofrece tanto quants estaticos como dinamicos. La model card indica que los ficheros mmproj (proyeccion multimodal) del modelo de vision, si existen, se encuentran en el repositorio estatico, lo que sugiere que el modelo base podria tener capacidades de vision, aunque no se confirma en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Generacion de contenido sin las capas de rechazo del modelo original (uncensored), lo que permite respuestas sobre temas que el modelo base rechazaria.
- Posible soporte de vision si el modelo base incorpora proyeccion multimodal (mmproj), aunque no confirmado en la informacion disponible.
- Capacidad de razonamiento y generacion de codigo heredada del modelo base Qwen4, sin datos de benchmark que la cuantifiquen.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles; no se confirman otros idiomas.

## Casos de uso

- Investigacion sobre alineamiento y red teaming: el modelo permite generar respuestas sin rechazo, lo que lo hace util para estudiar los limites de los sistemas de seguridad y para construir conjuntos de datos de ataques y defensas en entornos controlados.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles sin las interrupciones habituales de los modelos alineados, usando los quants Q4_K_M o Q5_K_M para equilibrar calidad y coste.
- Despliegue en hardware de consumo: gracias a los quants i1-Q4_K_S (35,3 GB) e i1-Q4_K_M (36,7 GB), el modelo puede ejecutarse en estaciones de trabajo con 48 GB de VRAM o en configuraciones con offload a RAM, algo inviable con el modelo base en bf16.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 14 tipos de quant mas el fichero imatrix, lo que permite medir el impacto de la cuantizacion en la calidad de un modelo MoE de gran tamano en tareas concretas.
- Experimentacion con arquitecturas MoE: el modelo sirve para estudiar el comportamiento de un MoE de ~56 mil millones de parametros con ~3 mil millones activos en tareas de generacion de texto, midiendo latencia y calidad frente a modelos densos equivalentes.
- Prototipado de asistentes conversacionales especializados: en entornos donde se requiere un asistente sin filtros de contenido (por ejemplo, simulacion de personajes o escritura tecnica sensible), el modelo puede integrarse via llama.cpp u Ollama con los quants Q4 o Q5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~25,7 GB (i1-Q2_K) hasta ~51,8 GB (i1-Q6_K); el quant recomendado i1-Q4_K_M ocupa 36,7 GB y el i1-Q4_K_S 35,3 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada 48 GB para los quants altos (Q5, Q6); RTX 4090 24 GB no es suficiente para ningun quant completo y requeriria offload parcial a RAM.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB; si en configuraciones con dos GPUs de 24 GB (48 GB) para los quants Q4_K_S y Q4_K_M, o mediante offload a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, pero el quant GGUF esta pensado para llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3 (este quant) | ~56,4 B totales, ~3 B activos | no disponible | apache-2.0 | GGUF (i1) | Fine-tune sin censura, vision posible |
| Qwen4-35B-A3B (base, sin uncensored) | ~35 B nominales | no disponible | no disponible | safetensors | Modelo original alineado |
| InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3 (base del quant) | ~56,4 B totales | no disponible | apache-2.0 | safetensors/bf16 | Modelo sin cuantizar, requiere ~112 GB en bf16 |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre si.

## Limitaciones y advertencias

- Modelo sin censura: elimina las capas de rechazo del modelo original, por lo que puede generar contenido danino, ofensivo o ilegal; su uso en produccion exige filtros y supervision adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede inventar hechos, citas o codigo incorrecto.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen4, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Limitaciones de idioma: la model card solo declara ingles; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el caracter uncensored del modelo puede contravenir politicas de plataformas o normativas locales; la responsabilidad legal recae en el desplegador.
- Discrepancia de parametros: el nombre indica 35B pero safetensors muestra 56,4 B; planificar el hardware segun el recuento real, no segun el nombre.
- Contexto no documentado: se desconoce la longitud de contexto soportada, lo que impide garantizar conversaciones largas o tareas de retrieval.
- Cuantizacion agresiva: los quants por debajo de Q4 (Q2_K, Q3_K) degradan la calidad de forma notable; para produccion se recomienda Q4_K_M o superior.

## Enlaces

- Repositorio Hugging Face del quant: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-i1-GGUF
- Modelo base: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Quants estaticos: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Uncensored-v3_3-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Uncensored-v3_3-i1-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
