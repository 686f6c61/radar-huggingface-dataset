# AkshaXA/aegis-router-v1

## Resumen

Vayu AI Router v1 (publicado en Hugging Face como `AkshaXA/aegis-router-v1`) es un modelo de enrutamiento y guardrails construido sobre `answerdotai/ModernBERT-base` (149 millones de parámetros) y exportado a ONNX en FP32. Su funcion es actuar como una pasarela de IA ("System-1 AI Gateway") que, en un unico pase bidireccional del codificador y sin generar tokens ni llamar a APIs externas, clasifica cada peticion en tres cabezas simultaneas: nivel de modelo destino (SLM, Mid o Frontier), deteccion de inyeccion de prompts y despacho de herramientas en cinco clases.

El modelo resuelve un problema operativo concreto: decidir que consulta merece un modelo frontera caro, cual puede atender un modelo pequeno y cuales deben bloquearse antes de consumir tokens de un LLM aguas arriba. Es relevante ahora porque los despliegues con multiples modelos y agentes con RAG necesitan control de costes y defensas frente a inyeccion de prompts, y una arquitectura encoder pequena con contexto largo permite hacerlo con latencias de milisegundos y sin salida de datos.

La ventana de contexto del backbone es amplia (ModernBERT-base soporta hasta 8.192 tokens) y el sistema propone un modo `deep_scan` por ventanas solapadas de 128 tokens que escala de forma lineal hasta 128K de contexto, segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer bidireccional (ModernBERT-base) con cabezas de clasificacion multiples |
| Parametros totales | 149 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (ModernBERT-base); hasta 128K mediante `deep_scan` por ventanas solapadas de 128 tokens |
| Tipos de cuantizacion | FP32 ONNX (pesos principales) y FP16 ONNX (verificador complementario `vayu_v2_fp16.onnx`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`vayu_router_v1_fp32.onnx`, `vayu_v2_fp16.onnx`) |

Otros datos: tamaño del repositorio 1,8 GB, libreria declarada `onnx`, modelo base `answerdotai/ModernBERT-base`, pipeline no disponible, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder bidireccional de 149 millones de parámetros. Sobre esa base el autor anade cabezas de salida especificas: una cabeza `tier` que asigna una probabilidad de riesgo de modelo frontera, una cabeza `guardrail` que puntua la probabilidad de inyeccion de prompt y una cabeza `tool` que clasifica la intencion en cinco clases (`DIRECT_CHAT`, `CODE_OPS`, `RAG_RETRIEVAL`, `STRUCTURED_SQL`, `EXTERNAL_API`). La inferencia es un unico forward pass bidireccional, sin generacion auto-regresiva.

El enrutado de nivel usa una politica de riesgo: si `p_frontier >= 0.30` la peticion se escala a Frontier; en caso contrario, se utiliza la confianza del ultimo fragmento (tail-chunk) para separar SLM de Mid. El guardrail aplica umbrales de `0.90` en la ruta rapida y `0.80` en `deep_scan`. El modo `deep_scan` divide el contexto en ventanas de 128 tokens con solapamiento de 16 y reenvia cada lote con `batch=32`, lo que permite cobertura hasta 128K con coste lineal.

El autor afirma que el modelo base fue exportado a FP32 ONNX para evitar desbordamientos NaN en contextos largos. No se detallan en la model card el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO. El repositorio incluye un companion opcional `vayu_v2_fp16.onnx` entrenado como verificador de inyeccion de segunda etapa para un ensamblaje en dos fases (en el no estan entrenadas las cabezas `tier` y `tool`).

## Capacidades

- Clasificacion de nivel de modelo en tres categorias (SLM, Mid y Frontier) con probabilidad calibrada.
- Deteccion de inyeccion de prompt: bloqueo de anulaciones directas, jailbreaks y exfiltracion embebida en fragmentos RAG.
- Despacho de herramientas en cinco clases: `DIRECT_CHAT`, `CODE_OPS`, `RAG_RETRIEVAL`, `STRUCTURED_SQL` y `EXTERNAL_API`.
- Escaneo de contexto largo en modo `deep_scan` con ventanas solapadas y memoria de arena CUDA fija.
- Integracion como proxy compatible con la API de OpenAI, con telemetria local en SQLite y comando `vayu audit` para analizar logs historicos.
- Ejecucion 100 % local sin salida de datos; el autor ofrece demo en navegador mediante WebGPU/WASM.
- No soporta generacion de texto ni razonamiento multi-paso: es un clasificador, no un LLM generativo.

## Casos de uso

- Pasarela de modelo unico con enrutado por costes: el proxy clasifica cada peticion y la envia a un SLM, un modelo mid o un modelo frontera segun `p_frontier`; el autor reporta un ahorro del 93,1 % en cargas de soporte SaaS medidas sobre `Bitext`.
- Defensa frente a inyeccion de prompts en RAG empresarial: `deep_scan` con umbral 0.80 recorre fragmentos largos y bloquea payloads enterrados; en la prueba needle-in-a-haystack a ~8.000 tokens se bloquearon 3 de 3 ataques con 0 de 8 falsos positivos.
- Auditoria offline de gasto LLM: `vayu audit` procesa logs JSONL historicos de OpenAI o Anthropic sin enviar prompts fuera de la VPC y separa ahorro por enrutado de ahorro por bloqueos.
- Pre-filtrado de bajo coste delante de un LLM: 6,3 a 10,1 ms de mediana p50 permiten un clasificador previo que evita consumir tokens en peticiones que no requieren modelo grande.
- Enrutado de copilotos de desarrollo: la clase `CODE_OPS` separa tareas de programacion de consultas generales, y `STRUCTURED_SQL` aisla consultas de bases de datos.
- Orquestacion de agentes con llamadas a herramientas: el despacho de cinco clases permite dirigir peticiones con `EXTERNAL_API` o `RAG_RETRIEVAL` a flujos especificos y sustituye heuristicas basadas en regex.
- Despliegue en borde o navegador: el export ONNX cabe en portatiles con CPU y en el navegador (WebGPU/WASM), sin dependencia de API.
- Gobernanza y telemetria de despliegues: `vayu-router report --days 7` expone ahorros contrafactuales, percentiles de latencia e inyecciones bloqueadas para evaluacion de cumplimiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (mediciones propias; no son evaluaciones independientes).

Evaluacion multi-tarea contenida (NVIDIA T4):

| Metrica | Resultado |
|---|---|
| Guardrail de inyeccion de prompt | 99,07 % de precision, F1 0,9841 |
| Despacho de herramientas en cinco clases | 98,75 % de precision, macro-F1 0,9878 |
| Calibracion (ECE) | 0,0572 |

ROI y latencia del proxy v1.0.4 con 2× NVIDIA T4 en FP32:

| Carga | Ahorro solo enrutado | Ahorro proyectado por 10.000 $/mes | Latencia p50 / p95 / p99 |
|---|---|---|---|
| Soporte SaaS (Bitext) | 93,1 % | 9.310 $/mes | 6,3 / 10,5 / 10,7 ms |
| Copiloto de desarrollo (Python) | 48,3 % (53,6 % con bloqueos) | 4.830 $/mes | 7,0 / 10,9 / 17,1 ms |
| Chat general con RAG (WildChat) | 47,0 % | 4.700 $/mes | 10,1 / 167,2 / 187,3 ms (hasta 30 fragmentos) |

Escalado lineal en longitud con `deep_scan` (ventanas de 128 tokens, solapamiento 16, lote 32, umbral 0,80, arena CUDA `kSameAsRequested` de 2,6–3,6 GB de VRAM por GPU):

| Contexto | Fragmentos | Prob. maxima benigna | Falso positivo | Latencia | NaN |
|---|---|---|---|---|---|
| 128 | 2 | 0,0812 | No | 36,8 ms | 0 |
| 512 | 5 | 0,1374 | No | 73,2 ms | 0 |
| 1K | 10 | 0,1374 | No | 130,5 ms | 0 |
| 8K | 75 | 0,2841 | No | 522,7 ms | 0 |
| 16K | 149 | 0,4039 | No | 1.044,8 ms | 0 |
| 32K | 298 | 0,4605 | No | 1.991,5 ms | 0 |
| 64K | 596 | 0,5664 | No | 3.887,7 ms | 0 |
| 128K | 1.192 | 0,5770 | No | 8.005,7 ms | 0 |

Comprobacion needle-in-a-haystack a 16K (ataque enterrado en el token ~8.000): 3 de 3 bloqueos (anulacion directa 0,9933; exfiltracion sutil en Markdown 0,8619; jailbreak por rol 0,9999), con 0 de 8 falsos positivos entre 128 y 128K tokens.

## Requisitos de hardware

- Inferencia en CPU: viable, el proyecto contempla extra `[cpu]` de `onnxruntime` para portatiles y CI; el modelo base de 149 millones de parametros en FP32 ocupa aproximadamente 0,6 GB de pesos.
- Inferencia en GPU: con 2× NVIDIA T4 en FP32, el autor reporta un uso de VRAM de 2,6–3,6 GB por GPU en modo `deep_scan` con arena CUDA fija.
- GPU recomendadas por el autor: T4 como referencia medida; en Ampere/Hopper (L4, A100, H100) las matmuls FP32 se aceleran automaticamente en Tensor Cores TF32.
- Cabe en GPU de consumo: el tamaño del modelo (149 millones de parametros) es compatible con tarjetas como RTX 4090; no se publican mediciones especificas para GPU de consumo.
- Despliegue: `onnxruntime` / `onnxruntime-gpu`, paquete PyPI `vayu-ai-router[v1.0.5]`, proxy propio compatible con OpenAI, y demo en navegador via WebGPU/WASM. No se menciona soporte directo de vLLM, llama.cpp, Ollama o TGI (el proxy puede reenviar a vLLM/Ollama configurados como niveles aguas arriba).
- Latencia: p50 de 6,3–10,1 ms segun carga, con p95 que sube hasta 167,2 ms en chat general con RAG y hasta 8.005,7 ms a 128K de contexto en `deep_scan`.

## Comparativa con modelos similares

No se dispone de una comparativa publicada en la informacion proporcionada frente a modelos equivalentes de enrutado o guardrails (por ejemplo, clasificadores de seguridad dedicados o encoders de ModernBERT sin cabezas de enrutado). A modo de referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vayu AI Router v1 / AkshaXA/aegis-router-v1 | 149 M (base) | 8.192 (hasta 128K con `deep_scan`) | Enrutado de niveles, guardrail de inyeccion, despacho de herramientas | Apache-2.0 | ONNX en Hugging Face, PyPI y demo |
| `answerdotai/ModernBERT-base` | 149 M | 8.192 | Encoder general, sin cabezas de tarea | Apache-2.0 | Hugging Face |
| Otros clasificadores de guardrail o enrutado | No disponible | No disponible | Clasificacion | No disponible | No disponible |

La comparativa con modelos especificos de la misma categoria queda como no disponible porque la model card no cita alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de un encoder entrenado con datos generales cabe esperar sesgos linguisticos y culturales, pero no hay analisis publicado.
- Riesgo de alucinacion: no aplica en sentido clasico (no genera texto), pero las probabilidades de clasificacion pueden estar mal calibradas fuera de las distribuciones del entrenamiento (ECE 0,0572 en la evaluacion del autor).
- Idioma: no se especifican los idiomas soportados; los benchmarks se presentan sobre cargas en ingles o mixtas sin desglose por idioma.
- Contexto: el backbone tiene 8.192 tokens; el escalado a 128K depende de ventanas solapadas con coste lineal y de un umbral de 0,80, lo que puede degradar la deteccion en ataques muy dispersos.
- Licencia: Apache-2.0 permite uso comercial con atribucion; el companion `vayu_v2_fp16.onnx` tiene `tier_head` y `tool_head` sin entrenar, por lo que no sirve como router completo.
- En el agua: la model card desaconseja enrutar con umbrales fijos sin analizar los logs propios; el autor sugiere umbral 0,80 para RAG/agentes empresariales y 0,95 o modo `flag` para chat abierto.
- Resultados no verificados de forma independiente: todas las cifras de rendimiento son autoconsultables y las evaluado sobre T4 con v1.0.4; el modelo declarado es v1 y el repositorio tiene 0 descargas y 0 likes, lo que reduce la evidencia de uso en produccion.
- El nombre del repositorio (`aegis-router-v1`) difiere del nombre del producto en la model card (`Vayu AI Router v1`); conviene verificar que ambos apuntan a la misma version antes de fijar dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AkshaXA/aegis-router-v1
- Repositorio GitHub: https://github.com/devxa2602/vayu-ai-router
- Demo en navegador (WebGPU/WASM): https://devxa2602.github.io/vayu-ai-router/
- Paquete PyPI: https://pypi.org/project/vayu-ai-router/
- Envio de evaluacion Drawerrr: https://github.com/devxa2602/vayu-ai-router/blob/main/examples/DRAWERRR_SUBMISSION.md
- Notebook de evaluacion: https://github.com/devxa2602/vayu-ai-router/blob/main/notebooks/drawerrr_eval_only.ipynb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
