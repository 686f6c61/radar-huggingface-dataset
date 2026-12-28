# flintglass/PrismJQ-9B

## Resumen
PrismJQ-9B es un adaptador PEFT LoRA desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en generar filtros `jq 1.7` para transformación de JSON y pipelines de datos. Esta orientado a dominios de DevOps y CLI, donde la corrección sintáctica y semántica de los filtros generados es crítica.

El adaptador se ha entrenado con el corpus sintético PrismJQ-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test ciego) y se evaluó ejecutando los filtros generados con `jq-1.7.1` contra inputs visibles y payloads ocultos adversariales (nulos, claves opcionales ausentes, arrays vacíos, empates y duplicados). Frente al modelo base sin adaptar, duplica la tasa de ejecución limpia (37,0% a 80,2%) y casi cuadruplica el Pass@1 exacto en el test ciego (5,60% a 19,40%).

Su relevancia radica en que un adaptador LoRA compacto sobre un modelo de 9B supera en la tarea específica a modelos significativamente mayores como Qwen3.8-27B, DeepSeek-V3.2 o GPT-OSS-120B, con una reducción del 24,4% en tokens de salida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (el recuento en HF es sin verificar; repo de 18,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repo; se ofrece GGUF Q4_K_M (5,29 GB) en el repo hermano |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors) |

## Arquitectura y entrenamiento
PrismJQ-9B es un adaptador LoRA entrenado mediante PEFT sobre el modelo de lenguaje Qwen/Qwen3.5-9B. No modifica la arquitectura subyacente: se carga con `PeftModel.from_pretrained` sobre el base en transformers. El adaptador esta orientado a la generación de filtros `jq 1.7` para transformaciones JSON de un solo filtro.

El entrenamiento utilizó el corpus sintético `flintglass/PrismJQ-Hard-Corpus` (3.200 train / 300 val / 500 hard_test), generado con `google/gemma-4-26b-a4b-it` y verificado en vivo con `jq-1.7.1`. La selección de checkpoint fue estricta sobre validación (`best_epoch=1`). Los datos de entrenamiento incluyen casos adversariales: valores nulos, claves opcionales ausentes, arrays vacíos, empates y IDs duplicados, tanto en inputs visibles como en payloads ocultos. No se reporta información sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF/DPO.

## Capacidades
- Generación de filtros `jq 1.7` para transformación de JSON de un solo filtro.
- Ejecución limpia de los filtros generados (80,2% de tasa de ejecución limpia en el test ciego).
- Razonamiento orientado a transformaciones de datos en entornos CLI y pipelines de DevOps.
- Reducción del número de tokens de salida respecto al base (255,4 frente a 337,7 de media).
- Soporte de inputs adversariales con nulos, claves opcionales ausentes, arrays vacíos y duplicados.
- Idiomas: inglés.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso
- Normalización de respuestas de APIs: el modelo genera filtros `jq` para reestructurar JSON de servicios REST, aprovechando su tasa del 80,2% de ejecución limpia en payloads con claves opcionales ausentes.
- Pipelines ETL en CI/CD: integrado como paso de transformación en scripts de `jq` dentro de flujos de integración continua, reduciendo el tokens de salida un 24,4% frente al base.
- Procesamiento de logs y NDJSON: transformaciones puntuales de registros JSON estructurados en tareas de observabilidad y monitorización (fuera del alcance evaluado están el streaming `--stream` multi-GB y los módulos externos de `jq`).
- Asistencia a desarrolladores en terminal: generación de filtros `jq` bajo demanda desde un asistente CLI o IDE para manipular respuestas JSON de herramientas como `kubectl` o `aws`.
- Validación y limpieza de configuraciones: extracción y reformateo de campos en ficheros JSON de configuración de infraestructura.
- Migración y transformación de datos: conversión de esquemas JSON en procesos de migración entre sistemas, con especial robustez ante campos nulos y arrays vacíos.
- Enseñanza de `jq`: generación de ejemplos de filtros comentados para documentación técnica o formación de equipos.

## Benchmarks y rendimiento

| Modelo | All-JQ Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismJQ-9B | 19,40% | 80,2% | 34,6% | 19,4% | 255,4 |
| Qwen3.8-27B | 13,20% | 66,8% | 28,0% | 13,2% | 401,3 |
| DeepSeek-V3.2 | 11,80% | 50,6% | 21,6% | 11,8% | 226,4 |
| Qwen3.6-35B-A3B | 11,60% | 57,4% | 21,8% | 11,6% | 465,2 |
| Gemma-4-31B-IT | 11,40% | 50,8% | 22,6% | 11,4% | 324,7 |
| GPT-OSS-120B | 7,00% | 26,2% | 15,4% | 7,0% | 1795,9 |
| Qwen3.5-9B (base) | 5,60% | 37,0% | 11,2% | 5,6% | 337,7 |

Mejoras sobre el base idéntico en `hard_test` (n=500): Pass@1 all-JQ +13,80 puntos (5,60% a 19,40%), tasa de ejecución limpia 37,0% a 80,2% y reducción de tokens de salida del 24,4%.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del base Qwen3.5-9B y del nivel de cuantización.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: se ofrece una versión GGUF Q4_K_M de 5,29 GB en el repo hermano, compatible con `llama.cpp` y Ollama; no se especifican requisitos mínimos de VRAM.
- Opciones de despliegue: transformers + PEFT para el adaptador LoRA; `llama.cpp` y Ollama para la versión GGUF Q4_K_M.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | All-JQ Pass@1 | Exec Rate | Licencia | Contexto |
|---|---:|---:|---:|---|---|
| PrismJQ-9B | 9B | 19,40% | 80,2% | Apache-2.0 | No disponible |
| Qwen3.5-9B (base) | 9B | 5,60% | 37,0% | Apache-2.0 | No disponible |
| Qwen3.8-27B | 27B | 13,20% | 66,8% | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | 11,80% | 50,6% | No disponible | No disponible |
| Qwen3.6-35B-A3B | 35B (A3B MoE) | 11,60% | 57,4% | No disponible | No disponible |
| Gemma-4-31B-IT | 31B | 11,40% | 50,8% | No disponible | No disponible |
| GPT-OSS-120B | 120B | 7,00% | 26,2% | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; no obstante, el Pass@1 exacto del 19,40% implica que la mayoría de filtros no producen salida JSON idéntica.
- Limitaciones de contexto o idioma: solo inglés; no se especifica la longitud de contexto.
- Restricciones de licencia: Apache-2.0, sin restricciones conocidas para uso comercial, pero conviene verificar la licencia del modelo base (Qwen3.5-9B).
- Distribución sintética: los benchmarks evalúan transformaciones JSON de un solo filtro; el streaming `--stream` multi-GB y los módulos externos de `jq` quedan fuera de la distribución evaluada.
- El recuento de parámetros en HF es sin verificar; no debe usarse para inferir tamaño de pesos ni VRAM.
- El adaptador requiere cargarse junto al base; para despliegue autónomo debe usarse la versión GGUF.

## Enlaces
- Hugging Face (adaptador): https://huggingface.co/flintglass/PrismJQ-9B
- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismJQ-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
