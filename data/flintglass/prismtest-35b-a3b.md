# flintglass/PrismTest-35B-A3B

## Resumen

PrismTest-35B-A3B es un ajuste fino supervisado (SFT) mediante LoRA con rango 32 sobre el modelo base Qwen3.6-35B-A3B, desarrollado por Flintglass Labs. Está especializado en una tarea muy concreta: la generación de tests unitarios de casos límite para código Python, con énfasis en detección de mutaciones (mutation testing). El entrenamiento se realizó exclusivamente sobre el corpus sintético PrismTest-Hard-Corpus, compuesto por tests verificados mediante oráculos de mutación y con los comentarios eliminados.

El modelo se distribuye en BF16 bajo licencia Apache-2.0, lo que elimina las restricciones de uso comercial habituales en muchos modelos de código. Su propuesta de valor es doble: por un lado, mejora sustancialmente la tasa de detección de mutantes frente a su base sin ajustar (+29,25 puntos en Clean Mutation Kill Rate); por otro, reduce drásticamente la longitud de los tests generados (22,3 líneas de media frente a 63,8 del base), lo que abarata su integración en pipelines de CI.

Es relevante ahora porque ataca un cuello de botella real en ingeniería de software asistida por IA: no basta con generar código que compile, sino tests que detecten regresiones de forma efectiva. El modelo forma parte de una tríada de agentes de código de Flintglass (PrismDiff, PrismTest, PrismPatch) orientada a flujos de trabajo de reparación y verificación automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe), ajuste LoRA r=32 sobre Qwen3.6-35B-A3B |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (según nombre del modelo; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repo; GGUF disponible en repo separado (flintglass/PrismTest-35B-A3B-GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.6-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 32 usando el framework Tinker. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento ni sobre fases de RLHF o DPO.

El corpus de entrenamiento, PrismTest-Hard-Corpus, es 100% sintético y abarca 14 dominios de ingeniería. Los tests se generaron con un pipeline de oráculo de mutación de doble modelo (gemma-4-26b-a4b-it y gpt-oss-120b, ambos Apache-2.0), se verificaron mediante mutantes ocultos y se les eliminaron los comentarios con `tokenize`. Los splits de train, validación y test usan dominios de ingeniería disjuntos y módulos únicos. El checkpoint final corresponde a la época 2, seleccionada por mejor Clean Mutation Kill Rate en validación (300 módulos, 45,75%).

## Capacidades

- Generación de tests unitarios de casos límite en Python, orientados a detección de mutaciones.
- Razonamiento sobre código: análisis de módulos para identificar puntos débiles y condiciones de borde.
- Generación de código compacta: produce tests de ~22 líneas de media, muy por debajo de modelos comparables.
- Integración como agente de código dentro de flujos de verificación y reparación (tríada PrismDiff/PrismTest/PrismPatch).
- Capacidad multilingüe limitada: el modelo declara únicamente inglés.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Generación automática de tests en CI/CD: el modelo puede insertarse como paso previo al merge para producir tests de casos límite sobre módulos nuevos, con tests compactos que reducen el coste de revisión y ejecución.
- Refuerzo de cobertura en código legado: dado un módulo sin tests, el modelo genera una batería orientada a mutaciones que detecta regresiones sutiles que los tests convencionales pasan por alto.
- Verificación de parches en pipelines de reparación automática: combinado con PrismPatch y PrismDiff, permite validar que un parche generado no rompe comportamiento existente mediante tests dirigidos.
- Auditoría de calidad de tests existentes: el modelo puede proponer tests adicionales que cubran mutantes que la suite actual no detecta, sirviendo como métrica de robustez.
- Formación y revisión de código: generar ejemplos de tests de casos límite para revisión humana en equipos que quieran mejorar sus prácticas de testing.
- Evaluación comparativa de modelos de código: al estar especializado en mutation testing, sirve como referencia para medir la calidad real (no solo la compilación) de tests generados por otros modelos.

## Benchmarks y rendimiento

Evaluación sobre PrismTest-Hard (hard_test, n=500 módulos, 2.000 mutantes ocultos, 4 dominios no vistos), temperatura 0.0, max_tokens 768, sandbox Python 3.10 aislado.

| Modelo | Clean Mutation Kill Rate | All-4 Kill@1 | Clean Pass Rate | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismTest-35B-A3B (entrenado, Ep 2) | 63,65% | 50,20% | 71,00% | 22,3 | 211,4 |
| Qwen3.6-35B-A3B (base sin ajustar) | 34,40% | 25,60% | 38,80% | 63,8 | 768,0 |
| Gemma-4-31B-IT | 64,10% | 57,60% | 71,40% | 41,9 | 578,6 |
| GPT-OSS-120B | 39,60% | 35,80% | 41,80% | 50,2 | 664,3 |
| Qwen3.6-35B-A3B (referencia) | 33,05% | 25,60% | 36,80% | 64,0 | 768,0 |
| Qwen3.8-27B | 24,30% | 20,80% | 40,60% | 68,7 | 765,7 |
| DeepSeek-V3.2 | 18,10% | 17,40% | 32,40% | 70,7 | 763,1 |

El modelo entrenado mejora al base en +29,25 puntos de Clean Mutation Kill Rate y reduce el consumo de tokens un 72,5%. Queda ligeramente por debajo de Gemma-4-31B-IT en kill rate (63,65% frente a 64,10%) y en All-4 Kill@1 (50,20% frente a 57,60%), pero genera tests notablemente más compactos (22,3 frente a 41,9 líneas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el tamaño del repo es de 74,1 GB en BF16. El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repo, un despliegue en BF16 requeriría GPUs de centro de datos (A100/H100 de 80 GB) o multi-GPU.
- Cabe en GPU de consumo: no disponible; las cuantizaciones GGUF del repo separado podrían permitir despliegue en GPUs consumer, pero no se documentan requisitos concretos.
- Opciones de despliegue: llama.cpp/Ollama vía GGUF (repo flintglass/PrismTest-35B-A3B-GGUF); vLLM o TGI no se documentan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Clean Mutation Kill Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTest-35B-A3B | 35B (MoE, ~3B activos) | no disponible | 63,65% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Qwen3.6-35B-A3B (base) | 35B (MoE, ~3B activos) | no disponible | 34,40% | Apache-2.0 | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 64,10% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 39,60% | Apache-2.0 | Hugging Face |

La comparativa se limita a la tarea de mutation testing sobre el corpus PrismTest-Hard. Gemma-4-31B-IT obtiene el mejor kill rate absoluto, mientras que PrismTest-35B-A3B ofrece el mejor equilibrio entre calidad y compacidad de tests. GPT-OSS-120B, pese a su mayor tamaño, queda muy por debajo en esta tarea específica.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se orienta exclusivamente a generación de tests Python con verificación por mutación; su rendimiento en otras tareas de código o en otros lenguajes no está documentado.
- Idioma: solo se declara inglés, lo que limita su uso en entornos con documentación o comentarios en castellano.
- Datos sintéticos: el corpus es 100% sintético y generado por un pipeline de dos modelos; puede no reflejar la distribución de código real y presentar sesgos hacia patrones del generador.
- Riesgo de alucinación: como todo modelo generativo, puede producir tests que pasen pero no verifiquen el comportamiento real; la evaluación exige ejecución en sandbox y validación con mutantes.
- Contexto: no se documenta la longitud de contexto, dato crítico para módulos grandes.
- Recuento de parámetros sin verificar: no debe inferirse VRAM ni tamaño de pesos a partir del nombre del modelo.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales documentadas, pero conviene revisar las condiciones del modelo base Qwen3.6-35B-A3B.
- Adopción mínima: 0 descargas y 1 like en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTest-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismTest-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Dataset PrismDiff: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Dataset PrismPatch: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
