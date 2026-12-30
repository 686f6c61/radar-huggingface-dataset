# hUh63/Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF

## Resumen

Repositorio de cuantizaciones GGUF publicadas por el usuario hUh63 sobre el modelo base `balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD`, una variante "abliterated" de la familia Nanbeige 4.3 de 3.000 millones de parámetros, ajustada con DPO y LoRA sobre plantilla ChatML. El trabajo no entrena el modelo: genera ficheros GGUF listos para `llama.cpp` con una escalera estándar de cuantizaciones K-quant (Q8_0 hasta Q2_K) y tres variantes propias llamadas DynamicMix, en las que cada matriz de pesos recibe un tipo distinto (Q2_K, IQ3_XXS, IQ4_XS, Q3_K, Q4_K, Q5_K, Q6_K, Q8_0) resuelto por un optimizador que minimiza el error de reconstrucción ponderado por activaciones bajo una restricción de tamano.

La aportación técnica es la matriz de importancia (importance matrix) usada en `llama-quantize --imatrix`, construida con una única pasada limpia sobre un corpus de calibración de 6,0 MiB (2.649 fragmentos de 512 tokens, 1.356.288 tokens en total, incluyendo LM head y los tokens especiales ChatML). Adicionalmente se publica una matriz refinada que sustituye solo las 22 filas `ffn_down.weight` por las de un escaneo mayor de 17,6 MiB (3.603 ventanas de 1.024 tokens, 3,69 millones de tokens), porque el resto de grupos de tensores empeoraba la perplejidad en al menos un corpus.

Es relevante ahora porque demuestra, con perplejidad medida sobre `wikitext-103-raw-v1` test, que una mezcla dinámica de 4,31 bits por peso (21,345 de PPL) se acerca al Q8_0 de referencia (20,645) con casi la mitad de tamano (2,09 GB frente a 4,13 GB), y porque documenta un caso poco habitual: el `Q4_K_M` estándar del repositorio no lleva la matriz de importancia, sino el build vanilla de origen, tras dos re-tests de terceros que detectaron fallos de estructura en llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (arquitectura `nanbeige` en llama.cpp); detalles internos no disponibles |
| Parametros totales | No disponible (el nombre indica 3B; el recuento de parametros del repo aparece sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 524.288 tokens (`nanbeige.context_length` en los metadatos) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_M, Q3_K_S, Q2_K; DynamicMix por tensor con Q2_K, IQ3_XXS, IQ4_XS, Q3_K, Q4_K, Q5_K, Q6_K y Q8_0, en mezclas de 3,61, 4,31 y 5,01 bpw |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en fichero unico (compatible con llama.cpp) |
| Vocabulario | 166.144 tokens, ChatML |
| Tamano del repositorio | 55,1 GB (conjunto completo de ficheros) |

## Arquitectura y entrenamiento

El objeto de esta ficha no es un modelo entrenado desde cero, sino un conjunto de cuantizaciones GGUF derivadas del modelo base `balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD`. Segun las etiquetas del repositorio, ese base procede de un proceso de ajuste con DPO y LoRA sobre la familia Nanbeige 4.3, adopta la plantilla conversacional ChatML y ha sido sometido a una ablación ("abliterated") que elimina la direccion de rechazo del modelo. Los detalles exactos de arquitectura interna (capas, cabezas, dimension oculta, atencion) no estan disponibles en la informacion proporcionada; el modelo declara 166.144 tokens de vocabulario y una longitud de contexto de 524.288 tokens en los metadatos.

La innovacion tecnica del repositorio esta en la pipeline de cuantizacion. La matriz de importancia se obtiene con una sola pasada sobre un corpus de calibracion de 6,0 MiB, con 2.649 fragmentos de 512 tokens (1.356.288 tokens contados una sola vez), procesando la salida y los tokens especiales ChatML (etiquetas think incluidas, segun la model card). Cada fichero de la escalera estandar se produce con `llama-quantize --imatrix`, donde las importancias guian las escalas de bloque de las K-quant. Los tres ficheros DynamicMix asignan, mediante un solver, un tipo de cuantizacion distinto a cada matriz de pesos para minimizar el error de reconstruccion ponderado por activaciones bajo un presupuesto de bits por peso. La matriz refinada sustituye unicamente las 22 filas `ffn_down.weight` por las de un escaneo de 17,6 MiB (3.603 ventanas de 1.024 tokens, 3,69 millones de tokens, con pesos de escaneo `ffn_down` x1,40, `attn_output` x1,15, `ffn_gate` x1,10 y `ffn_up` x1,10), ya que reconstruir todos los niveles con la matriz completa empeoraba la perplejidad (Q4_K_M: en +1,59 %, zh +1,03 %, codigo +0,27 %).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino, con plantilla ChatML y etiquetas think procesadas durante la cuantizacion.
- Codigo y razonamiento, segun el corpus de calibracion refinado, que intercala texto de codigo y razonamiento, dialogo, escritura y libros de texto en ingles y chino.
- Contexto declarado de 524.288 tokens en metadatos, con vocabulario de 166.144 tokens.
- Ajuste DPO y LoRA en el modelo base, orientado a alineamiento conversacional.
- Modo sin rechazo ("abliterated") como rasgo deliberado del base.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni uso de agentes; de hecho, los re-tests de terceros mencionan fallos de estructura en llamadas a herramientas en el Q4_K_M.

## Casos de uso

- Asistente conversacional local en equipos sin GPU dedicada: los ficheros Q3_K_S (1,86 GB) y DynamicMix-3.6bpw (1,75 GB) permiten ejecutar un modelo de 3B en portatiles con 4-6 GB de RAM usando llama.cpp u Ollama, manteniendo una perplejidad de 24,3 y 26,1 respectivamente frente a 20,6 de Q8_0.
- Despliegue en servidores con presupuesto de memoria ajustado: DynamicMix-4.3bpw ocupa 2,09 GB con 4,31 bpw y PPL de 21,345, mucho mas cerca del Q8_0 que el Q3_K_M de 2,02 GB y PPL 22,118, lo que lo hace preferible para servicios de generacion de texto en contenedores.
- Evaluacion comparativa de metodos de cuantizacion: la tabla de perplejidades sobre wikitext-103 test con distintos bits por peso, mas el delta en correlacion en/zh/codigo de las variantes refinadas, sirve como conjunto de referencia para investigar cuantizacion por tensor frente a K-quant homogeneas.
- Aplicaciones bilingues en y zh: el modelo declara ambos idiomas y el corpus de calibracion refinado intercala libros de texto en ingles y chino, lo que favorece tareas de traduccion asistida y generacion de contenido en ambas lenguas.
- Experimentacion con modelos sin rechazo: al tratarse de una variante abliterated con DPO y LoRA, resulta adecuada para investigacion sobre alineamiento, censura y comportamiento conversacional en entornos controlados.
- Inferencia de codigo en editor local: aunque no se documenta tool calling fiable, la presencia de codigo en el corpus de calibracion y el contexto largo declarado permiten autocompletado y explicacion de fragmentos mediante llama.cpp en estaciones de trabajo.
- Prototipado de chat con plantilla ChatML: los tokens especiales ChatML se incluyen en la matriz de importancia, por lo que los ficheros conservan mejor el comportamiento de la plantilla conversacional al cuantizar, algo util para integrar el modelo en pipelines propios que envian `im_start` e `im_end`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son de perplejidad sobre `wikitext-103-raw-v1` test (fuera del conjunto de calibracion), medidos con `llama-perplexity -c 512 --chunks 4 --no-warmup` y cache KV en F16, sobre una muestra de 4 x 512 tokens, valida solo para comparacion relativa.

| Fichero | Tamano | bits/peso | PPL Wikitext-103 test |
|---|---|---|---|
| Q8_0 (referencia) | 4,13 GB | 8,51 | 20,645 |
| Q6_K | 3,19 GB | 6,57 | 20,930 |
| Q5_K_M | 2,78 GB | 5,73 | 20,800 |
| Q5_K_S | 2,74 GB | 5,64 | 20,820 |
| Q4_K_M (upstream vanilla) | 2,57 GB | 4,94 | 20,942 |
| Q4_K_S | 2,33 GB | 4,80 | 20,688 |
| Q3_K_M | 2,02 GB | 4,15 | 22,118 |
| Q3_K_S | 1,86 GB | 3,83 | 24,281 |
| Q2_K | 1,64 GB | 3,37 | 28,332 |
| DynamicMix-3.6bpw | 1,75 GB | 3,61 | 26,114 |
| DynamicMix-4.3bpw | 2,09 GB | 4,31 | 21,345 |
| DynamicMix-5.0bpw | 2,43 GB | 5,01 | 21,107 |

Variantes refinadas (matriz con las 22 filas `ffn_down.weight` sustituidas):

| Fichero | Tamano | bits/peso | PPL en refinada | Delta en / zh / codigo frente a matriz limpia |
|---|---|---|---|---|
| Refined-Q3_K_M | 2,17 GB | 4,15 | 24,581 | -0,11 % / -0,26 % / -0,02 % |
| Refined-DynamicMix-3.6bpw | 1,88 GB | 3,61 | 27,581 | -0,60 % / -0,70 % / -0,46 % |

Las variantes refinadas no regresan en ninguno de los tres corpus y mejoran las pruebas estadisticas de chino y codigo (Q3_K_M: t -1,9 en ingles, t -2,3 en chino; DynamicMix-3.6: t -4,2 en ingles, t -4,0 en chino). Un Q4_K_M con matriz refinada llego a obtener PPL en 23,519 (delta -0,03 % / -0,23 % / -0,09 %, zh t -3,8), pero se retiro tras dos re-tests de terceros que le asignaron 9,0 / 16 y detectaron los mismos fallos de estructura en llamadas a herramientas.

## Requisitos de hardware

- VRAM estimada para inferencia (documento y KV en F16, mas overhead de llama.cpp): Q8_0 en torno a 4,5-5 GB; Q6_K 3,5-4 GB; Q5_K_M 3,1-3,6 GB; Q4_K_M 2,9-3,4 GB; Q4_K_S 2,6-3,1 GB; Q3_K_M 2,3-2,8 GB; Q3_K_S 2,1-2,6 GB; Q2_K 1,9-2,4 GB; DynamicMix-5.0bpw 2,7-3,2 GB, DynamicMix-4.3bpw 2,3-2,8 GB y DynamicMix-3.6bpw 2,0-2,5 GB. Estimaciones derivadas del tamano de fichero, no publicadas por el autor.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB (RTX 3060, RTX 4060, RTX 2070) para Q3 y Q4; los ficheros de 1,6-2,1 GB caben en tarjetas de 4 GB y en Apple Silicon con memoria unificada de 8 GB o mas, ejecutando con controladores de chat de llama.cpp, Ollama o LM Studio.
- GPU de datacenter recomendadas: A100, H100, L40S o L4 para servir lotes concurrentes; una RTX 4090 o RTX 4080 permite cargar Q8_0 completo con margen amplio.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) y `llama-quantize` para reproducir la cuantizacion; Ollama u otros wrappers compatibles con GGUF; el repositorio lleva la etiqueta `endpoints_compatible` y pipeline `text-generation`. No se mencionan vLLM ni TGI con soporte para la arquitectura `nanbeige`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El contexto declarado de 524.288 tokens aconseja cuantizar tambien la cache KV (por ejemplo, Q8_0 o Q4) para no agotar la memoria en secuencias muy largas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos GGUF en la informacion proporcionada para construir una comparativa numerica fiable. La comparacion interna entre variantes del propio repositorio es la siguiente:

| Variante | Tamano | bits/peso | PPL | Nota |
|---|---|---|---|---|
| Q8_0 | 4,13 GB | 8,51 | 20,645 | Referencia de 8 bits |
| DynamicMix-5.0bpw | 2,43 GB | 5,01 | 21,107 | Cerca de Q4/Q5 K con menor tamano que Q5_K_M |
| DynamicMix-4.3bpw | 2,09 GB | 4,31 | 21,345 | Mejor relacion PPL/tamano por debajo de 3 GB |
| Q3_K_M | 2,02 GB | 4,15 | 22,118 | Peor que DynamicMix-4.3bpw con tamano similar |
| DynamicMix-3.6bpw | 1,75 GB | 3,61 | 26,114 | Mejor que Q2_K (28,332) con +0,11 GB |
| Q4_K_M vanilla | 2,57 GB | 4,94 | 20,942 | Sin importancias; fallos reportados en tool calling |

Como alternativas de la misma categoria (modelos conversacionales de ~3B en GGUF, como Llama 3.2 3B, Qwen2.5 3B o Phi-3.5 mini): no disponible en la informacion proporcionada; no se aportan numeros de comparacion externos.

## Limitaciones y advertencias

- El modelo base es "abliterated": la ablación de la direccion de rechazo reduce las negativas del modelo y puede facilitar contenido no deseado; requiere filtros y politicas de uso adecuadas en produccion.
- El Q4_K_M estandar del repositorio (2,57 GB, PPL 20,942) NO usa la matriz de importancia: desde el 30 de diciembre de 2026 carga el build vanilla de origen. Los re-tests de terceros documentados en la model card le asignaron 9,0 / 16 y fallos de estructura en llamadas a herramientas. Si se necesita Q4_K_M con importancias, no esta publicado actualmente (el refinado se retiro).
- Riesgo de alucinacion no cuantificado: no hay benchmarks de verdad, seguimiento de instrucciones ni evaluaciones de tool calling publicados; los datos de perplejidad proceden de solo 4 x 512 tokens, por lo que la PPL relativa no garantiza calidad en tareas largas o agenticas.
- Cobertura linguistica limitada a ingles y chino; no se documenta calidad en castellano ni en otros idiomas.
- La longitud de contexto de 524.288 tokens es un valor de metadatos y no se demuestra rendimiento a esa longitud; la cache KV en F16 a tales longitudes puede consumir decenas de gigabytes.
- La licencia Apache-2.0 del repositorio de cuantizaciones es permisiva para uso comercial, pero las caracteristicas del modelo base (DPO, LoRA, abliteration) y posibles condiciones de los creadores originales de Nanbeige no estan detalladas en la informacion disponible; conviene verificar la licencia del base antes de uso comercial.
- El recuento de parametros del repositorio aparece sin verificar y el tamano total de 55,1 GB corresponde al conjunto completo de ficheros, no a la huella en memoria de una unica cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hUh63/Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD
- Repositorio llama.cpp: no disponible (no se incluye enlace en la informacion proporcionada)
- Paper, blog, demo o repositorio adicionales: no disponible
