# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF es una coleccion de cuantizaciones GGUF del modelo Swift-Qwen4-35B-A3B-LiberShift, un post-entrenamiento de Qwen4-35B-A3B realizado por UkisAI (ukisai/Swift-Qwen4-35B-A3B) al que akumaburn ha eliminado deliberadamente la alineacion de seguridad (abliterated) y sobre el que ha aplicado una refinacion de cuantizacion denominada MACaQ-R. Se trata de un modelo MoE (Mixture of Experts) multimodal con 56.376.690.560 parametros totales en pesos turbulentos BF16 y, segun el nombre, 35B de parametros con 3B activos, orientado a generacion de texto, razonamiento y comprension de imagen.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion (MACaQ-R) que refina los codigos de peso dentro de cada bloque contra activaciones de calibracion, reduciendo a la mitad el coste de perplejidad de la cuantizacion (Q4_K_M pasa de +1,6% a +0,7% de perplejidad frente a BF16); por otro, advierte de que es un artefacto de investigacion sin alineacion de seguridad y con restricciones explicitas de uso.

El repositorio ocupa 972,5 GB, incluye un proyector de vision separado (`mmproj`), una cabecera de borrador MTP para decodificacion especulativa y una tabla de embeddings n-grama (PLE/engram). Su licencia declarada es Apache-2.0, aunque la model card lo etiqueta como "research-only".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nombre: 35B totales / 3B activos), multimodal image-text-to-text, con cabecera MTP y embeddings n-grama (PLE) |
| Parametros totales | 56.376.690.560 (pesos BF16 según metadatos del Hub); ~35B equivalentes de parametros del modelo |
| Parametros activos | ~3B (según el nombre "A3B"; no confirmado en la model card) |
| Longitud de contexto | 32.768 tokens (configuración de medición `-c 32768`); no se declara máximo oficial |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, IQ3_M, Q3_K_S, IQ3_XXS, Q2_K, IQ2_M (todos los K/IQ refinados con MACaQ-R salvo Q8_0), plus proyector mmproj F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (la model card lo etiqueta como research-only) |
| Formato de pesos | GGUF (llama.cpp), múltiples ficheros por shard; proyector de visión en GGUF F16; tabla engram Q8_0 |

## Arquitectura y entrenamiento

El modelo base es Swift-Qwen4-35B-A3B, un post-entrenamiento de Qwen4-35B-A3B desarrollado por UkisAI. Segun el nombre y las etiquetas (`qwen4_moe`, `moe`, `mtp`), se trata de un transformer MoE con 35B de parametros totales y 3B activos, dotado de una cabecera MTP (Multi-Token Prediction) que permite decodificacion especulativa auto-documentada mediante `--spec-type draft-mtp` en llama.cpp. Tambien incorpora una tabla de embeddings n-grama (PLE, engram) cuyos 20,5B parametros (11,5-22 GB dentro de cada fichero) se usa como lookup de entrada en memoria del host mediante memory-mapped, no en GPU. La parte de vision se resuelve con un proyector separado (`mmproj-...-F16.gguf`, 0,90 GB).

Sobre ese modelo, akumaburn aplica una edicion de rechazo (LiberShift) que elimina la alineacion de seguridad. El BF16 de origen fue reajustado para modo razonamiento el 2026-12-26; estos GGUFs derivan de la revision `62e2d91`, que es la mejor con el pensamiento desactivado (6 rechazos reales por 100 frente a 7, y 6 por 300 en held out frente a 19) pero la peor con razonamiento activo (29 por 100 frente a 2). Todas las cifras de rechazo se midieron con el pensamiento desactivado.

La innovacion tecnica principal es MACaQ-R, una extension del metodo MACaQ de Huawei CSL: re-elige los codigos de peso dentro de cada bloque contra activaciones de calibracion para acercar las salidas del modelo cuantizado a las del modelo BF16. La refinacion reduce aproximadamente a la mitad el coste de perplejidad: Q4_K_M pasa de +1,6% a +0,7%, Q3_K_M de +6,1% a +3,2% y Q2_K de +20,2% a +12,5% de perplejidad frente a BF16 (perplejidad BF16 de referencia: 7,161 en WikiText-2 test, 80 × 512 tokens con `llama-perplexity --kl-divergence`). Ademas de MACaQ-R se aplican overrides de tensor que, junto a la refinacion, recortan la KL de Q4 en torno a un 21% frente a la receta estandar de llama.cpp (0,0972 en Q4_K_M y 0,1066 en Q4_K_S sin overrides). Las escalas de bloque y los tipos de tensor se mantienen tal como los escribe el cuantizador de llama.cpp, por lo que los ficheros funcionan en cualquier build de llama.cpp con soporte para Qwen4.

## Capacidades

- Generacion de texto conversacional y razonamiento (etiquetas think mencionadas en la model card, con modo de pensamiento configurable).
- Comprension de imagen junto con texto (pipeline `image-text-to-text`), mediante el proyector de vision separado.
- Generacion de codigo y matematicas (capacidad heredada del modelo base, no documentada explicitamente en la model card).
- Modo de razonamiento con etiquetas think; el autor advierte de que la fiabilidad de rechazo empeora significativamente cuando el modelo razona (29 rechazos por 100 frente a 6 con pensamiento desactivado).
- Decodificacion especulativa auto-documentada mediante cabecera MTP (`--spec-type draft-mtp` en llama.cpp).
- Tabla de embeddings n-grama (engram/PLE) para lookup de entrada, con script auxiliar `engram_tool.py` para intercambiar tablas entre ficheros.
- Multilingue: no disponible (los metadatos del Hub no declaran idiomas).
- Tool calling / function calling y soporte de agentes: no disponible en la model card.

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo se presenta como artefacto de investigacion para estudiar la eliminacion de alineacion y medir tasas de rechazo (6 por 100 con pensamiento desactivado, 29 por 100 con razonamiento). Es adecuado precisamente porque expone el comportamiento sin moderacion.
- Analisis de robustez de cuantizaciones: la tabla de KL y perplejidad frente a BF16 permite comparar el impacto de cada tipo de cuantizacion (Q8_0 con KL 0,0221 frente a Q2_K con KL 0,3559) y validar el efecto de MACaQ-R frente a la cuantizacion sin refinar.
- Despliegue local multimodal en llama.cpp: con el proyector mmproj F16 y un fichero Q4_K_M (36,6 GB, 23,7 GiB de VRAM a 32K), el modelo cabe en una GPU de 24 GB de gama consumer-alta con cuantizacion Q3/IQ3 y permite conversacion imagen-texto.
- Evaluacion de decodificacion especulativa: la cabecera MTP incluida en cada fichero permite medir el elevado throughput de drafting en llama.cpp para comparar metricas de latencia con y sin `--spec-type draft-mtp`.
- Experimentos de agentes sin moderacion: para estudiar como se comporta un modelo sin restricciones en tareas multi-turno (pero sin garantias de alineacion, solo en entorno aislado).
- Prototipado de cuantizacion de modelos MoE con tabla PLE: el script `engram_tool.py` permite intercambiar la tabla n-grama entre ficheros, util para estudiar el impacto de esa tabla en la perplejidad y el uso de memoria del host.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de fidelidad de cuantizacion frente al BF16 de referencia, no benchmarks de capacidad (MMLU, HumanEval, GSM8K no aparecen).

| Fichero | Tipo | Tamano | VRAM (32K) | KL vs BF16 | KL sin refinar | Perplejidad vs BF16 | Sin refinar |
|---|---|---|---|---|---|---|---|
| Q8_0 | Q8_0 plano | 60,3 GB | ~38 GiB | 0,0221 | — | +0,3% | — |
| Q6_K MACaQ-R | Q6_K | 51,7 GB | ~31 GiB | 0,0295 | 0,0309 | +0,3% | +0,4% |
| Q5_K_M MACaQ-R | Q5_K_M | 41,5 GB | ~27 GiB | 0,0414 | 0,0462 | +0,7% | +1,0% |
| Q4_K_M MACaQ-R | Q4_K_M | 36,6 GB | 23,7 GiB | 0,0762 | 0,0873 | +0,7% | +1,6% |
| Q4_K_S MACaQ-R | Q4_K_S | 35,2 GB | ~22,5 GiB | 0,0845 | 0,0955 | +0,8% | +1,6% |
| Q3_K_M MACaQ-R | Q3_K_M | 29,5 GB | 19,5 GiB | 0,1542 | 0,1821 | +3,2% | +6,1% |
| IQ3_M MACaQ-R | IQ3_M | 28,1 GB | 18,3 GiB | 0,1624 | 0,1854 | +4,5% | +4,6% |
| Q3_K_S MACaQ-R | Q3_K_S | 27,8 GB | 18,0 GiB | 0,2167 | 0,2665 | +5,9% | +9,4% |
| IQ3_XXS MACaQ-R | IQ3_XXS | 26,4 GB | 16,7 GiB | 0,2490 | 0,2895 | +8,1% | +9,9% |
| Q2_K MACaQ-R | Q2_K | 25,6 GB | 16,0 GiB | 0,3559 | 0,4402 | +12,5% | +20,2% |
| IQ2_M MACaQ-R | IQ2_M | 24,5 GB | 14,9 GiB | 0,3992 | 0,4577 | +17,5% | +20,2% |
| BF16 | BF16 | 112,8 GB | ~70 GiB | 0 | — | 7,161 | — |

Medido con `llama-perplexity --kl-divergence` sobre WikiText-2 test, 80 × 512 tokens, contra el BF16 GGUF de este mismo modelo. VRAM medido con `nvidia-smi` en una sola GPU con `-ngl 99 -c 32768 -fa on`, mmproj cargado y MTP activo. La tabla PLE (20,5B parametros, 11,5-22 GB de cada fichero) reside en memoria del host, no en GPU.

## Requisitos de hardware

- VRAM estimada a 32K de contexto: de 14,9 GiB (IQ2_M) a ~38 GiB (Q8_0); Q4_K_M mide 23,7 GiB exactos medidos con `nvidia-smi` en una sola GPU.
- GPU recomendadas: para Q4_K_M o superiores hace falta una GPU de 24 GiB o mas (RTX 4090, L40, A100 40GB, H100). Con configuracion multi-GPU o descarga de capas a RAM es posible bajar a 16-18 GiB (IQ3/Q3).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q3_K_M (19,5 GiB) a 32K, y con mayor holgura si se reduce el contexto. En GPUs de 16 GB solo con IQ3_XXS o IQ2_M y contexto recortado.
- Opciones de despliegue: llama.cpp (cualquier build con soporte Qwen4; los ficheros usan tipos y escalas estandar), con `--spec-type draft-mtp` para MTP y mmproj para vision. No se documenta soporte con vLLM, Ollama o TGI en la model card.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP esta documentada pero no se publican cifras de tokens por segundo.
- Memoria del host: la tabla n-grama (11,5-22 GB) se mapea en memoria RAM, por lo que hay que prever esa RAM adicional ademas de la VRAM.
- El repositorio completo ocupa 972,5 GB; conviene descargar solo el fichero de cuantizacion deseado mas `mmproj`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF (este) | 56,38B totales (~35B, ~3B activos segun nombre) | 32K medido | KL vs BF16: 0,0762 (Q4_K_M); perplejidad BF16 7,161 | apache-2.0; etiquetado research-only | Hugging Face, 57.642 descargas |
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift (base BF16) | 56,38B totales | no disponible | modelo de referencia (KL 0) | no disponible | Hugging Face, revision 62e2d91 |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B (modelo original de Qwen) | no disponible en esta búsqueda | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de capacidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion con la alineacion de seguridad eliminada deliberadamente: intentara cumplir solicitudes daninas, peligrosas, ilegales y no eticas que el modelo base rechaza, sin moderacion de contenido. No debe desplegarse en produccion orientada a usuarios ni sin filtros externos.
- La model card lo etiqueta como "research-only", a pesar de que la licencia declarada sea Apache-2.0; la restriccion de uso comercial es ambigua y conviene tratarla como advertencia de uso.
- Todas las cifras de rechazo se midieron con el pensamiento desactivado: con razonamiento activo los rechazos se disparan (29 por 100 frente a 6 por 100), por lo que el comportamiento con etiquetas think es inconsistente y menos predecible.
- La revision base elegida (62e2d91) es peor en modo razonamiento que la revision posterior del BF16 (29 vs 2 rechazos por 100), lo que introduce una limitacion conocida si se usa el modelo razonando.
- Riesgo de alucinacion: al ser un post-entrenamiento de un modelo Qwen4 sin alineacion, no hay garantias de factualidad; no se publican benchmarks de capacidad que acoten este riesgo.
- El proyecto ocupa 972,5 GB en total y cada fichero incluye una tabla PLE de 11,5-22 GB que consume RAM del host: no es viable en maquinas con poca memoria aunque haya GPU suficiente.
- Las cuantizaciones de 2 y 3 bits tienen costes de perplejidad significativos (+12,5% en Q2_K, +17,5% en IQ2_M), y la model card recomienda Q3_K_M sobre IQ3_M y Q2_K sobre IQ2_M por 1,1-1,4 GB de diferencia.
- No se documentan idiomas soportados ni capacidad de tool calling, agentes o function calling, por lo que no deben asumirse.
- No se ofrecen garantias ni responsabilidad por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Modelo base (BF16): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Revision de origen del BF16: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift/tree/62e2d91b5829
- Modelo original de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Codigo MACaQ (Huawei CSL): https://github.com/huawei-csl/MACaQ
- Infografia de la model card: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF/resolve/main/infographic.png
