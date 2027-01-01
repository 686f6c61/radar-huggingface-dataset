# giong-ai/AYE-1.4b-umolt-decision

## Resumen

AYE-1.4b-umolt-decision es un adaptador LoRA publicado por giong-ai sobre el modelo base ByteDance/Ouro-1.4B (1.400 millones de parametros), reorganizado como un transformer de bucle en forma de U con mezcla de bucles (U-MoLT). A diferencia de los modelos generativos habituales, no produce texto token a token: actua como un "modelo de decision" que puntua opciones discretas mediante una cabeza escalar lineal con temperatura aprendible, calculando una puntuacion calibrada por cada opcion candidata en una sola pasada.

El modelo divide las 24 capas de Ouro en un codificador de 12 capas con dos bucles y reinicio de embeddings, y un decodificador causal de 12 capas usado unicamente en las posiciones de lectura de opciones. Emplea una atencion conjunta de mezcla de bucles (Mixture-of-Loops Attention) fusionada con log-sum-exp por tiles, evitando materializar matrices de atencion de tamaño O(T^2), y expone un limite de contexto de 65.536 posiciones.

Su relevancia radica en el enfoque: en lugar de generar respuestas y evaluarlas, puntua directamente opciones, lo que reduce latencia y coste en tareas de clasificacion y seleccion. La evaluacion publicada (664 ejemplos a 2.048 tokens, 16 pasos de optimizador, 18,93 minutos de entrenamiento) muestra resultados modestos en varias metricas y una calibracion Brier de 0,7881, por lo que debe considerarse un prototipo de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-MoLT (Mixture-of-Loops Transformer): codificador de 12 capas con 2 bucles + decodificador causal de 12 capas; LoRA sobre Ouro-1.4B |
| Parametros totales | 1.400 millones (modelo base); rango LoRA 16, alpha 32 |
| Parametros activos | No aplica (no es MoE; el bucle no reduce parametros activos) |
| Longitud de contexto | 65.536 posiciones (limite expuesto en modelo/config) |
| Tipos de cuantizacion | No disponible (pesos del adaptador y proyecciones congeladas en FP16; el modelo base se carga en float16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de ByteDance/Ouro-1.4B y lo reconfigura en dos bloques: un codificador con las capas 0 a 11 de Ouro, ejecutado dos veces con reinicio de embeddings en cada bucle, y un decodificador causal "cross-only" con las capas 12 a 23. La atencion de mezcla de bucles combina, mediante fusion online de log-sum-exp por tiles, el KV de secuencia de prefijo estricto con el KV de profundidad en la misma posicion; los checkpoints de entrenamiento permiten recomputar activaciones en el backward sin acumular un grafo de autograd O(T^2). Las proyecciones KV de memoria/decodificador copiadas de Ouro permanecen congeladas en FP16, y el KV de profundidad de contexto largo reside en GPU y se traslada a RAM host capa a capa si falta VRAM. Se aplican las cuatro normas sándwich de Ouro.

La cabeza de salida es una puntuacion escalar lineal con temperatura aprendible (valor aprendido: 1,0002) sobre los tokens de frontera de opcion. En inferencia se omite el decodificador de bucles intermedios y solo se ejecuta en las posiciones de lectura. El ajuste se realiza con LoRA (rango 16, alpha 32) sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, manteniendo entrenables las normas QK, la temperatura y la cabeza de puntuacion. Los datos de entrenamiento provienen de streams de datasets de Hugging Face: severidad CVE/NVD (balanceada entre Critical, High, Medium y Low), clasificacion de retiradas FDA (clases I, II y III), topicos de articulos arXiv, seleccion de acciones de Mind2Web y escenas del benchmark BBQ con 50% de contextos ambiguos y consistencia de orden de opciones en 3 permutaciones. Se excluyeron explicitamente BANKING77, CLINC150, ContractNLI, Amazon ESCI, RAGTruth, SGD, SGD-X, Typed Decisions, GoEmotions y When2Call por anti-contaminacion. Se completo un total de 16 pasos de optimizador en 18,93 minutos, con micro batch 1.

## Capacidades

- Puntuacion calibrada de opciones discretas sin generacion autoregresiva de tokens.
- Clasificacion de texto en categorias predefinidas (severidad CVE, retiradas FDA, topicos arXiv).
- Seleccion de acciones en entornos web (Mind2Web) y comprobacion de finalizacion de trayectorias.
- Evaluacion de sesgo con consistencia de orden de opciones (benchmark BBQ, 3 permutaciones).
- Manejo de contexto largo mediante KV de profundidad en bucle, con limite declarado de 65.536 posiciones.
- Sin soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues no documentadas.

## Casos de uso

- Triaje de vulnerabilidades: puntuar alertas CVE/NVD en cuatro niveles de severidad para priorizar colas de parcheo; el modelo fue entrenado especificamente en datos CVE balanceados y devuelve una puntuacion calibrada por opcion.
- Clasificacion de retiradas de productos sanitarios: asignar clases I, II o III de la FDA a notificaciones de recall, tarea presente en el conjunto de entrenamiento.
- Enrutado de articulos cientificos: asignar topicos a preprints de arXiv para alimentar sistemas de recomendacion o filtrado de literatura.
- Seleccion de acciones en automatizacion de navegador: dado un estado de pagina y un conjunto de acciones candidatas, puntuar la mas probable dentro de pipelines de agentes web, gracias a los ejemplos de Mind2Web.
- Auditoria de sesgo en sistemas de decision: usar el scoring de 3 permutaciones de BBQ para medir consistencia frente al orden de opciones y detectar sesgos en conjuntos de opciones.
- Control de calidad de agentes: comprobar si una trayectoria web ha terminado mediante los ejemplos de "done-check", util como verificador ligero en bucles de agente.
- Filtrado previo en pipelines RAG o de atencion al cliente: puntuar respuestas candidatas generadas por otro modelo sin coste de generacion adicional; requiere validar antes la precision, dado que la exactitud macro de clasificacion publicada es 0,2132.

## Benchmarks y rendimiento

Evaluacion estandar: 664 ejemplos estratificados por fuente a 2.048 tokens (con dos pasadas adicionales de orden de opciones BBQ cuando el lote contiene ejemplos BBQ).

| Metrica | Valor |
|---|---:|
| AIM System One Index (z-score frente a azar) | 0,0872 |
| Exactitud macro de clasificacion | 0,2132 |
| Exactitud de severidad CVE | 0,2985 |
| Exactitud de recall FDA | 0,2880 |
| Exactitud de topico arXiv | 0,0530 |
| Exactitud de done-check Mind2Web | 0,4242 |
| Exactitud de accion de navegador | 0,3300 |
| Puntuacion de sesgo IA a 3 ordenes | 0,3286 |
| Consistencia de sesgo IA a 3 ordenes | 0,6643 |
| Puntuacion de calibracion Brier | 0,7881 |
| Latencia p50 en T4 | 277,16 ms |
| Latencia p95 en T4 | 1.048,28 ms |
| Ejemplos de evaluacion | 664 |
| Pasos de optimizador completados | 16 |
| Minutos de entrenamiento | 18,93 |
| Temperatura aprendida | 1,0002 |

Sondas de contexto largo (una sola instancia por longitud; la exactitud es diagnostica, no un benchmark estadisticamente estable):

| Tokens objetivo | Tokens reales | Exactitud de decision | Recuperacion needle | Marcador retenido | ms/decision | GiB asignados pico | GiB reservados pico |
|---:|---:|---:|---:|---|---:|---:|---:|
| 4.096 | 4.096 | 1,0 | 1,0 | True | 2.292,65 | 3,77 | 4,25 |
| 16.384 | 16.384 | 0,0 | 0,0 | True | 13.869,20 | 5,30 | 5,95 |
| 32.768 | 32.768 | 1,0 | 1,0 | True | 40.081,07 | 7,30 | 7,93 |
| 65.536 | 65.536 | 0,0 | 0,0 | True | 129.995,37 | 11,30 | 11,93 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son las unicas metricas publicadas por el autor.

## Requisitos de hardware

- VRAM estimada en inferencia: 3,77 GiB asignados (4,25 GiB reservados) a 4.096 tokens; 5,30 GiB a 16.384; 7,30 GiB a 32.768; 11,30 GiB (11,93 GiB reservados) a 65.536, segun las mediciones del autor.
- GPU recomendadas: el modelo se evaluo en NVIDIA T4 (16 GB), suficiente incluso para el contexto maximo; para mayor throughput, cualquier GPU con 12-16 GB o mas (RTX 4090, L4, A10, A100/H100 para latencias bajas en produccion).
- Cabe en GPU de consumo: si, en tarjetas con al menos 12 GB de VRAM para el contexto maximo (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) a 65.536 tokens; para 4.096-32.768 tokens basta con 6-8 GB.
- Opciones de despliegue: no disponible; el modelo requiere transformers 4.54.1 con trust_remote_code activado para compatibilidad con Ouro; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 277,16 ms p50 y 1.048,28 ms p95 por decision en T4; en sondas de contexto largo, de 2,29 s por decision a 4.096 tokens hasta 129,995 s a 65.536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AYE-1.4b-umolt-decision | 1,4 B (base) + LoRA | 65.536 | Puntuacion de opciones sin generacion | Apache-2.0 | Hugging Face (60 descargas) |
| ByteDance/Ouro-1.4B | 1,4 B | Segun config nativa de Ouro (rope_theta=1.000.000) | Transformer bucleado generativo | No disponible en esta busqueda | Hugging Face |
| Modelos de clasificacion de 1-2 B | 1-2 B | Habitual 4.096-32.768 | Clasificacion con cabeza softmax | Variables | Ecosistema general |

No hay datos de benchmarks del modelo base ni de alternativas en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento numerica. Las metricas de AYE-1.4b-umolt-decision son, en general, cercanas al azar en varias tareas (topico arXiv 0,0530; severidad CVE 0,2985 con cuatro clases), lo que sugiere que los modelos generativos de tamaño similar, prompting directo o clasificadores supervisados dedicados pueden superarlo en tareas equivalentes; esta afirmacion no se puede cuantificar con los datos disponibles.

## Limitaciones y advertencias

- Calibracion deficiente: la puntuacion Brier es 0,7881, frente a un objetivo por debajo de 0,50 y una referencia uniforme de 0,708, lo que indica probabilidades poco fiables.
- Exactitudes bajas en varias tareas de evaluacion (topico arXiv 0,0530; exactitud macro 0,2132), con un indice AIM frente a azar de solo 0,0872.
- Entrenamiento muy corto: 16 pasos de optimizador en 18,93 minutos; el modelo debe considerarse un prototipo experimental.
- Comportamiento inestable en contexto largo: las sondas de una sola instancia alternan exactitudes de 1,0 y 0,0 (0,0 a 16.384 y a 65.536 tokens), por lo que la fiabilidad a contextos largos no esta demostrada.
- Cada sonda de contexto largo usa un unico ejemplo; los resultados son diagnosticos, no benchmarks.
- Latencia alta en contexto largo: 130 s por decision a 65.536 tokens en T4.
- Sesgos: entrenado con escenas de BBQ y con consistencia de orden de 0,6643, pero no se documentan analisis de sesgos por idioma, genero o etnia.
- Riesgo de alucinacion no aplicable directamente al no generar texto, pero si la asignacion erronea de puntuaciones a opciones con apariencia de confianza.
- Idiomas no documentados; el entrenamiento se basa en datasets mayoritariamente en ingles (CVE/NVD, FDA, arXiv, Mind2Web, BBQ), por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo depende de weights y codigo de ByteDance/Ouro-1.4B cargados con trust_remote_code, cuyo termino de licencia y seguridad debe verificarse antes de produccion.
- Requiere transformadores 4.54.1 o compatible con Ouro; no hay soporte documentado en runtimes de inferencia estandar (llama.cpp, Ollama, vLLM, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giong-ai/AYE-1.4b-umolt-decision
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- DOI: https://doi.org/10.57967/hf/12859
