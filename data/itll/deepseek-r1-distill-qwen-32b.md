# ITLL/DeepSeek-R1-Distill-Qwen-32B

## Resumen

DeepSeek-R1-Distill-Qwen-32B es un modelo de lenguaje denso de 32.7 mil millones de parametros, resultado de destilar las capacidades de razonamiento del modelo DeepSeek-R1 (un MoE de gran tamano) sobre la base de Qwen2.5-32B. Lo desarrolla DeepSeek AI y lo distribuye el usuario ITLL en Hugging Face bajo licencia MIT. Resuelve el problema de acceder a razonamiento de tipo cadena de pensamiento (chain-of-thought) en un modelo denso que cabe en hardware de una o dos GPU profesionales, sin necesidad de servir el MoE completo de R1.

La relevancia del modelo radica en que demuestra que los patrones de razonamiento de un modelo grande pueden transferirse mediante fine-tuning supervisado sobre las trazas generadas por R1, superando en diversos benchmarks a OpenAI o1-mini y estableciendo un nuevo estado del arte para modelos densos de su categoria. Se entrenó con datos de razonamiento generados por DeepSeek-R1 y emplea la arquitectura transformer decoder-only de Qwen2.5, con atencion de tipo GQA y RoPE.

El checkpoint aqui referenciado es una copia subida por el usuario ITLL, con 32.763.876.352 parametros segun los metadatos del Hub y un repositorio de 65,5 GB en formato safetensors. La model card reproduce la documentacion oficial de DeepSeek-R1 y no anade informacion especifica del autor de la copia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Qwen2.5-32B) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Qwen2.5 soporta hasta 131.072 tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (formato original en safetensors, probablemente bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso construido sobre la arquitectura Qwen2.5-32B, que emplea atencion con grouped-query attention (GQA), embeddings rotatorios (RoPE) y normalizacion RMSNorm. No es un modelo de mezcla de expertos: todos los parametros se activan en cada token, lo que simplifica el despliegue frente al MoE de DeepSeek-R1 completo.

El entrenamiento sigue la estrategia de destilacion descrita en el paper de DeepSeek-R1: se generaron trazas de razonamiento (chain-of-thought) con el modelo DeepSeek-R1 y se utilizaron para hacer fine-tuning supervisado sobre el modelo base Qwen2.5-32B. Segun la model card, este enfoque de destilacion supera a aplicar RL directamente sobre modelos pequenos. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF o DPO sobre el modelo destilado.

La innovacion principal del linaje R1 es el uso de RL a gran escala sobre el modelo base sin SFT previo (R1-Zero), que hizo emerger comportamientos de auto-verificacion y reflexion, y el pipeline posterior de dos etapas de RL y dos de SFT que dio lugar a R1. El destilado hereda esos patrones de razonamiento en un modelo denso manejable.

## Capacidades

- Generacion de texto y razonamiento multi-paso con cadenas de pensamiento largas (etiquetas think), heredadas de DeepSeek-R1.
- Razonamiento matematico competitivo, con resultados destacados en benchmarks como AIME y MATH-500 segun el paper original.
- Generacion y comprension de codigo, incluyendo tareas de reparacion y explicacion.
- Razonamiento cientifico y de sentido comun en dominios diversos.
- Soporte multilingue: no confirmado de forma especifica para este checkpoint; la base Qwen2.5 es multilingue, pero la informacion proporcionada no detalla los idiomas cubiertos tras el destilado.
- Capacidad de reflexion y auto-verificacion durante la generacion (revisar y corregir su propio razonamiento).
- No se confirma soporte de tool calling ni function calling en la informacion proporcionada.
- No se confirma capacidad de vision ni audio; es un modelo exclusivamente de texto.
- Uso como modelo de razonamiento en pipelines de agentes mediante prompting, aunque sin garantias documentadas de soporte nativo de herramientas.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de competicion y demostraciones paso a paso, mostrando la cadena de pensamiento para auditar el resultado, lo que lo hace util en entornos educativos y de investigacion.
- Generacion y revision de codigo: se puede integrar en pipelines de CI/CD para explicar fallos, proponer parches y razonar sobre trazas de error, aprovechando su entrenamiento en tareas de codigo.
- Analisis de documentos tecnicos largos: con una ventana de contexto amplia (sujeta a verificacion), puede resumir y razonar sobre informes, papers o especificaciones en una sola pasada.
- Asistente de investigacion cientifica: util para descomponer problemas, plantear hipotesis y verificar pasos intermedios en dominios de fisica, quimica o biologia.
- Tutorizacion automatizada: al exponer su razonamiento, permite generar explicaciones didacticas paso a paso para plataformas de aprendizaje.
- Evaluacion de modelos y generacion de datos sinteticos: sirve como generador de trazas de razonamiento de alta calidad para destilar modelos mas pequenos o para construir datasets de entrenamiento.
- Despliegue on-premise con requisitos de privacidad: al ser un modelo denso de 32B con licencia MIT, puede servirse en infraestructura propia sin dependencia de APIs externas.

## Benchmarks y rendimiento

La model card incluye una figura de benchmarks (figures/benchmark.jpg) pero no reproduce los valores numericos en el texto proporcionado. El paper original de DeepSeek-R1 reporta que DeepSeek-R1-Distill-Qwen-32B supera a OpenAI o1-mini en diversos benchmarks y alcanza nuevo estado del arte para modelos densos. No se dispone de los valores numericos concretos en la informacion proporcionada.

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 65 GB de pesos, por lo que requiere al menos 2 GPU de 48 GB o una GPU de 80 GB (A100/H100) para caber con margen para el KV cache.
- En cuantizacion de 8 bits: alrededor de 33 GB, cabe en una A100 de 40 GB o en una RTX 4090 de 24 GB solo con cuantizacion de 4 bits.
- En cuantizacion de 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 17-20 GB, cabe en una RTX 4090 de 24 GB o en una RTX 3090.
- GPU recomendadas: A100 80 GB, H100 80 GB para precision completa; RTX 4090 o 3090 para cuantizaciones de 4-8 bits.
- Opciones de despliegue: transformers, vLLM, Text Generation Inference (TGI), llama.cpp y Ollama (mediante conversion a GGUF), entre otras.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia general, un modelo denso de 32B en bfloat16 sobre una A100 80 GB ofrece un throughput moderado; en cuantizacion de 4 bits sobre consumer GPU la latencia aumenta de forma notable con contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B | 32,7B denso | No disponible | Supera a o1-mini segun el paper | MIT | Hugging Face |
| DeepSeek-R1-Distill-Llama-70B | 70B denso | No disponible | Superior al de 32B en benchmarks del paper | MIT | Hugging Face |
| Qwen2.5-32B-Instruct | 32,7B denso | 131.072 tokens (base) | Sin razonamiento explicito de tipo CoT | Apache 2.0 | Hugging Face |
| OpenAI o1-mini | No disponible | No disponible | Referencia de comparacion en el paper | Propietaria | API |

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo generativo, puede producir razonamientos plausibles pero incorrectos, especialmente en dominios fuera de su distribucion de entrenamiento.
- Sesgos: no se documentan analisis de sesgo especificos para este checkpoint; hereda los sesgos de los datos de Qwen2.5 y de las trazas de R1.
- Mezcla de idiomas: el paper original senala que R1-Zero presentaba problemas de mezcla de idiomas; el destilado deberia mitigarlo, pero no se confirma para este checkpoint.
- Contexto: la longitud de contexto efectiva de este checkpoint no esta confirmada en la informacion proporcionada; conviene verificarla antes de usarlo con documentos largos.
- Licencia MIT: permite uso comercial sin restricciones, pero el usuario debe verificar que la copia de ITLL mantiene los terminos y que el modelo base Qwen2.5 (Apache 2.0) es compatible.
- Repositorio de terceros: este checkpoint lo sube el usuario ITLL, no DeepSeek AI; conviene contrastar con el repositorio oficial deepseek-ai/DeepSeek-R1-Distill-Qwen-32B antes de usarlo en produccion.
- Sin soporte confirmado de tool calling: no se debe asumir compatibilidad con function calling sin validacion previa.
- Coste de inferencia elevado en precision completa: 65 GB de pesos requieren hardware profesional; en consumer GPU solo es viable con cuantizacion agresiva.

## Enlaces

- Hugging Face (copia de ITLL): https://huggingface.co/ITLL/DeepSeek-R1-Distill-Qwen-32B
- Repositorio oficial DeepSeek-R1-Distill-Qwen-32B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Paper DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/DeepSeek_R1.pdf
- Repositorio GitHub DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Web oficial DeepSeek: https://www.deepseek.com/
- Chat DeepSeek: https://chat.deepseek.com/
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Licencia MIT del proyecto: https://github.com/deepseek-ai/DeepSeek-R1/blob/main/LICENSE
