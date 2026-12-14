# flintglass/Inkling-2-Mini-PrismJQ

## Resumen

Inkling-2-Mini-PrismJQ es un ajuste fino supervisado (SFT) mediante LoRA con rango 32 sobre el modelo base thinkingmachines/Inkling-2-Mini, desarrollado por Flintglass Labs. El modelo está especializado en la generación de transformaciones JSON ejecutables con la herramienta de línea de comandos `jq`, orientado a tareas de DevOps, automatización de APIs y manipulación de datos estructurados. Se distribuye en BF16 bajo licencia Apache-2.0.

El problema que resuelve es concreto: los modelos generalistas generan con frecuencia filtros `jq` sintácticamente inválidos o semánticamente incorrectos. Este ajuste se entrena exclusivamente sobre flintglass/PrismJQ-Hard-Corpus, un corpus 100% sintético verificado por ejecución real con `jq-1.6` en 14 dominios de DevOps y APIs, lo que reduce drásticamente la tasa de error en la tarea objetivo y acorta la longitud de las respuestas.

La relevancia del modelo radica en su especialización estrecha y medible: frente a modelos de mayor tamaño como Qwen3.8-27B, Gemma-4-31B-IT o GPT-OSS-120B, este ajuste alcanza un 62,00% de Pass@1 en ejecución triple sobre tareas retenidas, con solo 93,1 tokens de media por respuesta. Se ofrece también una variante cuantizada en GGUF para despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; ajuste LoRA r=32 sobre el base) |
| Parametros totales | no disponible (el recuento sin verificar no permite inferir tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF disponible en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio alternativo |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado con LoRA de rango 32 sobre thinkingmachines/Inkling-2-Mini, ejecutado en la infraestructura Tinker. No se especifica en la información disponible la arquitectura interna del modelo base (transformer denso, MoE u otra), su número de parámetros ni su ventana de contexto. Los pesos se distribuyen en BF16.

El entrenamiento se realizó exclusivamente sobre el corpus flintglass/PrismJQ-Hard-Corpus, compuesto por datos 100% sintéticos generados por un pipeline oráculo de doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) que verifica cada transformación mediante ejecución real de `jq-1.6`. El corpus cubre 14 dominios de DevOps y APIs. El checkpoint seleccionado corresponde a la época 1, elegido estrictamente sobre validation.jsonl (300 tareas) con un mejor Pass@1 de validación All-3 del 64,67%. No se documenta en la información proporcionada el uso de RLHF, DPO ni otras fases de alineamiento posteriores al SFT.

## Capacidades

- Generación de filtros y expresiones `jq` ejecutables para transformación de JSON.
- Razonamiento sobre estructuras JSON anidadas y payloads de APIs.
- Generación de texto conversacional orientada a tareas de transformación de datos.
- Especialización en dominios DevOps y de APIs (14 dominios de entrenamiento).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de filtros `jq` en pipelines de CI/CD: el modelo produce expresiones `jq` ejecutables a partir de una descripción en lenguaje natural y un payload de ejemplo, lo que permite automatizar la validación de respuestas JSON en pruebas de integración.
- Transformación de respuestas de APIs REST: dado un JSON de entrada y el esquema de salida deseado, el modelo genera el filtro `jq` que normaliza y extrae los campos necesarios, útil en capas de agregación de datos.
- Procesamiento de logs estructurados en DevOps: extracción y reestructuración de campos de logs JSON en tiempo casi real, con respuestas cortas (93,1 tokens de media) que reducen el coste de inferencia.
- Asistente de CLI para operadores: integración en herramientas de terminal que sugieren comandos `jq` a partir de una consulta en inglés, reduciendo el tiempo de escritura manual de filtros complejos.
- Enriquecimiento y limpieza de datasets JSON: aplicación de transformaciones verificadas por ejecución sobre lotes de registros, adecuado por su tasa de validez del 92,20% en la generación de `jq`.
- Generación de fixtures y casos de prueba: creación de transformaciones JSON de referencia para suites de test de servicios que consumen o emiten JSON.
- Despliegue en entornos con recursos limitados: la variante GGUF permite ejecutar el modelo en local mediante llama.cpp u Ollama para tareas de transformación sin depender de APIs externas.

## Benchmarks y rendimiento

Evaluación sobre PrismJQ-Hard (`hard_test`, n = 500 tareas / 1.500 ejecuciones JSON, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=384`, verificación mediante `jq -c` real contra el payload de muestra y 2 payloads de casos límite ocultos:

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa `jq` válido | Tokens medios |
|---|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismJQ (Ep 1) | 62,00% | 69,00% | 92,20% | 93,1 |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 0,00% | 0,00% | 0,00% | 383,7 |
| Qwen3.8-27B | 54,20% | 60,80% | 82,60% | 82,9 |
| Gemma-4-31B-IT | 48,40% | 54,80% | 72,00% | 120,9 |
| DeepSeek-V3.2 | 42,80% | 50,60% | 68,80% | 80,1 |
| GPT-OSS-120B | 39,60% | 45,20% | 56,20% | 298,9 |
| Qwen3.6-35B-A3B | 34,60% | 42,40% | 66,40% | 108,8 |

Los modelos de referencia se evaluaron zero-shot sin ajuste sobre este corpus. El modelo base sin ajustar obtiene un 0,00% en todas las métricas, lo que refleja la dificultad específica de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (54,9 GB) incluye pesos en BF16, pero la información no permite determinar el número de parámetros ni la VRAM exacta.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; la existencia de una variante GGUF sugiere viabilidad en hardware de consumo, pero no se especifican requisitos.
- Opciones de despliegue: llama.cpp u Ollama mediante los pesos GGUF del repositorio flintglass/Inkling-2-Mini-PrismJQ-GGUF; para BF16, se requiere un framework compatible con safetensors (por ejemplo, transformers). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Pass@1 (All-3) | Tasa `jq` válido | Tokens medios | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Inkling-2-Mini-PrismJQ | 62,00% | 92,20% | 93,1 | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen3.8-27B | 54,20% | 82,60% | 82,9 | no disponible | OpenRouter |
| Gemma-4-31B-IT | 48,40% | 72,00% | 120,9 | no disponible | OpenRouter |
| GPT-OSS-120B | 39,60% | 56,20% | 298,9 | no disponible | OpenRouter |

La comparación se limita a la tarea de transformación `jq` evaluada en PrismJQ-Hard; no se dispone de datos comparativos en benchmarks generales (MMLU, HumanEval, GSM8K).

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado exclusivamente a transformaciones `jq` sobre JSON; su rendimiento en tareas generales de lenguaje no está documentado y probablemente sea inferior al del modelo base.
- Idioma: solo se declara soporte de inglés.
- Distribución sintética: todo el corpus de entrenamiento es sintético y generado por un pipeline de dos modelos; puede no cubrir la variabilidad de JSON del mundo real.
- Tasa de error no nula: un 7,80% de las salidas no son `jq` válido y un 38% no superan las tres ejecuciones en el conjunto de test, por lo que se recomienda validación por ejecución en producción.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas fuera de dominio puede generar filtros plausibles pero incorrectos.
- Sesgos conocidos: no documentados.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini.
- Contexto: la longitud de contexto del modelo base no se especifica, lo que impide garantizar el manejo de payloads JSON muy extensos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismJQ
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismJQ-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
