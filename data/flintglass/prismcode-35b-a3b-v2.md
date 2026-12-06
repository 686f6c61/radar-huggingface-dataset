# flintglass/PrismCode-35B-A3B-v2

## Resumen

PrismCode-35B-A3B-v2 es un modelo multimodal de tipo image-text-to-text publicado en Hugging Face por el usuario flintglass bajo licencia Apache 2.0. Segun los metadatos del repositorio y la model card incluida, se trata de una adaptacion o reempaquetado de los pesos de Qwen3.6-35B-A3B, el primer modelo de pesos abiertos de la serie Qwen3.6 desarrollada por el equipo Qwen (Alibaba). El modelo combina un codificador de vision con un modelo de lenguaje causal de arquitectura Mixture of Experts (MoE) con 35 000 millones de parametros totales y 3000 millones activados por token.

La relevancia del modelo radica en su enfoque hacia el "agentic coding": razonamiento a nivel de repositorio, flujos de trabajo frontend y una ventana de contexto nativa de 262 144 tokens extensible hasta aproximadamente 1 010 000 tokens. Incorpora ademas una innovacion denominada "thinking preservation", que permite retener el contexto de razonamiento de mensajes historicos para reducir la sobrecarga en desarrollo iterativo.

El repositorio ocupa 35,6 GB en formato safetensors y es compatible con transformers, vLLM, SGLang y KTransformers. No obstante, la model card esta practicamente copiada de la de Qwen3.6-35B-A3B sin adaptaciones especificas de PrismCode, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de vision; MoE hibrido con Gated DeltaNet y Gated Attention |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 010 000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con mezcla de expertos (MoE) y un diseno hibrido de atencion. Consta de 40 capas organizadas en un patron de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Gated Attention, todas ellas acompanadas de capas MoE. La dimension oculta es de 2048 y el embedding de tokens alcanza 248 320 entradas (con padding). El modulo MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto de 512.

La Gated DeltaNet utiliza 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Gated Attention emplea 16 cabezas para Q y 2 para KV, con dimension de cabeza 256 y dimension de Rotary Position Embedding de 64. El modelo fue entrenado con Multi-Token Prediction (MTP) en multiples pasos. Segun la model card, el entrenamiento comprende fases de pre-entrenamiento y post-entrenamiento, aunque no se especifican el numero de tokens, la composicion del dataset ni los detalles de RLHF/DPO. La innovacion destacada es la "thinking preservation", que permite conservar el contexto de razonamiento de mensajes historicos.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Codificacion agentica: razonamiento a nivel de repositorio y flujos de trabajo frontend.
- Razonamiento multi-paso con preservacion opcional del contexto de pensamiento historico.
- Capacidades multilingues en el ambito del codigo (evaluado en SWE-bench Multilingual).
- Compatibilidad con tool calling y function calling (implicito en el enfoque agentico, aunque no se detalla explicitamente en la informacion disponible).
- Soporte de etiquetas think para modos de razonamiento (mencionado como "thinking preservation").
- Compatibilidad de despliegue con transformers, vLLM, SGLang y KTransformers.

## Casos de uso

- Agente de codificacion autonomo en repositorios: el modelo puede resolver issues y generar parches a nivel de repositorio gracias a su contexto de 262 144 tokens y a su entrenamiento orientado a SWE-bench, lo que lo hace adecuado para pipelines de integracion continua.
- Desarrollo frontend asistido: su enfasis en flujos de trabajo frontend permite generar y refactorizar componentes de interfaz con coherencia entre multiples archivos.
- Revision de codigo multi-archivo: con contexto largo puede analizar un repositorio completo y detectar inconsistencias entre modulos sin truncar informacion.
- Asistente de desarrollo iterativo: la opcion de thinking preservation reduce la sobrecarga de recalcular el razonamiento en conversaciones largas de depuracion.
- Analisis de documentacion tecnica con imagenes: al ser image-text-to-text, puede interpretar diagramas de arquitectura, capturas de pantalla de errores o mockups junto con texto.
- Automatizacion de tareas de terminal: su evaluacion en Terminal-Bench 2.0 sugiere utilidad en agentes que operan entornos de linea de comandos.
- Traduccion y mantenimiento de codigo multilingue: su rendimiento en SWE-bench Multilingual lo hace apto para bases de codigo con varios lenguajes.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan Qwen3.6-35BA3B con Qwen3.5-27B, Gemma4-31B, Qwen3.5-35BA3B y Gemma4-26BA4B. La tabla disponible esta parcialmente truncada, por lo que solo se recogen las filas completas.

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | 49,5 |
| Terminal-Bench 2.0 | no disponible (truncado) | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks de lenguaje general (MMLU, GSM8K, HumanEval) ni datos especificos de PrismCode-35B-A3B-v2, solo los heredados de Qwen3.6-35B-A3B.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 70 GB para los 35B parametros, lo que exige multiples GPU o una GPU de 80 GB.
- Al ser MoE con solo 3B parametros activos, el throughput por token es comparativamente bajo en computo, aunque la memoria requerida sigue dependiendo del total de parametros.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU para BF16. Para cuantizaciones de 8 bits o 4 bits (si estan disponibles) podria caber en una RTX 4090 de 24 GB o en una RTX 6000 Ada, aunque no se confirman formatos de cuantizacion en la informacion disponible.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCode-35B-A3B-v2 | 35B (3B activos) | 262 144 (ext. 1 010 000) | no disponible (hereda 73,4 de Qwen3.6-35BA3B) | Apache 2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (3B activos) | 262 144 (ext. 1 010 000) | 73,4 | Apache 2.0 | Hugging Face |
| Qwen3.5-35B-A3B | 35B (3B activos) | no disponible | 70,0 | Apache 2.0 | Hugging Face |
| Qwen3.5-27B | 27B | no disponible | 75,0 | Apache 2.0 | Hugging Face |
| Gemma4-31B | 31B | no disponible | 52,0 | no disponible | no disponible |

## Limitaciones y advertencias

- La model card del repositorio PrismCode-35B-A3B-v2 es una copia de la de Qwen3.6-35B-A3B sin adaptaciones; no se documentan los cambios especificos introducidos por flintglass.
- El repositorio no registra descargas ni likes, lo que impide validar su uso en comunidad.
- No se especifican los idiomas soportados ni la composicion del dataset de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Aunque la licencia es Apache 2.0, la licencia enlazada apunta al fichero LICENSE de Qwen3.6-35B-A3B; conviene verificar los terminos exactos antes de uso comercial.
- El contexto extendido hasta 1 010 000 tokens puede degradar la calidad y aumentar el coste computacional; no se aportan datos de rendimiento en esa franja.
- No se confirman formatos de cuantizacion (GGUF, AWQ, GPTQ) ni soporte en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismCode-35B-A3B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
