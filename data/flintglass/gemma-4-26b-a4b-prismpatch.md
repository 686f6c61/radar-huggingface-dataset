# flintglass/Gemma-4-26B-A4B-PrismPatch

## Resumen

Gemma-4-26B-A4B-PrismPatch es un ajuste fino por LoRA SFT (r=32) del modelo google/gemma-4-26b-a4b-it, desarrollado por Flintglass Labs. Su proposito es especializar al modelo base en la generacion de parches quirurgicos de codigo mediante el formato SEARCH/REPLACE, el mecanismo que utilizan herramientas de agente programador como Aider, Cline y Roo Code para aplicar modificaciones sobre ficheros existentes sin reescribirlos por completo.

El entrenamiento se realizo exclusivamente sobre el corpus sintetico flintglass/PrismPatch-Hard-Corpus, compuesto por correcciones de errores verificadas por ejecucion, con comentarios eliminados y distribuidas en 14 dominios de ingenieria distintos. El resultado es un modelo que reduce el numero medio de tokens generados por parche en un 44,3% respecto al base (89,0 frente a 159,9) manteniendo una tasa de aplicacion exacta del 97,80%.

La relevancia practica del modelo reside en su licencia Apache-2.0 completa y en su orientacion a despliegues locales de agentes de codigo, donde la precision del parche y el bajo consumo de tokens determinan tanto la fiabilidad como el coste por iteracion. El repositorio ocupa 51,6 GB en pesos BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-26b-a4b-it) |
| Parametros totales | 26B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no disponible (la nomenclatura A4B sugiere arquitectura MoE con ~4B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (flintglass/Gemma-4-26B-A4B-PrismPatch-GGUF); niveles concretos no disponibles |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio companion |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it y aplica un ajuste fino supervisado mediante LoRA con rango 32. No se modifican los hiperparametros arquitectonicos del base; el entrenamiento se limita a adaptar los pesos para la tarea de parcheo de codigo. El checkpoint publicado corresponde a la epoca 2, seleccionada sobre validation.jsonl (300 parches en 2 dominios disjuntos) con un Surgical Pass@1 de validacion del 90,67%.

El corpus de entrenamiento, PrismPatch-Hard-Corpus, es 100% sintetico y fue generado por un pipeline dual con verificacion por ejecucion que combina google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. Los splits de entrenamiento, validacion y test emplean dominios de ingenieria estrictamente disjuntos y modulos unicos, con los comentarios eliminados mediante tokenize. Cada ejemplo contiene un parche quirurgico en formato SEARCH/REPLACE orientado a corregir un fallo, y la calidad se valida ejecutando regression_tests, repro_test y holdout_edge_tests ocultos que nunca aparecen en el prompt. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de parches quirurgicos de codigo en formato SEARCH/REPLACE, el formato nativo de Aider y compatible con Cline y Roo Code.
- Correccion de errores con cambios minimos: media de 2,98 lineas modificadas por parche, frente a 3,79 del modelo base.
- Generacion de diffs de git y aplicacion exacta de parches sobre ficheros existentes (97,80% de tasa de aplicacion exacta).
- Razonamiento sobre codigo en 14 dominios de ingenieria cubiertos por el corpus de entrenamiento.
- Integracion en flujos de agente programador de multiples pasos (lectura, localizacion del fallo, parche, verificacion).
- Capacidades heredadas del modelo base Gemma 4 (generacion de texto, conversacion, instruction following), no reentrenadas ni evaluadas de forma especifica en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Agente de correccion de bugs en local: el modelo recibe el fragmento de codigo relevante y devuelve un bloque SEARCH/REPLACE que Aider aplica directamente, con una media de 89 tokens por parche que reduce el coste y la latencia en cada iteracion del bucle del agente.
- Integracion en pipelines de CI/CD para parcheo automatico: ante un fallo de tests, el agente puede generar un parche quirurgico y validarlo contra la suite, aprovechando la tasa de aplicacion exacta del 97,80% para minimizar conflictos de aplicacion.
- Revision de pull requests asistida: el modelo produce diffs minimos y legibles, adecuados para el corpus companion PrismDiff, lo que facilita la revision humana de cambios pequenos y localizados.
- Despliegue en entornos con requisitos de licencia estrictos: al ser Apache-2.0 en su totalidad, puede incorporarse a productos comerciales sin las restricciones de uso de otros modelos de pesos abiertos.
- Automatizacion de tareas de mantenimiento en dominios acotados: dado que el corpus cubre 14 dominios de ingenieria, resulta adecuado para equipos que trabajan en refactorizaciones y correcciones repetitivas dentro de esos ambitos.
- Sustitucion de modelos frontera en bucles de agente con presupuesto de tokens ajustado: la reduccion del 44,3% en tokens por parche frente al base disminuye el coste por tarea en despliegues de alto volumen.
- Ejecucion local en estaciones de trabajo de desarrollo: los pesos GGUF del repositorio companion permiten desplegar el modelo con llama.cpp u Ollama sin depender de APIs externas.

## Benchmarks y rendimiento

Evaluacion sobre PrismPatch-Hard (hard_test, n=500 parches quirurgicos, 4 dominios no vistos), temperatura 0,0, max_tokens 512, con holdout_edge_tests ocultos:

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Lineas cambiadas (media) | Tokens (media) |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismPatch (ep. 2) | 89,60% | 89,60% | 97,80% | 2,98 | 89,0 |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 87,00% | 88,20% | 94,60% | 3,79 | 159,9 |
| Gemma-4-31B-IT | 89,80% | 90,00% | 98,00% | 3,55 | 122,1 |
| Qwen3.8-27B | 87,00% | 87,80% | 96,40% | 3,48 | 127,9 |
| GPT-OSS-120B | 85,60% | 87,20% | 93,20% | 4,66 | 186,1 |
| Qwen3.6-35B-A3B | 85,40% | 87,60% | 99,00% | 3,86 | 138,3 |
| DeepSeek-V3.2 | 61,60% | 63,80% | 67,60% | 4,49 | 324,1 |

El modelo ajustado supera al base en 2,60 puntos de Surgical Pass@1 y reduce el consumo de tokens por parche un 44,3%. Los baselines frontera se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible en la informacion proporcionada; el repositorio ocupa 51,6 GB, por lo que el despliegue en BF16 requiere al menos una GPU con esa capacidad.
- Cuantizaciones GGUF: disponibles en flintglass/Gemma-4-26B-A4B-PrismPatch-GGUF; los niveles concretos y sus requisitos de VRAM no estan detallados en la informacion disponible.
- GPU recomendadas: no disponible. Por el tamano del repositorio, un despliegue en BF16 requiere GPUs de clase A100 80GB o H100; no se confirma en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. Las versiones GGUF podrian permitir despliegue en RTX 4090 (24 GB) o superiores segun el nivel de cuantizacion, pero este dato no se especifica.
- Opciones de despliegue: llama.cpp y Ollama mediante los pesos GGUF; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Surgical Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismPatch | 26B (nomenclatura del base) | no disponible | 89,60% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| google/gemma-4-26b-a4b-it | 26B | no disponible | 87,00% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 89,80% | no disponible | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 87,00% | no disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | 85,40% | no disponible | Hugging Face |

Frente a Gemma-4-31B-IT, el modelo ajustado obtiene un Surgical Pass@1 ligeramente inferior (89,60% frente a 89,80%) pero genera menos tokens por parche (89,0 frente a 122,1) y modifica menos lineas (2,98 frente a 3,55). Frente a Qwen3.6-35B-A3B, supera en Surgical Pass@1 (89,60% frente a 85,40%) y en tokens (89,0 frente a 138,3), aunque este ultimo alcanza una tasa de aplicacion exacta superior (99,00% frente a 97,80%).

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta evaluado y probablemente sea deficiente.
- El corpus de entrenamiento es 100% sintetico y generado por un pipeline dual; aunque verificado por ejecucion, puede no cubrir la diversidad de codigo real en produccion.
- La evaluacion se limita a la tarea de parcheo quirurgico SEARCH/REPLACE sobre 14 dominios de ingenieria; no hay datos sobre otras tareas de codigo como generacion desde cero, refactorizacion amplia o explicacion de codigo.
- Riesgo de alucinacion en la localizacion del fallo: el modelo puede generar un bloque SEARCH que no coincida exactamente con el fichero, aunque la tasa de aplicacion exacta del 97,80% acota este riesgo en el conjunto de test.
- El recuento de parametros (26B) procede de la nomenclatura del modelo base y no ha sido verificado en la informacion proporcionada; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Gemma puede estar sujeto a terminos propios que conviene revisar antes de un despliegue comercial.
- Sin descargas ni likes en el momento de la consulta; no existe validacion independiente por parte de la comunidad.
- No se documentan capacidades de tool calling, vision ni modo de razonamiento extendido; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPatch
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPatch-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Corpus companion de revision de PRs: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Demo de revision de PRs: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
