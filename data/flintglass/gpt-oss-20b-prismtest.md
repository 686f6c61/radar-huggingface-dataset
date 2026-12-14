# flintglass/GPT-OSS-20B-PrismTest

## Resumen

GPT-OSS-20B-PrismTest es un ajuste fino mediante LoRA SFT (r=32) del modelo abierto `openai/gpt-oss-20b`, desarrollado por Flintglass Labs. El modelo está especializado en la generación de tests unitarios de casos límite para código Python, entrenado exclusivamente sobre el corpus sintético `flintglass/PrismTest-Hard-Corpus`, que contiene tests verificados por mutación y con comentarios eliminados a través de 14 dominios de ingeniería. El objetivo es producir suites de test compactas y de alta calidad que detecten mutaciones sutiles en el código bajo prueba.

La relevancia del modelo radica en su enfoque: en lugar de un asistente de código generalista, es una herramienta vertical para mutation testing y verificación de calidad. Según la model card, supera a su modelo base en la tasa de detección de mutaciones (58,30 % frente a 20,90 %) y reduce drásticamente la longitud media de los tests generados (22,0 líneas frente a 52,4), lo que lo hace atractivo para integrarse en pipelines de CI/CD donde el coste por test importa.

El modelo se distribuye en BF16 con licencia Apache-2.0 y dispone de cuantizaciones GGUF en un repositorio separado. Su tamaño de repositorio es de 42,8 GB, coherente con un modelo de la familia GPT-OSS-20B en precisión completa, aunque el recuento exacto de parámetros no está verificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openai/gpt-oss-20b; detalles de atención y capas no disponibles) |
| Parametros totales | no disponible (el recuento no está verificado; no inferir del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF disponible en repositorio separado (variantes GGUF concretas no especificadas) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo `flintglass/GPT-OSS-20B-PrismTest-GGUF`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` y se ajusta mediante LoRA SFT con rango 32 sobre el corpus `flintglass/PrismTest-Hard-Corpus`. Este corpus es 100 % sintético, generado por un pipeline dual de oráculos de mutación (según la model card, `google/gemma-4-26b-a4b-it` + `openai/gpt-oss-120b`, ambos Apache-2.0), con módulos únicos y dominios de ingeniería disjuntos entre los splits de entrenamiento, validación y test. Los comentarios se eliminan mediante el módulo `tokenize` de Python, de modo que el modelo aprende a inferir comportamiento a partir del código y no de la documentación.

El checkpoint seleccionado corresponde a la época 2, elegido estrictamente sobre `validation.jsonl` (300 módulos) por la mejor tasa de detección de mutaciones en código limpio (51,67 %). No se mencionan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de los 14 dominios, ni si hubo etapas de RLHF o DPO. La innovación principal no es arquitectónica sino de datos y de objetivo: entrenar para generar tests que maten mutantes ocultos sin producir falsos positivos sobre código limpio.

## Capacidades

- Generación de tests unitarios de casos límite para Python, con énfasis en código sin comentarios y en escenarios sutiles.
- Razonamiento orientado a mutation testing: el modelo infiere invariantes y comportamientos esperados a partir del código fuente.
- Producción de tests compactos (media de 22,0 líneas y 192,3 tokens en la evaluación reportada), lo que reduce el coste de revisión y ejecución.
- Capacidad de agente de código: la model card lo etiqueta como `coding-agent`, orientado a tareas de verificación dentro de pipelines.
- Soporte de conversación multi-turno (`text-generation`, `conversational`).
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- No se documentan capacidades de visión, audio ni tool calling específicas en la información disponible.

## Casos de uso

- Integración en CI/CD para generación automática de tests: el modelo puede recibir un módulo Python y devolver una suite de tests de casos límite que se ejecuta contra el código en cada pull request, gracias a su entrenamiento específico en detección de mutaciones.
- Mutation testing asistido: usar los tests generados como entrada para herramientas como mutmut o Cosmic Ray, midiendo la tasa de mutantes muertos y priorizando los módulos con peor cobertura.
- Auditoría de código heredado sin documentación: al haber sido entrenado con comentarios eliminados, el modelo infiere el contrato del código a partir de su implementación, lo que encaja con bases de código antiguas o mal documentadas.
- Generación de tests de regresión para funciones críticas: su énfasis en casos límite permite cubrir entradas de borde (valores vacíos, límites numéricos, tipos inesperados) que los tests generados por modelos generalistas suelen omitir.
- Agente de verificación en pipelines de revisión: combinado con los otros corpus de la tríada de Flintglass (PrismDiff y PrismPatch), puede formar parte de un flujo de agente que detecta diferencias, genera tests y propone parches.
- Reducción de coste en suites de test: al producir tests mucho más cortos que el modelo base (22,0 frente a 52,4 líneas de media), disminuye el tiempo de ejecución y el mantenimiento en proyectos con muchas suites.
- Evaluación comparativa de calidad de código: usar el modelo como generador de tests de referencia para medir la robustez de otros modelos o de refactorizaciones.

## Benchmarks y rendimiento

Evaluación sobre `PrismTest-Hard` (`hard_test`, n = 500 módulos, 2.000 mutantes ocultos, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=768` en sandbox aislado de Python 3.10. La tasa de detección en código limpio exige un 100 % de aprobación en `clean_code` (0 % de falsos positivos).

| Modelo | Clean Mutation Kill Rate ↑ | All-4 Kill@1 ↑ | Clean Pass Rate ↑ | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/GPT-OSS-20B-PrismTest (Ep 2) | 58,30 % | 43,80 % | 65,60 % | 22,0 | 192,3 |
| openai/gpt-oss-20b (base sin ajustar) | 20,90 % | 18,60 % | 21,80 % | 52,4 | 762,7 |
| Gemma-4-31B-IT | 64,10 % | 57,60 % | 71,40 % | 41,9 | 578,6 |
| GPT-OSS-120B | 39,60 % | 35,80 % | 41,80 % | 50,2 | 664,3 |
| Qwen3.6-35B-A3B | 33,05 % | 25,60 % | 36,80 % | 64,0 | 768,0 |
| Qwen3.8-27B | 24,30 % | 20,80 % | 40,60 % | 68,7 | 765,7 |
| DeepSeek-V3.2 | 18,10 % | 17,40 % | 32,40 % | 70,7 | 763,1 |

Los resultados proceden de la model card del autor; los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable, ya que el recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (42,8 GB, que incluye pesos BF16 y posiblemente otros artefactos).
- GPU recomendadas: no disponibles en la información proporcionada; para un modelo de la familia GPT-OSS-20B en BF16 se requeriría, en general, una GPU con suficiente memoria para pesos y caché KV, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no confirmada; dependerá de la cuantización GGUF disponible en el repositorio separado.
- Opciones de despliegue: el repositorio GGUF sugiere compatibilidad con llama.cpp y ecosistemas derivados (Ollama, LM Studio); para safetensors, vLLM o TGI serían opciones habituales, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clean Mutation Kill Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismTest | no disponible (base GPT-OSS-20B) | no disponible | 58,30 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| openai/gpt-oss-20b | 20B (familia) | no disponible | 20,90 % | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B (familia) | no disponible | 64,10 % | no disponible en la información | Hugging Face |
| GPT-OSS-120B | 120B (familia) | no disponible | 39,60 % | Apache-2.0 | Hugging Face |

La comparativa se limita a los datos de la model card; no se dispone de información sobre contexto, cuantizaciones ni otros benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para generación de tests en Python; su rendimiento en otras tareas de código o en otros lenguajes no está documentado.
- El corpus de entrenamiento es 100 % sintético y generado por un pipeline concreto; puede no cubrir patrones de código reales fuera de los 14 dominios de ingeniería utilizados.
- Riesgo de alucinación: como todo modelo generativo, puede producir tests que parezcan válidos pero que no reflejen el comportamiento real del código; la evaluación mitiga falsos positivos con una puerta estricta sobre `clean_code`, pero no los elimina en producción.
- Idiomas: solo inglés según la etiqueta; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base `openai/gpt-oss-20b` debe cumplir también su propia licencia y términos.
- El checkpoint se seleccionó sobre validación con una métrica concreta (51,67 % en validación); el rendimiento en dominios muy distintos a los del corpus puede degradarse.
- No se documentan sesgos específicos, pero al entrenarse sobre código sintético puede heredar sesgos de estilo o de patrones del generador.
- Los benchmarks reportados son del autor y no han sido replicados de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismTest
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismTest-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Corpus PrismDiff: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Corpus PrismPatch: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
