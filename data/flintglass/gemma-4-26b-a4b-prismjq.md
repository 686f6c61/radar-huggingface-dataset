# flintglass/Gemma-4-26B-A4B-PrismJQ

## Resumen

Gemma-4-26B-A4B-PrismJQ es un ajuste fino mediante LoRA SFT (r=32) del modelo google/gemma-4-26b-a4b-it, desarrollado por Flintglass Labs. El modelo está especializado en la generación de filtros `jq` para transformaciones JSON, un dominio muy concreto dentro del trabajo con DevOps, APIs y pipelines de datos. Se entrenó exclusivamente sobre el corpus sintético flintglass/PrismJQ-Hard-Corpus, verificado mediante ejecución real con `jq-1.6` en 14 dominios de entrenamiento.

La relevancia del modelo reside en su enfoque de evaluación por ejecución: en lugar de medir similitud textual, valida que el filtro generado produzca la salida JSON esperada al ejecutarlo sobre payloads visibles y sobre dos payloads ocultos de casos límite. Según la model card, el ajuste mejora la tasa de aprobación de las tres ejecuciones (All-3 Pass@1) del 51,20% del modelo base al 63,00%, y reduce el número medio de tokens generados un 38,4%.

El modelo se distribuye en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF publicadas en un repositorio separado. El tamaño del repositorio es de 51,6 GB. La información disponible no detalla el número de parámetros totales ni activos, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de google/gemma-4-26b-a4b-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF (repo flintglass/Gemma-4-26B-A4B-PrismJQ-GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) con LoRA de rango 32 sobre el checkpoint instructivo google/gemma-4-26b-a4b-it. La model card no describe la arquitectura interna del modelo base (si es transformer denso, MoE u otra variante), por lo que este dato no está disponible. El ajuste se realizó exclusivamente sobre el corpus flintglass/PrismJQ-Hard-Corpus, un conjunto 100% sintético de transformaciones JSON verificadas por ejecución con `jq-1.6` en 14 dominios DevOps y de API.

El corpus se generó mediante un pipeline oráculo de doble modelo bajo licencia Apache-2.0, combinando google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. Los splits de entrenamiento, validación y test usan dominios DevOps/API estrictamente disjuntos. El checkpoint seleccionado corresponde a la época 2, elegido sobre validation.jsonl (300 tareas) por el mejor All-3 Pass@1 de validación (62,67%). No se menciona en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de filtros `jq` para transformaciones JSON sobre payloads de entrada.
- Razonamiento orientado a tareas de manipulación de datos estructurados en contextos DevOps y de API.
- Generación de texto y formato conversacional (pipeline text-generation, etiqueta conversational).
- Capacidad de producir filtros válidos y ejecutables, evaluada mediante ejecución real con `jq -c`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Transformación de respuestas de API: el modelo puede generar el filtro `jq` adecuado para extraer o remodelar campos de un JSON de respuesta, lo que encaja con su entrenamiento en dominios de API y su verificación por ejecución.
- Automatización de pipelines de CI/CD: generación de expresiones `jq` para procesar artefactos JSON (manifiestos, informes de test, metadatos de despliegue) dentro de scripts de integración continua.
- Procesamiento de salidas de herramientas DevOps: creación de filtros para normalizar la salida JSON de herramientas de infraestructura antes de almacenarla o compararla.
- Asistencia a ingenieros en la CLI: el modelo puede proponer comandos `jq` para tareas de consulta y filtrado sobre ficheros JSON, reduciendo el tiempo de escritura manual de expresiones complejas.
- Enriquecimiento de datos estructurados: generación de transformaciones para aplanar, renombrar o agregar campos en lotes de documentos JSON.
- Generación de filtros con validación previa: al producir filtros de menor longitud media (83,1 tokens frente a 135,0 del base), resulta adecuado para entornos donde el coste por token o la latencia importan.
- Evaluación comparativa de modelos en tareas de transformación JSON: sirve como referencia especializada para medir la calidad de filtros generados por otros modelos en el mismo dominio.

## Benchmarks y rendimiento

Evaluación sobre PrismJQ-Hard (hard_test, n = 500 tareas / 1.500 ejecuciones JSON, 4 dominios no vistos), con temperatura 0,0 y max_tokens 384, ejecutando `jq -c` real contra el payload de muestra y dos payloads ocultos de casos límite.

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de `jq` válido | Tokens medios |
|---|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismJQ (Ep 2) | 63,00% | 70,20% | 92,00% | 83,1 |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 51,20% | 57,80% | 73,80% | 135,0 |
| Qwen3.8-27B | 54,20% | 60,80% | 82,60% | 82,9 |
| Gemma-4-31B-IT | 48,40% | 54,80% | 72,00% | 120,9 |
| DeepSeek-V3.2 | 42,80% | 50,60% | 68,80% | 80,1 |
| GPT-OSS-120B | 39,60% | 45,20% | 56,20% | 298,9 |
| Qwen3.6-35B-A3B | 34,60% | 42,40% | 66,40% | 108,8 |

Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus. Todos los splits proceden de dominios DevOps/API disjuntos sintetizados por el mismo pipeline oráculo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (51,6 GB) corresponde a pesos BF16, pero la información proporcionada no permite inferir con fiabilidad los parámetros totales ni activos, por lo que no se ofrece una estimación de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del tamaño real del modelo base, que no se detalla.
- Opciones de despliegue: al existir cuantizaciones GGUF en flintglass/Gemma-4-26B-A4B-PrismJQ-GGUF, es desplegable mediante llama.cpp y herramientas compatibles con GGUF. Para el repo BF16 en safetensors, cabría esperar vLLM o TGI, aunque la model card no lo confirma.
- Latencia y throughput: no disponibles. El único dato relacionado es la reducción del 38,4% en tokens medios generados (83,1 frente a 135,0), que sugiere menor coste de decodificación por tarea.

## Comparativa con modelos similares

| Modelo | Enfoque | All-3 Exec Pass@1 | Tasa de `jq` válido | Tokens medios | Licencia |
|---|---|---:|---:|---:|---|
| Gemma-4-26B-A4B-PrismJQ | Ajuste LoRA SFT especializado en `jq` | 63,00% | 92,00% | 83,1 | apache-2.0 |
| google/gemma-4-26b-a4b-it | Modelo base instructivo general | 51,20% | 73,80% | 135,0 | no disponible en la información |
| Qwen3.8-27B | Modelo general zero-shot | 54,20% | 82,60% | 82,9 | no disponible en la información |
| Gemma-4-31B-IT | Modelo general zero-shot | 48,40% | 72,00% | 120,9 | no disponible en la información |

La comparación se limita a la tarea de transformación JSON evaluada en PrismJQ-Hard. No se dispone de datos de benchmarks generales (MMLU, HumanEval, GSM8K) para ninguno de los modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; el entrenamiento sobre corpus sintético puede no reflejar la distribución real de payloads JSON.
- Riesgo de alucinación: el modelo puede generar filtros `jq` sintácticamente plausibles pero incorrectos; la model card reporta un 92,00% de tasa de `jq` válido, lo que implica un 8% de filtros inválidos en la evaluación.
- Limitación de idioma: solo se declara inglés, lo que puede afectar a instrucciones o comentarios en otros idiomas.
- Limitación de dominio: el ajuste se centra en transformaciones JSON con `jq` en 14 dominios DevOps/API; su rendimiento fuera de ese dominio no está documentado.
- Distribución sintética: todos los splits proceden de datos sintéticos generados por el mismo pipeline, lo que puede introducir sesgos de distribución y limitar la generalización a payloads reales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-26b-a4b-it, cuya licencia no se detalla en la información disponible.
- Caveat de producción: al ser un ajuste LoRA sobre un modelo instructivo, conviene validar los filtros generados mediante ejecución real antes de aplicarlos en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJQ
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismJQ-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
