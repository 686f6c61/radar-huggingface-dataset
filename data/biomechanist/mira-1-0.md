# Biomechanist/Mira-1.0

## Resumen

Mira-1.0 es una publicacion del usuario Biomechanist en Hugging Face que redistribuye el checkpoint `cerebras/GLM-4.7-Flash-REAP-23B-A3B`, un modelo de lenguaje causal de arquitectura Mixture-of-Experts dispersa (SMoE) obtenido al podar un 25 % de los expertos del modelo GLM-4.7-Flash de Z.ai mediante el metodo REAP (Router-weighted Expert Activation Pruning). El modelo pasa de 30B a 23B parametros totales manteniendo 3B parametros activos por token y una longitud de contexto de 202.752 tokens.

El checkpoint base lo desarrolla Cerebras aplicando la tecnica REAP descrita en el preprint arXiv:2510.13999, y la publicacion Mira-1.0 anade cuantizaciones GGUF generadas con Unsloth Dynamic 2.0, junto con correcciones de la plantilla de chat. El proposito es ofrecer una variante mas ligera del modelo original para despliegue en entornos con memoria limitada sin perder practicamente capacidades en generacion de codigo, flujos agente y function calling.

Es relevante porque la compresion one-shot de modelos MoE sin reentrenamiento permite reducir costes de despliegue aproximadamente un 25 % manteniendo el rendimiento, y porque la publicacion incluye formatos cuantizados listos para usarse con llama.cpp, vLLM y herramientas compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts dispersa (SMoE) causal, 47 capas, 20 cabezas de atencion para QKV, 48 expertos con 4 activados por token |
| Parametros totales | 22.996.118.432 (aproximadamente 23B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 202.752 tokens |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 2.0, con fichero imatrix); pesos en safetensors de precision completa en el repo base |
| Idiomas soportados | Ingles (segun metadatos de la model card; no se declaran otros idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors y GGUF |
| Modelo base | cerebras/GLM-4.7-Flash-REAP-23B-A3B (a su vez derivado de GLM-4.7-Flash) |
| Tamano del repositorio | 389,8 GB |
| Libreria | transformers |
| Etiquetas | transformers, gguf, glm, unsloth, MOE, pruning, compression, text-generation, imatrix, conversational |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Mixture-of-Experts dispersa con 47 capas. Parte de GLM-4.7-Flash, que contaba con 64 expertos, y tras la poda uniforme con REAP queda en 48 expertos; en cada token se activan 4 expertos (ratio 3B activos sobre 23B totales). El mecanismo de atencion mantiene 20 cabezas para QKV. La longitud de contexto de 202.752 tokens la convierte en una ventana muy amplia, adecuada para tareas de repositorio completo y conversaciones extensas.

REAP (Router-weighted Expert Activation Pruning) elimina expertos segun un criterio de saliencia que combina los valores de la compuerta del router (frecuencia e intensidad con la que el router activa cada experto) con las normas de activacion de cada experto. Al no fusionar expertos, preserva el control independiente y dependiente de la entrada que el router ejerce sobre los expertos restantes y evita el colapso funcional de subespacios que suele aparecer en métodos de fusion. La poda es one-shot: no se requiere fine-tuning posterior al pruning.

No hay informacion disponible en la model card sobre los datos de entrenamiento originales del modelo GLM-4.7-Flash, sobre composicion del dataset, ni sobre si se aplico RLHF o DPO. Tampoco se detalla la metodologia exacta de cuantizacion mas alla de indicar que se usa Unsloth Dynamic 2.0 con fichero imatrix y correcciones de la plantilla de chat para compatibilidad con llama.cpp (opcion `--jinja`).

## Capacidades

- Generacion de texto conversational en ingles.
- Generacion de codigo, segun los resultados reportados en HumanEval y HumanEval+.
- Comprension a escala de repositorio, gracias a la ventana de 202.752 tokens.
- Flujos de trabajo agente y multi-paso.
- Function calling y eleccion automatica de herramientas en despliegue vLLM (parser `glm47`, `--enable-auto-tool-choice`).
- Modo de razonamiento (reasoning parser `glm45` en vLLM).
- Soporte de formato GGUF para inferencia en llama.cpp y compatibilidad con endpoints.
- No se declara soporte de vision, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Asistente de programacion en repositorios grandes: la ventana de 202.752 tokens permite cargar varios ficheros y contexto del proyecto para tareas de comprension, refactorizacion y generacion de parches. El modelo mantiene capacidades de codigo proximas al GLM-4.7-Flash original.
- Agentes autonomos con tool calling: su soporte nativo de function calling en vLLM y su rendimiento en tareas agente permiten construir flujos que decidan llamadas a herramientas encadenadas.
- Autocompletado y revision de codigo en pipelines de CI: gracias a la cuantizacion GGUF y al tamano reducido de 23B totales (3B activos), puede desplegarse en GPUs de gama media para generacion de sugerencias o revision de pull requests.
- Despliegue en entornos con memoria limitada: la reduccion del 25 % en parametros respecto al GLM-4.7-Flash permite servir el modelo en nodos con menos VRAM que el original, manteniendo calidad comparable.
- Investigacion academica sobre compresion MoE: el modelo sirve como referencia reproducible del metodo REAP y permite estudiar el impacto del pruning en tareas generativas.
- Despliegue mediante vLLM con tensor-parallel: el checkpoint funciona con vLLM sin parches (por ejemplo con `--tensor-parallel-size 4`), lo que facilita integrarlo en infraestructuras multi-GPU existentes.

## Benchmarks y rendimiento

| Benchmark | GLM-4.7-Flash | GLM-4.7-Flash-REAP-23B-A3B |
|---|---|---|
| Compresion | - | 25 % |
| HumanEval | 94,5 | 95,1 |
| HumanEval+ | 89,0 | 89,0 |

Los datos publicados en la model card muestran un rendimiento practicamente identico al modelo original en tareas de codigo, con una reduccion del 25 % en parametros. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 23B en precision de 16 bits en safetensors rondaria los 46 GB de pesos mas KV cache, aunque la model card no confirma cifras exactas.
- GPUs recomendadas: la model card muestra un despliegue en vLLM con `--tensor-parallel-size 4` y menciona reducir `--max-num-seqs` a 64 si falta memoria; no especifica modelos de GPU concretos.
- Aptitud para consumer GPU: no disponible de forma explicita; el tamano de 23B totales y la existencia de cuantizaciones GGUF indican que podria funcionar en GPUs de consumo con memoria suficiente, pero no se confirma.
- Opciones de despliegue: vLLM (con `--reasoning-parser glm45`, `--tool-call-parser glm47`, `--enable-auto-tool-choice` y la opcion `--jinja` para llama.cpp), llama.cpp con la plantilla de chat de Unsloth y formato GGUF, y herramientas compatibles con Unsloth Dynamic 2.0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Biomechanist/Mira-1.0 (GLM-4.7-Flash-REAP-23B-A3B) | 23B totales / 3B activos (MoE) | 202.752 tokens | HumanEval 95,1; HumanEval+ 89,0 | MIT | Hugging Face (repo de Biomechanist) |
| cerebras/GLM-4.7-Flash-REAP-23B-A3B | 23B / 3B activos | 202.752 tokens | Mismos datos que Mira-1.0 | MIT | Hugging Face, cerebras |
| GLM-4.7-Flash (original) | aproximadamente 30B | 202.752 tokens (segun la model card del REAP) | HumanEval 94,5; HumanEval+ 89,0 | MIT (segun la model card) | Hugging Face, zai-org |

Mira-1.0 añade respecto al modelo base de Cerebras las cuantizaciones GGUF con Unsloth Dynamic 2.0 y las correcciones de la plantilla de chat, pero mantiene las mismas especificaciones y resultados del checkpoint REAP. No se dispone de datos comparativos con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como todo modelo generativo, existe riesgo de contenido incorrecto y no se han publicado evaluaciones especificas en la model card.
- Limitaciones de idioma: la model card solo declara ingles; el uso en castellano u otros idiomas no esta verificado ni soportado oficialmente.
- Licencia: MIT, permisiva y compatible con uso comercial segun el repositorio, pero la model card enlaza la licencia original de zai-org/GLM-4.7-Flash; conviene revisar ambas antes de un despliegue comercial.
- La publicacion Mira-1.0 tiene 0 descargas y 0 likes, con fecha de creacion 2026-12-24, por lo que no hay evidencia de uso en produccion.
- Al ser una poda one-shot del 25 % de expertos, puede degradar de forma no uniforme en tareas muy distintas del codigo (razonamiento matematico, agentes complejos) aunque la model card reporte resultados practicamente sin perdida en HumanEval.
- No se detalla el hardware recomendado ni cifras de laten

## Enlaces

- Hugging Face: https://huggingface.co/Biomechanist/Mira-1.0
- Modelo base en Cerebras: https://huggingface.co/cerebras/GLM-4.7-Flash-REAP-23B-A3B
- Modelo original zai-org/GLM-4.7-Flash: https://huggingface.co/zai-org/GLM-4.7-Flash
- Preprint REAP: https://arxiv.org/abs/2510.13999
- Documentacion Unsloth Dynamic 2.0: https://docs.unsloth.ai/basics/unsloth-dynamic-v2.0-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth
