# focustiki/eigentiki-v2

## Resumen

eigentiki-v2 es un adaptador LoRA de destilación (distillation) sobre el modelo base google/gemma-2-9b-it, desarrollado por el usuario focustiki. El modelo está especializado en tareas de agente de código (coding agent) y uso de herramientas (tool-use), y se obtiene mediante destilación de conocimiento desde Qwen2.5-Coder-14B-Instruct (en cuantización 4-bit) hacia el modelo base Gemma 2 de 9B. Se trata de la segunda etapa (Stage 2) de un pipeline que parte de un modelo previo de ajuste supervisado, focustiki/eigentiki.

El problema que aborda es el de transferir capacidades de agente de código de un modelo mayor (14B) a uno más pequeño (9B), reduciendo el coste de inferencia y los requisitos de hardware sin perder demasiada calidad en tareas de generación de código y ejecución de herramientas. La relevancia actual radica en el interés por modelos compactos capaces de operar como agentes en pipelines de CI/CD o entornos de desarrollo, donde el coste por token y la latencia son críticos.

El repositorio tiene un tamaño de 1,3 GB, coherente con un adaptador LoRA más los pesos del tokenizador, y se distribuye bajo licencia Apache 2.0. No se dispone de información sobre el pipeline de inferencia, los idiomas soportados ni el número de descargas (0 en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con adaptador LoRA |
| Parametros totales | 9B (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Gemma 2-9B-it; el valor exacto no se especifica en la información) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó con destilación desde un modelo 4-bit, pero no se listan cuantizaciones del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de Gemma 2 de 9B parámetros, un transformer decoder-only con atención por ventanas deslizantes y alternancia de capas locales/globales. Sobre este modelo base se aplica un adaptador LoRA entrenado mediante destilación de conocimiento desde Qwen2.5-Coder-14B-Instruct en cuantización 4-bit, con un esquema de multiplexación temporal (time-multiplexed) que permite alternar entre estados off-policy y on-policy durante el entrenamiento.

El entrenamiento de Stage 2 se realizó con tres configuraciones diferenciadas por el parámetro `lmbda` (grado de on-policy): `0.0` (off-policy puro), `0.5` (híbrido) y `1.0` (on-policy puro). Las pérdidas de evaluación oscilaron entre 0,8030 y 0,8082, mientras que las pérdidas de entrenamiento fueron de 0,7068, 0,6673 y 0,6649 respectivamente. En las tres configuraciones se obtuvo una puntuación de 10/10 en una prueba de cordura (sanity check) de 10 problemas. Los datasets utilizados son focustiki/distill-coding-agent-mix y focustiki/sft-coding-agent-traces. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de código: el modelo está especializado en tareas de programación mediante destilación desde Qwen2.5-Coder-14B-Instruct.
- Uso de herramientas (tool-use): entrenado explícitamente para invocar funciones y herramientas externas.
- Comportamiento de agente: capacidad de razonamiento multi-paso orientado a tareas de agente de código.
- Destilación de conocimiento: hereda capacidades del modelo profesor de 14B en un modelo de 9B.
- Soporte de ajuste fino con LoRA: el adaptador puede combinarse con el modelo base para inferencia o seguir entrenándose.
- Capacidades multilingües: no disponible (no se especifica en la información).
- Modo de razonamiento explícito (thinking mode): no disponible (no se menciona en la model card).

## Casos de uso

- Asistente de código en IDE: el modelo puede integrarse en extensiones de editor para autocompletar y generar fragmentos de código, aprovechando su especialización en código y su tamaño de 9B, que permite ejecución en GPUs de consumo con cuantización.
- Agente de resolución de issues en repositorios: puede recibir un issue de GitHub y generar un parche o una secuencia de comandos para resolverlo, gracias a su entrenamiento en tool-use y razonamiento multi-paso.
- Automatización de pipelines de CI/CD: el modelo puede invocar herramientas de build, test y despliegue mediante function calling, integrándose en flujos automatizados de integración continua.
- Generación de tests unitarios: dado un fragmento de código, el modelo puede producir tests asociados, una tarea típica en la que los modelos destilados desde profesores de código muestran buen rendimiento.
- Refactorización asistida: el modelo puede proponer reescrituras de código con contexto multi-turno, aunque la longitud de contexto efectiva no está especificada.
- Agente de consulta a documentación técnica: combinado con herramientas de búsqueda (RAG), el modelo puede responder preguntas sobre APIs y librerías invocando funciones de recuperación.
- Prototipado rápido de scripts: para desarrolladores que necesitan generar scripts de automatización en local sin depender de APIs externas, el modelo de 9B puede ejecutarse en una GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdidas de entrenamiento y evaluación, así como una prueba de cordura de 10 problemas con resultado 10/10 en las tres configuraciones de Stage 2:

| Run | On-Policy (lmbda) | Learning Rate | Eval Loss | Train Loss | Sanity 10 problemas |
|---|---|---|---|---|---|
| run_1_offpolicy_kd | 0.0 | 5e-05 | 0.8030 | 0.7068 | 10/10 |
| run_2_hybrid_gold | 0.5 | 2e-05 | 0.8060 | 0.6673 | 10/10 |
| run_3_onpolicy_gold | 1.0 | 1e-05 | 0.8082 | 0.6649 | 10/10 |

No se dispone de resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo base de 9B parámetros, en FP16 requiere aproximadamente 18 GB de VRAM; en cuantización 8-bit, unos 9-10 GB; en 4-bit, unos 5-6 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base, no en datos publicados para este adaptador.
- GPU recomendadas: A100 (40/80 GB) o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16-24 GB) para 8-bit; RTX 3060/4060 (8-12 GB) para 4-bit.
- Cabe en GPU de consumo: sí, especialmente con cuantización 4-bit u 8-bit, aunque no se especifican cuantizaciones oficiales del adaptador.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con modelos Gemma 2, aunque el adaptador LoRA debe fusionarse o cargarse según el soporte de cada herramienta. No se confirma compatibilidad explícita en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eigentiki-v2 | 9B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face | Destilado desde Qwen2.5-Coder-14B |
| Qwen2.5-Coder-14B-Instruct | 14B | 128K (según documentación pública de Qwen) | Apache 2.0 | Hugging Face | Modelo profesor; mayor tamaño y coste |
| google/gemma-2-9b-it | 9B | 8K (según documentación pública de Gemma 2) | Gemma license (no Apache 2.0) | Hugging Face | Modelo base sin especialización en código/agente |
| focustiki/eigentiki (Stage 1) | 9B (base) + LoRA | No disponible | No disponible | Hugging Face | Etapa previa de SFT sobre el mismo base |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al heredar el modelo base Gemma 2, es probable que presente sesgos similares a los de este, no evaluados en la model card.
- Riesgo de alucinación: no se reporta ninguna evaluación de alucinación; al ser un modelo destilado para código y agentes, puede generar APIs o funciones inexistentes.
- Limitaciones de contexto o idioma: la longitud de contexto efectiva no está especificada; los idiomas soportados no se detallan, aunque el modelo base Gemma 2 es multilingüe.
- Restricciones de licencia: el adaptador se distribuye como Apache 2.0, pero el modelo base Gemma 2 tiene su propia licencia (Gemma Terms of Use), que puede imponer restricciones adicionales al uso comercial combinado. Es necesario revisar ambas licencias.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; no hay benchmarks estándar publicados; el pipeline de inferencia no está especificado; el adaptador requiere fusionarse con el modelo base o cargarse con soporte LoRA, lo que añade complejidad operativa.
- El entrenamiento se realizó con destilación desde un modelo cuantizado a 4-bit, lo que puede introducir pérdida de calidad en la transferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/focustiki/eigentiki-v2
- Repositorio GitHub de Stage 2: https://github.com/tolani007/distill-coding-agent
- Dataset de destilación: https://huggingface.co/datasets/focustiki/distill-coding-agent-mix
- Modelo Stage 1 (SFT): https://huggingface.co/focustiki/eigentiki
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
