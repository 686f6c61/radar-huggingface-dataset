# LeonidasTGBU/Temple-Medium-Sage-Evolve-35B-Complete

## Resumen

Temple-Medium-Sage-Evolve-35B-Complete es un modelo derivado de `internlm/Sage-Evolve-35B`, un transformer de tipo mixture-of-experts (MoE) con arquitectura hibrida que combina Gated DeltaNet y atencion clasica. El modelo lo publica el usuario LeonidasTGBU bajo el paraguas "temple-models" y se presenta como una construccion "sequential additive levers 1-5" sobre el checkpoint base, es decir, una pila de modificaciones incrementales (adaptadores LoRA, modulos de memoria tipo Engram, drafter especulativo, bucles de control y cuantizacion NVFP4/SuperTern).

El checkpoint tiene 35.951.822.704 parametros en BF16 completo (71,9 GB en el Hub) y licencia Apache 2.0. Su relevancia practica radica en que documenta un pipeline de mejora verificable sobre un MoE de 35B con datos de evaluacion en diez benchmarks, incluyendo una version cuantizada en NVFP4 de 25,7 GB que mantiene coherencia cercana al BF16 (coseno medio 0,99566) y una variante ternaria SuperTern-v3.5 de 16 GB.

No obstante, la ficha debe leerse con cautela: es un modelo de autor individual, con cero descargas y cero "likes" en el momento de la consulta, y algunos resultados de benchmarks (GPQA-Diamond al 13,64 %, BFCL al 15 %) son muy bajos para un modelo de 35B, lo que sugiere evaluacion parcial o configuraciones no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Gated DeltaNet + atencion), tipo `qwen3_5_moe` |
| Parametros totales | 35.951.822.704 (BF16 completo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalua una prueba "16K Long-Horizon" de 20 items, sin especificar ventana oficial) |
| Tipos de cuantizacion | BF16 completo, NVFP4 (`nvfp4_e2m1_blk16`, 25,738 GB), SuperTern-v3.5 ternario (16,036 GB, solo expertos enrutados 3D) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `internlm/Sage-Evolve-35B`, un MoE de 35B con capas hibridas Gated DeltaNet (atencion lineal con estado recurrente) y capas de atencion estandar, etiquetado en el Hub con la arquitectura `qwen3_5_moe`. Sobre esa base el autor aplica cinco "levers" secuenciales y aditivos: (1) un Riemann-LoRA anclado por divergencia KL (rango 16, alpha 32), que reduce la perdida de entropia cruzada de 1,52344 a 0,73516 con KL de 0,76482 y se fusiona a alpha 0,40 en todos los objetivos LM; (2) un modulo Engram v2 de memoria que consigue NLL con modulo activo de 0,02086 frente a 0,70288 apagado y 0,99609 con entradas aleatorizadas (ganancia causal de 0,97523); (3) un drafter especulativo DFlash-2 con sidecar de KV-QAT en 40 capas, que baja el MSE de 0,15509 a 0,02157; (4) un bucle WS-Loop con k=3 y KL entre k=1 y k=3 de 0,00188; y (5) cuantizacion NVFP4 y SuperTern-v3.5.

El pipeline declara haber pasado una "ship gate" con cero fallos (`verify_ship_gate.py --on --require-nvfp4 --require-ternary --require-5bench`). No se especifican el numero de tokens de entrenamiento, la composicion del dataset del preentrenamiento base ni si hubo RLHF o DPO; solo se describe el procedimiento de adaptacion y la evaluacion. La innovacion tecnica destacable es la combinacion de adaptadores anclados por KL, memoria externa tipo Engram, decodificacion especulativa y cuantizacion ternary/NVFP4 en un unico checkpoint verificable.

## Capacidades

- Generacion de texto y razonamiento de proposito general, con resultados solido en ARC-Challenge (93,52 %) y GSM8K (95,3 %) en BF16.
- Razonamiento matematico de nivel competicion intermedio: MATH-500 al 61,6 % en BF16 (54,6 % en NVFP4).
- Generacion de codigo: HumanEval+ al 84,76 % y MBPP+ al 78,57 % en BF16.
- Seguimiento de instrucciones: IFEval con evaluacion prompt-strict de 73,2 % en BF16 y 75,42 % en NVFP4.
- Decoherencia controlada: prueba Coherency-64 sin fugas al 98,44 % en ambas variantes.
- Evaluacion de horizonte largo: 100 % en una prueba 16K Long-Horizon de 20 items.
- Tool calling / function calling: existe una metrica BFCL, pero los resultados (15 % BF16, 5 % NVFP4 sobre 40 items) indican que la capacidad no esta demostrada de forma fiable.
- Capacidades multilingues: no disponibles.
- Modo "thinking", vision o audio: no disponibles; no hay evidencia de soporte.

## Casos de uso

- Generacion de codigo asistida en editor: con HumanEval+ al 84,76 % y MBPP+ al 78,57 %, el modelo es adecuado para autocompletado y resolucion de funciones en lenguaje Python integrado en plugins tipo LSP, siempre que se valide con tests propios.
- Razonamiento matematico asistido en tutorias: el 95,3 % en GSM8K permite resolver problemas aritmeticos de nivel escolar con alta fiabilidad; para problemas de olimpiada conviene usar MATH-500 con revision humana dado el 61,6 %.
- Clasificacion y respuesta a preguntas academicas: ARC-Challenge al 93,52 % lo hace util como motor de QA sobre ciencia en contextos educativos o de divulgacion.
- Pipelines de generacion con restricciones de formato: IFEval al 73,2 % (prompt-strict) sugiere un uso aceptable en tareas donde el prompt especifique formato, aunque conviene validar la salida con parsers.
- Experimentos de decodificacion especulativa: al incluir un drafter DFlash-2 con sidecar KV-QAT, es un buen candidato para estudiar aceleracion de inferencia en entornos de investigacion con vLLM y soporte de draft models.
- Despliegue con cuantizacion agresiva en GPUs modestas: la variante SuperTern-v3.5 de 16 GB permite probar el modelo en una GPU consumer de 24 GB con calidad degradada (canario Tier-1 87,08 %), util para prototipado.
- Estudio de tecnicas de memoria y adaptacion: las metricas de Engram v2 (NLL activo 0,02086 frente a apagado 0,70288) lo convierten en una referencia reproducible para investigar memoria externa anclada en MoE.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (suite de 10 benchmarks):

| Benchmark | BF16 (`Complete`) | NVFP4 (`nvfp4_e2m1_blk16`) |
|---|---:|---:|
| ARC-Challenge (1172) | 93,52 % (1096/1172) | 95,48 % (1119/1172) |
| GPQA-Diamond (198) | 13,64 % (27/198) | 14,14 % (28/198) |
| GSM8K (1319) | 95,3 % (1257/1319) | 94,47 % (1246/1319) |
| MATH-500 (500) | 61,6 % (308/500) | 54,6 % (273/500) |
| IFEval (541, prompt-strict) | 73,2 % (396/541) | 75,42 % (408/541) |
| HumanEval+ (164) | 84,76 % (139/164) | 76,22 % (125/164) |
| MBPP+ (378) | 78,57 % (297/378) | 76,19 % (288/378) |
| BFCL (40) | 15,0 % (6/40) | 5,0 % (2/40) |
| Coherency-64 (0 leaks) | 98,44 % (63/64) | 98,44 % (63/64) |
| 16K Long-Horizon (20) | 100,0 % (20/20) | 100,0 % (20/20) |
| **Macro de 10 benchmarks** | **71,4 %** | **68,99 %** |

No se han publicado comparaciones con modelos de terceros en la informacion disponible. La metrica Tier-1 canary macro para SuperTern-v3.5 es 87,08 %, pero no se detalla el conjunto de pruebas que la compone.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 72 GB para pesos; con activaciones y overhead de inferencia se recomienda entorno de 80 GB o multi-GPU.
- VRAM estimada en NVFP4: 25,738 GB de pesos, lo que encaja en una GPU de 40 GB (A100 40 GB, A6000) con margen; en 24 GB dependeria del overhead del runtime.
- VRAM estimada en SuperTern-v3.5: 16,036 GB, cabe en GPUs consumer de 24 GB (RTX 4090, RTX 3090) dejando espacio para KV cache.
- GPUs recomendadas: H100 80 GB o A100 80 GB para BF16; A100 40 GB o L40S para NVFP4; RTX 4090/3090 para la variante ternaria.
- Opciones de despliegue: no hay documentacion en la model card; al ser safetensors con arquitectura `qwen3_5_moe`, cabe esperar soporte mediante vLLM o Transformers si la arquitectura esta integrada, y llama.cpp/Ollama solo si existe conversion GGUF, que no esta publicada.
- Latencia y throughput: no disponibles. El drafter DFlash-2 con KV-QAT en 40 capas esta disenado para decodificacion especulativa, pero no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

No se han publicado comparativas oficiales con otros modelos en la informacion disponible. Como referencia estructural, el modelo deriva directamente de `internlm/Sage-Evolve-35B`, del que hereda arquitectura, tamano y licencia, y anade modulos de adaptacion, memoria y decodificacion especulativa. Cualquier comparacion frente a otros MoE de 35B (como Qwen3-MoE o Mixtral 8x7B) requeriria ejecutar evaluaciones propias, ya que la model card no las incluye.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Temple-Medium-Sage-Evolve-35B-Complete | 35,95 M (MoE) | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| internlm/Sage-Evolve-35B | 35B (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Otros MoE de ~35B | no disponible | no disponible | variable | variable |

## Limitaciones y advertencias

- Riesgo de alucinacion no cuantificado: no hay evaluaciones de factualidad (TruthfulQA, HaluEval) en la suite declarada.
- GPQA-Diamond al 13,64 % indica un rendimiento muy debil en ciencia de nivel posgrado, muy por debajo de lo esperado para un modelo de 35B; no debe usarse en tareas de razonamiento cientifico avanzado.
- BFCL al 15 % (6/40) y al 5 % en NVFP4 sugiere que el soporte de tool calling no esta demostrado y no se recomienda para agentes en produccion sin validacion exhaustiva.
- Las pruebas 16K Long-Horizon (20 items) y Coherency-64 (64 items) tienen tamanos muestrales muy pequenos; sus resultados al 100 % y 98,44 % no son estadisticamente concluyentes.
- Idiomas soportados no declarados: no hay garantia de calidad fuera del ingles.
- Longitud de contexto oficial no disponible: la evaluacion a 16K no implica soporte formal de esa ventana.
- La variante ternaria degrada la calidad: canario Tier-1 al 87,08 % y descarte de `linear_attn`, `self_attn` y `shared_expert` de la cuantizacion, lo que puede alterar el comportamiento del modelo.
- Repositorio sin descargas ni "likes" y creado el mismo dia de su actualizacion: no existe evidencia de uso comunitario ni de validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `internlm/Sage-Evolve-35B` deberia verificarse por si tuviera condiciones adicionales no reflejadas en los metadatos.
- No hay informacion sobre sesgos, toxicidad o filtros de seguridad; en produccion serian necesarios controles propios.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Sage-Evolve-35B-Complete
- Modelo base: https://huggingface.co/internlm/Sage-Evolve-35B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
