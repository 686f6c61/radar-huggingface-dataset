# flintglass/Gemma-4-E4B-PrismPatch

## Resumen

Gemma-4-E4B-PrismPatch es un ajuste fino mediante LoRA SFT (r=64) del modelo google/gemma-4-e4b-it, desarrollado por Flintglass Labs. El modelo está especializado en una tarea muy concreta: la generación de parches quirúrgicos de código en formato SEARCH/REPLACE, el formato que utilizan herramientas de agente programador como Aider, Cline o Roo Code para aplicar modificaciones sobre ficheros existentes sin reescribirlos por completo.

El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismPatch-Hard-Corpus, compuesto por correcciones de bugs verificadas por ejecución, con comentarios eliminados y distribuido en 14 dominios de ingeniería de entrenamiento. El objetivo declarado es mejorar la precisión de aplicación exacta del parche y reducir el número de líneas modificadas y de tokens generados respecto al modelo base, lo que se traduce en menos errores de contexto en pipelines de agentes.

La relevancia de esta ficha radica en que el autor publica una evaluación sobre un conjunto de test duro (n=500 parches, 4 dominios no vistos) con tests de regresión, reproducción y tests de borde ocultos, y compara con modelos de mayor tamaño. El modelo se distribuye en BF16 con licencia Apache-2.0 y dispone de cuantizaciones GGUF en un repositorio separado. El tamaño del repositorio es de 15,9 GB y el modelo base es un modelo de la familia Gemma 4 con etiqueta "E4B", aunque el recuento de parámetros no está verificado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-e4b-it); detalles internos no disponibles |
| Parámetros totales | no disponible (el recuento no está verificado; no inferir del tamaño del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 en el repo principal; GGUF en repositorio separado (niveles no especificados) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it y se ajusta mediante LoRA SFT con rango r=64. El autor no detalla la arquitectura interna del modelo base (número de capas, atención, posibles componentes MoE), por lo que no se puede confirmar si incorpora mezcla de expertos ni qué tipo de atención utiliza. El checkpoint publicado corresponde a la época 3, seleccionada estrictamente sobre validation.jsonl (300 parches en 2 dominios disjuntos), con un mejor Surgical Pass@1 de validación del 81,33 %.

El corpus de entrenamiento es 100 % sintético, generado por un pipeline dual verificado por ejecución con google/gemma-4-26b-a4b-it y openai/gpt-oss-120b, ambos bajo licencia Apache-2.0. Los splits de train, validation y hard_test usan dominios de ingeniería estrictamente disjuntos y módulos únicos, con comentarios eliminados mediante tokenize. La tarea de entrenamiento es la corrección quirúrgica de bugs en formato SEARCH/REPLACE sobre 14 dominios de entrenamiento. No se menciona el uso de RLHF ni DPO; el proceso descrito es SFT supervisado. Tampoco se especifica el número de tokens de entrenamiento ni innovaciones de decodificación (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de parches de código en formato SEARCH/REPLACE para herramientas de agente programador (Aider, Cline, Roo Code).
- Corrección quirúrgica de bugs con cambios mínimos: media de 3,18 líneas modificadas por parche en la evaluación publicada.
- Aplicación exacta de parches: 98,20 % de Exact Apply Rate en el conjunto hard_test.
- Generación de texto conversacional (pipeline text-generation).
- Integración como modelo local en agentes de codificación de múltiples pasos, al estar entrenado para el bucle de edición de ficheros de dichas herramientas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Corrección de bugs en producción con agentes locales: el modelo genera parches SEARCH/REPLACE que Aider o Cline aplican directamente sobre el árbol de trabajo; su alta tasa de aplicación exacta (98,20 %) reduce los fallos de contexto al integrarse en un flujo de edición iterativo.
- Revisión automatizada de pull requests: combinado con el corpus complementario PrismDiff, el modelo puede proponer parches mínimos sobre el diff de una PR, lo que facilita la revisión humana al limitar el ruido de líneas cambiadas.
- Refactorizaciones pequeñas y localizadas: al mantener una media de 3,18 líneas modificadas, es adecuado para tareas de renombrado, corrección de condiciones o ajustes de una sola función sin reescribir ficheros completos.
- Integración en CI/CD como paso de auto-fix: un pipeline puede invocar el modelo sobre tests fallidos, generar un parche y validarlo con la suite de tests antes de abrir una rama, aprovechando su entrenamiento con tests de regresión y reproducción.
- Asistente de codificación en estaciones de trabajo sin GPU de gran capacidad: al ser un modelo E4B con cuantizaciones GGUF, puede ejecutarse en local con llama.cpp u Ollama para tareas de parcheo dentro del editor.
- Generación de parches sobre dominios de ingeniería diversos: al haberse entrenado en 14 dominios y evaluado en 4 dominios no vistos, es apto para tareas de corrección en bases de código de distinta naturaleza dentro del ámbito de los parches quirúrgicos.
- Evaluación comparativa de agentes de codificación: sirve como referencia ligera y Apache-2.0 para medir la calidad de parcheo frente a modelos de mayor tamaño en entornos de investigación.

## Benchmarks y rendimiento

Evaluación sobre PrismPatch-Hard (hard_test, n=500 parches quirúrgicos, 4 dominios no vistos), temperature=0.0, max_tokens=512, en sandbox Python 3.10 aislado, con regression_tests, repro_test y holdout_edge_tests ocultos.

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Avg Changed Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismPatch (Ep 3) | 81,40 % | 81,40 % | 98,20 % | 3,18 | 106,8 |
| google/gemma-4-e4b-it (base sin ajustar) | 79,20 % | 81,20 % | 96,40 % | 4,56 | 139,0 |
| Gemma-4-31B-IT | 89,80 % | 90,00 % | 98,00 % | 3,55 | 122,1 |
| Qwen3.8-27B | 87,00 % | 87,80 % | 96,40 % | 3,48 | 127,9 |
| GPT-OSS-120B | 85,60 % | 87,20 % | 93,20 % | 4,66 | 186,1 |
| Qwen3.6-35B-A3B | 85,40 % | 87,60 % | 99,00 % | 3,86 | 138,3 |
| DeepSeek-V3.2 | 61,60 % | 63,80 % | 67,60 % | 4,49 | 324,1 |

El ajuste mejora al base en Surgical Pass@1 (+2,20 puntos) y reduce el consumo de tokens un 23,2 % (de 139,0 a 106,8 de media). Los baselines de OpenRouter se evaluaron zero-shot sin ajuste sobre este corpus, según indica el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio).
- GPU recomendadas: no disponible en la información proporcionada; el modelo base es de la familia Gemma 4 con etiqueta E4B, pero el autor no publica requisitos.
- Compatibilidad con GPU de consumo: no confirmada; la existencia de cuantizaciones GGUF en repositorio separado sugiere viabilidad en hardware de consumo, pero sin cifras publicadas.
- Opciones de despliegue: llama.cpp, Ollama u otros runners compatibles con GGUF (repositorio flintglass/Gemma-4-E4B-PrismPatch-GGUF); para BF16, frameworks estándar de Hugging Face Transformers. vLLM y TGI no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Surgical Pass@1 (PrismPatch-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismPatch | no disponible | no disponible | 81,40 % | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| google/gemma-4-e4b-it | no disponible | no disponible | 79,20 % | no disponible en la información | Hugging Face |
| Gemma-4-31B-IT | no disponible | no disponible | 89,80 % | no disponible en la información | Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | 87,00 % | no disponible en la información | Hugging Face |

La comparativa se limita a los datos publicados por el autor; no se dispone de parámetros ni contexto de los modelos alternativos en la información proporcionada. El modelo se posiciona como una opción ligera y Apache-2.0 que supera ligeramente a su base y queda por debajo de modelos de 27B a 120B en precisión de parcheo, aunque con menor consumo de tokens que el base.

## Limitaciones y advertencias

- El entrenamiento es 100 % sintético y generado por un pipeline dual de modelos; existe riesgo de que el modelo reproduzca sesgos o patrones del generador, no de código real.
- El corpus y la evaluación cubren únicamente parches quirúrgicos en formato SEARCH/REPLACE; el rendimiento fuera de esa tarea (generación libre de código, explicaciones, refactorizaciones grandes) no está evaluado.
- Solo idioma inglés según la model card; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en la generación de parches: un Exact Apply Rate del 98,20 % implica que aproximadamente 1 de cada 50 parches no se aplica exactamente, por lo que se recomienda validación con tests antes de integrar en producción.
- Los tests de borde ocultos (holdout_edge_tests) forman parte de la evaluación, pero el autor no publica su composición, lo que limita la reproducibilidad independiente.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-e4b-it puede tener condiciones adicionales que el autor no detalla; conviene verificar la licencia del base antes de desplegar.
- El recuento de parámetros no está verificado y el tamaño del repositorio (15,9 GB) no debe usarse para inferir tamaño ni VRAM.
- No se publican requisitos de hardware, latencia ni throughput, lo que dificulta la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPatch
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPatch-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Corpus complementario de revisión de PR: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Demo PrismDiff: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
