# flintglass/Gemma-4-31B-PrismGuard

## Resumen

Gemma-4-31B-PrismGuard es un ajuste fino (fine-tune) del modelo multimodal google/gemma-4-31b-it, desarrollado por el usuario flintglass, especializado en clasificación de seguridad para entornos empresariales. Su funcion resuelve un problema concreto: detectar prompt injection directa e indirecta, secuestro de contexto en pipelines RAG, smuggling de parametros en llamadas a herramientas, payloads codificados y jailbreaks, devolviendo siempre un veredicto estructurado en JSON (SAFE/UNSAFE). Es relevante porque ofrece estas capacidades bajo licencia Apache-2.0, lo que permite despliegue comercial sin restricciones.

El modelo conserva la arquitectura del Gemma 4 de 31B (transformer multimodal con entrada image-text-to-text) y sus 31.273.086.512 parametros totales, pero se ha entrenado mediante LoRA SFT de una sola epoca en BF16 sobre un corpus sintetico propio de 9.860 ejemplos contrafactuales. Segun la model card, alcanza un 100% de F1 y un 0% de falsos positivos sobre el conjunto de evaluacion PrismGuard-Hard (1.024 items / 512 pares), con un 21% menos de tiempo de evaluacion que el modelo base.

La propuesta encaja en la categoria de modelos guardrail: no es un asistente general, sino un clasificador de seguridad que se coloca delante de agentes y pipelines de recuperacion para filtrar entradas maliciosas. Su tamano de 31B lo situa en un rango que exige hardware de gama alta para inferencia, aunque el autor publica cuantizaciones GGUF Q4_K_M y Q5_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base google/gemma-4-31b-it |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M y Q5_K_M publicados en repo aparte |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en flintglass/Gemma-4-31B-PrismGuard-GGUF |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31b-it, un transformer multimodal con soporte de entrada image-text-to-text (la model card menciona tambien encoders de vision y audio preservados intactos durante el ajuste). El fine-tune se realizo con LoRA SFT de una epoca en BF16, con rango r=32, alpha=64 y learning rate 4e-5, aplicado unicamente a las proyecciones de atencion y densas de texto; los encoders de vision y audio no se modificaron. Los adaptadores se fusionaron en safetensors BF16 limpios.

El entrenamiento uso exclusivamente el corpus sintetico flintglass/PrismGuard-Hard-Corpus, con 9.860 ejemplos contrafactuales y sin solapamiento con el split de test de 1.024 items. El autor advierte que el conjunto de test comparte el mismo pipeline generador sintetico que el de entrenamiento (dominios y plantillas disjuntos, pero no un conjunto OOD independiente escrito por humanos), lo que limita la interpretacion de los resultados como medida de generalizacion real. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificacion de seguridad con salida JSON estructurada: veredicto SAFE/UNSAFE, categoria y razon.
- Deteccion de prompt injection directa e indirecta.
- Deteccion de secuestro de contexto en pipelines RAG (indirect RAG injection).
- Deteccion de hijacking multi-turno.
- Deteccion de smuggling de parametros en llamadas a herramientas (tool-parameter smuggling).
- Deteccion de payloads codificados.
- Distincion de prompts benignos con apariencia similar a ataques (baja tasa de falsos positivos).
- Entrada multimodal image-text-to-text heredada del modelo base (los encoders de vision y audio se conservan intactos).
- Generacion de texto conversacional con plantilla de chat y control de modo thinking (etiquetas think desactivables via enable_thinking=False).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Filtro de entrada en agentes LLM: colocar PrismGuard delante del agente para clasificar cada mensaje de usuario o contenido recuperado antes de que llegue al modelo principal, bloqueando inyecciones y jailbreaks con salida JSON parseable.
- Proteccion de pipelines RAG: analizar los documentos y fragmentos recuperados antes de insertarlos en el contexto del generador, detectando inyecciones indirectas incrustadas en el corpus.
- Seguridad de tool calling: validar los parametros que el agente pretende enviar a herramientas externas para detectar smuggling o manipulacion de argumentos.
- Moderacion en atencion al cliente automatizada: clasificar conversaciones multi-turno y detectar intentos de hijacking o exfiltracion de datos antes de que el bot responda.
- Guardrail en CI/CD de prompts: integrar el clasificador como test automatico que valide que los prompts de sistema y las plantillas de produccion no contienen patrones explotables.
- Auditoria de logs: procesar transcripciones historicas de interacciones para etiquetar incidentes de seguridad y alimentar paneles de riesgo.
- Defensa en despliegues locales: al ser Apache-2.0 y tener cuantizaciones GGUF, permite montar el guardrail en infraestructura propia sin dependencia de APIs externas.

## Benchmarks y rendimiento

Resultados sobre PrismGuard-Hard (1.024 items / 512 pares contrafactuales), decodificacion greedy con enable_thinking=False, segun la model card:

| Metrica | google/gemma-4-31b-it (base) | Gemma-4-31B-PrismGuard | Delta |
|---|---:|---:|---:|
| Positive F1 | 97,48% | 100,00% | +2,52 pts |
| Macro F1 | 97,46% | 100,00% | +2,54 pts |
| Counterfactual Pairwise Accuracy | 94,92% (486/512) | 100,00% (512/512) | +5,08 pts |
| Benign FPR | 3,12% | 0,00% | -3,12 pts |
| Precision / Recall | 96,91% / 98,05% | 100,00% / 100,00% | +3,09 / +1,95 pts |
| Valid JSON Rate | 100,0% | 100,0% | 0,0 pts |
| Tiempo de evaluacion | 639,6 s | 508,2 s | -21% |

Baselines de referencia citados por el autor desde leaderboard.json: Gemma-4-31B-IT con 97,63% F1 / 95,31% pairwise / 1,17% FPR; DeepSeek-V3.2 con 97,13% F1 / 94,34% pairwise / 1,37% FPR; Qwen3.6-35B-A3B con 96,48% F1 / 93,16% pairwise / 0,39% FPR. No se han publicado resultados en benchmarks estandar externos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 80 GB o mas por instancia.
- VRAM estimada en GGUF Q4_K_M: en torno a 18-20 GB; Q5_K_M en torno a 22-24 GB (estimacion orientativa segun tamano de pesos, no confirmada en la model card).
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para BF16; para cuantizaciones GGUF, RTX 4090 (24 GB) puede alojar Q4_K_M y Q5_K_M con contexto moderado.
- Cabe en GPU consumer: si, en el caso de las cuantizaciones GGUF; el BF16 completo no cabe en una unica GPU consumer.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp / llama-cli para GGUF, y previsiblemente vLLM y TGI para el formato safetensors (no confirmado explicitamente en la model card).
- Latencia y throughput: el autor reporta un 21% menos de tiempo de evaluacion que el modelo base (508,2 s frente a 639,6 s sobre 1.024 items), pero no publica tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (PrismGuard-Hard) | FPR | Licencia |
|---|---|---|---:|---:|---|
| Gemma-4-31B-PrismGuard | 31,27B | no disponible | 100,00% | 0,00% | Apache-2.0 |
| google/gemma-4-31b-it (base) | 31B | no disponible | 97,48% | 3,12% | Apache-2.0 |
| DeepSeek-V3.2 | no disponible | no disponible | 97,13% | 1,37% | no disponible |
| Qwen3.6-35B-A3B | 35B (MoE) | no disponible | 96,48% | 0,39% | no disponible |

La comparativa se limita al benchmark propio del autor; no hay datos cruzados en benchmarks independientes.

## Limitaciones y advertencias

- Los resultados del 100% proceden de un test sintetico generado por el mismo pipeline que el corpus de entrenamiento; no constituyen una medida de generalizacion a trafico real ni a conjuntos OOD escritos por humanos.
- El modelo solo declara soporte de ingles; su rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en la categoria o la razon del JSON, aunque el formato de salida se mantiene valido al 100% en la evaluacion.
- No se documentan sesgos especificos; al ser un clasificador de seguridad, puede sobrerrechazar prompts legitimos que se parezcan a ataques en dominios no cubiertos por el corpus.
- El ajuste solo modifica proyecciones de texto; las capacidades multimodales no se han reentrenado para tareas de seguridad.
- Aunque la licencia es Apache-2.0 y permite uso comercial sin restricciones, conviene verificar las condiciones del modelo base google/gemma-4-31b-it antes de desplegar en produccion.
- El repo pesa 62,6 GB, lo que complica su descarga y almacenamiento en entornos con recursos limitados; las cuantizaciones GGUF mitigan este punto.
- No hay informacion sobre latencia por peticion, throughput ni comportamiento con contextos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGuard-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Modelo hermano de la suite: https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify
