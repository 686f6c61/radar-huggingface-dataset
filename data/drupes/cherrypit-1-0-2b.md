# DRUPEs/CherryPit-1.0-2B

## Resumen

CherryPit-1.0-2B es un modelo de lenguaje causal de aproximadamente 2.500 millones de parametros desarrollado por DRUPEs (Dense Representation & Unified Parameter Encoding Systems) como primer lanzamiento de su familia CherryPit. Se construye mediante ajuste fino sobre openbmb/MiniCPM5-2B, conservando la misma arquitectura Llama estandar, tamano y velocidad que el modelo base, pero optimizando el razonamiento dentro de un presupuesto de pensamiento fijo de 8.192 tokens.

El modelo aborda un problema concreto de los modelos pequenos: la tendencia a agotar el presupuesto de razonamiento sin llegar a una respuesta. Mediante entrenamiento por refuerzo con presupuesto acotado y una estrategia de "escalera" sobre problemas dificiles, CherryPit aprende a resolver problemas de matematicas de competicion y de codigo dentro de esa ventana, y a comprometerse con una respuesta una vez la encuentra en lugar de seguir pensando.

Es relevante para quienes necesitan un modelo pequeno desplegable en dispositivo (on-device) con capacidad de razonamiento, generacion de codigo, matematicas y tool calling, todo bajo licencia Apache 2.0. Soporta una longitud de contexto de 128K tokens y se distribuye en safetensors (bf16) y en formato GGUF para llama.cpp, Ollama y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama estandar (transformer causal) |
| Parametros totales | 2.516.756.480 (~2,5B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | bf16 (pesos originales); GGUF con Q4_K_M, Q5_K_M y superiores en el repo GGUF |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF (repo separado) |

## Arquitectura y entrenamiento

CherryPit-1.0-2B es un transformer causal denso con arquitectura Llama estandar, heredada directamente de MiniCPM5-2B. No introduce cambios estructurales: mismo numero de capas, dimensiones y mecanismo de atencion que el modelo base, lo que garantiza identica velocidad de inferencia y compatibilidad con el ecosistema transformers y vLLM.

El entrenamiento se articula en tres ejes. Primero, razonamiento con presupuesto acotado: aprendizaje por refuerzo bajo un limite fijo de pensamiento, de modo que el modelo aprende a llegar a una respuesta dentro de 8K tokens en lugar de quedarse sin margen. Segundo, entrenamiento en escalera sobre problemas dificiles (matematicas y codigo): el modelo parte de pistas extraidas de sus propias soluciones largas correctas y estas pistas se retiran progresivamente hasta que resuelve el problema de forma autonoma. Tercero, compromiso con la respuesta: una vez encontrada, el modelo la fija en lugar de continuar razonando. Para desarrollo web, se entreno con componentes React escritos para superar un conjunto de tests dado (procedente del preview WebDev). No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, con identificacion propia como CherryPit cuando no se proporciona system prompt.
- Razonamiento matematico de competicion: AIME, HMMT, AMC y MATH-500, con modo de pensamiento activable.
- Generacion de codigo: LiveCodeBench, HumanEval+, MBPP+, con y sin modo de pensamiento.
- Desarrollo web: generacion de aplicaciones React y tareas full-stack evaluadas con tests (WebApp1K-React, FullStack Bench).
- Tool calling / function calling soportado a traves de la plantilla de chat integrada.
- Modo de pensamiento (thinking) con presupuesto configurable; se desactiva pasando `enable_thinking=False` a `apply_chat_template` (en vLLM via `chat_template_kwargs`) para respuestas cortas y directas.
- Seguimiento de instrucciones estricto (IFEval).
- Contexto largo de hasta 128K tokens.
- Orientado a despliegue on-device por su tamano reducido.

## Casos de uso

- Tutoria matematica automatizada: el modelo resuelve problemas de competicion (AIME, AMC) dentro de un presupuesto de 8K tokens, adecuado para plataformas educativas que necesitan explicaciones paso a paso sin desbordar el contexto.
- Asistente de codigo en el editor: con tool calling y una ventana de 128K, puede integrarse en extensiones tipo Copilot para autocompletado, explicacion de funciones y generacion de tests sobre repositorios completos.
- Generacion de aplicaciones web React: a partir de una especificacion y un conjunto de tests, produce componentes que los superan (79,9 en WebApp1K-React), util para prototipado rapido en entornos de desarrollo frontend.
- Agente local en dispositivo: su tamano (~2,5B) permite ejecutarlo en portatiles y equipos de gama consumer mediante GGUF en llama.cpp u Ollama, habilitando asistentes personales con razonamiento multi-paso sin conexion a la nube.
- Automatizacion de tareas con herramientas: la plantilla de chat con soporte de function calling permite construir agentes que consultan APIs, bases de datos o servicios externos en flujos multi-paso.
- Procesamiento de documentos largos: con 128K de contexto puede resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas en una sola pasada.
- Evaluacion y generacion de problemas de benchmark: util como generador de soluciones de referencia o para aumentar datasets de matematicas y codigo en pipelines de investigacion.

## Benchmarks y rendimiento

Resultados publicados por el autor (bf16 en vLLM; "thinking, 8K" = hasta 8.192 tokens de pensamiento; "–" = no medido):

| Benchmark | Configuracion | MiniCPM5-2B | CherryPit-1.0 |
|---|---|---:|---:|
| AIME 2025 | thinking, 8K, media de 4 | – | 47,5 |
| AIME 2026 | thinking, 8K, media de 4 | – | 56,7 |
| HMMT Feb 2025 | thinking, 8K, media de 4 | – | 29,2 |
| HMMT Feb 2026 | thinking, 8K, media de 4 | – | 27,3 |
| AMC 2023 | thinking, 8K, media de 4 | – | 88,1 |
| MATH-500 | sin thinking, greedy | 79,4 | 87,8 |
| LiveCodeBench v6 | thinking, 8K | – | 46,3 |
| LiveCodeBench v6 (dificiles) | thinking, 8K, sonda de 80 | – | 24,2 |
| LiveCodeBench v6 | sin thinking, media de 4 | 30,4 | 31,0 |
| HumanEval+ | sin thinking, greedy | 85,4 | 82,9 |
| MBPP+ | sin thinking, greedy | 61,9 | 67,2 |
| WebApp1K-React | sin thinking, 1.000 tareas | – | 79,9 |
| FullStack Bench (web) | sin thinking, 98 items x5 | – | 46,6 |
| IFEval | estricto, nivel de prompt | – | 83,2 |

En el conjunto agrupado de 163 problemas de competicion, la puntuacion es 51,7. En LiveCodeBench con thinking consume una media de 6.176 tokens por problema. El autor advierte que las comparaciones con MiniCPM5-2B son aproximadas, ya que sus resultados proceden de una ejecucion separada con thinking desactivado.

Impacto de la cuantizacion Q4_K_M (reconvertida a bf16 y reevaluada):

| Benchmark | bf16 | Q4_K_M |
|---|---:|---:|
| LiveCodeBench v6, thinking 8K | 46,3 | 41,1 |
| LiveCodeBench v6, sin thinking | 31,0 | 29,6 |
| HumanEval+ | 82,9 | 84,8 |
| MBPP+ | 67,2 | 63,8 |
| MATH-500 | 87,8 | 84,8 |
| IFEval | 83,2 | 81,9 |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 5 GB para los pesos (el repo ocupa 5,0 GB), mas overhead de activaciones y KV cache; con contexto largo el consumo crece de forma significativa.
- VRAM estimada en Q4_K_M: en torno a 1,5-2 GB para los pesos, lo que permite ejecucion holgada en GPUs consumer.
- GPUs recomendadas: A100 o H100 para despliegue en produccion con contexto largo y batching; RTX 4090, RTX 3090 o RTX 4080 para bf16 en una sola tarjeta.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB o mas en bf16, y en equipos con 4 GB o mas usando GGUF Q4_K_M. Tambien es viable en CPU via llama.cpp.
- Opciones de despliegue: transformers, vLLM (comando de ejemplo `vllm serve DRUPEs/CherryPit-1.0-2B --max-model-len 32768`), llama.cpp, Ollama y LM Studio mediante el repo GGUF, y text-generation-inference (tag TGI).
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica que la velocidad es identica a la de MiniCPM5-2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | HumanEval+ | Licencia |
|---|---:|---:|---:|---:|---|
| CherryPit-1.0-2B | ~2,5B | 128K | 87,8 | 82,9 | Apache 2.0 |
| MiniCPM5-2B (base) | ~2B | 128K | 79,4 | 85,4 | no disponible en la informacion |
| Alternativas de ~2-3B (Qwen, Gemma, Phi) | ~2-3B | variable | no disponible | no disponible | variable |

La comparacion directa disponible es con MiniCPM5-2B: CherryPit mejora MATH-500 en +8,4 puntos y MBPP+ en +5,3, pero retrocede en HumanEval+ (-2,5) y en LiveCodeBench sin thinking solo avanza +0,6. No se dispone de datos de benchmarks frente a otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de 2B: puede responder con seguridad a cuestiones en las que se equivoca; conviene verificar las respuestas criticas.
- HumanEval+ queda ligeramente por debajo de MiniCPM5-2B (82,9 frente a 85,4).
- Solo probado en ingles; no hay evidencia de calidad en castellano ni en otros idiomas.
- La cuantizacion Q4_K_M degrada especialmente el razonamiento en modo thinking (LiveCodeBench cae 5,2 puntos); si hay memoria, el autor recomienda Q5_K_M o superior.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de este tamano, agravado en tareas de codigo y matematicas cuando el presupuesto de pensamiento es insuficiente.
- Las comparaciones con el modelo base son aproximadas: los resultados de MiniCPM5-2B proceden de una ejecucion separada y con thinking desactivado.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DRUPEs/CherryPit-1.0-2B
- Version GGUF: https://huggingface.co/DRUPEs/CherryPit-1.0-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
