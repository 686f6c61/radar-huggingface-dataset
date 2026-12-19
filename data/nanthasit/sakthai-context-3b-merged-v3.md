# Nanthasit/sakthai-context-3b-merged-v3

## Resumen

SakThai Context 3B — Merged v3 es un modelo de generacion de texto de 3.000 millones de parametros derivado de Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario Nanthasit dentro de la familia SakThai. Se trata de un merge de pesos completos (fp16) del adaptador QLoRA `sakthai-context-3b-tools-sft-v3` sobre el modelo base, orientado especificamente a tool calling y function calling en ingles.

El modelo resuelve el problema de seleccionar y emitir llamadas a herramientas con formato correcto en escenarios de agentes, y se distribuye con cuantizaciones GGUF listas para Ollama y llama.cpp, ademas de pesos safetensors para transformers. Su relevancia radica en que ofrece un perfil de tool calling competitivo en un tamano de 3B que cabe en GPU de consumo, con licencia Apache 2.0.

La informacion disponible no detalla la longitud de contexto efectiva del modelo ni el numero exacto de tokens de entrenamiento; la model card lo describe como una "receta de configuracion" de la familia SakThai con pesos completos y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 3B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M incluido en el repo); pesos fp16 safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5, partiendo de `Qwen/Qwen2.5-3B-Instruct`. Sobre esa base se entreno un adaptador QLoRA con rango 16 durante 3 epochs sobre el dataset `Nanthasit/sakthai-cycle-suite-v1` v1.4.0 (solo ingles, etiquetado como zero-leak), y posteriormente se fusiono en fp16 en CPU (Colab) para producir los pesos completos. El entrenamiento se realizo en una Kaggle T4.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el modelo es un merge de `sakthai-context-3b-tools-sft-v3` y que el flujo incluye QLoRA y merge, pero no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos en formato estructurado.
- Soporte para agentes y razonamiento multi-paso orientado a llamadas a herramientas.
- Capacidad de generalizacion a herramientas no vistas durante el entrenamiento (held-out tools).
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni multilingueismo fuera del ingles.

## Casos de uso

- Asistentes de agentes en produccion: el modelo puede seleccionar la herramienta adecuada y emitir argumentos validos en llamadas encadenadas, gracias a su entrenamiento especifico en tool calling y a las puntuaciones de seleccion en BFCL v3.
- Automatizacion de flujos con APIs: integrado en pipelines que requieren function calling, el modelo traduce lenguaje natural a llamadas JSON a endpoints internos.
- Chatbots de atencion al cliente con acciones: puede gestionar conversaciones multi-turno y decidir cuando invocar funciones de consulta de pedidos, reservas o tickets.
- Enrutamiento de consultas en sistemas RAG: el modelo clasifica la intencion del usuario y llama a la herramienta de recuperacion correspondiente antes de responder.
- Despliegue en edge y entornos con recursos limitados: al ser un 3B con GGUF Q4_K_M, puede ejecutarse en portatiles y dispositivos con poca VRAM mediante Ollama o llama.cpp.
- Evaluacion y benchmarking de tool calling: util como modelo de referencia en pipelines de evaluacion de agentes en ingles, con scores publicados en BFCL v3 y SakThai Bench v2.
- Prototipado rapido de agentes en investigacion: su licencia Apache 2.0 y su tamano permiten iterar en una sola GPU de consumo sin restricciones de uso comercial.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 88.6 |
| SakThai Bench v2 | Overall Strict | 34.7 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 78.0 |
| BFCL v3 (n=1240) | Non-Live Selection | 94.44 |
| BFCL v3 (n=1240) | Non-Live AST | 74.31 |
| BFCL v3 (n=1240) | Overall AST | 73.39 |

La model card indica ademas 50.0% partial y 1 caso degenerado en bench-v2 (500), y un overall de 88.47% en BFCL v3. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en fp16 para 3B; en torno a 2-3 GB con cuantizacion GGUF Q4_K_M.
- GPU recomendadas: A100, H100 o L4 para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4070 para inferencia local en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4 GB o mas usando GGUF Q4_K_M.
- Opciones de despliegue: transformers, Ollama (`ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v3`), llama.cpp, text-generation-inference (el tag `text-generation-inference` y `endpoints_compatible` estan presentes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v3 | 3B | No disponible | 74.31 (non-live macro) | Apache 2.0 | Pesos completos + GGUF |
| sakthai-context-1.5b-tools-sft-v3 | 1.5B | No disponible | 61.4 | No disponible | Adaptador LoRA |
| sakthai-context-0.5b-merged-v8 | 0.5B | No disponible | 47.6 | No disponible | Pesos completos |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | No disponible | No disponible | Apache 2.0 | Pesos completos |

La comparativa se limita a los modelos de la propia familia SakThai recogidos en la model card; no se dispone de datos de BFCL v3 para el modelo base Qwen2.5-3B-Instruct en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`), por lo que deben tomarse con cautela.
- La diferencia entre Selection (94.44) y AST (74.31) en BFCL v3 sugiere que, aunque elige bien la herramienta, la generacion exacta de argumentos es menos fiable.
- El score Strict en SakThai Bench v2 es bajo (34.7), lo que indica que las respuestas estrictamente correctas son una fraccion minoritaria.
- Riesgo de alucinacion en llamadas a herramientas no vistas o con esquemas complejos; se recomienda validacion de argumentos en produccion.
- No se documenta la longitud de contexto efectiva; no asumir ventanas largas sin verificar.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-3B-Instruct.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Coleccion de la familia SakThai: https://huggingface.co/collections/Nanthasit/sakthai-model-family-6a64745450b12d421c1f9f02
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Benchmark BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
