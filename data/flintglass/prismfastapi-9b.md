# flintglass/PrismFastAPI-9B

## Resumen

PrismFastAPI-9B es un adaptador LoRA de tipo PEFT, con licencia Apache 2.0, especializado en la síntesis de APIs REST con FastAPI y Pydantic v2. Lo desarrolla el usuario flintglass y parte del modelo base Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros. Su propósito es concreto: generar código de backend moderno que pase verificaciones reales de ejecución mediante `TestClient` de FastAPI, evitando las APIs obsoletas de Pydantic v1 que los modelos generalistas suelen mezclar.

El adaptador se entrenó sobre el corpus sintético flintglass/PrismFastAPI-Hard-Corpus, compuesto por especificaciones de módulos únicos con estado en memoria. La evaluación se realizó en un subproceso aislado con 500 casos y 5.000 comprobaciones HTTP reales, midiendo tanto la tasa de éxito funcional como la limpieza sintáctica respecto a Pydantic v2. El resultado principal es un salto de 26,20% a 79,40% en Pass@1 respecto al modelo base sin ajuste, con una reducción del 27,7% en tokens generados.

Es relevante ahora porque demuestra que un ajuste LoRA pequeño (el repositorio ocupa 0,2 GB) puede superar en una tarea vertical muy específica a modelos frontier de 27B a 120B ejecutados en modo zero-shot. Para equipos que generan scaffolding de APIs en pipelines de CI/CD, este tipo de especialización vertical ofrece una alternativa ligera y desplegable en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-9B) con adaptador PEFT LoRA |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0,2 GB en el repositorio |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio LoRA; existe una variante GGUF en flintglass/PrismFastAPI-9B-GGUF para Ollama, llama.cpp y LM Studio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango entrenado sobre Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parámetros. No se modifica la arquitectura del modelo base: el adaptador se aplica sobre las capas existentes y se distribuye en formato safetensors compatible con la librería PEFT. El repositorio pesa 0,2 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

El entrenamiento se realizó sobre el dataset sintético flintglass/PrismFastAPI-Hard-Corpus, con licencia Apache 2.0, formado por especificaciones de módulos FastAPI con función `create_app() -> FastAPI` y estado en memoria. La validación se hizo con 300 casos y la evaluación final con 500 casos (`hard_test`), ejecutando 5.000 comprobaciones HTTP reales mediante `TestClient` en un subproceso aislado. Cada caso incluye 5 peticiones HTTP visibles y 5 ocultas adversariales, además de comprobaciones AST estrictas y de higiene Pydantic v2 (`v2_clean`, sin APIs de Pydantic v1). El mejor checkpoint se seleccionó estrictamente sobre validación (época 2). No se detalla en la información disponible si hubo RLHF, DPO u otras fases de alineamiento, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de código Python para APIs REST con FastAPI y Pydantic v2, con contrato HTTP verificado mediante ejecución real.
- Cumplimiento estricto de Pydantic v2 (99,6% `v2_clean` en la evaluación), evitando APIs de Pydantic v1.
- Generación de módulos autocontenidos con función `create_app() -> FastAPI` y estado en memoria.
- Cumplimiento de contratos HTTP visibles y adversariales (5 visibles + 5 ocultas por caso).
- Eficiencia de tokens: 805,5 tokens de media frente a 1.114,6 del base (-27,7%).
- Capacidades generales heredadas del modelo base Qwen/Qwen3.5-9B (razonamiento, código, matemáticas), aunque no cuantificadas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas a inglés según la etiqueta `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Generación de scaffolding de APIs REST en pipelines de CI/CD: el modelo produce módulos `create_app()` que pasan `TestClient` en un 79,40% de los casos, lo que permite integrarlo como generador de borradores que luego se validan automáticamente en el pipeline.
- Migración de código FastAPI con Pydantic v1 a v2: su 99,6% de `v2_clean` lo hace adecuado para reescribir validadores, modelos y esquemas eliminando APIs obsoletas sin revisión manual exhaustiva.
- Generación de tests de contrato HTTP: al estar entrenado contra `TestClient`, puede producir casos de prueba visibles y adversariales coherentes con el contrato de la API.
- Prototipado rápido de microservicios con estado en memoria: útil para demos, pruebas de concepto y entornos de desarrollo donde no se requiere persistencia real.
- Asistente de código en IDE para desarrolladores backend: el adaptador se puede servir en local (GGUF vía Ollama, llama.cpp o LM Studio) para autocompletar y generar endpoints con Pydantic v2 correcto.
- Evaluación comparativa de modelos de código especializado: sirve como referencia de que un LoRA de 0,2 GB supera a modelos frontier zero-shot en una tarea vertical concreta, útil para justificar estrategias de fine-tuning interno.
- Generación de especificaciones OpenAPI derivadas: al respetar contratos HTTP y modelos Pydantic v2, el código generado tiende a producir esquemas OpenAPI válidos, aunque esto no está cuantificado en la información disponible.

## Benchmarks y rendimiento

Evaluación `hard_test` (n=500, 5.000 comprobaciones HTTP reales con `TestClient`), checkpoint época 2:

| Modelo | All-10 HTTP Pass@1 | Visible-5 | Hidden-5 | Pydantic v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismFastAPI-9B (Trained, Ep 2) | 79,40% | 88,0% | 83,6% | 99,6% | 805,5 |
| Qwen/Qwen3.5-9B (Zero-Shot Base) | 26,20% | 38,2% | 39,4% | 87,6% | 1114,6 |
| Qwen3.8-27B (Frontier Zero-Shot) | 61,40% | 69,0% | 63,6% | 96,2% | 1090,1 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 58,20% | 67,2% | 59,4% | 78,2% | 1182,8 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 58,00% | 71,0% | 63,2% | 86,8% | 1286,8 |
| GPT-OSS-120B (Frontier Zero-Shot) | 51,00% | 60,4% | 53,2% | 73,4% | 1745,4 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 21,20% | 25,0% | 23,2% | 53,6% | 1706,0 |

- Ganancia neta frente al base idéntico: 26,20% → 79,40% (+53,20 puntos).
- Eficiencia de tokens frente al base: 1.114,6 → 805,5 (-27,7%).
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.5-9B completo (9B parámetros densos).
- VRAM estimada para el modelo base en FP16: aproximadamente 18 GB; en cuantización de 8 bits, alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones estándar para un modelo denso de 9B; no confirmadas en la información disponible).
- GPU recomendadas para FP16: A100 40GB, H100, L40S, RTX A6000. Para cuantización 4/8 bits: RTX 4090, RTX 3090, RTX 4080.
- Cabe en GPU de consumo (RTX 3090, RTX 4090) usando cuantización GGUF de 4 bits a través de la variante flintglass/PrismFastAPI-9B-GGUF.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante la variante GGUF; vLLM y TGI para el adaptador PEFT sobre el modelo base (compatibilidad no confirmada en la información disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Pydantic v2 Clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismFastAPI-9B (LoRA) | 9B (base) | No disponible | 79,40% | 99,6% | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.5-9B (base) | 9B | No disponible | 26,20% | 87,6% | No disponible | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 61,40% | 96,2% | No disponible | No disponible |
| Gemma-4-31B-IT | 31B | No disponible | 58,20% | 78,2% | No disponible | No disponible |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | 58,00% | 86,8% | No disponible | No disponible |
| GPT-OSS-120B | 120B | No disponible | 51,00% | 73,4% | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | No disponible | 21,20% | 53,6% | No disponible | No disponible |

La comparativa se limita al benchmark específico de FastAPI + Pydantic v2 del autor. No hay datos de benchmarks generales para comparar en otras tareas.

## Limitaciones y advertencias

- Distribución sintética: entrenado y evaluado sobre especificaciones sintéticas de módulos únicos con estado en memoria; los resultados no garantizan ganancias equivalentes en aplicaciones de producción con múltiples servicios, SQL asíncrono u ORMs.
- Sesgo de dominio: muy especializado en FastAPI + Pydantic v2; su rendimiento en otras tareas de código o en APIs de otros frameworks no está medido.
- Idioma: solo inglés según la etiqueta `language: en`; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo de código, puede producir imports, rutas o firmas inexistentes que pasen AST pero fallen en ejecución real fuera del sandbox.
- Longitud de contexto: no disponible; no se puede asumir una ventana amplia para APIs grandes o múltiples módulos.
- Uso comercial: la licencia Apache 2.0 del adaptador lo permite, pero la licencia del modelo base Qwen/Qwen3.5-9B no está confirmada en la información disponible y debe verificarse antes de uso comercial.
- Modelo base requerido: el adaptador no es autónomo; necesita cargar Qwen/Qwen3.5-9B, lo que implica los requisitos de VRAM del base.
- Repositorio sin métricas de adopción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- Evaluación del autor: los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismFastAPI-9B
- Variante GGUF: https://huggingface.co/flintglass/PrismFastAPI-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
