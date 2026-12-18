# flintglass/Gemma-4-E4B-PrismPromQL

## Resumen

Gemma-4-E4B-PrismPromQL es un adaptador LoRA (PEFT) especializado en la generacion de consultas PromQL para Prometheus, desarrollado por el usuario flintglass sobre el modelo base google/gemma-4-e4b-it. Su proposito es resolver un problema muy concreto de observabilidad y SRE: traducir intenciones en lenguaje natural (alertas, recording rules, paneles) a consultas PromQL sintacticamente validas y ejecutables contra un TSDB real. El adaptador se entrena sobre el corpus sintetico flintglass/PrismPromQL-Hard-Corpus, con verificacion de ejecucion contra Prometheus en vivo.

La relevancia de este modelo radica en que un adaptador pequeno (repo de 0.3 GB) supera en su tarea especifica a modelos frontera de decenas de miles de millones de parametros, segun los datos publicados por el autor: 81.20% de All-Pass@1 frente al 68.00% de Gemma-4-31B-IT o el 47.40% de DeepSeek-V3.2. Ademas, reduce la longitud media de salida de 112.2 a 63.2 tokens, lo que abarata la inferencia en pipelines de generacion automatica de alertas.

El modelo esta publicado con licencia Apache-2.0, en formato PEFT/safetensors, y solo soporta ingles. Existe una version GGUF Q4_K_M publicada por el mismo autor para inferencia local en Ollama, llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma-4-E4B-IT) con adaptador LoRA via PEFT |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0.3 GB; los parametros del base no se detallan en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador PEFT en safetensors; existe GGUF Q4_K_M publicado aparte por el autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA adapter); GGUF Q4_K_M en repo separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (PEFT) montado sobre google/gemma-4-e4b-it, un transformer decoder-only de la familia Gemma 4. No se modifican los pesos del modelo base: el adaptador se carga con PeftModel.from_pretrained sobre el base en bfloat16. El autor no detalla en la informacion disponible el rango del LoRA, los modulos objetivo ni los hiperparametros de entrenamiento.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismPromQL-Hard-Corpus, un dataset sintetico 100% Apache-2.0 con tareas PromQL verificadas por ejecucion contra un TSDB Prometheus en vivo. Los splits train, validation y hard_test son disjuntos. El checkpoint seleccionado es el de la epoca 3, elegido mediante seleccion estricta solo sobre validation (80.67% en validacion). La evaluacion en hard_test (n=500 tareas, 2,000 evaluaciones contra TSDB en vivo) reporta 81.20% de All-Pass@1, 98.80% de tasa de validez con el parser oficial Rust promql-parser y 82.05% de Snapshot Pass. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de consultas PromQL para Prometheus: alertas, recording rules y expresiones de agregacion.
- Verificacion de ejecucion: las salidas se evaluan contra un TSDB real en 4 snapshots, no solo por validez sintactica.
- Cumplimiento del parser oficial Rust promql-parser (98.80% de validez).
- Reduccion de tokens de salida: media de 63.2 tokens frente a 112.2 del base, util para pipelines de bajo coste.
- Especializacion en tareas "hard" de PromQL (corpus PrismPromQL-Hard-Corpus).
- Capacidades generales heredadas del base Gemma-4-E4B-IT (generacion de texto, razonamiento, codigo) aunque no se documentan en la ficha del adaptador.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Multilingue: no; solo ingles.

## Casos de uso

- Generacion automatica de alertas de Prometheus: a partir de una descripcion en lenguaje natural ("alerta si el p99 de latencia de la API supera 500 ms durante 5 minutos"), el modelo produce una expresion PromQL valida que se puede validar contra el TSDB antes de desplegarla.
- Asistentes de SRE en incidentes: integrado en un chatbot de guardia que traduce sintomas reportados ("el cluster tiene CPU alta en los nodos de ingesta") a consultas PromQL ejecutables en el dashboard de incidentes.
- Recording rules en pipelines de CI/CD: el modelo genera reglas de grabacion a partir de especificaciones de servicio y estas se validan con promql-parser y contra un TSDB de staging antes de fusionar el PR.
- Migracion de dashboards: conversion de consultas heredadas o mal formadas a PromQL canonico y ejecutable, aprovechando la tasa de validez del 98.80% con el parser oficial.
- Generacion de paneles para Grafana: el modelo traduce descripciones de metricas a expresiones PromQL listas para pegar en paneles, con una media de 63.2 tokens de salida que reduce coste y latencia.
- Evaluacion de calidad de alertas: uso del adaptador como juez o generador de consultas de referencia en suites de test de observabilidad, comparando su salida con la ejecucion en un TSDB de pruebas.
- Formacion y documentacion interna: generacion de ejemplos PromQL verificados para guias de SRE y runbooks, dado que el corpus de entrenamiento esta verificado por ejecucion.

## Benchmarks y rendimiento

Resultados publicados por el autor en PrismPromQL hard_test (n=500 tareas, 2,000 evaluaciones contra TSDB en vivo, temperature=0.0, 0 errores de API):

| Modelo | All-Pass@1 | Valid PromQL | 4/4 Exec Pass | Snapshot Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| **Gemma-4-E4B-PrismPromQL** (E4B) | **81.20%** | 98.80% | 81.20% | 82.05% | 63.2 |
| Gemma-4-31B-IT (Frontier) | 68.00% | 96.40% | 68.00% | 69.45% | 61.6 |
| Qwen3.8-27B (Frontier) | 56.20% | 86.40% | 56.20% | 56.90% | 56.4 |
| Qwen3.6-35B-A3B (Frontier) | 54.80% | 78.80% | 54.80% | 55.85% | 55.6 |
| DeepSeek-V3.2 (Frontier) | 47.40% | 87.60% | 47.40% | 49.10% | 61.8 |
| GPT-OSS-120B (Frontier) | 42.80% | 51.00% | 42.80% | 43.10% | 423.1 |
| google/gemma-4-e4b-it (Base) | 17.80% | 49.20% | 17.80% | 18.00% | 112.2 |

Mejora del adaptador frente al base: +63.40 puntos en All-Pass@1 (17.80% a 81.20%) y reduccion del 43.7% en tokens de salida (112.2 a 63.2). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador LoRA ocupa 0.3 GB y se suma a la huella del modelo base google/gemma-4-e4b-it en bfloat16 (que el autor no cuantifica en la ficha).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado en la informacion disponible; existe una version GGUF Q4_K_M publicada aparte para Ollama, llama.cpp y LM Studio, lo que sugiere despliegue local en consumer GPU, aunque no se especifica el modelo concreto.
- Opciones de despliegue: PEFT + transformers (bfloat16, device_map="auto"); GGUF Q4_K_M para Ollama, llama.cpp y LM Studio; vLLM, TGI u otros no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismPromQL | No disponible (base E4B) | No disponible | 81.20% | Apache-2.0 | Hugging Face (PEFT + GGUF) |
| Gemma-4-31B-IT | 31B (según nombre) | No disponible | 68.00% | No disponible en la informacion | Frontera |
| Qwen3.8-27B | 27B (según nombre) | No disponible | 56.20% | No disponible en la informacion | Frontera |
| DeepSeek-V3.2 | No disponible | No disponible | 47.40% | No disponible en la informacion | Frontera |
| google/gemma-4-e4b-it | Base E4B | No disponible | 17.80% | Apache-2.0 (segun repo) | Hugging Face |

La comparativa se limita a la tarea PromQL del corpus hard_test; no hay datos de benchmarks generales para comparar en otras dimensiones. El adaptador supera a todos los modelos frontera listados en All-Pass@1 pese a su menor tamano, a costa de estar especializado exclusivamente en PromQL en ingles.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (PrismPromQL-Hard-Corpus): puede no generalizar bien a PromQL del mundo real con metricas, etiquetas o patrones no representados en el corpus.
- Solo ingles: no se ha entrenado ni evaluado en otros idiomas.
- El autor recomienda validar las consultas de alerta y recording generadas contra las metricas reales de Prometheus antes de usarlas en produccion.
- Riesgo de alucinacion en nombres de metricas y etiquetas: el modelo puede inventar series que no existen en el TSDB del usuario.
- Licencia Apache-2.0 en el adaptador y en el dataset, pero el modelo base google/gemma-4-e4b-it tiene su propia licencia que debe verificarse antes de uso comercial.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- No hay datos publicados sobre contexto maximo, cuantizaciones distintas de Q4_K_M, ni rendimiento en tareas generales fuera de PromQL.
- La seleccion de checkpoint se hizo solo sobre validation (epoca 3); no se documenta barrido de hiperparametros ni intervalos de confianza en los benchmarks.

## Enlaces

- Hugging Face (adaptador PEFT): https://huggingface.co/flintglass/Gemma-4-E4B-PrismPromQL
- GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPromQL-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPromQL-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
