# Holycit7/Ergo-mxfp8

## Resumen

Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo la organizacion Amazon-FMR en Hugging Face) y orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, Ergo esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional contenido gracias a su arquitectura dispersa. Su ventana de contexto alcanza el millon de tokens, lo que lo situa en la categoria de modelos de contexto extendido para repositorios y sesiones agenticas prolongadas.

La version Ergo-mxfp8 que nos ocupa es una cuantizacion en formato MXFP8 (bloques de coma flotante de 8 bits con escala compartida) del checkpoint original en BF16 (Amazon-FMR/Ergo-bf16). Esta pensada para reducir el espacio de almacenamiento e inferencia a aproximadamente la mitad respecto a BF16, manteniendo una calidad cercana al original, y es compatible con stacks de inferencia como SGLang y vLLM. El repositorio ocupa 1,17 TB y contiene 1.139.373.801.216 parametros segun los metadatos de safetensors.

El modelo es relevante por su enfoque declarado en benchmarks de ingenieria de software (74,2% en DeepSWE, 31,5% en FrontierSWE v2, 46,2% en Terminal-Bench 4.0) y por su disponibilidad tanto en Amazon Bedrock como en pesos abiertos bajo la licencia Amazon Ergo Open Weight License. No obstante, la model card disponible es parcial y muchos detalles tecnicos (composicion del dataset, proceso de RLHF, arquitectura interna) no se detallan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer; detalles internos no disponibles |
| Parametros totales | 1.139.373.801.216 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP8 (esta version), MXFP4, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo emplea una arquitectura de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. La model card no especifica el numero de expertos, la estrategia de enrutamiento ni la profundidad de la red, por lo que estos detalles se consideran no disponibles. La ventana de contexto de 1M tokens sugiere el uso de tecnicas de atencion eficiente o extendida, pero no se documentan explicitamente en la informacion proporcionada.

En cuanto a entrenamiento, la model card no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Se menciona que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon y que existe un informe de seguridad en preparacion, pero no se publican detalles del proceso de alineamiento. La model card tampoco describe innovaciones tecnicas como decodificacion especulativa o atencion lineal, aunque se indica que en Bedrock se alcanzan mas de 400 tokens de salida por segundo y que existe un modo Turbo con 2.200 tokens por segundo en preview limitada.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ingenieria de software: resolucion de tareas de codigo, depuracion y refactorizacion.
- Flujos de trabajo agenticos y de multiples pasos, con soporte para tareas de larga duracion gracias al contexto de 1M tokens.
- Capacidad de codificacion evaluada en benchmarks especificos (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, FMR-Bench AI SWE).
- Soporte de tool calling / function calling: la model card lo etiqueta como modelo para agentic workflows, aunque no se detalla el formato exacto de las herramientas.
- Capacidades multilingues limitadas al ingles segun el campo `language`.
- Modo de razonamiento extendido no confirmado explicitamente en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede gestionar sesiones de trabajo prolongadas sobre repositorios completos gracias a su contexto de 1M tokens, lo que permite cargar grandes bases de codigo y mantener el estado de la tarea a lo largo de multiples pasos.
- Resolucion de incidencias en produccion: con un 74,2% en DeepSWE y 46,2% en Terminal-Bench 4.0, es adecuado para diagnosticar fallos, aplicar parches y validar cambios en entornos de terminal simulados.
- Revision de codigo automatizada: su capacidad de generar y evaluar codigo (Code Quality con puntuacion de rubrica 32,1) lo hace util para pipelines de revision en CI/CD, detectando problemas de calidad y proponiendo correcciones.
- Migracion y refactorizacion de codebases grandes: la ventana de contexto permite analizar modulos interrelacionados y mantener coherencia en refactorizaciones que abarcan multiples archivos.
- Asistente de desarrollo en IDE: integrable mediante vLLM o SGLang para autocompletado y generacion de codigo en tiempo real, con latencias compatibles con uso interactivo si se despliega en hardware adecuado.
- Automatizacion de tareas de terminal y DevOps: el rendimiento en Terminal-Bench 4.0 sugiere su uso en agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Generacion de pruebas y documentacion tecnica: puede producir tests unitarios y documentacion a partir de especificaciones y codigo existente, aprovechando su capacidad de razonamiento sobre contextos extensos.

## Benchmarks y rendimiento

Los datos disponibles en la model card incluyen una tabla comparativa con modelos como Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra. Se reproducen a continuacion los valores de Ergo y, cuando estan disponibles, los de los comparadores mas relevantes:

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Nemotron 3 Ultra |
|---|---|---|---|---|---|
| DeepSWE | 74,2% | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5% | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2% | no disponible | no disponible | no disponible | no disponible |
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 0,0 |
| FMR-Bench Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 1,4 |

La model card menciona ademas resultados en DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0, pero la tabla publica solo incluye la comparativa completa para los benchmarks FMR-Bench (internos). No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP8 ocupa aproximadamente 1,17 TB en disco; en memoria, la inferencia requiere al menos esa cantidad distribuida entre GPUs, mas overhead de activaciones y KV cache. Para contexto de 1M tokens, el KV cache anade una demanda considerable adicional.
- GPU recomendadas: para servir el modelo completo se necesitan multiples aceleradores de clase datacenter (H100, H200, B200 o A100 de 80 GB) distribuidos en varios nodos. No es viable en una sola GPU consumer.
- GPU consumer: no cabe en ninguna GPU consumer (RTX 4090, 3090, etc.) ni en configuraciones multi-GPU de consumo.
- Opciones de despliegue: SGLang y vLLM segun la model card; para inferencia o fine-tuning con Hugging Face Transformers se recomienda el checkpoint BF16. No se menciona soporte de llama.cpp u Ollama.
- Latencia y throughput: en Amazon Bedrock se superan los 400 tokens de salida por segundo; el modo Turbo alcanza 2.200 tokens por segundo en preview limitada. No se proporcionan cifras de throughput para despliegues propios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo (MXFP8) | 1,1 B totales / 55 B activos | 1M | Amazon Ergo Open Weight License | Pesos abiertos en HF + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible |

La model card incluye comparaciones de rendimiento con Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra, pero no se detallan sus especificaciones tecnicas (parametros, contexto, licencia) en la informacion proporcionada. Por tanto, la comparativa completa no esta disponible.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: la Amazon Ergo Open Weight License es una licencia "other" con condiciones especificas; es imprescindible revisar el archivo LICENSE.md antes de cualquier uso comercial.
- Alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad en la model card.
- Contexto: aunque la ventana es de 1M tokens, el rendimiento efectivo en contextos muy largos no esta cuantificado en la informacion disponible.
- Despliegue: el tamano del modelo (1,17 TB en MXFP8) exige infraestructura multi-GPU de datacenter; no es apto para entornos con recursos limitados.
- Seguridad: el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon, pero el informe de seguridad esta en preparacion y no se ha publicado.
- Datos de entrenamiento: no se detalla la composicion del dataset ni posibles sesgos derivados de ella.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Holycit7/Ergo-mxfp8
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Version MXFP8 original: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Version MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-mxfp8/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
