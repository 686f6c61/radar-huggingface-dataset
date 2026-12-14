# flintglass/GPT-OSS-20B-PrismShell-GGUF

## Resumen

GPT-OSS-20B-PrismShell-GGUF es la distribucion en formato GGUF del modelo ajustado GPT-OSS-20B-PrismShell, desarrollado por Flintglass Labs sobre la base abierta `openai/gpt-oss-20b`. El ajuste esta orientado a la generacion de pipelines de linea de comandos en Bash, AWK, sed y utilidades CLI, con enfasis en comandos validos y concisos. La version GGUF permite ejecutar el modelo en local mediante `llama.cpp`, Ollama y agentes de terminal.

El modelo base cuenta con 20.914.757.184 parametros (aproximadamente 20,9 mil millones) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio GGUF ocupa 55,0 GB e incluye tres cuantizaciones: Q4_K_M (14,72 GB), Q5_K_M (15,73 GB) y Q8_0 (20,73 GB). El entrenamiento se realizo sobre el corpus `flintglass/PrismShell-Hard-Corpus`, un conjunto de tareas de shell consideradas dificiles.

La relevancia de esta ficha radica en que el autor reporta mejoras sustanciales frente al modelo base sin ajustar en tareas de generacion de comandos, con una tasa de comandos validos del 98,80% y una reduccion del 70,3% en el numero medio de tokens generados. La informacion disponible sobre arquitectura interna, contexto y datos de entrenamiento es limitada; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `openai/gpt-oss-20b`) |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (14,72 GB), Q5_K_M (15,73 GB), Q8_0 (20,73 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

La arquitectura interna del modelo no se detalla en la informacion proporcionada, mas alla de que deriva de `openai/gpt-oss-20b` y de que el ajuste se realizo mediante LoRA, segun se desprende de la nota de evaluacion ("merged BF16 / LoRA model"). No se especifican numero de capas, dimensiones de atencion, mecanismo de atencion ni si se trata de un transformer denso o de una arquitectura MoE.

El entrenamiento se llevo a cabo sobre el dataset `flintglass/PrismShell-Hard-Corpus`, orientado a tareas de shell consideradas dificiles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. El modelo base de referencia es `flintglass/GPT-OSS-20B-PrismShell`, del que esta ficha es la cuantizacion GGUF.

## Capacidades

- Generacion de comandos y pipelines de Bash, AWK, sed y utilidades CLI.
- Generacion de texto general en ingles.
- Conversacion multi-turno (tag `conversational`).
- Integracion con agentes de terminal y flujos de trabajo de linea de comandos.
- Salida concisa: el modelo reduce el numero medio de tokens frente al base sin ajustar (76,6 frente a 257,7).
- Compatibilidad con endpoints (`endpoints_compatible`) y con `llama.cpp`, Ollama y `llama-cli`.
- No se reportan capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de pipelines de shell en produccion: el modelo puede producir comandos Bash/AWK/sed validos con una tasa de validez reportada del 98,80%, adecuado para integrarse en scripts de automatizacion y tareas de administracion de sistemas.
- Agentes de terminal locales: al ejecutarse en GGUF con `llama.cpp` u Ollama, puede actuar como motor de un agente CLI que traduzca instrucciones en lenguaje natural a comandos ejecutables en la maquina del usuario sin depender de la nube.
- Asistencia en refactorizacion de scripts: el modelo puede reescribir o simplificar pipelines existentes, aprovechando su entrenamiento en tareas de shell dificiles.
- Automatizacion de tareas de CI/CD: generacion de comandos de build, empaquetado o despliegue en pipelines, con salida concisa que reduce el coste de tokens por invocacion.
- Herramientas de documentacion tecnica: generacion de ejemplos de comandos y explicaciones para manuales internos o documentacion de operaciones.
- Educacion y formacion en administracion de sistemas: el modelo puede proponer soluciones paso a paso a problemas de shell, con comandos validos y breves.
- Prototipado rapido de utilidades CLI: generacion de esqueletos de scripts y one-liners para validacion temprana de ideas.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre `PrismShell-Hard` (n = 500 tareas, 1.500 ejecuciones en sandbox, evaluacion en BF16). Los resultados corresponden al modelo fusionado BF16/LoRA; las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test).

| Modelo | All-3 Exec Pass@1 | Sample Exact | Valid Cmd Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| GPT-OSS-20B-PrismShell (BF16) | 52,60% (+26,60 pts) | 59,60% | 98,80% | 76,6 (-70,3%) |
| openai/gpt-oss-20b (base sin ajustar) | 26,00% | 32,40% | 76,40% | 257,7 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q4_K_M ~14,72 GB de pesos; Q5_K_M ~15,73 GB; Q8_0 ~20,73 GB. A estos valores hay que sumar el overhead de contexto KV cache, no cuantificado en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, Q4_K_M y Q5_K_M requieren GPUs con al menos 16-24 GB de VRAM; Q8_0 requiere al menos 24 GB.
- Cabe en consumer GPU: Q4_K_M y Q5_K_M son compatibles con GPUs de 24 GB (por ejemplo, RTX 3090/4090) en teoria; no se confirma en la informacion disponible.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (PrismShell-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismShell-GGUF | ~20,9 mil millones | no disponible | 52,60% All-3 Exec Pass@1 (BF16) | Apache-2.0 | GGUF en Hugging Face |
| openai/gpt-oss-20b (base sin ajustar) | ~20,9 mil millones | no disponible | 26,00% All-3 Exec Pass@1 | no disponible en la informacion | modelo base de referencia |
| Alternativas de shell/CLI | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es frente al modelo base `openai/gpt-oss-20b` sin ajustar, sobre el que el ajuste PrismShell mejora 26,60 puntos en All-3 Exec Pass@1, 27,20 puntos en Sample Exact y 22,40 puntos en tasa de comandos validos, reduciendo el numero medio de tokens en un 70,3%.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado explicitamente; el modelo puede generar comandos plausibles pero incorrectos, por lo que se recomienda ejecucion en sandbox antes de produccion.
- Limitaciones de contexto o idioma: el modelo esta entrenado y etiquetado solo en ingles (`en`); el soporte multilingue no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveat importante: los benchmarks reportados corresponden al modelo fusionado BF16/LoRA, no a las cuantizaciones GGUF, que solo se sometieron a smoke test con `llama-cli`. El rendimiento real de las versiones cuantizadas puede diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni validacion independiente.
- La arquitectura interna, la longitud de contexto y los datos de entrenamiento no se detallan, lo que limita la evaluacion rigurosa del modelo.

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/flintglass/GPT-OSS-20B-PrismShell-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/GPT-OSS-20B-PrismShell
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo base original: `openai/gpt-oss-20b` (referenciado en la model card; sin URL directa en la informacion proporcionada)
