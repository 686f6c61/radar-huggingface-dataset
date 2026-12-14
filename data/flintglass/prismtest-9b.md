# flintglass/PrismTest-9B

## Resumen

PrismTest-9B es un ajuste fino por SFT con LoRA (r=64) del modelo Qwen/Qwen3.5-9B, desarrollado por Flintglass Labs y especializado en la generacion de tests unitarios de alta dificultad. El modelo se ha entrenado exclusivamente sobre el corpus sintetico flintglass/PrismTest-Hard-Corpus, compuesto por casos limite verificados mediante mutacion, con los comentarios eliminados y distribuidos en 14 dominios de ingenieria de entrenamiento. Su proposito es cubrir una carencia concreta: los modelos generalistas generan tests superficiales que no detectan mutaciones sutiles del codigo bajo prueba.

El modelo parte de la arquitectura de Qwen3.5-9B, con 8.953.803.264 parametros en pesos completos y distribucion en BF16 (repo de 17,9 GB). La relevancia actual reside en su enfoque de evaluacion: la metrica principal, Clean Mutation Kill Rate, exige un 100% de acierto en clean_code (cero falsos positivos) antes de contabilizar mutantes eliminados, lo que lo convierte en una referencia practica para pipelines de testing automatizado.

Frente a su modelo base sin ajustar, PrismTest-9B eleva el Clean Mutation Kill Rate del 2,20% al 40,00% y reduce el consumo medio de tokens por test de 763,9 a 225,2, manteniendo una media de 22,3 lineas de test por modulo. La licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF facilitan su integracion en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en flintglass/PrismTest-9B-GGUF (niveles no especificados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer decoder-only de Qwen3.5-9B y se ha adaptado mediante un ajuste fino supervisado con LoRA de rango 64. El entrenamiento se realizo exclusivamente sobre el dataset sintetico flintglass/PrismTest-Hard-Corpus, generado por un pipeline de oraculo de mutacion de doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) bajo licencia Apache-2.0. Los splits de entrenamiento, validacion y test duro emplean dominios de ingenieria estrictamente disjuntos y modulos unicos, con comentarios eliminados mediante el modulo tokenize de Python.

La seleccion del checkpoint se hizo estrictamente sobre validation.jsonl (300 modulos), eligiendo la epoca 3 por su mejor Clean Mutation Kill Rate de validacion (30,17%). La innovacion tecnica principal no esta en la arquitectura sino en la metodologia de evaluacion y datos: cada modulo incluye 4 mutantes ocultos que nunca aparecen en el prompt, y la metrica de eliminacion de mutantes solo se contabiliza si el modelo supera el 100% de los casos clean_code sin falsos positivos. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de tests unitarios en Python orientados a casos limite y mutaciones sutiles, con una media de 22,3 lineas por test.
- Razonamiento sobre codigo para identificar condiciones de frontera y ramas no cubiertas.
- Especializacion en testing de mutacion: deteccion de fallos introducidos deliberadamente en el codigo bajo prueba.
- Integracion como agente de codificacion dentro de la triada Flintglass Coding Agent (PrismDiff, PrismTest, PrismPatch).
- Generacion de texto y conversacion (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Testing automatizado en CI/CD: el modelo genera suites de tests unitarios a partir de modulos Python y puede insertarse como paso previo al merge, reduciendo el consumo de tokens (225,2 de media frente a 763,9 del base) y el coste por ejecucion.
- Mejora de cobertura en codigo heredado: dado un modulo sin tests, PrismTest-9B produce casos limite que cubren ramas no ejercitadas, con verificacion de que no introduce falsos positivos en codigo limpio.
- Auditoria de calidad de tests existentes: se pueden comparar los tests generados por el modelo con los del repositorio para detectar mutantes que la suite actual no elimina.
- Evaluacion de mutaciones en pipelines de seguridad: integrado con herramientas de mutation testing, el modelo propone tests dirigidos a los mutantes supervivientes de forma iterativa.
- Formacion y revision de codigo: los tests generados sirven como material de revision para equipos que necesitan ejemplos de casos limite bien construidos en dominios concretos.
- Agente de codificacion multi-paso: combinado con PrismDiff y PrismPatch, el modelo puede formar parte de un flujo que detecta diferencias, genera tests y propone parches dentro de un mismo pipeline.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF permiten ejecutar el modelo en infraestructura sin GPUs de gama alta para tareas de generacion de tests por lotes.

## Benchmarks y rendimiento

Evaluacion sobre PrismTest-Hard (hard_test, n = 500 modulos, 2.000 mutantes ocultos, 4 dominios no vistos), temperatura 0.0, max_tokens 768, sandbox Python 3.10 aislado:

| Modelo | Clean Mutation Kill Rate | All-4 Kill@1 | Clean Pass Rate | Lineas medias de test | Tokens medios |
|---|---:|---:|---:|---:|---:|
| PrismTest-9B (entrenado, ep. 3) | 40,00% | 27,60% | 48,20% | 22,3 | 225,2 |
| Qwen3.5-9B (base sin ajustar) | 2,20% | 2,20% | 17,00% | 63,6 | 763,9 |
| Gemma-4-31B-IT | 64,10% | 57,60% | 71,40% | 41,9 | 578,6 |
| GPT-OSS-120B | 39,60% | 35,80% | 41,80% | 50,2 | 664,3 |
| Qwen3.6-35B-A3B | 33,05% | 25,60% | 36,80% | 64,0 | 768,0 |
| Qwen3.8-27B | 24,30% | 20,80% | 40,60% | 68,7 | 765,7 |
| DeepSeek-V3.2 | 18,10% | 17,40% | 32,40% | 70,7 | 763,1 |

Los baselines frontier se evaluaron zero-shot sin ajuste fino sobre este corpus. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 24 GB.
- VRAM estimada en cuantizacion GGUF de 8 bits: en torno a 9-10 GB; en 4 bits: en torno a 5-6 GB (estimaciones a partir del tamano de pesos, niveles GGUF no confirmados en la informacion disponible).
- GPUs recomendadas: A100 40/80 GB o H100 para BF16 en produccion; RTX 4090 (24 GB) para BF16 en inferencia individual; RTX 3090/4080 o superiores para cuantizaciones GGUF.
- Cabe en GPU de consumo: si, mediante las cuantizaciones GGUF del repo flintglass/PrismTest-9B-GGUF.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en BF16; el pipeline declarado es text-generation.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Clean Mutation Kill Rate | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismTest-9B | 8,95B | Tests unitarios especializados | 40,00% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-9B | 9B (aprox.) | Modelo generalista base | 2,20% | No disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120B | Modelo generalista de gran escala | 39,60% | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B | Modelo generalista instruido | 64,10% | No disponible en la informacion | Hugging Face |

PrismTest-9B iguala practicamente a GPT-OSS-120B (40,00% frente a 39,60%) con trece veces menos parametros y un consumo de tokens muy inferior (225,2 frente a 664,3). Gemma-4-31B-IT supera al modelo en kill rate absoluto, pero con mayor coste computacional y de tokens.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado solo para generacion de tests unitarios en Python; su rendimiento en otras tareas de codigo o generacion general puede degradarse respecto al base.
- Idioma: solo se declara soporte de ingles, lo que limita su uso en documentacion o comentarios en castellano.
- Distribucion sintetica: todos los splits provienen del mismo pipeline de generacion, lo que puede introducir sesgos de distribucion y reducir la generalizacion a codigo real fuera de los 14 dominios de entrenamiento.
- Tasa de acierto moderada: el Clean Pass Rate es del 48,20%, por lo que mas de la mitad de los tests generados no superan la validacion de codigo limpio y requieren filtrado.
- Riesgo de alucinacion: como modelo generativo, puede producir tests sintacticamente validos pero semanticamente incorrectos o que referencien APIs inexistentes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales que deben verificarse antes de su explotacion.
- Seleccion de checkpoint: el mejor resultado de validacion (30,17%) es inferior al de test duro (40,00%), lo que sugiere variabilidad entre conjuntos y aconseja validacion propia antes de produccion.
- Sin datos de contexto maximo ni de soporte de tool calling, lo que impide confirmar su idoneidad para flujos de agente complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTest-9B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismTest-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Dataset PrismDiff-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Dataset PrismPatch-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
