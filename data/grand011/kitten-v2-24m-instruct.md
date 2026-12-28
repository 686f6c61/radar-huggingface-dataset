# Grand011/Kitten-V2-24M-Instruct

## Resumen

Kitten-V2-24M-Instruct es un modelo de lenguaje generativo de 23,43 millones de parametros, desarrollado por Grand011 y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino de tipo instructivo sobre el checkpoint base Grand011/Kitten-V2-24M-Base, un transformer recursivo relajado de arquitectura personalizada (kitten_v2) con profundidad elastica y bucles repetidos mediante LoRA por bucle. El modelo esta orientado a generacion de texto conversacional, razonamiento, codigo y tareas verificables de dominio acotado.

El problema que resuelve es el de disponer de un modelo compacto y ejecutable en entornos muy limitados (incluso navegador mediante WebAssembly/ONNX) que combine entrenamiento post-supervisado con refuerzo verificable (RLVR) y decodificacion especulativa sin perdida. Su relevancia actual radica en que sirve como banco de pruebas reproducible para estudiar recurrencia por bucle, profundidad elasto-dinamica y decodificacion especulativa con auto-draft exacto a nivel de bit, con metricas publicadas por el propio autor.

El contexto maximo es de 512 tokens y el modelo solo soporta ingles. No obstante, dentro de esas restricciones, el autor reporta mejoras notables frente a versiones anteriores de la familia Kitten en perplejidad de chat, ejecucion de Python y adherencia de formato JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recursivo relajado (kitten_v2) con profundidad elastica, bucles repetidos con LoRA por bucle, ShortConv y decodificacion especulativa automatica |
| Parametros totales | 23.429.248 (23,43 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (la demo publica usa ONNX/WebAssembly, sin detalle de cuantizacion) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer recursivo relajado con dos innovaciones principales: profundidad elastica (`k_loops` configurable entre 1 y 4 bucles, equivalente a 8 y 20 capas respectivamente) y parametros LoRA independientes por bucle (`per-loop-lora`). Incluye ademas una capa ShortConv y soporte nativo para decodificacion especulativa automatica (`generate_self_speculative`), en la que el propio modelo actua como draft y verificador. El modelo se distribuye con codigo personalizado (`custom_code`), por lo que la carga requiere `trust_remote_code=True`.

El post-entrenamiento se realizo en dos fases. La primera (SFT general con replay intensivo) combino SmolTalk multiturno limpio, razonamiento con capacidad ajustada, lectura anclada de SQuAD y un 30% de replay de pretrain en 4 dominios, con una perdida JEPA de SFT y Skew-KL. La segunda fase consistio en cuatro rondas de `STaR` RLVR en 6 dominios con verificacion determinista (tareas reales de MBPP y tests unitarios procedurales en Python, aritmetica verificada paso a paso, restricciones estrictas de JSON/formato, seguimiento de estado, silogismos logicos y recuerdo multiturno), ancladas a la fase 1 mediante Skew-KL y un 55% de replay de chat/pretrain.

## Capacidades

- Generacion de texto conversacional multiturno en ingles con contexto de hasta 512 tokens.
- Razonamiento logico basico, incluida deduccion exacta en silogismos de tipo "Zorps" no vistos durante el entrenamiento.
- Generacion de codigo Python con verificacion de ejecucion: el autor reporta un 52,5% en tareas frescas MBPP+procedurales y un 50,0% en `PyEval` retenido.
- Aritmetica paso a paso verificado, aunque con capacidad muy limitada por el tamano del modelo (5/40 en la ronda 3).
- Adherencia estricta a formatos como arrays JSON puros.
- Seguimiento de estado y recuerdo multiturno (40/40 en las dos tareas de memoria y 34/40 en estado en la ronda 3).
- Decodificacion especulativa automatica sin perdida (`bit_exact`) con factor de aceleracion de 1,70x y tasa de aceptacion de draft del 93,3%.
- Inferencia con profundidad elastica: `k_loops=1` para modo rapido (8 capas) y `k_loops=4` para razonamiento completo (20 capas).
- No se reporta soporte de tool calling, function calling ni vision.

## Casos de uso

- Evaluacion de investigacion en recurrencia por bucle: permite medir el efecto de `k_loops` (1 frente a 4) sobre calidad y coste computacional con un checkpoint realmente pequeno y reproducible.
- Banco de pruebas de decodificacion especulativa sin perdida: el metodo `generate_self_speculative` con `k_draft=1` y `k_verify=4` sirve para comparar aceleraciones exactas a nivel de bit frente a decodificacion greedy.
- Prototipado en navegador y entornos sin servidor: la demo publica en WebAssembly/ONNX confirma viabilidad de despliegue en cliente sin GPU, útil para demos academicas.
- Tareas de ejecucion de Python en pipelines de RLVR: el modelo puede utilizarse como generador dentro de un bucle de verificacion determinista con tests unitarios procedurales.
- Extraccion o generacion de JSON estructurado en tareas educativas o de micro-servicios sin requisitos fuertes de precision.
- Razonamiento logico de juguete: validacion de deducciones silogisticas y seguimiento de estado simple en bots de pruebas.
- Educacion y ensenanza de arquitecturas: por su trazabilidad (curva de las 4 rondas RLVR publicada), es útil como material didactico sobre `STaR` y RLVR.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card para la ronda 3 (`Wide STaR Round 3`, checkpoint EMA):

| Benchmark | Kitten-V1-12M | Kitten-V1.5-22.5M | Stage 1 SFT | V2 R3 (publicado) |
|---|---:|---:|---:|---:|
| Parametros | 11,84 M | 22,52 M | 23,43 M | 23,43 M |
| ChatVal PPL (k=4) | 14,10 | 10,32 | 4,99 | **2,71** |
| 5-Bench zero-shot (n=500) | 37,60 % | 40,00 % (n=200) | 41,32 % | 39,88 % |
| Python unidad retenido (8) | N/A | N/A | 50,0 % (4/8) | 50,0 % (4/8) |
| 6 dominios sin asistencia (240) | N/A | N/A | 25,8 % (62/240) | **70,4 % (169/240)** |
| Silogismo "Zorps" no visto | Falla | Falla | Falla | **Acierto exacto** |
| JSON array no visto | Falla | Falla | Genero Python | **JSON puro** |
| Auto-especulativa (k1->k4) | 1,58x | 1,54x | 1,48x (67,8 %) | **1,70x (93,3 %, bit-exact)** |

Desglose 5-Bench ronda 3 (zero-shot, n=500): ARC-Easy 34,4 %, ARC-Challenge 21,8 %, PIQA 59,0 %, HellaSwag 33,4 %, WinoGrande 50,8 %, promedio 39,88 %.

Curva de las 4 rondas RLVR en 240 tareas frescas por ronda:

| Ronda | Acierto (240) | Python (40) | Math (40) | Formato/JSON (40) | Estado (40) | Logica (40) | Memoria (40) | 5-Bench (n=500) | Auto-spec |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| R1 | 62 (25,8 %) | 7 | 1 | 1 | 15 | 6 | 32 | 39,72 % | 1,61x |
| R2 | 163 (67,9 %) | 18 | 1 | 34 | 31 | 39 | 40 | 39,80 % | 1,64x |
| **R3** | **169 (70,4 %)** | **21** | **5** | 29 | 34 | **40** | **40** | **39,88 %** | **1,70x** |
| R4 | 172 (71,7 %) | 20 | 3 | 34 | 35 | 40 | 40 | 39,72 % | 1,43x |

## Requisitos de hardware

- VRAM estimada: el modelo en float32 ocupa aproximadamente 94 MB de pesos (23,43 M × 4 bytes), por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 1-2 GB de VRAM libre.
- GPU recomendadas: practicamente cualquier GPU con soporte PyTorch (RTX 3050, RTX 4090, A100, H100); no requiere modelos de gran memoria.
- Cabe en consumer GPU y tambien en CPU. La demo oficial utiliza WebAssembly/ONNX en cliente, sin GPU ni servidor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte principal). La model card no menciona vLLM, llama.cpp, Ollama ni TGI; el requisito de codigo personalizado (`kitten_v2`) puede dificultar esos runtimes.
- Latencia y throughput estimados: no disponible numericamente mas alla del factor de aceleracion de la decodificacion especulativa (1,70x frente a greedy `k_loops=4`, verificado bit-exacto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento destacado |
|---|---:|---:|---|---|---|
| **Kitten-V2-24M-Instruct (R3)** | 23,43 M | 512 | Ingles | Apache 2.0 | 5-Bench 39,88 %, 6 dominios 70,4 %, auto-spec 1,70x |
| Kitten-V1.5-22.5M-Instruct | 22,52 M | No disponible | Ingles | Apache 2.0 | 5-Bench 40,00 % (n=200), ChatVal PPL 10,32 |
| Kitten-V1-12M-Instruct | 11,84 M | No disponible | Ingles | Apache 2.0 | 5-Bench 37,60 %, auto-spec 1,58x |
| Modelos comparables de terceros | No disponible | — | — | — | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Capacidad muy limitada: con 23,43 M de parametros y contexto de 512 tokens, la aritmetica mental de varios pasos y el conocimiento factual amplio estan fuertemente restringidos, como admite el propio autor.
- Solo ingles: no hay soporte multilingue declarado; cualquier uso en castellano degradara notablemente la calidad.
- Riesgo de alucinacion alto en preguntas factuales por la ausencia de conocimiento de mundo a esta escala; el modelo esta disenado para tareas verificables o conversacion superficial, no para QA abierto.
- Sesgos: no se documentan evaluaciones de sesgo; al haber sido entrenado sobre SmolTalk y repos de pretrain no especificados en detalle, no pueden descartarse sesgos heredados de esos corpus.
- Restriccion tecnica: requiere `trust_remote_code=True`, lo que implica ejecutar codigo publicado por el autor; en entornos de produccion debe auditarse antes de integrar.
- Licencia Apache 2.0: uso comercial permitido conforme a los terminos, pero los dos unicos estados publicados (repos con 0 descargas y 0 likes en el momento de la ficha) indican un modelo de investigacion sin validacion externa de terceros.
- No es un modelo de proposito general para produccion: el propio autor lo define como modelo compacto de investigacion para estudiar recurrencia, RLVR y decodificacion especulativa.
- Riesgo de deriva de calidad con `k_loops` bajo: reducir `k_loops` a 1 (8 capas) acelera la inferencia pero degrada el razonamiento respecto a `k_loops=4` (20 capas).
- La ronda 4 obtuvo un acierto ligeramente superior en tareas frescas (71,7 % frente a 70,4 %) pero peor auto-especulativa (1,43x), lo que sugiere que la seleccion del checkpoint es un compromiso no trivial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Grand011/Kitten-V2-24M-Instruct
- Modelo base: https://huggingface.co/Grand011/Kitten-V2-24M-Base
- Demo interactiva (WebAssembly/ONNX): https://huggingface.co/spaces/Grand011/Kitten-V2-24M-Demo
- Kitten-V1-12M-Instruct: https://huggingface.co/Grand011/Kitten-V1-12M-Instruct
- Kitten-V1.5-22.5M-Instruct: https://huggingface.co/Grand011/Kitten-V1.5-22.5M-Instruct
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
