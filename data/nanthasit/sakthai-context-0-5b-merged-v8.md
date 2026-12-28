# Nanthasit/sakthai-context-0.5b-merged-v8

## Resumen

SakThai Context 0.5B Merged v8 es un modelo de generacion de texto de 0,5 mil millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como un merge de pesos completos de Qwen/Qwen2.5-0.5B-Instruct con el adaptador LoRA Nanthasit/sakthai-context-0.5b-tools-sft-v8 (rango LoRA r16, epoca 2), orientado a escenarios de agentes conversacionales ligeros.

El modelo ocupa un nicho muy concreto: ofrecer capacidad de seleccion y generacion de llamadas a herramientas en un tamano que cabe en menos de 1 GB de almacenamiento, pensado para despliegue en entornos de borde o con VRAM muy limitada. Su relevancia actual reside en que los modelos de 0,5B rara vez se evaluan con un benchmark externo de funcionamiento real como BFCL v3; este modelo publica resultados en SakThai Bench v2 y en el Berkeley Function Calling Leaderboard v3.

El autor advierte que existe una version posterior (sakthai-context-0.5b-merged-v9) que deberia usarse salvo que se necesite especificamente la v8. La fecha de creacion en el Hub es el 18 de diciembre de 2026, con ultima actualizacion el 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2 (familia Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican GGUFs en la informacion disponible; el repo contiene safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Tipo de modelo | Pesos completos (full-weight merge de LoRA r16, epoca 2) |
| Tamano del repositorio | 1,0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredando la arquitectura de Qwen/Qwen2.5-0.5B-Instruct con 494 millones de parametros. El proceso de obtencion es un merge de pesos completos: se parte del modelo base Instruct y se fusiona el adaptador LoRA sakthai-context-0.5b-tools-sft-v8 (rango r16, entrenado durante 2 epocas con una mezcla de datos descrita como "simple x3 + parallel x3", es decir, llamadas simples triplicadas y llamadas en paralelo triplicadas).

La model card indica que los modelos merged comparten la puntuacion del adaptador del que derivan, por lo que las evaluaciones de SakThai Bench v2 y BFCL v3 corresponden al comportamiento tras el merge del LoRA sobre el base. No se detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales mas alla del ajuste supervisado. Tampoco se describen innovaciones tecnicas como decodificacion especulativa ni atencion lineal; el modelo se presenta como un ajuste orientado a tool calling sobre una arquitectura densa convencional.

## Capacidades

- Generacion de texto conversacional y de seguimiento de instrucciones (heredadas de Qwen2.5-0.5B-Instruct).
- Tool calling y function calling, con enfasis en la seleccion correcta de herramienta y en la generacion de argumentos (evaluado en SakThai Bench v2 y BFCL v3).
- Soporte de llamadas en paralelo (el adaptador base incluye datos "parallel x3").
- Manejo de preguntas de irrelevancia (no llamada a herramienta cuando no procede), medida en BFCL v3 no-call.
- Capacidad de agente de un paso: seleccion de herramienta y generacion de llamada para integracion en pipelines de agentes.
- Capacidad multilingue: no disponible (solo ingles declarado).
- Razonamiento avanzado, matematicas, codigo general, vision o audio: no documentadas en la informacion disponible.

## Casos de uso

- Enrutamiento de llamadas a herramientas en asistentes ligeros: el modelo selecciona la herramienta correcta entre un catalogo dado, con 84,4 % de seleccion en SakThai Bench v2, lo que permite usar un modelo de 0,5B como primera capa de un enrutador en place de un modelo mayor.
- Despliegue en dispositivos de borde: con menos de 1 GB de peso en safetensors y 494 millones de parametros, cabe en CPU o GPU integrada para asistentes offline que solo necesitan decidir que funcion invocar y con que argumentos.
- Automatizacion de agentes con llamadas en paralelo: el entrenamiento incluye llamadas paralelas, lo que permite generar varias invocaciones de herramientas en una sola respuesta para escenarios como consultar varios endpoints a la vez.
- Preprocesado de intenciones en backends de bajo coste: actua como filtro que decide si una solicitud requiere tool call o no (evaluado en BFCL v3 irrelevance), reduciendo llamadas innecesarias antes de llegar a modelos mayores.
- Integracion via Hugging Face Inference Endpoints: la model card declara endpoints_compatible y text-generation-inference, lo que facilita desplegarlo como endpoint gestionado con un coste minimo.
- Prototipado rapido de pipelines de agentes en entornos con memoria limitada (por ejemplo, notebooks o contenedores con GPU T4, plataforma usada por el autor para las evaluaciones BFCL).
- Clasificacion de solicitudes en sistemas de tickets: dado un esquema de funciones de negocio, el modelo puede asignar la funcion correspondiente con una tasa de seleccion alta en su benchmark interno, aunque con baja precision estricta.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor del modelo en la model card (no verificados de forma independiente).

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 84,4 |
| SakThai Bench v2 | Overall Strict | 32,0 |
| SakThai Bench v2 | Overall Partial | 42,7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78,0 |
| SakThai Bench v2 | Degeneraciones | 0 |
| BFCL v3 (no-live) | Selection macro | 77,69 |
| BFCL v3 (no-live) | AST macro | 47,56 |
| BFCL v3 (no-live) | Overall selection | 75,24 |
| BFCL v3 (no-live) | Overall AST micro | 50,73 |

El autor indica que la evaluacion BFCL v3 se ejecuto sobre 1.240 filas con un tiempo de 287,2 segundos en una Kaggle T4. La model card resume la puntuacion principal como 47,6 % en BFCL v3 non-live AST y 84,4 % en sakthai-bench-v2 selection.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 494 millones de parametros en precision completa (fp32) el peso ronda 2 GB, en bf16/fp16 aproximadamente 1 GB, y en cuantizaciones de 8 o 4 bits seria inferior a 1 GB (no se publican pesos GGUF para esta variante concreta).
- GPU recomendadas: el autor uso una Kaggle T4 para las evaluaciones BFCL v3; cualquier GPU con al menos ~2 GB de VRAM en fp16 es suficiente. No se publican recomendaciones adicionales.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo reciente (GTX 1660, RTX 3060, RTX 4090, etc.) y tambien en CPU con memoria suficiente.
- Opciones de despliegue: transformers (libreria declarada), Hugging Face Inference Endpoints (endpoints_compatible) y Text Generation Inference (text-generation-inference, segun tags). Para llama.cpp, Ollama o vLLM no hay soporte declarado en la informacion disponible.
- Latencia y throughput: no disponible; solo se conoce el tiempo de evaluacion de BFCL v3 (287,2 segundos para 1.240 filas en una T4), que no equivale a una medida aislada de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SakThai Context 0.5B Merged v8 (este modelo) | 0,5B | no disponible | 47,6 % | 84,4 % | Apache 2.0 | Pesos completos safetensors |
| SakThai Context 0.5B Merged v9 | 0,5B | no disponible | no disponible | no disponible | Apache 2.0 | Version posterior recomendada por el autor |
| SakThai Context 1.5B Tools SFT v7 | 1,5B | no disponible | 65,6 % | 90,6 % | Apache 2.0 | Adaptador LoRA |
| SakThai Context 3B Merged v8.1 | 3B | no disponible | 86,5 % | 86,0 % | Apache 2.0 | Pesos completos + GGUF |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible | no disponible | no disponible | Apache 2.0 | Modelo base original, sin afinado especifico de tool calling |

Dentro de la propia familia SakThai, este modelo es la opcion "Edge" (0,5B), con menor rendimiento en BFCL que las variantes de 1,5B y 3B pero con menor huella de memoria. Frente a Qwen2.5-0.5B-Instruct, el ajuste LoRA sobre tool calling es la diferencia principal documentada. No se han encontrado en la informacion disponible comparativas con modelos externos de 0,5B especializados en function calling.

## Limitaciones y advertencias

- El autor recomienda usar sakthai-context-0.5b-merged-v9 en lugar de esta v8, salvo necesidad especifica de la version 8.
- La metrica Overall Strict en SakThai Bench v2 es baja (32,0), lo que indica que la salida exacta de los argumentos de la llamada falla con frecuencia aunque la seleccion de herramienta sea correcta.
- El BFCL v3 AST micro (50,73) y el AST macro (47,56) son moderados, por lo que la generacion de argumentos en llamadas reales tiene margen de error relevante.
- Solo admite ingles segun los metadatos; no hay soporte multilingue declarado.
- La longitud de contexto no esta documentada en la informacion proporcionada; no se debe asumir la de Qwen2.5 sin verificarlo.
- Resultados de benchmarks no verificados de forma independiente (todos marcados como verified: false en el model-index).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del model card del autor y las del modelo base Qwen2.5-0.5B-Instruct.
- No se publican pesos cuantizados GGUF para esta variante, lo que limita el despliegue directo en runtimes como llama.cpp u Ollama sin conversion propia.
- El modelo es una fusion de un LoRA entrenado con solo 2 epocas y un dataset descrito de forma escueta; el riesgo de sobreajuste al estilo de los datos de entrenamiento (llamadas simples y paralelas) no esta analizado.
- Riesgo de alucinacion no evaluado de forma especifica en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version posterior v9: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Adaptador LoRA origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Perfil del autor: https://huggingface.co/Nanthasit
- Leaderboard en Hugging Face Spaces: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Familia SakThai (ejemplos): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1, https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2 (referenciado como Nanthasit/sakthai-bench-v2)
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html (referenciado como gorilla-llm/Berkeley-Function-Calling-Leaderboard)
