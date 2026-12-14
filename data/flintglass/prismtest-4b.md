# flintglass/PrismTest-4B

## Resumen

PrismTest-4B es un ajuste fino supervisado (SFT) mediante LoRA con rango 64 sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por Flintglass Labs. Su proposito es especializar un modelo de 4.200 millones de parametros en la generacion de tests unitarios de casos limite para codigo Python, con enfasis en la deteccion de mutaciones sutiles (mutation testing). El modelo se ha entrenado exclusivamente sobre el corpus sintetico flintglass/PrismTest-Hard-Corpus, compuesto por tests verificados mediante mutacion y con comentarios eliminados, distribuidos en 14 dominios de ingenieria.

La relevancia de este modelo reside en su eficiencia: con solo 4.200 millones de parametros, alcanza una tasa de eliminacion de mutantes limpia del 33,55% en el conjunto de evaluacion PrismTest-Hard, superando a modelos mucho mayores como GPT-OSS-120B (39,60% en la misma metrica, pero con un coste computacional muy superior) y quedando por encima de Qwen3.6-35B-A3B (33,05%). Ademas, genera tests significativamente mas concisos: un promedio de 21,2 lineas y 204,5 tokens por test, frente a las 69,1 lineas y 762,8 tokens del modelo base sin ajustar, lo que representa una reduccion del 73,2% en tokens generados.

El modelo se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales, y esta disponible en formato safetensors (BF16) en el repositorio principal, con cuantizaciones GGUF en un repositorio separado. Su enfoque en un dominio muy concreto lo convierte en una herramienta especializada para pipelines de integracion continua y agentes de codigo automatizados, mas que en un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura del base Qwen3.5-4B, etiqueta qwen3_5_text) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (repo principal); GGUF disponible en repositorio separado (niveles concretos no especificados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo flintglass/PrismTest-4B-GGUF) |

## Arquitectura y entrenamiento

PrismTest-4B es un ajuste fino por LoRA (r=64) sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4,2 mil millones de parametros. El entrenamiento se realizo exclusivamente sobre el dataset flintglass/PrismTest-Hard-Corpus, un corpus 100% sintetico generado mediante un pipeline de oraculo de mutacion de doble modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b), ambos bajo licencia Apache-2.0. El corpus contiene tests unitarios de casos limite verificados mediante mutacion, con comentarios eliminados mediante la libreria tokenize de Python, y cubre 14 dominios de ingenieria distintos. Las particiones de entrenamiento, validacion y test duro utilizan dominios de ingenieria estrictamente disjuntos y modulos unicos para evitar fugas de datos.

El checkpoint final corresponde a la epoca 3, seleccionado estrictamente sobre validation.jsonl (300 modulos) por la mejor tasa de eliminacion de mutantes limpia en validacion (31,00%). La evaluacion se realizo en un sandbox aislado de Python 3.10 con temperatura 0.0 y max_tokens 768. Los cuatro mutantes ocultos por modulo nunca se muestran en el prompt, y la metrica Clean Mutation Kill Rate se condiciona estrictamente a un 100% de aprobacion en clean_code (0% de falsos positivos). No se menciona en la informacion disponible el uso de RLHF o DPO; el entrenamiento descrito es SFT con LoRA.

## Capacidades

- Generacion de tests unitarios de casos limite para codigo Python, con enfasis en la deteccion de mutaciones sutiles.
- Razonamiento sobre codigo: analiza modulos Python y produce tests que cubren condiciones de borde.
- Generacion de tests concisos: promedio de 21,2 lineas y 204,5 tokens por test, con una reduccion del 73,2% en tokens frente al modelo base.
- Especializacion en mutation testing: disenado para eliminar mutantes ocultos que no se muestran en el prompt.
- Capacidad de agente de codigo: etiquetado como coding-agent, orientado a pipelines automatizados de testing.
- Generacion de texto conversacional (pipeline text-generation, conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatizada de tests en integracion continua: el modelo puede invocarse en un pipeline de CI/CD para generar tests unitarios de casos limite a partir de modulos Python, aprovechando su especializacion en mutation testing y su bajo coste de inferencia (4,2 mil millones de parametros).
- Refuerzo de suites de tests existentes: se puede usar para identificar condiciones de borde no cubiertas en codigo legado, generando tests concisos (21,2 lineas de media) que reducen el ruido en las suites.
- Agente de codigo para mutation testing: integrado en un flujo de agente que recibe un modulo, genera tests y los valida contra mutantes ocultos, el modelo actua como generador de tests en la fase de verificacion.
- Evaluacion de calidad de codigo en revisiones: el modelo puede generar tests que expongan mutaciones sutiles en propuestas de cambio, ayudando a los revisores a detectar regresiones logicas.
- Generacion de tests para dominios de ingenieria especificos: al haber sido entrenado en 14 dominios disjuntos, puede aplicarse a modulos de dominios variados dentro del ambito de Python.
- Automatizacion de pruebas en entornos con recursos limitados: su tamano de 4,2 mil millones de parametros permite desplegarlo en GPUs de consumo, lo que facilita la generacion de tests en estaciones de trabajo de desarrolladores sin infraestructura dedicada.
- Prototipado rapido de suites de tests: para equipos que necesitan una base inicial de tests de casos limite antes de refinarlos manualmente, el modelo ofrece una tasa de aprobacion limpia del 38,00% con 0% de falsos positivos en clean_code.

## Benchmarks y rendimiento

Evaluacion sobre PrismTest-Hard (hard_test, n = 500 modulos / 2.000 mutantes ocultos, 4 dominios no vistos), temperatura 0.0, max_tokens 768, sandbox Python 3.10 aislado:

| Modelo | Clean Mutation Kill Rate ↑ | All-4 Kill@1 ↑ | Clean Pass Rate ↑ | Avg Test Lines | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismTest-4B (entrenado, ep. 3) | 33,55% | 24,60% | 38,00% | 21,2 | 204,5 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 0,65% | 0,60% | 20,80% | 69,1 | 762,8 |
| Gemma-4-31B-IT | 64,10% | 57,60% | 71,40% | 41,9 | 578,6 |
| GPT-OSS-120B | 39,60% | 35,80% | 41,80% | 50,2 | 664,3 |
| Qwen3.6-35B-A3B | 33,05% | 25,60% | 36,80% | 64,0 | 768,0 |
| Qwen3.8-27B | 24,30% | 20,80% | 40,60% | 68,7 | 765,7 |
| DeepSeek-V3.2 | 18,10% | 17,40% | 32,40% | 70,7 | 763,1 |

Nota: los baselines de modelos frontera se evaluaron zero-shot sin ajuste fino sobre este corpus. El checkpoint de PrismTest-4B se selecciono sobre validacion con una tasa de eliminacion de mutantes limpia del 31,00%.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para los pesos (4,2 mil millones de parametros a 2 bytes por parametro), mas overhead de activaciones y cache KV.
- VRAM estimada con cuantizacion GGUF: no disponible en la informacion proporcionada (los niveles concretos de cuantizacion no se especifican).
- GPU recomendadas: para BF16, GPUs con 16 GB o mas de VRAM (por ejemplo, RTX 4090, A100 40GB, H100). Para cuantizaciones GGUF, probablemente cabe en GPUs de consumo con 8 GB o menos, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: si, en BF16 cabe en RTX 4090 (24 GB) y en GPUs de 16 GB; con GGUF previsiblemente en GPUs de 8 GB, aunque no se detalla.
- Opciones de despliegue: llama.cpp y Ollama para los pesos GGUF; vLLM y TGI para los pesos safetensors BF16 (compatibilidad no confirmada explicitamente en la informacion disponible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Clean Mutation Kill Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismTest-4B | 4,2 mil millones | No disponible | 33,55% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,2 mil millones | No disponible | 0,65% | No disponible en la informacion | Hugging Face |
| Qwen3.6-35B-A3B | 35 mil millones (MoE, A3B) | No disponible | 33,05% | No disponible en la informacion | Hugging Face |
| GPT-OSS-120B | 120 mil millones | No disponible | 39,60% | No disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31 mil millones | No disponible | 64,10% | No disponible en la informacion | Hugging Face |

PrismTest-4B ofrece un rendimiento en eliminacion de mutantes comparable a Qwen3.6-35B-A3B (33,55% frente a 33,05%) con una fraccion de los parametros (4,2 mil millones frente a 35 mil millones), y supera a GPT-OSS-120B en concision de tests (21,2 lineas frente a 50,2). Gemma-4-31B-IT lidera la metrica con 64,10%, pero con 31 mil millones de parametros y un coste de inferencia muy superior.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para generacion de tests unitarios de casos limite en Python; su rendimiento en otras tareas de codigo o de proposito general no esta evaluado y probablemente sea limitado.
- Solo ingles: el modelo solo declara soporte de ingles, lo que limita su uso en entornos con documentacion o comentarios en otros idiomas.
- Tasa de aprobacion limpia moderada: el 38,00% de Clean Pass Rate implica que una mayoria de tests generados no pasan la validacion limpia, aunque la metrica de eliminacion de mutantes se condiciona a 0% de falsos positivos en clean_code.
- Riesgo de alucinacion: como todo modelo generativo, puede producir tests sintacticamente validos pero logicamente incorrectos o que no cubren el caso limite deseado; se recomienda validacion en sandbox.
- Corpus 100% sintetico: el entrenamiento se basa en datos generados por un pipeline de mutacion, lo que puede introducir sesgos hacia los patrones de ese pipeline y limitar la generalizacion a codigo real con estilos o dominios no representados.
- Distribucion sintetica: las particiones usan dominios disjuntos, pero todos los datos provienen del mismo pipeline de oraculo, lo que puede reducir la diversidad real de los tests generados.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero se debe conservar el aviso de licencia y la atribucion correspondiente.
- Caveat para produccion: la evaluacion se realizo con temperatura 0.0 y max_tokens 768; el comportamiento con otras configuraciones de decodificacion no esta documentado.
- Longitud de contexto no documentada: se desconoce la ventana de contexto efectiva, lo que dificulta planificar su uso con modulos Python de gran tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismTest-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismTest-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTest-Hard-Corpus
- Dataset PrismDiff-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Dataset PrismPatch-Hard-Corpus: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
