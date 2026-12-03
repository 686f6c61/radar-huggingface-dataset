# amuhak/Qwen3-Looped-CSA2-Engram-0.6B

## Resumen

Qwen3-Looped-CSA2-Engram-0.6B es un modelo de lenguaje hibrido de tipo "looped transformer" desarrollado por el usuario independiente amuhak, obtenido mediante upcycling del modelo base Qwen/Qwen3-0.6B-Base (Apache-2.0). El modelo parte de los 28 layers preentrenados de Qwen3-0.6B y los reorganiza en una estructura recurrente de profundidad (4 layers de preludio, 20 layers de nucleo compartido repetidos 3 veces y 4 layers de coda), lo que da 68 layers efectivos y aproximadamente 1.200 millones de parametros activos por token, sobre un total real de 1.126.968.057 parametros en safetensors.

Sobre esa base se anaden tres innovaciones: un mecanismo de atencion dispersa entre bucles (CSA2) con cache KV global comprimido en FP4 empaquetado (10,67x de compresion), una memoria condicional tipo "Engram" de unos 512 millones de parametros basada en tablas hash de n-gramas (2/3-gramas con SplitMix64), y una calibracion de salida temprana adaptativa (Ouro Stage II) que permite hasta 2,55x de aceleracion en H200. El entrenamiento de upcycling se realizo sobre 20.000 millones de tokens depurados.

El modelo es relevante ahora porque demuestra que es posible aumentar la profundidad efectiva de un modelo pequeno sin multiplicar el coste de inferencia ni el footprint de cache KV, combinando recurrencia, atencion dispersa y memoria de n-gramas. Su tamano (0,6B de base, 1,1B totales) y su licencia Apache-2.0 lo hacen adecuado para experimentacion en hardware de consumo, aunque su soporte idiomatico se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido looped (recurrent-depth) derivado de Qwen3, con atencion dispersa CSA2 entre bucles y memoria Engram |
| Parametros totales | 1.126.968.057 |
| Parametros activos | Aproximadamente 1,2B efectivos por token (68 layers efectivos: 4 preludio + 20 nucleo x 3 + 4 coda) |
| Longitud de contexto | Entrenado a 8.192 tokens; generaliza a 16K en NIAH de aguja unica |
| Tipos de cuantizacion | GGUF Q8_0 disponible (1,37 GB); KV cache en FP4 empaquetado (E2M1/E4M3, grupo 16) en modo sparse_fp4; en llama.cpp K q8_0 + V q4_0 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer looped de profundidad recurrente. Los 28 layers de Qwen3-0.6B-Base se particionan en 4 layers de preludio, 20 layers de nucleo compartido que se ejecutan 3 veces (R=3) y 4 layers de coda, alcanzando 68 layers efectivos. Cada bucle dispone de RMSNorms no compartidos, escalares residuales por bucle, LoRAs de rango 16 por bucle (11,88 millones de parametros) y mezcla de anclaje que preserva la entrada. Se incorpora una calibracion de salida temprana adaptativa (Ouro Stage II) que permite hasta 2,55x de aceleracion real en H200.

El mecanismo CSA2 aplica atencion dispersa entre bucles: el bucle 0 opera en modo Full y escribe KV global empaquetado en FP4 (E2M1/E4M3, grupo 16) junto con claves de indice ligeras (K_idx, d=64); los bucles 1 y 2 operan en modo Reindex, sin escribir nuevos bytes de KV global, emitiendo consultas dispersas Top-K (K=1024) por bucle. El footprint de KV se reduce de 278,5 GB por millon de tokens (looped ingenuo en BF16) a 58,4 GB por millon en PyTorch sparse_fp4, y a 49,2 GB por millon en llama.cpp (~805 MB a 16K de contexto).

La memoria Engram (~512M parametros) es una tabla hash determinista multi-cabeza SplitMix64 de 2/3-gramas sobre tokens Qwen3 canonicalizados en NFKC, consultada una vez por token antes del bucle 0 y re-gateada mediante producto escalar RMSNorm y ShortConv causal dentro de cada pasada. El entrenamiento de upcycling se realizo sobre 20.000 millones de tokens depurados, con mezclas de pretraining y post-training derivadas de datasets abiertos de NVIDIA Nemotron (ClimbMix, CC-Math-v1, CC-Code-v1, Pretraining-SFT-v1, Post-Training-Dataset-v2), seguido de SFT multi-turno y RL con Dr. GRPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo think (traza de razonamiento) y modo no-think.
- Generacion de codigo (HumanEval 47,56% pass@1 en modo post-RL).
- Matematicas (MATH-500 34,80% en modo no-think con cap de 1024 tokens).
- Tool calling / function calling, medido con BFCL v3 AST (58,50%).
- Recuperacion en contexto largo con cache KV comprimido en FP4 (NIAH 100% a 8K y 16K con aguja unica).
- Salida temprana adaptativa que reduce el coste de computo en inferencia.
- Memoria condicional de n-gramas (Engram) para refuerzo de patrones lexicos.
- Soporte de servidor OpenAI-compatible con streaming y Web UI mediante scripts/serve_openai.py.

## Casos de uso

- Experimentacion en investigacion de arquitecturas: el modelo sirve como banco de pruebas reproducible para estudiar recurrencia de profundidad, atencion dispersa y memoria de n-gramas sobre una base Qwen3 conocida, con codigo y pesos abiertos.
- Generacion de codigo en pipelines ligeros: con HumanEval del 47,56% y soporte de tool calling, puede integrarse en asistentes de autocompletado o generacion de tests en entornos con presupuesto de VRAM reducido.
- Razonamiento matematico acotado: el modo no-think con cap de 1024 tokens permite resolver problemas de MATH-500 en produccion con latencia controlada, evitando la verbosidad del modo think.
- Recuperacion en contexto largo: la compresion 10,67x del KV permite procesar documentos de hasta 16K tokens en NIAH de aguja unica con 100% de acierto, util para QA sobre documentos extensos.
- Despliegue en hardware de consumo: con GGUF Q8_0 de 1,37 GB y footprint de KV de ~805 MB a 16K, cabe en GPUs consumer y en CPU via llama.cpp, ideal para prototipos locales.
- Agentes conversacionales con tool calling: BFCL v3 AST del 58,50% permite construir agentes que invocan funciones en escenarios controlados, con la ventaja de un coste de inferencia bajo.
- Evaluacion de tecnicas de salida temprana: la calibracion Ouro Stage II con hasta 2,55x de aceleracion en H200 es util para medir el trade-off precision/velocidad en despliegues reales.

## Benchmarks y rendimiento

| Benchmark | 6B Dense R=1 | 6B Looped (Iso) | 20B Pre-RL SFT | 20B Post-RL + Ouro (este repo) |
|---|---|---|---|---|
| 8K Pretrain Val PPL (menor es mejor) | 3,5965 | 3,2126 (-10,7%) | 2,9639 | 2,9827 (-17,1%) |
| HumanEval pass@1 | 39,02% | 38,41% | 42,07% | 47,56% (+8,54%) |
| MBPP pass@1 | 41,25% | 38,52% | 48,64% | 43,97% |
| BFCL v3 AST (n=400) | 25,00% | 25,00% | 61,25% | 58,50% |
| MATH-500 no-think (cap=1024) | 33,60% | 31,80% | no disponible | 34,80% |
| GPQA-Diamond (media 4-perm) | 27,53% | 30,30% | 27,65% | 29,17% (1-perm: 29,80%) |
| 8K / 16K FP4 NIAH | no disponible | 100% / 100% | 100% / 100% | 100% / 100% |
| 8K RULER (Reindex / Reuse) | no disponible | 71,9% / 75,0% | 53,1% / 50,0% | 68,75% / 65,62% (+3,13%) |

Footprint de KV cache por millon de tokens: 278,5 GB (looped ingenuo R=3 en BF16), 58,4 GB (PyTorch sparse_fp4 con preludio/coda en BF16 y K_idx) y 49,2 GB (llama.cpp con K q8_0 + V q4_0 en los 28 layers y K_idx).

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q8_0 ocupa 1,37 GB; el repo en safetensors ocupa 2,3 GB. El footprint de KV es de ~805 MB a 16K de contexto en llama.cpp.
- GPU recomendadas: H200 para aprovechar la aceleracion de salida temprana (hasta 2,55x); A100 y H100 para el modo PyTorch sparse_fp4 completo; RTX 4090 y GPUs consumer de 8 GB o mas para el GGUF Q8_0.
- Cabe en GPU consumer: si, con el GGUF Q8_0 y contexto moderado; tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (rama qwen3-looped del fork amuhak/llama.cpp-qwen3-looped), servidor OpenAI-compatible incluido en el repo (scripts/serve_openai.py con FastAPI/uvicorn), y PyTorch nativo con el paquete del repositorio.
- Latencia y throughput: no se han publicado cifras absolutas de throughput; la model card reporta hasta 2,55x de aceleracion en H200 por salida temprana adaptativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Looped-CSA2-Engram-0.6B | 1,13B totales (~1,2B activos) | 8K entrenado, 16K NIAH | 47,56% | Apache-2.0 | Hugging Face + GGUF + llama.cpp |
| Qwen/Qwen3-0.6B-Base | 0,6B | 32K (nativo Qwen3) | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Modelos looped/dense de referencia (6B Dense R=1) | ~6B | 8K (segun benchmark) | 39,02% | no disponible | solo referencia interna del paper |

La comparativa directa con alternativas comerciales del mismo tamano no esta disponible en la informacion proporcionada. El modelo se posiciona frente a su base Qwen3-0.6B con mayor profundidad efectiva y menor coste de KV, a cambio de menor cobertura idiomatica (solo ingles) y contexto de entrenamiento de 8K.

## Limitaciones y advertencias

- Recuperacion multi-clave degradada: el modelo se entreno exclusivamente a L=8192; en RULER multi-clave cae a 15,6% a 16K y 0,0% a 32K, aunque NIAH de aguja unica mantiene 100% a 16K.
- Verbosidad en modo think: el RL con Dr. GRPO alargo las trazas think, con un 52% alcanzando el cap de 2.048 tokens en MATH-500 modo think frente a un 34,8% en modo no-think.
- Solo ingles: la model card declara unicamente el idioma en; no hay soporte multilingue verificado.
- Riesgo de alucinacion: como todo modelo de 0,6B de base, la fiabilidad factica es limitada y requiere validacion en produccion.
- Arquitectura no estandar: requiere el paquete del repositorio amuhak/Qwen3-Looped-CSA2-Engram o el fork de llama.cpp; no es compatible con transformers estandar ni con vLLM/TGI sin port.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-0.6B-Base tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Madurez: 104 descargas y 0 likes en el momento de la ficha; ecosistema y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/amuhak/Qwen3-Looped-CSA2-Engram-0.6B
- GGUF listo para llama.cpp: https://huggingface.co/amuhak/Qwen3-Looped-CSA2-Engram-0.6B-GGUF
- Informe tecnico: https://qwen3-looped.amuhak.com/
- Repositorio de codigo: https://github.com/amuhak/Qwen3-Looped-CSA2-Engram
- Port de llama.cpp (rama qwen3-looped): https://github.com/amuhak/llama.cpp-qwen3-looped
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
