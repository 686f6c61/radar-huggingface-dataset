# flintglass/PrismPromQL-4B

## Resumen

PrismPromQL-4B es un adaptador LoRA (PEFT) para Qwen/Qwen3.5-4B, desarrollado por flintglass y publicado el 17 de diciembre de 2026, especializado en la generacion de consultas PromQL para Prometheus y entornos de observabilidad. Su proposito es resolver la brecha de rendimiento de los modelos generalistas en un lenguaje de dominio muy especifico: PromQL, donde la sintaxis estricta y la semantica de series temporales provocan tasas de fallo elevadas incluso en modelos frontera.

El modelo se entrena exclusivamente sobre un corpus sintetico verificado por ejecucion (flintglass/PrismPromQL-Hard-Corpus, 100 % Apache-2.0), con separacion estricta entre train, validation y hard_test. El autor reporta un salto de 22,60 % a 80,60 % en All-Pass@1 sobre 500 tareas y 2.000 evaluaciones reales contra TSDB, superando a modelos frontera de 27B-120B en esta tarea concreta. Es relevante porque demuestra que un adaptador de ~0,2 GB sobre un modelo de 4B puede dominar una tarea de dominio estrecho con un coste de despliegue minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | ~4B (modelo base) + adaptador LoRA de ~0,2 GB en repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repo separado (flintglass/PrismPromQL-4B-GGUF); bfloat16 en PEFT |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-4B, un transformer decoder-only de ~4.000 millones de parametros. El adaptador se distribuye en formato PEFT con pesos safetensors y requiere cargar el modelo base junto con el adaptador mediante `PeftModel.from_pretrained`. El autor ofrece tambien una version GGUF Q4_K_M independiente para inferencia local en Ollama, llama.cpp o LM Studio.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismPromQL-Hard-Corpus, un corpus sintetico 100 % Apache-2.0 con tareas PromQL verificadas por ejecucion contra instancias reales de TSDB. Los conjuntos train, validation y hard_test son disjuntos. El checkpoint seleccionado es el de la epoca 3, elegido mediante seleccion estricta sobre validation (79,00 %), no sobre test. Cada tarea se evalua con cuatro instantaneas de TSDB (4/4 Exec Pass), lo que penaliza consultas sintacticamente validas pero semanticamente incorrectas. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de consultas PromQL para Prometheus (alertas y recording rules).
- Razonamiento sobre series temporales y metricas de observabilidad.
- Cumplimiento estricto de sintaxis PromQL: 99,40 % de tasa de validez con el parser oficial en Rust (`promql-parser`).
- Verificacion por ejecucion: las consultas generadas se validan contra instantaneas reales de TSDB.
- Reduccion de verbosidad: 54,3 tokens de salida de media frente a 66,5 del modelo base (-18,3 %).
- Capacidades heredadas del modelo base Qwen/Qwen3.5-4B (generacion de texto, codigo, razonamiento general), aunque el ajuste esta orientado a PromQL.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Generacion automatica de alertas de Prometheus: el modelo produce expresiones PromQL que se validan contra el parser oficial y se ejecutan contra TSDB antes de desplegarse, reduciendo falsos positivos en reglas de alerta.
- Asistente de SRE en incidentes: dado un sintoma (latencia, saturacion, errores), el modelo propone consultas PromQL para diagnosticar la causa raiz en dashboards y paneles de Grafana.
- Creacion de recording rules: el modelo traduce descripciones en lenguaje natural a reglas de agregacion precalculadas, optimizando el coste de consulta en Prometheus.
- Integracion en pipelines de CI/CD de observabilidad: validacion automatica de reglas PromQL en repositorios de infraestructura (alertmanager, kube-prometheus-stack) antes de mergear.
- Migracion de consultas entre sistemas de metricas: el modelo puede adaptarse a traducir expresiones entre dialectos PromQL y otros lenguajes de consulta de series temporales.
- Chatbot de autoservicio para equipos de desarrollo: los desarrolladores describen la metrica que necesitan y el modelo devuelve la consulta lista para copiar en Grafana, con validacion sintactica previa.
- Generacion de paneles de Grafana: a partir de una descripcion de SLO o SLA, el modelo produce las consultas PromQL subyacentes a cada panel.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `PrismPromQL hard_test` (n=500 tareas, 2.000 evaluaciones contra TSDB, temperature=0.0, 0 errores de API):

| Modelo | All-Pass@1 | PromQL valido | 4/4 Exec Pass | Snapshot Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismPromQL-4B (4B) | 80,60 % | 99,40 % | 80,60 % | 81,60 % | 54,3 |
| Gemma-4-31B-IT (frontera) | 68,00 % | 96,40 % | 68,00 % | 69,45 % | 61,6 |
| Qwen3.8-27B (frontera) | 56,20 % | 86,40 % | 56,20 % | 56,90 % | 56,4 |
| Qwen3.6-35B-A3B (frontera) | 54,80 % | 78,80 % | 54,80 % | 55,85 % | 55,6 |
| DeepSeek-V3.2 (frontera) | 47,40 % | 87,60 % | 47,40 % | 49,10 % | 61,8 |
| GPT-OSS-120B (frontera) | 42,80 % | 51,00 % | 42,80 % | 43,10 % | 423,1 |
| Qwen/Qwen3.5-4B (base) | 22,60 % | 54,00 % | 22,60 % | 22,95 % | 66,5 |

Mejora sobre el modelo base: +58,00 puntos en All-Pass@1. El checkpoint seleccionado (epoca 3) obtuvo 79,00 % en validation.

## Requisitos de hardware

- VRAM estimada en bfloat16: ~8-10 GB para el modelo base de 4B mas el adaptador LoRA.
- VRAM estimada con GGUF Q4_K_M: ~3-4 GB, apto para GPU de consumo.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100/H100 solo si se sirve en produccion con alta concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas con 4-6 GB usando el GGUF Q4_K_M.
- Opciones de despliegue: `transformers` + `peft` para el adaptador; llama.cpp, Ollama y LM Studio para el GGUF; vLLM y TGI para el adaptador en servidor (requieren cargar el modelo base y fusionar o servir el adaptador).
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo genera 54,3 tokens de media por respuesta, lo que reduce el coste de inferencia frente al modelo base (66,5 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (PromQL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPromQL-4B | ~4B + LoRA | no disponible | 80,60 % | Apache-2.0 | HF (PEFT + GGUF) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | 22,60 % | Apache-2.0 | HF |
| Gemma-4-31B-IT | 31B | no disponible | 68,00 % | no disponible | HF |
| Qwen3.8-27B | 27B | no disponible | 56,20 % | no disponible | HF |
| DeepSeek-V3.2 | no disponible | no disponible | 47,40 % | no disponible | HF |

La comparativa se limita a la tarea PromQL evaluada por el autor; no hay datos de benchmarks generales (MMLU, HumanEval) en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos: el rendimiento en consultas PromQL del mundo real puede diferir del reportado, especialmente con metricas no representadas en el corpus.
- Idioma limitado al ingles: las descripciones en castellano u otros idiomas pueden degradar la calidad de las consultas generadas.
- Riesgo de alucinacion en nombres de metricas y etiquetas: el modelo puede inventar series que no existen en el TSDB del usuario; se recomienda validar toda consulta generada contra las metricas reales antes de usarla en alertas de produccion.
- El autor recomienda explicitamente validar las consultas de alerta y recording contra el Prometheus en vivo antes de llevarlas a produccion.
- Dependencia del modelo base: el adaptador requiere cargar Qwen/Qwen3.5-4B, por lo que la licencia y las limitaciones del modelo base aplican en cascada.
- Contexto maximo no documentado en la informacion proporcionada; no se garantiza el rendimiento en prompts muy largos con muchas metricas de contexto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni informes independientes de terceros.
- El checkpoint se selecciono por validation (79,00 %) y el rendimiento en test (80,60 %) es ligeramente superior, lo que sugiere que la seleccion no esta sobreajustada al test, pero no elimina el riesgo de sobreajuste al corpus sintetico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPromQL-4B
- Version GGUF: https://huggingface.co/flintglass/PrismPromQL-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
