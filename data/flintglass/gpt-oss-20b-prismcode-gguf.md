# flintglass/GPT-OSS-20B-PrismCode-GGUF

## Resumen

GPT-OSS-20B-PrismCode es un ajuste fino especializado en generacion de codigo Python desarrollado por flintglass sobre el modelo base `openai/gpt-oss-20b`. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 20.914.757.184 parametros totales (aproximadamente 21B) y 3.6B parametros activos por token, entrenado mediante RLVR (Reinforcement Learning with Verifiable Rewards) con verificacion de ejecucion on-policy sobre problemas de programacion en Python.

El modelo resuelve el problema de la generacion de codigo fiable en produccion, priorizando no solo la correccion sintactica y semantica sino tambien la eficiencia en el numero de tokens generados. Segun la model card, logra un 83.06% en EvalPlus Strict Macro (una mejora de +1.29 puntos sobre la base), 78.31% en MBPP+ (+3.18 puntos) y 87.80% en HumanEval+, reduciendo ademas el consumo de tokens en un 15%.

Esta publicacion concreta es la version cuantizada en formato GGUF del modelo original, distribuida en dos variantes (Q4_K_M y Q5_K_M) pensadas para inferencia local con llama.cpp y Ollama. Su relevancia actual radica en que permite desplegar un especialista de codigo de 21B en hardware de consumo (24 GB de RAM o Apple Silicon) manteniendo la licencia permisiva Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, derivada de openai/gpt-oss-20b |
| Parametros totales | 20.914.757.184 (~21B) |
| Parametros activos | 3.6B por token |
| Longitud de contexto | 16.384 tokens (valor usado en el quickstart de la model card) |
| Tipos de cuantizacion | Q4_K_M (~15 GB), Q5_K_M (~16 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del `openai/gpt-oss-20b`, con 21B parametros totales de los cuales solo 3.6B se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion elevada. Sobre esta base, flintglass aplico un proceso de RLVR (Reinforcement Learning with Verifiable Rewards) "pure on-policy" centrado en problemas de codigo Python con verificacion de ejecucion: las recompensas se calculan ejecutando el codigo generado contra casos de prueba, lo que penaliza soluciones incorrectas y favorece respuestas que pasan los tests.

La innovacion destacable es doble: por un lado, el entrenamiento con verificacion de ejecucion garantiza que las mejoras en benchmarks como EvalPlus y MBPP+ correspondan a codigo funcionalmente correcto; por otro, el modelo reduce un 15% el numero de tokens generados, lo que abarata la inferencia y acelera la respuesta en pipelines de generacion de codigo. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de SFT o DPO previas al RLVR.

## Capacidades

- Generacion de codigo Python con enfasis en correccion funcional verificada por ejecucion.
- Razonamiento y resolucion de problemas de programacion tipo benchmark (HumanEval, MBPP, EvalPlus).
- Generacion de codigo eficiente en tokens, con un 15% menos de tokens de salida segun la model card.
- Conversacion multi-turno (tag `conversational` en Hugging Face).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Despliegue local via llama.cpp y Ollama.
- Capacidades multilingues limitadas al ingles segun el campo `language` de la model card.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Asistencia de programacion en IDE: el modelo puede completar funciones y generar soluciones a problemas Python con alta tasa de acierto en tests, integrandose en extensiones que invocan llama.cpp o un endpoint compatible.
- Generacion de codigo en produccion: al reducir un 15% los tokens de salida, disminuye el coste por peticion en pipelines de generacion automatica de codigo y en revisiones de pull requests.
- Evaluacion y correccion de codigo: su entrenamiento con verificacion de ejecucion lo hace adecuado para tareas donde la correccion funcional es critica, como generacion de tests unitarios o parcheo de bugs.
- Despliegue local en estaciones de trabajo: con cuantizacion Q4_K_M (~15 GB) cabe en equipos con 24 GB de RAM o Apple Silicon, permitiendo asistencia de codigo sin enviar datos a la nube.
- Prototipado rapido de scripts Python: util para desarrolladores que necesitan generar utilidades, scripts de automatizacion o transformaciones de datos con contexto de 16K tokens.
- Educacion y aprendizaje: puede usarse como tutor de programacion en ingles que explica y genera soluciones Python paso a paso.
- Backend de agentes de codigo: al ser compatible con endpoints, puede servir como motor de generacion en frameworks de agentes que orquestan tareas de programacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Diferencia vs. base |
|---|---|---|
| EvalPlus Strict Macro | 83.06% | +1.29 pts |
| MBPP+ | 78.31% | +3.18 pts |
| HumanEval+ | 87.80% | no disponible |
| Tokens generados | -15% | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K ni otras evaluaciones generales.

## Requisitos de hardware

- VRAM/RAM estimada: ~15 GB para Q4_K_M, ~16 GB para Q5_K_M.
- GPU recomendadas: no especificadas en la model card; por tamano, una RTX 4090 (24 GB) o superior (A100, H100) puede alojar ambas cuantizaciones en VRAM.
- Consumer GPU: si, cabe en GPUs de 24 GB (RTX 3090, RTX 4090) y en equipos Apple Silicon con 24 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama; al ser GGUF, tambien es compatible con otros runners basados en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que Q4_K_M "runs fast on 24 GB RAM / Apple Silicon".
- Contexto de despliegue recomendado: `--ctx-size 16384 --jinja` segun el quickstart.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismCode (este) | 21B totales / 3.6B activos | 16.384 | Codigo Python (RLVR) | Apache-2.0 | GGUF |
| openai/gpt-oss-20b (base) | 21B totales / 3.6B activos | no disponible | Proposito general | Apache-2.0 | safetensors |
| flintglass/GPT-OSS-20B-PrismCode | 21B totales / 3.6B activos | no disponible | Codigo Python (RLVR) | Apache-2.0 | safetensors |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de la misma categoria para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Especializado en Python: el entrenamiento RLVR se centra en codigo Python, por lo que su rendimiento en otros lenguajes puede ser inferior al del modelo base.
- Idioma: la model card declara unicamente ingles (`en`), lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo sintacticamente plausible pero funcionalmente incorrecto fuera de los dominios cubiertos por el entrenamiento.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al derivar del modelo base, puede heredar los sesgos de este.
- Contexto limitado: la configuracion recomendada usa 16.384 tokens, insuficiente para repositorios grandes o conversaciones muy largas.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `openai/gpt-oss-20b` y citar la procedencia.
- Cuantizacion: las versiones GGUF Q4_K_M y Q5_K_M introducen perdida de precision respecto a los pesos safetensors originales; para maxima fidelidad en benchmarks, usar el modelo base.
- Repositorio con 0 likes y 669 descargas: comunidad pequena, sin validacion externa amplia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismCode-GGUF
- Modelo base (safetensors): https://huggingface.co/flintglass/GPT-OSS-20B-PrismCode
- Modelo original de OpenAI: https://huggingface.co/openai/gpt-oss-20b
