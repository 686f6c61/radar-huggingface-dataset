# flintglass/PrismJQ-35B-A3B

## Resumen

PrismJQ-35B-A3B es un ajuste fino por supervisión (SFT) con LoRA de rango 32 sobre el modelo base Qwen3.6-35B-A3B, desarrollado por Flintglass Labs. Su propósito es muy específico: generar transformaciones JSON en el lenguaje de consulta `jq` (versión 1.6) para tareas de DevOps y manipulación de APIs. El modelo se entrenó exclusivamente con el corpus sintético PrismJQ-Hard-Corpus, compuesto por transformaciones verificadas por ejecución real de `jq` en 14 dominios de DevOps y APIs.

La relevancia del modelo radica en su enfoque vertical: en lugar de competir como modelo generalista, optimiza una tarea concreta donde la corrección sintáctica y semántica de `jq` es crítica. Según la model card, el ajuste mejora la tasa de ejecución correcta en las tres pruebas (All-3 Exec Pass@1) del 34,80 % al 61,00 % respecto al base sin ajustar, y reduce el número medio de tokens generados de 113,9 a 79,1.

El modelo se distribuye en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF disponibles en un repositorio separado. El tamaño del repositorio es de 74,1 GB, aunque el número de parámetros indicado en el nombre (35B-A3B) no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM. El modelo base es Qwen3.6-35B-A3B, y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como `qwen3_5_moe`) |
| Parámetros totales | no disponible (el nombre indica 35B, sin verificar) |
| Parámetros activos | no disponible (el nombre indica A3B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (repo principal); GGUF en repositorio separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA (r=32) realizado con Tinker sobre Qwen3.6-35B-A3B. La arquitectura subyacente corresponde al modelo base, etiquetado en Hugging Face como `qwen3_5_moe`, lo que sugiere una arquitectura de mezcla de expertos (MoE), aunque no se detallan en la información disponible el número de expertos, la dimensión oculta ni la ventana de contexto. El ajuste se aplicó sobre pesos en BF16 y se publica íntegramente bajo Apache-2.0.

El entrenamiento utilizó exclusivamente el dataset PrismJQ-Hard-Corpus, generado de forma 100 % sintética mediante un pipeline oráculo de doble modelo (Gemma-4-26B-A4B-IT y GPT-OSS-120B) que verifica cada transformación ejecutando `jq-1.6` real. El corpus cubre 14 dominios de DevOps y APIs, con splits disjuntos entre entrenamiento, validación y test. El checkpoint se seleccionó en la época 1 según la métrica de validación (300 tareas, mejor All-3 Pass@1 del 62,00 %). No se menciona en la información disponible el uso de RLHF, DPO ni datos humanos.

## Capacidades

- Generación de expresiones `jq` para transformación de JSON, con verificación de ejecución real frente a payloads de ejemplo y casos límite ocultos.
- Razonamiento aplicado a estructuras JSON anidadas y operaciones de filtrado, mapeo y reducción.
- Generación de texto conversacional en inglés, heredada del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Eficiencia de salida: el ajuste reduce la longitud media de respuesta un 30,6 % frente al base (79,1 frente a 113,9 tokens), lo que sugiere expresiones `jq` más concisas.

## Casos de uso

- Automatización de pipelines CI/CD: el modelo puede generar filtros `jq` para extraer y transformar metadatos de artefactos, logs o manifiestos JSON dentro de scripts de integración continua, reduciendo la escritura manual de expresiones complejas.
- Procesamiento de respuestas de APIs: dado un payload JSON de ejemplo, el modelo produce la expresión `jq` que extrae o remodela los campos deseados, útil en tareas de integración entre servicios.
- Enriquecimiento de datos en ETL: el modelo genera transformaciones para normalizar estructuras JSON procedentes de fuentes heterogéneas antes de cargarlas en un almacén de datos.
- Asistente de línea de comandos para DevOps: integrado en una CLI, el modelo traduce una petición en lenguaje natural a una expresión `jq` ejecutable, con la ventaja de que fue entrenado contra un oráculo de ejecución real.
- Generación de plantillas de consulta para herramientas de observabilidad: el modelo puede producir filtros `jq` para extraer métricas o campos de eventos JSON en sistemas de monitorización.
- Reducción de coste en inferencia por lotes: al generar respuestas un 30,6 % más cortas que el base, es adecuado para pipelines que procesan miles de transformaciones JSON donde el coste por token importa.
- Formación y documentación técnica: el modelo puede generar ejemplos de expresiones `jq` verificables para manuales internos o tutoriales de DevOps.

## Benchmarks y rendimiento

Evaluación sobre PrismJQ-Hard (`hard_test`, n = 500 tareas / 1.500 ejecuciones JSON, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=384`, ejecutando `jq -c` real contra el payload de ejemplo y dos payloads de casos límite ocultos.

| Modelo | All-3 Exec Pass@1 ↑ | Sample Exact ↑ | Valid `jq` Rate ↑ | Avg Tokens |
|---|---:|---:|---:|---:|
| PrismJQ-35B-A3B (ajustado, época 1) | 61,00 % | 67,40 % | 91,80 % | 79,1 |
| Qwen3.6-35B-A3B (base sin ajustar) | 34,80 % | 42,80 % | 70,40 % | 113,9 |
| Qwen3.8-27B | 54,20 % | 60,80 % | 82,60 % | 82,9 |
| Gemma-4-31B-IT | 48,40 % | 54,80 % | 72,00 % | 120,9 |
| DeepSeek-V3.2 | 42,80 % | 50,60 % | 68,80 % | 80,1 |
| GPT-OSS-120B | 39,60 % | 45,20 % | 56,20 % | 298,9 |
| Qwen3.6-35B-A3B (vía OpenRouter) | 34,60 % | 42,40 % | 66,40 % | 108,8 |

Los baselines de modelos frontera se evaluaron zero-shot, sin ajuste sobre este corpus. El modelo ajustado supera al base en 26,20 puntos porcentuales en All-3 Exec Pass@1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (74,1 GB) corresponde a pesos BF16, pero el número de parámetros no está verificado y no debe usarse para calcular VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: se ofrecen cuantizaciones GGUF en `flintglass/PrismJQ-35B-A3B-GGUF`, lo que permite despliegue con llama.cpp u Ollama; para BF16 se puede usar vLLM o TGI, aunque no se detalla en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | All-3 Exec Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJQ-35B-A3B | no disponible (nombre: 35B-A3B) | no disponible | 61,00 % | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen3.6-35B-A3B | no disponible (nombre: 35B-A3B) | no disponible | 34,80 % | no disponible | Hugging Face |
| Qwen3.8-27B | no disponible (nombre: 27B) | no disponible | 54,20 % | no disponible | OpenRouter |
| Gemma-4-31B-IT | no disponible (nombre: 31B) | no disponible | 48,40 % | no disponible | OpenRouter |

La comparativa se limita a la tarea de transformación JSON con `jq`, ya que no se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Los modelos alternativos se evaluaron zero-shot, por lo que la comparación favorece al modelo ajustado en su dominio específico.

## Limitaciones y advertencias

- El modelo está especializado en transformaciones `jq` sobre JSON; su rendimiento en tareas generales de texto o código no se ha documentado y probablemente herede las capacidades del base sin mejoras.
- El idioma declarado es únicamente inglés, lo que limita su uso en entornos en castellano sin un prompt en inglés.
- El corpus de entrenamiento es 100 % sintético y generado por un pipeline de dos modelos; existe riesgo de que el modelo reproduzca sesgos o artefactos de ese pipeline, especialmente en dominios no cubiertos por los 14 dominios de DevOps/APIs.
- Riesgo de alucinación en expresiones `jq` para estructuras JSON muy alejadas de la distribución de entrenamiento; la tasa de `jq` válido es del 91,80 %, no del 100 %.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.6-35B-A3B puede tener condiciones adicionales que no se detallan en la información disponible; conviene verificar la licencia del base antes de producción.
- El número de parámetros del nombre (35B-A3B) no está verificado y no debe usarse para estimar requisitos de hardware.
- No se han publicado datos sobre tool calling, agentes, contexto máximo ni cuantizaciones distintas de BF16 y GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismJQ-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismJQ-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
