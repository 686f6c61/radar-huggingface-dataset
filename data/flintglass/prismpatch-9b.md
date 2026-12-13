# flintglass/PrismPatch-9B

## Resumen

PrismPatch-9B es un ajuste fino por LoRA SFT (r=64) de Qwen3.5-9B, desarrollado por Flintglass Labs y publicado con licencia Apache-2.0. El modelo está especializado en una tarea muy concreta: generar parches quirúrgicos de código en formato `SEARCH/REPLACE`, el formato que consumen herramientas de agente programador como Aider, Cline y Roo Code. En lugar de reescribir ficheros completos, el modelo produce bloques mínimos de sustitución que aplican un arreglo sobre el código existente, lo que reduce drásticamente el consumo de tokens y el riesgo de romper código no relacionado.

El modelo parte de la arquitectura de Qwen3.5-9B (transformer denso de aproximadamente 8.950 millones de parámetros, según los metadatos del Hub) y se entrena exclusivamente sobre el corpus sintético PrismPatch-Hard-Corpus, compuesto por parches verificados por ejecución en 14 dominios de ingeniería, con comentarios eliminados mediante `tokenize`. El resultado es un modelo que, según la evaluación del autor, mejora al base en 5 puntos de Pass@1 quirúrgico y reduce el número medio de tokens generados en un 50,5%.

Su relevancia actual radica en que ocupa un nicho infrautilizado: los modelos generalistas suelen ser competentes escribiendo código nuevo, pero inconsistentes a la hora de emitir parches mínimos y aplicables sobre código existente. PrismPatch-9B se posiciona como un componente especializado para pipelines de agentes de código locales, con un tamaño que cabe en GPUs de consumo y una licencia permisiva sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en `flintglass/PrismPatch-9B-GGUF` (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de rango 64 sobre Qwen3.5-9B, un transformer denso de aproximadamente 8,95 mil millones de parámetros. No se trata de un MoE ni de una arquitectura híbrida: la innovación no está en la arquitectura, sino en el dominio de entrenamiento. El ajuste se realizó exclusivamente sobre PrismPatch-Hard-Corpus, un dataset 100 % sintético generado por un pipeline dual con verificación de ejecución (Gemma-4-26B-A4B-IT y GPT-OSS-120B como modelos generadores), en el que cada parche se valida contra tests de regresión, test de reproducción y tests de borde ocultos. Los comentarios del código se eliminan con `tokenize` para evitar que el modelo aprenda a depender de pistas textuales irrelevantes.

El corpus cubre 14 dominios de ingeniería en entrenamiento, con splits de validación y test estrictamente disjuntos (2 y 4 dominios respectivamente). El checkpoint publicado corresponde a la época 3, seleccionada sobre `validation.jsonl` (300 parches en 2 dominios disjuntos) con un Surgical Pass@1 de validación del 78,67 %. No se documentan en la información disponible detalles sobre volumen total de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO; el entrenamiento descrito es SFT supervisado.

## Capacidades

- Generación de parches de código en formato `SEARCH/REPLACE`, el formato nativo de Aider y compatible con Cline y Roo Code.
- Aplicación quirúrgica de correcciones: el modelo tiende a modificar pocas líneas (media de 3,07 líneas cambiadas por parche en la evaluación del autor).
- Razonamiento sobre bugs y reproducción de fallos a partir de tests, con verificación de ejecución en el pipeline de entrenamiento.
- Integración en agentes de código locales con flujo multi-paso (leer fichero, localizar bloque, emitir parche, validar).
- Generación de diffs estilo git como parte del ecosistema de herramientas del autor (suite PrismDiff).
- Capacidad multilingüe limitada: la model card declara únicamente inglés.
- No se documentan capacidades de visión, audio, tool calling genérico ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Reparación automática de bugs en CI/CD: el modelo recibe el fragmento de código y el test que falla, y emite un bloque `SEARCH/REPLACE` que se aplica directamente en el pipeline. Su formato de salida acotado y su baja media de líneas cambiadas reducen el riesgo de romper código no relacionado.
- Agente de código local con Aider: se configura como modelo de parcheo dentro de Aider para sesiones de refactorización guiada, aprovechando que el formato de salida es el nativo de la herramienta y que el modelo cabe en GPUs de consumo.
- Asistente de revisión de PR: combinado con la suite PrismDiff del mismo autor, el modelo puede generar parches de corrección sobre los comentarios de revisión, aplicando cambios mínimos sobre el diff propuesto.
- Automatización de correcciones en bases de código legacy: al entrenarse con comentarios eliminados y tests de borde ocultos, el modelo es adecuado para parchear código antiguo donde las pistas textuales son escasas o engañosas.
- Generación de parches en entornos con presupuesto de tokens ajustado: con una media de 86,1 tokens por parche frente a 174,1 del base, es adecuado para agentes que ejecutan muchos ciclos de parcheo por sesión y necesitan controlar coste y latencia.
- Integración en flujos de Cline o Roo Code para tareas de corrección puntual en el editor, donde el usuario describe el fallo y el modelo devuelve el bloque de sustitución listo para aplicar.
- Evaluación comparativa de agentes de parcheo: sirve como baseline especializado y ligero para medir la calidad de parches quirúrgicos frente a modelos generalistas de mayor tamaño.

## Benchmarks y rendimiento

Evaluación del autor sobre `PrismPatch-Hard` (`hard_test`, n = 500 parches quirúrgicos, 4 dominios no vistos), con `temperature=0.0` y `max_tokens=512` en sandbox de ejecución Python 3.10:

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Lineas cambiadas (media) | Tokens (media) |
|---|---:|---:|---:|---:|---:|
| PrismPatch-9B (Ep 3) | 80,60 % | 80,80 % | 97,80 % | 3,07 | 86,1 |
| Qwen3.5-9B (base sin ajustar) | 75,60 % | 77,00 % | 93,60 % | 3,78 | 174,1 |
| Gemma-4-31B-IT | 89,80 % | 90,00 % | 98,00 % | 3,55 | 122,1 |
| Qwen3.8-27B | 87,00 % | 87,80 % | 96,40 % | 3,48 | 127,9 |
| GPT-OSS-120B | 85,60 % | 87,20 % | 93,20 % | 4,66 | 186,1 |
| Qwen3.6-35B-A3B | 85,40 % | 87,60 % | 99,00 % | 3,86 | 138,3 |
| DeepSeek-V3.2 | 61,60 % | 63,80 % | 67,60 % | 4,49 | 324,1 |

Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus. El autor advierte que todos los splits usan dominios de ingeniería estrictamente disjuntos y módulos únicos, generados por el mismo pipeline sintético verificado por ejecución.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 17,9 GB de pesos, por lo que se necesitan alrededor de 20-24 GB de VRAM para inferencia con overhead de contexto.
- VRAM estimada en cuantización GGUF de 8 bits: en torno a 9-10 GB; en 4 bits, en torno a 5-6 GB (estimaciones a partir del tamaño de parámetros, no confirmadas en la información disponible).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090, RTX 4080 o GPUs de 12-16 GB para cuantizaciones GGUF de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 y en GPUs de 12-16 GB con cuantización GGUF.
- Opciones de despliegue: llama.cpp y Ollama mediante el repo GGUF; vLLM o TGI para el repo safetensors en BF16; integración directa con Aider, Cline y Roo Code.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Surgical Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPatch-9B | ~8,95 B | No disponible | 80,60 % | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-9B (base) | ~8,95 B | No disponible | 75,60 % | No disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | ~35 B (MoE, ~3 B activos) | No disponible | 85,40 % | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | ~31 B | No disponible | 89,80 % | No disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos reportados por el autor en la evaluación de PrismPatch-Hard. PrismPatch-9B es el más pequeño de la tabla y, aun así, supera al base del que deriva y queda por debajo de los modelos de 27-31 B, con la ventaja de un consumo de tokens muy inferior (86,1 frente a 122-186 del resto).

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para parcheo quirúrgico en formato `SEARCH/REPLACE`; su rendimiento en generación de código libre, chat general o tareas fuera de ese formato no está documentado y probablemente sea inferior al de su base.
- Idioma: solo declara inglés, lo que limita su uso en comentarios, documentación o instrucciones en castellano.
- Dataset 100 % sintético: aunque verificado por ejecución, la distribución sintética puede no cubrir patrones de código real de producción; el propio autor advierte de la naturaleza sintética de todos los splits.
- Riesgo de alucinación en bloques `SEARCH`: si el bloque de búsqueda no coincide exactamente con el fichero, el parche no se aplica (aunque el Exact Apply Rate reportado es alto, 97,80 %).
- Contexto: la longitud de contexto no está disponible en la información proporcionada, lo que impide garantizar el manejo de ficheros grandes.
- Benchmarks autoevaluados: los resultados provienen de la evaluación del propio autor sobre su corpus; no hay verificación independiente ni resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene revisar antes de desplegar en producción.
- Madurez: el repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismPatch-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismPatch-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Dataset de la suite de revisión de PR: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Demo de la suite PrismDiff: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
