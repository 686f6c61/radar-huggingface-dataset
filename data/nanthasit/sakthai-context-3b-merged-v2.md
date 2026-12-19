# Nanthasit/sakthai-context-3b-merged-v2

## Resumen

SakThai Context 3B — Merged v2 es un modelo de generacion de texto de 3.000 millones de parametros obtenido mediante la fusion (merge) a pesos completos de Qwen/Qwen2.5-3B-Instruct con el adaptador QLoRA r16 Nanthasit/sakthai-context-3b-tools-sft-v2. Lo publica el usuario Nanthasit en Hugging Face bajo licencia Apache 2.0 y esta orientado de forma explicita a tool calling, function calling y flujos de agentes en ingles.

El modelo hereda la arquitectura transformer densa de Qwen2.5-3B-Instruct y se ha ajustado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0 (solo ingles, "zero-leak", 2 epocas en Kaggle T4). Es relevante como ejemplo de modelo pequeno (3B) especializado en llamadas a herramientas, con metricas publicadas en BFCL v3 y un conjunto propio de evaluacion (bench-v2), pensado para despliegue economico en entornos con recursos limitados.

El repositorio ocupa 6,2 GB en safetensors, tiene 0 descargas y 1 like en el momento de la consulta, y se distribuye en formato compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (heredados del modelo base; no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en fp16 tras el merge) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3B parametros, y se ha especializado mediante un ajuste QLoRA de rango 16 (adaptador Nanthasit/sakthai-context-3b-tools-sft-v2) que posteriormente se ha fusionado a pesos completos en fp16 sobre CPU en Colab. El entrenamiento se realizo con el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, solo en ingles, con la propiedad declarada "zero-leak" (sin filtracion de datos de evaluacion) durante 2 epocas en una GPU Kaggle T4.

No se han publicado en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal declarada es la especializacion en tool calling y function calling con un conjunto de datos propio y evaluacion propia (bench-v2 y BFCL v3).

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, con evaluacion especifica en BFCL v3.
- Soporte para flujos de agentes y razonamiento multi-paso (tag "agent").
- Capacidad declarada "zero-leak" en el proceso de entrenamiento y evaluacion.
- Capacidades multilingues: solo ingles segun la model card.
- Vision, audio y modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de llamadas a herramientas: el modelo esta especializado en function calling y puede integrarse en pipelines donde el LLM selecciona y estructura llamadas a APIs a partir de esquemas JSON, con buenos resultados declarados en BFCL v3.
- Automatizacion de tareas internas en ingles: asistente para consultar bases de datos o servicios internos mediante tool calling en un entorno de 3B parametros desplegable en una sola GPU consumer.
- Prototipado rapido de agentes: al ser un modelo pequeno con licencia Apache 2.0, permite iterar sobre disenos de agentes en local sin costes de inferencia elevados.
- Clasificacion y enrutamiento de peticiones: uso como modelo auxiliar que decide que herramienta o accion ejecutar antes de delegar en un modelo mayor.
- Despliegue en entornos con restricciones de VRAM: al ser 3B en fp16, cabe en GPUs de 8-12 GB, adecuado para edge o estaciones de trabajo sin A100/H100.
- Evaluacion comparativa de tecnicas de merge QLoRA: util como referencia reproducible de fusion de adaptadores r16 sobre Qwen2.5-3B-Instruct con metricas publicadas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card:

| Benchmark | Metrica | Valor |
|---|---|---|
| bench-v2 (500) | seleccion | 88,4% |
| bench-v2 (500) | strict | 33,0% |
| bench-v2 (500) | partial | 50,4% |
| bench-v2 (500) | held-out | 85,4% |
| bench-v2 (500) | degeneracion | 0 |
| BFCL v3 (n=1240) | seleccion | 93,38% |
| BFCL v3 (n=1240) | AST non-live macro | 70,38% |
| BFCL v3 (n=1240) | overall | 87,74% / 70,65% |

No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden del propio autor y no estan verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6-7 GB para pesos y overhead, compatible con GPUs de 8 GB o superiores.
- Cuantizacion disponible: no se han publicado versiones GGUF ni cuantizaciones oficiales; seria necesario generarlas con herramientas como llama.cpp o AutoGPTQ.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090; A100/H100 no necesarias.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 y en 4-6 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; vLLM y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Merged v2 | 3B | no disponible | tool calling / agentes (en) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | no disponible | proposito general | Apache 2.0 | Hugging Face |
| Llama 3.2 3B Instruct | 3B | no disponible | proposito general | Llama 3.2 Community | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | no disponible | proposito general | MIT | Hugging Face |

La comparativa se limita a parametros, licencia y disponibilidad; no se dispone de datos de rendimiento comparable para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo en ingles; el rendimiento en castellano no esta documentado.
- Las metricas de BFCL v3 y bench-v2 son declaradas por el autor y no han sido verificadas de forma independiente.
- El modelo es un merge de un adaptador QLoRA r16; no se documentan detalles de la composicion del dataset ni posibles sesgos heredados de Qwen2.5-3B-Instruct.
- Riesgo de alucinacion en llamadas a herramientas cuando los esquemas son complejos o ambiguos; el 33,0% de acierto strict en bench-v2 indica margen de mejora en ejecucion exacta.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-3B-Instruct.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en produccion ni soporte de la comunidad.
- No se han publicado versiones cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que anade trabajo de conversion para despliegue en entornos con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v2
- Adaptador QLoRA de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Leaderboard del autor: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
