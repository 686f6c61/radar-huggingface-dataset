# IteraCompute/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una cuantizacion de precision mixta del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer de tipo Mixture-of-Experts (MoE) con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token. La cuantizacion la publica IteraCompute, un tercero independiente, no el autor original del modelo base (OpenBMB). El objetivo es hacer viable el despliegue del modelo en una unica GPU de consumo con 16 GB o 24 GB de VRAM, algo imposible con los pesos en BF16, que ocupan 27,95 GiB.

La tecnica empleada es NVFP4 con esquema W4A16 (pesos en FP4 de 4 bits, activaciones en BF16), formato soportado de forma nativa por las GPU NVIDIA Blackwell (RTX 5080, RTX 5090, RTX PRO 6000, B200). Solo se cuantizan las matrices FFN de los expertos enrutados (12.963 matrices); las capas de atencion con gated attention, los expertos compartidos, los routers MoE, los embeddings, el lm_head y las RMSNorm se mantienen intactos en BF16 para preservar el contexto largo de 512K y el razonamiento matematico.

El resultado es un checkpoint de 9,69 GiB (frente a 27,95 GiB en BF16, una reduccion del 65,3 %) con una fidelidad media de pesos expertos de 20,447 dB de SQNR. Es relevante porque permite ejecutar un modelo con supuesta capacidad de razonamiento de nivel medalla de oro en olimpiadas matematicas y soporte de tool calling y coding en hardware asequible, a costa de depender de vLLM y de GPU Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con gated attention |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 512K tokens (segun model card) |
| Tipos de cuantizacion | NVFP4 W4A16 (group_size=16, escalas FP8-E4M3 por bloque); existe variante MXFP4 del mismo autor |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 3 shards, 9,69 GiB cuantizados + 2,54 GiB BF16 protegidos |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas, de las cuales 27 son MoE y 1 es MLP densa. Cada capa MoE contiene 160 expertos enrutados y un experto compartido (shared expert). Emplea gated attention en las 28 capas y routers MoE con prefetch training, con un sesgo de correccion de puntuacion en FP32 (e_score_correction_bias). El vocabulario es de 130.560 tokens con dimension de embedding de 2.048.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. IteraCompute parte del commit fijado 7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6 del modelo base y aplica NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque a las 12.963 matrices FFN de expertos enrutados (MLP densa de la capa 0 + 27 capas MoE x 160 expertos x 3 proyecciones), con una weight_global_scale compartida alineada con vLLM para cada par (gate_proj, up_proj). El resto de tensores permanece en BF16 nativo. La model card no detalla los datos de entrenamiento originales (numero de tokens, composicion del dataset, RLHF/DPO); esa informacion corresponderia a la model card del modelo base, no incluida aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento matematico avanzado: la model card atribuye al modelo base medalla de oro en IMO 2026 y CMO 2026.
- Generacion de codigo: compatible con Codex, Claude Code y DeepSeek Harness segun la model card.
- Tool calling / function calling (etiqueta explicita en el repositorio).
- Contexto largo de hasta 512K tokens, preservado al mantener la gated attention en BF16.
- Capacidades multilingues limitadas a ingles y chino.
- Sin soporte declarado de vision ni audio en esta ficha.

## Casos de uso

- Razonamiento matematico y cientifico en local: el modelo puede resolver problemas de competicion (estilo IMO/CMO) en una unica RTX 5090, util para investigacion educativa o generacion de soluciones paso a paso sin depender de APIs externas.
- Asistente de codigo integrado en IDE: gracias a la compatibilidad con Codex y Claude Code y al tool calling, se puede conectar a un servidor vLLM local para autocompletado, refactorizacion y explicacion de codigo.
- Analisis de repositorios y documentos extensos: con 512K tokens de contexto y las capas de atencion en BF16, es adecuado para resumir o consultar bases de codigo o documentacion de gran tamano en una sola pasada.
- Agentes multi-paso con herramientas: el soporte de function calling permite construir agentes que consulten APIs, ejecuten comandos o encadenen razonamiento sobre resultados intermedios.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 9,69 GiB de pesos, deja margen de KV cache en tarjetas de 16 GB (RTX 5080/5070 Ti) y 24-32 GB (RTX 5090), habilitando prototipado e inferencia local de un modelo de 15B.
- Procesamiento de documentacion tecnica bilingue ingles-chino: traduccion, resumen y extraccion de informacion en entornos donde ambos idiomas son relevantes.
- Servicio de chat interno de baja latencia: con solo 2,5B parametros activos por token, el coste computacional por token es reducido, adecuado para atencion a usuarios concurrentes en un unico nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente aporta metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de pesos expertos | 20,447 dB (RMSE aproximado 9,50 %) |
| Reduccion de VRAM de pesos vs BF16 | -65,3 % (27,95 GiB a 9,69 GiB) |
| Tamano de pesos cuantizados NVFP4 | 7,15 GiB |
| Tensores BF16/FP32 protegidos | 2,54 GiB |

## Requisitos de hardware

- VRAM estimada: 9,69 GiB solo de pesos; con KV cache y overhead, un objetivo realista es 12-16 GB para contextos moderados y 24-32 GB para contexto muy largo (512K).
- GPU recomendadas: exclusivamente NVIDIA Blackwell para el formato NVFP4 nativo (RTX 5080, RTX 5090, RTX PRO 6000, B200). La model card cita RTX 5080/5070 Ti (16 GB) y RTX 5090 (24-32 GB).
- Cabe en GPU de consumo: si, en RTX 5080, RTX 5070 Ti y RTX 5090. No es compatible de forma nativa con arquitecturas anteriores (Ampere, Ada) para NVFP4; para esas se ofrece la variante MXFP4 del mismo autor.
- Opciones de despliegue: vLLM (libreria declarada, con soporte NVFP4A16). No se mencionan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / VRAM pesos | Licencia | Hardware |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM5-15B-A2.5B-NVFP4 (este) | 15B totales / 2,5B activos | 512K | NVFP4, 9,69 GiB | Apache 2.0 | NVIDIA Blackwell |
| IteraCompute/MiniCPM5-15B-A2.5B-MXFP4 | 15B totales / 2,5B activos | 512K | MXFP4, 9,29 GiB | Apache 2.0 | Blackwell, Hopper Marlin, RTX 30-40, ROCm |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B totales / 2,5B activos | 512K | BF16, 27,95 GiB | Apache 2.0 | 1x 48 GB |

Las tres variantes comparten arquitectura y capacidades; difieren en formato de cuantizacion, fidelidad (20,447 dB NVFP4 frente a 18,985 dB MXFP4) y compatibilidad de hardware. No se dispone de datos de benchmarks de tareas para comparar rendimiento cualitativo con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Compatibilidad de hardware restringida: NVFP4 requiere GPU NVIDIA Blackwell; en arquitecturas anteriores hay que usar la variante MXFP4.
- Dependencia de vLLM: el checkpoint esta pensado para vLLM con soporte NVFP4A16; otros motores de inferencia pueden no cargarlo.
- Perdida de fidelidad por cuantizacion: aunque las capas criticas se mantienen en BF16, los expertos enrutados presentan un RMSE aproximado del 9,5 % respecto a BF16, lo que puede degradar tareas sensibles.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Riesgo de alucinacion no cuantificado: la model card no aporta evaluaciones de fiabilidad ni tasas de alucinacion.
- Sesgos: no documentados en la informacion disponible.
- Las afirmaciones de medalla de oro en IMO/CMO y el ranking en AA-Index provienen de la model card del autor de la cuantizacion y no se verifican con benchmarks publicados en esta ficha.
- Cuantizacion de terceros: no es una publicacion oficial de OpenBMB, por lo que la responsabilidad de validacion en produccion recae en quien la despliega.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante MXFP4: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-MXFP4
- Toolkit de cuantizacion (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Coleccion de modelos FP4 del autor: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
