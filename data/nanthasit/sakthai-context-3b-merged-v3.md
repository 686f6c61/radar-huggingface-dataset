# Nanthasit/sakthai-context-3b-merged-v3

## Resumen

SakThai Context 3B — Merged v3 es un modelo de generacion de texto de 3.000 millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como un merge de pesos completos a partir de Qwen/Qwen2.5-3B-Instruct y del adaptador QLoRA Nanthasit/sakthai-context-3b-tools-sft-v3 (r16, 3 epocas), fusionado en fp16 sobre CPU de Colab.

El modelo esta orientado a agentes conversacionales que necesitan invocar herramientas de forma fiable: su propuesta de valor no es el razonamiento generalista, sino la seleccion y construccion de llamadas a funciones. El autor publica resultados propios en SakThai Bench v2 (88,6 % de seleccion) y en el Berkeley Function Calling Leaderboard v3 (94,44 % de seleccion non-live, 74,31 % de AST non-live macro), lo que lo situa como una opcion ligera para pipelines de agentes en entornos con recursos limitados.

Se distribuye bajo licencia Apache 2.0, solo en ingles, con pesos safetensors y cuantizaciones GGUF (Q4_K_M) listas para Ollama y llama.cpp. En el momento de la consulta acumula unas 6.108 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-3B-Instruct |
| Parametros totales | 3B (aproximadamente 3.000 millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M incluida en el repositorio; safetensors en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de la familia Qwen2. Sobre esa base se entreno un adaptador QLoRA de rango 16 durante 3 epocas usando el dataset Nanthasit/sakthai-cycle-suite-v1 (version v1.4.0, solo en ingles, con un diseno que el autor denomina "zero-leak", es decir, sin fuga entre conjuntos de entrenamiento y evaluacion). El adaptador se fusiono posteriormente con los pesos base en fp16, dando lugar a este modelo de pesos completos.

El entrenamiento se realizo en una GPU Kaggle T4, lo que indica un presupuesto de computo modesto y un enfoque de ajuste supervisado (SFT) sobre datos de llamadas a herramientas, no de RLHF o DPO. La innovacion principal no es arquitectonica sino de datos y evaluacion: el autor publica un benchmark propio (SakThai Bench v2) y evalua contra BFCL v3, e incluye una metrica de "held-out tools" (n=41) para medir generalizacion a herramientas no vistas durante el entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat compatible con la plantilla de Qwen2.5.
- Tool calling y function calling: seleccion de herramientas, extraccion de argumentos y generacion de llamadas estructuradas.
- Evaluado especificamente en BFCL v3 (non-live selection y AST) y en SakThai Bench v2.
- Capacidad de generalizacion a herramientas no vistas (metrica held-out tools, 78,0 %).
- Soporte de razonamiento multi-paso orientado a agentes, segun los tags del modelo (agent, multi-step).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Agentes de atencion al cliente con invocacion de APIs: el modelo puede decidir que herramienta llamar (consulta de pedidos, cambios de direccion, escalado a humano) y generar los argumentos en JSON. Su BFCL v3 non-live selection del 94,44 % lo hace adecuado para enrutado de herramientas en produccion.
- Automatizacion de tareas internas con function calling: integracion en asistentes que consultan bases de datos, calendarios o sistemas de tickets mediante esquemas de funciones. El tamano de 3B permite desplegarlo en una sola GPU consumer.
- Pipelines de agentes en entornos con recursos limitados: al caber en cuantizacion Q4_K_M (alrededor de 2 GB de pesos), puede ejecutarse en portatiles o instancias pequenas con Ollama, sirviendo como planificador de herramientas en arquitecturas multi-agente.
- Enrutado de consultas y clasificacion de intenciones con salida estructurada: el modelo puede mapear una peticion del usuario a una de N herramientas disponibles, util como primera etapa de un sistema RAG o de orquestacion.
- Prototipado rapido de asistentes con herramientas: gracias a la compatibilidad con transformers y Ollama (`ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v3`), se puede levantar un entorno de pruebas en minutos sin infraestructura dedicada.
- Evaluacion comparativa de modelos de tool calling: el autor mantiene un leaderboard publico (SakThai Leaderboard) donde este modelo sirve como referencia de la gama 3B para comparar contra adaptadores y modelos de otros tamanos.
- Generacion de llamadas a funciones en flujos de CI/CD o scripts de automatizacion: el modelo puede traducir instrucciones en lenguaje natural a invocaciones de herramientas internas, aunque con las cautelas de fiabilidad que se detallan mas abajo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88,6 % |
| SakThai Bench v2 | Overall Strict | 34,7 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 % |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 94,44 % |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 74,31 % |
| BFCL v3 (n=1240) | Overall AST (micro) | 73,39 % |

El autor reporta tambien un 50,0 % de acierto parcial y 1 caso degenerado en SakThai Bench v2 (500 ejemplos). La diferencia entre seleccion (88,6 %) y strict (34,7 %) sugiere que el modelo elige bien la herramienta pero falla con frecuencia en los argumentos exactos, un patron coherente con el AST de BFCL (74,31 %) frente al selection (94,44 %).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 6-7 GB (pesos de 3B mas overhead de contexto y KV cache); en Q4_K_M, alrededor de 2-2,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas en fp16 (RTX 3060 12 GB, RTX 4070, RTX 4090); en cuantizacion Q4_K_M cabe en GPUs de 4 GB (GTX 1650, RTX 3050) y en CPU con llama.cpp.
- Cabe en GPU consumer: si, tanto en fp16 en tarjetas de gama media como en cuantizacion en gama de entrada.
- Opciones de despliegue: transformers (AutoModelForCausalLM), Ollama (`ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v3`), llama.cpp con el GGUF Q4_K_M, text-generation-inference (el tag endpoints_compatible esta presente) y vLLM de forma previsible al ser arquitectura Qwen2, aunque no se documenta explicitamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento y las evaluaciones se realizaron en Kaggle T4, lo que da una referencia de que el modelo es ejecutable en GPUs de 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v3 (este) | 3B | No disponible | 74,31 % (non-live macro) | Apache 2.0 | HF + GGUF |
| sakthai-context-3b-merged-v6 | 3B | No disponible | 77,3 % | Apache 2.0 | HF + GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | No disponible | 65,6 % | Apache 2.0 | Adaptador LoRA |
| sakthai-context-0.5b-merged-v8 | 0,5B | No disponible | 47,6 % | Apache 2.0 | HF + GGUF |
| Qwen2.5-3B-Instruct (base) | 3B | 32.768 tokens (segun documentacion publica de Qwen) | No disponible en la informacion proporcionada | Apache 2.0 | HF |

Dentro de la propia familia SakThai, este modelo es la version previa al flagship v6, que mejora el AST en unos 3 puntos porcentuales (77,3 % frente a 74,31 %). Frente a la base Qwen2.5-3B-Instruct, el ajuste esta orientado a tool calling, aunque no se dispone de resultados comparativos directos de la base en BFCL en la informacion proporcionada.

## Limitaciones y advertencias

- Desequilibrio entre seleccion y argumentos: la brecha entre Overall Selection (88,6 %) y Overall Strict (34,7 %) indica una tasa alta de llamadas con argumentos incorrectos o incompletos; en produccion conviene validar los argumentos con esquemas JSON y reintentos.
- Solo ingles: la model card declara exclusivamente el idioma en; no hay soporte multilingue documentado.
- Longitud de contexto no especificada: aunque hereda la arquitectura de Qwen2.5, la informacion disponible no confirma la ventana de contexto efectiva tras el ajuste.
- Riesgo de alucinacion en nombres de herramientas y parametros: al ser un modelo de 3B ajustado por SFT, puede inventar funciones o campos no presentes en el esquema; se recomienda restringir la salida con gramaticas o validacion estricta.
- Resultados no verificados: todas las metricas son declaradas por el autor y figuran con `verified: false`; no hay evaluacion independiente.
- Modelo de nicho con baja traccion: 0 likes y unas 6.108 descargas en el momento de la consulta; la comunidad y el soporte son limitados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Estado "PREV": el propio autor lo marca como version previa al flagship v6, por lo que para nuevos despliegues recomienda la version mas reciente de la familia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Flagship de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
