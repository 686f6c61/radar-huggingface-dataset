# Chris0105/Inkling-2-Mini-Unbound-AntiLoop

## Resumen

Inkling-2-Mini-Unbound-AntiLoop es un ajuste fino del modelo `nokeepai/Inkling-2-Mini-Unbound` (version 2.1), publicado por el usuario Chris0105. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.388.646.440 parametros totales, orientado a razonamiento, uso de herramientas y comportamiento agentico. El cambio principal respecto al modelo base es la incorporacion de un adaptador LoRA de atencion de rango 32 entrenado con una tecnica de "unlikelihood" para reducir bucles degenerados en la generacion (de ahi el sufijo AntiLoop).

La propuesta del modelo es corregir el principal defecto del base: la tendencia a entrar en bucles de repeticion durante razonamientos largos o en formato estricto. Segun la model card, el ajuste reduce la tasa de "cap" (generaciones truncadas por bucle) en benchmarks como AIME, IFEval o GPQA, sin degradar las capacidades originales, ya que el splice se aplica unicamente sobre 120 matrices lineales de atencion en BF16 y mantiene el resto del checkpoint bit a bit identico.

El modelo se distribuye en safetensors con pesos de 8 bits (NVFP4/MXFP8 para los expertos enrutados), licencia Apache 2.0, y soporta ingles y chino. Incluye opcionalmente un drafter especulativo (DSpark v2) para decodificacion especulativa. Es relevante para quien necesite un MoE de ~26B con ventana de contexto muy larga (hasta 1.048.576 tokens segun los ejemplos de despliegue) y comportamiento agentico estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, con torre de vision y drafter MTP opcional |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (segun ejemplo de despliegue con `--max-ctx 1048576`) |
| Tipos de cuantizacion | 8 bits; expertos enrutados en NVFP4 y MXFP8; atencion en BF16 |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelopt), con drafter MTP en `dspark_v2/mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo es un MoE con 26.388.646.440 parametros totales, compuesto por 24 capas con expertos enrutados cuantizados en NVFP4 y MXFP8, torre de vision, cabezal LM y un drafter MTP (multi-token prediction) para decodificacion especulativa. El ajuste AntiLoop v3 se implementa como un LoRA de atencion puro de rango 32 y alpha 32, entrenado en una sola etapa con una tecnica de "unlikelihood" orientada a penalizar secuencias de repeticion. El LoRA se fusiona en FP64 y se aplica exclusivamente a 120 matrices lineales de atencion en BF16 (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`, `gate_attn`) distribuidas en las 24 capas, con un `merge_scale` de 1.00 y una delta relativa media del 0.168% (maximo 0.277%).

Segun la model card, los 1.124 tensores restantes del checkpoint (expertos enrutados NVFP4 y MXFP8, router gate, embeddings, LM head, torre de vision, `mtp.safetensors` raiz y tokenizer) se verifican bit a bit identicos al modelo base mediante `--verify-full`. El entrenamiento del LoRA se describe como "single-stage" y "pure", sin mas detalle sobre el volumen de datos, la composicion del dataset ni el proceso de RLHF/DPO. El drafter DSpark v2 se auto-destila sobre 16,23 millones de tokens con perdida nula en el tronco (`max_tok0_Δlp = 0.000000`) para decodificacion especulativa a ~160 tok/s en el motor `radiance`.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo "thinking" controlable mediante el parametro `effort` (por ejemplo `effort=0.9` para razonamiento profundo, `effort=0.0` para formato directo).
- Razonamiento matematico de competicion (AIME, MATH-500) y resolucion de problemas cientificos (GPQA Diamond).
- Generacion de codigo (HumanEval, HumanEval+) y cumplimiento estricto de instrucciones (IFEval).
- Soporte de tool calling / function calling, con pruebas especificas de bucles en uso de herramientas (`eval_tool_loops`).
- Comportamiento agentico multi-turno y multi-paso, con hardening de formato en modo no-thinking (`tools=[]`, `effort=0.0`): 0/16 fugas de tokens de tool-call y 0/10 ruido de markdown `**`.
- Capacidades de vision (torre de vision incluida en el checkpoint).
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa opcional mediante el drafter DSpark v2 (~160 tok/s).
- Anti-bucle: reduccion de repeticiones degeneradas en razonamientos largos y formatos estrictos.

## Casos de uso

- Razonamiento matematico y cientifico asistido: el modelo puede resolver problemas de competicion (AIME, MATH-500) y cuestiones de nivel doctorado (GPQA Diamond) con tasas de acierto del 95,00% y 80,30% respectivamente, adecuado para tutoria automatica o generacion de soluciones verificables.
- Generacion de codigo en produccion: con HumanEval+ al 92,68% y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches, usando el modo `effort=0.0` para evitar fugas de tokens de herramienta.
- Agentes autonomos multi-paso: las 36 pruebas de `eval_tool_loops` (35/36 superadas) y el hardening de formato lo hacen apto para orquestadores de agentes que encadenan llamadas a herramientas sin entrar en bucles.
- Atencion al cliente automatizada: la ventana de contexto de hasta 1.048.576 tokens permite gestionar conversaciones multi-turno muy largas o adjuntar documentacion extensa sin truncar.
- Procesamiento de documentos con vision: la torre de vision integrada permite extraer informacion de imagenes o capturas dentro de flujos documentales, combinando OCR implicito con razonamiento sobre el contenido.
- Evaluacion y benchmark de modelos: el repositorio incluye harness reproducible y resumenes JSON, util para investigadores que quieran replicar las metricas o comparar variantes de la familia AntiLoop.
- Servido de alta concurrencia: al ser un MoE de 26B con cuantizacion de 8 bits y drafter especulativo, encaja en despliegues con vLLM, SGLang o el motor `radiance` para cargas de inferencia con latencia ajustada.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados en el motor `radiance` con `effort=0.9` y sin tope de 4.096 tokens de pensamiento:

| Benchmark | Unbound v2.1 orig. | Unbound v3 (Prime) | Unbound + v2 | AntiLoop v3 (este repo) |
|---|---:|---:|---:|---:|
| AIME 24+25 T=0.0 (60) | 85,00% | 90,00% | 83,33% | 95,00% (57/60) |
| IFEval strict (P / I) (541) | 78,7% / 80,6% | 86,88% / 88,73% | 89,28% / 91,97% | 92,05% / 94,12% |
| GPQA Diamond (198) | 62,63% | 78,28% | 77,27% | 80,30% (159/198) |
| HumanEval / HumanEval+ (164) | 93,3% / 87,8% | 96,3% / 90,9% | 95,73% / 89,63% | 97,56% / 92,68% |
| MATH-500 (500) | 97,20% | 97,80% | 98,20% | 98,40% (492/500) |
| eval_tool_loops (36) | 20/36 | 30/36 | 36/36 | 35/36 |
| Hard stress loop99_t0 (100) | 46,0% cap | no disponible | 7,0% cap / 73,9% acc | 18,0% cap / 75,4% acc |

IFEval loose reportado: 93,72% / 95,32%. AIME desglosado: AIME 2024 93,33%, AIME 2025 96,67%, con 5,0% de cap. No se han publicado resultados adicionales fuera de los recogidos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 59,9 GB en safetensors de 8 bits; en GPU se necesita al menos ~30-35 GB solo para pesos, mas KV cache. Con contexto largo (hasta 1M tokens) el KV cache puede superar con creces la VRAM disponible, por lo que se recomienda `--kv-cache-dtype i8` y limitar `--max-ctx` al caso de uso.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o multiples GPU para contexto muy largo. En una sola RTX 4090 (24 GB) no cabe el checkpoint completo en 8 bits; seria necesario cuantizar mas agresivamente o usar offload a CPU.
- Cabe en consumer GPU: no en configuracion completa; solo con cuantizaciones adicionales no oficiales o descarga parcial de expertos a RAM.
- Opciones de despliegue: motor `radiance` (con soporte nativo del drafter DSpark v2 y receta `inkling2-mini-i8.recipe`), vLLM, SGLang y Transformers.
- Latencia y throughput: la model card cita ~160 tok/s con decodificacion especulativa DSpark v2 en `radiance`; no se aportan cifras de latencia por token ni throughput en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 24+25 | GPQA Diamond | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Inkling-2-Mini-Unbound-AntiLoop | 26,39B | hasta 1.048.576 | 95,00% | 80,30% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Unbound (base v2.1) | 26,39B | no disponible | 85,00% | 62,63% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Unbound v3 (Prime) | 26,39B | no disponible | 90,00% | 78,28% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-AntiLoop (oficial + AntiLoop) | 26,39B | no disponible | 94,17% (avg@4) | 81,82% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evaluacion ni garantia de calidad en castellano.
- Riesgo de alucinacion inherente a los modelos generativos; los benchmarks de razonamiento no eliminan este riesgo en dominios abiertos.
- El ajuste AntiLoop reduce pero no elimina los bucles: en el stress test `loop99_t0` la tasa de cap sube al 18,0% (frente al 7,0% de la variante v2), lo que indica que en condiciones extremas el comportamiento degenerado reaparece.
- El modelo base es un ajuste de `nokeepai/Inkling-2-Mini-Unbound`, no del oficial `thinkingmachines/Inkling-2-Mini`; conviene revisar la model card del base para conocer restricciones adicionales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con pesos cuantizados NVFP4/MXFP8 y un drafter MTP; la reproducibilidad bit a bit solo esta garantizada con el motor `radiance` y la receta oficial.
- El contexto de hasta 1M tokens es teoricamente soportado, pero el coste de KV cache en produccion puede hacerlo inviable sin hardware de gama alta.
- El drafter DSpark v2 es opcional y solo se ha validado en `radiance`; su uso en vLLM o SGLang no esta documentado.
- El repositorio tiene solo 91 descargas y 2 likes en el momento de la ficha; se trata de un ajuste comunitario sin el respaldo de un laboratorio grande, con el riesgo de mantenimiento que ello implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chris0105/Inkling-2-Mini-Unbound-AntiLoop
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Repositorio hermano (oficial + AntiLoop): https://huggingface.co/Chris0105/Inkling-2-Mini-AntiLoop
- LoRA standalone y harness de evaluacion: https://huggingface.co/Chris0105/Inkling-2-Mini-AntiLoop-LoRA
