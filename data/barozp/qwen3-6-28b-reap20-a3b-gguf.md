# barozp/Qwen3.6-28B-REAP20-A3B-GGUF

## Resumen

Qwen3.6-28B-REAP20-A3B-GGUF es una coleccion de cuantizaciones GGUF (de BF16 a Q2_K, 12 ficheros) del checkpoint 0xSero/Qwen3.6-28B, una version podada del modelo MoE Qwen/Qwen3.6-35B-A3B. La poda aplica REAP (expert pruning) al 20%, conservando 205 de los 256 expertos enrutados por capa, lo que reduce el total de parametros hasta 28.239.147.648 (~28,2 mil millones). El resultado se distribuye en formato GGUF para su uso con llama.cpp y runtimes compatibles.

El modelo hereda la arquitectura hibrida Gated DeltaNet / full-attention de la familia Qwen3.6, con 40 capas y unos 3 mil millones de parametros activos por token, lo que lo situa en la categoria de MoE disperso de gran contexto. La ventana de contexto del modelo base alcanza los 262.144 tokens, aunque las cuantizaciones GGUF requieren planificar el coste de la cache KV en funcion del contexto efectivo configurado en el runtime.

La relevancia de esta ficha es practica: ofrece niveles de cuantizacion adicionales (Q5_K_S, Q4_K_S, Q3_K_L/M/S, IQ3_XXS y Q2_K) que no estaban disponibles en el repositorio GGUF del autor original, pensados para GPUs y presupuestos de RAM mas modestos. Conviene senalar que el autor no ha medido calidad, velocidad ni memoria pico de ninguno de los ficheros, por lo que las cifras de rendimiento deben tratarse como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Gated DeltaNet / full-attention (40 capas, 256 expertos enrutados, 8 activos por token en el modelo base) |
| Parametros totales | 28.239.147.648 (~28,2 B) tras poda REAP20 |
| Parametros activos | ~3 B (heredado del modelo base Qwen3.6-35B-A3B) |
| Longitud de contexto | 262.144 tokens en el modelo base; contexto efectivo segun configuracion del runtime |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_XXS, Q2_K (12 ficheros) |
| Idiomas soportados | no disponible (la model card solo menciona ingles como idioma verificado de forma parcial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.6-35B-A3B, un transformer MoE hibrido que combina capas Gated DeltaNet con capas de atencion completa, 40 capas en total y 256 expertos enrutados con 8 activos por token (aproximadamente 3 B de parametros activos). Sobre esa base, 0xSero aplica una poda REAP del 20% de los expertos, conservando 205 de 256 por capa y reduciendo el total a ~28,2 B. La model card de origen es ambigua: en una seccion describe el checkpoint como una poda REAP20 pura y en otra, bajo el titulo "Qwen3.6-28B-REAP20-Opus-A3B", como una poda seguida de un ajuste LoRA sobre trazas de razonamiento de Claude Opus. Los metadatos GGUF (`general.name` = "Qwen3.6 28B REAP20 A3B Merged Bf16" y la ruta del dataset de imatrix con `gguf-qwen36-reap20-opus`) apuntan a la segunda interpretacion, aunque el autor no lo verifica sobre los pesos.

Las cuantizaciones se generaron con `llama-quantize` de llama.cpp a partir del BF16 GGUF del repositorio fuente. El fichero BF16 de este repo es byte-identico al de origen (mismo SHA-256, `0463559757a9…`). Solo IQ3_XXS utilizo la imatrix del repositorio fuente (`imatrix.dat`, 256 chunks); los demas niveles muestreados (Q8_0, Q4_K_M, Q3_K_S, Q2_K) no registran imatrix. El entorno de cuantizacion no se documenta mas alla de las rutas `/content/...` en los metadatos, que apuntan a Google Colab. No se aplico calibracion adicional ni se midio KLD, perplejidad ni tareas de evaluacion.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas del modelo base Qwen3.6-35B-A3B.
- Capacidad de razonamiento multi-paso con etiquetas think (segun el modelo base; no verificado en esta cuantizacion).
- Soporte de tool calling / function calling: no verificado en esta cuantizacion; la model card lo lista explicitamente como no medido.
- Capacidades de agente: no verificadas.
- Capacidades multilingues: no verificadas; la model card solo menciona ingles como idioma comprobado de forma parcial y no documenta otros.
- Vision: no disponible; no se incluye fichero mmproj, por lo que no hay entrada de imagen.
- Contexto largo: el modelo base soporta 262.144 tokens, pero el contexto efectivo depende de la cache KV configurada en el runtime y no se ha medido en estos ficheros.

## Casos de uso

- Despliegue en GPU de consumo con Q4_K_M (17,26 GB): permite ejecutar un MoE de ~28 B con ~3 B activos en tarjetas de 24 GB (RTX 3090/4090) dejando margen para cache KV a contextos moderados; adecuado para prototipado local y asistentes personales.
- Servidor OpenAI-compatible con llama-server: el modelo puede exponerse como endpoint `/v1/chat/completions` mediante `llama-server -ngl 99`, integrandose en aplicaciones existentes que ya consumen APIs compatibles con OpenAI sin cambiar el codigo cliente.
- Sustitucion de modelos densos de ~30 B en entornos con RAM limitada: al tener solo ~3 B activos, el coste de computo por token es menor que el de un denso equivalente, lo que resulta util en estaciones de trabajo con CPU y GPU mixtas usando Q3_K_M o IQ3_XXS.
- Experimentacion con modelos podados: util para investigadores que quieran evaluar el impacto de la poda REAP20 frente al Qwen3.6-35B-A3B original en tareas concretas, comparando ficheros Q4_K_M y Q5_K_M del mismo checkpoint.
- Generacion de codigo y texto tecnico en local: el modelo base esta orientado a generacion de texto y codigo; con Q5_K_M (20,16 GB) o Q6_K (23,23 GB) se obtiene mayor fidelidad de pesos para tareas de programacion, siempre que la VRAM lo permita.
- Fine-tuning ligero o evaluacion de calidad: el fichero BF16 (56,53 GB) sirve como referencia para comparar contra las cuantizaciones y para trabajos que requieran pesos sin perdida de cuantizacion, aunque su tamano exige 64 GB o mas de RAM/VRAM.
- Escenarios de contexto largo moderado: con Q4_K_S (16,23 GB) y una cache KV bien dimensionada se pueden mantener conversaciones multi-turno largas, aunque el contexto maximo real no esta medido en esta cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor indica explicitamente que no se midio KLD, perplejidad ni puntuaciones de tareas para ningun fichero, y que la tabla de cifras del modelo fuente contiene celdas vacias (placeholders). Tampoco se midieron velocidad, VRAM/RAM pico, contexto largo, tool calling ni idiomas distintos del ingles.

## Requisitos de hardware

- VRAM/RAM estimada: al menos el tamano del fichero mas la cache KV. Orientativo: Q2_K 10,60 GB; IQ3_XXS 11,15 GB; Q3_K_S 12,41 GB; Q3_K_M 13,69 GB; Q3_K_L 14,79 GB; Q4_K_S 16,23 GB; Q4_K_M 17,26 GB; Q5_K_S 19,55 GB; Q5_K_M 20,16 GB; Q6_K 23,23 GB; Q8_0 30,07 GB; BF16 56,53 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40 GB o H100 para Q6_K, Q8_0 y contextos largos; para BF16 se recomienda A100 80 GB o H100 80 GB, o bien ejecucion en CPU con RAM suficiente.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 12-16 GB (RTX 4070 Ti, 4080) con Q3_K_M, Q3_K_S o IQ3_XXS; en GPUs de 8-10 GB solo con Q2_K y contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y por compatibilidad de formato GGUF, teoricamente LM Studio, Ollama y Jan, aunque la model card indica que no se probaron en ninguno de estos runtimes.
- Latencia y throughput: no disponibles; no se midieron.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.6-28B-REAP20-A3B (este) | ~28,2 B | ~3 B | 262.144 (base) | Apache 2.0 | GGUF | Poda REAP20 de Qwen3.6-35B-A3B; 12 niveles de cuantizacion |
| Qwen/Qwen3.6-35B-A3B (base) | ~35 B | ~3 B | 262.144 | Apache 2.0 | safetensors, GGUF | Sin poda; mas expertos (256) y mayor huella |
| 0xSero/Qwen3.6-28B-GGUF | ~28,2 B | ~3 B | 262.144 (base) | Apache 2.0 | GGUF | Mismo checkpoint; solo BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Otras variantes podadas de Qwen3.6-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible | No comparadas por el autor |

## Limitaciones y advertencias

- Calidad no medida: no se calculo KLD, perplejidad ni puntuacion de tareas para ningun fichero; no hay garantia de que las cuantizaciones conserven la calidad del BF16.
- Comparativas no realizadas: no se comparo con otras builds GGUF del mismo checkpoint ni con otras variantes podadas de Qwen3.6-35B-A3B.
- Ambiguedad en la procedencia: la model card fuente describe el checkpoint como poda REAP20 pura y, en otra seccion, como poda seguida de LoRA sobre trazas de Claude Opus; los metadatos apuntan a la segunda, pero no se verifica sobre los pesos.
- Sin vision: no se incluye fichero mmproj, por lo que no hay entrada de imagen.
- Idiomas: solo se menciona el ingles de forma parcial; no hay datos de rendimiento en castellano ni en otros idiomas.
- Tool calling y agentes: no verificados en esta cuantizacion.
- Contexto largo: el maximo de 262.144 tokens corresponde al modelo base; el contexto efectivo depende de la cache KV y no se ha medido.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B y del checkpoint 0xSero por si anaden restricciones.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se aplican los riesgos generales de los LLM de la familia Qwen.
- Entorno de produccion: al no haberse probado la carga en llama.cpp, LM Studio, Ollama ni Jan, se recomienda validar cada fichero antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen3.6-28B-REAP20-A3B-GGUF
- Checkpoint fuente: https://huggingface.co/0xSero/Qwen3.6-28B
- GGUF del autor fuente: https://huggingface.co/0xSero/Qwen3.6-28B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper de referencia (arXiv 2510.13999): https://arxiv.org/abs/2510.13999
