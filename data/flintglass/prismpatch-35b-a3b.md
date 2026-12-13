# flintglass/PrismPatch-35B-A3B

## Resumen

PrismPatch-35B-A3B es un modelo multimodal de tipo imagen-texto-a-texto publicado por el usuario flintglass en Hugging Face bajo licencia Apache 2.0. Según los metadatos del repositorio, se trata de una variante de pesos derivada de Qwen3.6-35B-A3B, el primer modelo abierto de la serie Qwen3.6 desarrollada por el equipo Qwen de Alibaba. El repositorio tiene un tamano de 37,8 GB y emplea la libreria transformers con pesos en formato safetensors, con el tag de arquitectura qwen3_5_moe.

El modelo resuelve tareas de generacion de texto y razonamiento multimodal con un enfoque marcado en coding agentico: flujos de trabajo de frontend, razonamiento a nivel de repositorio y preservacion del contexto de razonamiento entre mensajes historicos. Su arquitectura combina atencion lineal (Gated DeltaNet) con atencion completa (Gated Attention) en un esquema hibrido, junto con una capa de mezcla de expertos (MoE) de 256 expertos y 3B de parametros activos sobre 35B totales, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano.

La relevancia actual reside en su ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, y en sus resultados publicados en benchmarks de agentes de codigo como SWE-bench Verified (73,4) o SWE-bench Pro (49,5), que lo sitúan por delante de alternativas como Qwen3.5-35BA3B o Gemma4-31B en esas pruebas. El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; hibrido Gated DeltaNet + Gated Attention con MoE |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 262.144 tokens nativo, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con encoder de vision, entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La columna vertebral del lenguaje tiene 40 capas con una disposicion hibrida de 10 bloques compuestos por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention, cada una acompanada de su correspondiente capa MoE. La dimension oculta es de 2048 y el embedding de tokens alcanza 248.320 entradas con padding. Gated DeltaNet emplea 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 16 cabezas para Q y 2 para KV con dimension 256 y RoPE de 64 dimensiones.

La capa MoE contiene 256 expertos con dimension intermedia de 512, de los cuales se activan 8 enrutados mas 1 compartido por token. El modelo incorpora entrenamiento con multi-token prediction (MTP) en varios pasos, lo que habilita decodificacion especulativa nativa y reduce la latencia de generacion. La model card menciona una innovacion denominada "Thinking Preservation", que permite retener el contexto de razonamiento de mensajes historicos en conversaciones iterativas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto y produce texto, segun el pipeline image-text-to-text.
- Codigo y agentes de codigo: optimizado para flujos de frontend y razonamiento a nivel de repositorio, con resultados publicados en SWE-bench Verified, SWE-bench Multilingual y SWE-bench Pro.
- Razonamiento multi-paso y preservacion de contexto de razonamiento entre turnos mediante la opcion de Thinking Preservation.
- Capacidad de contexto largo: ventana nativa de 262.144 tokens y extension hasta 1.010.000.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: la presencia de SWE-bench Multilingual sugiere cobertura multilingue en codigo, aunque no se detallan los idiomas soportados.
- Decodificacion especulativa mediante multi-token prediction (MTP) entrenado en varios pasos.
- Compatibilidad de despliegue con Hugging Face Transformers, vLLM, SGLang y KTransformers.

## Casos de uso

- Agente de codigo en repositorios: el modelo puede resolver issues y generar parches sobre bases de codigo completas gracias a su ventana de 262.144 tokens y a su rendimiento de 73,4 en SWE-bench Verified, integrándose en pipelines de revision automatizada.
- Desarrollo de frontend asistido: la model card destaca mejoras especificas en flujos de trabajo de frontend, por lo que encaja en herramientas de generacion de componentes y maquetacion a partir de descripciones o capturas de pantalla.
- Desarrollo iterativo con contexto persistente: la funcion de Thinking Preservation permite mantener el hilo de razonamiento entre mensajes, adecuada para sesiones largas de depuracion o refactorizacion.
- Analisis de documentacion tecnica con imagenes: al ser un modelo image-text-to-text, puede procesar diagramas de arquitectura, capturas de errores o esquemas junto a texto para generar explicaciones o codigo asociado.
- Automatizacion de tareas de terminal y CI/CD: su evaluacion en Terminal-Bench 2.0 y su soporte en vLLM y SGLang lo hacen apto para agentes que ejecutan comandos y validan resultados en entornos de integracion continua.
- Atencion al cliente tecnica: con contexto largo y capacidad multimodal, puede gestionar conversaciones multi-turno con historial extenso e imagenes adjuntas de errores o productos.
- Procesamiento de repositorios multilingues: su resultado de 67,2 en SWE-bench Multilingual lo hace util para equipos con bases de codigo en varios lenguajes.

## Benchmarks y rendimiento

Resultados publicados en la model card para la categoria de coding agent:

| Benchmark | Qwen3.5-27B | Gemma4-31B | Qwen3.5-35BA3B | Gemma4-26BA4B | Qwen3.6-35BA3B |
|---|---|---|---|---|---|
| SWE-bench Verified | 75,0 | 52,0 | 70,0 | 17,4 | 73,4 |
| SWE-bench Multilingual | 69,3 | 51,7 | 60,3 | 17,3 | 67,2 |
| SWE-bench Pro | 51,2 | 35,7 | 44,6 | 13,8 | 49,5 |
| Terminal-Bench 2.0 | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks de lenguaje general (MMLU, GSM8K, HumanEval) ni de tareas multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 70 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 80 GB.
- En cuantizacion de 8 bits: alrededor de 35-40 GB de VRAM; en 4 bits: alrededor de 18-22 GB, aunque los tipos de cuantizacion oficiales no estan disponibles en la informacion.
- GPU recomendadas: A100 80 GB, H100 80 GB o multiples GPU para BF16; una RTX 4090 (24 GB) podria alojar el modelo solo en cuantizaciones de 4 bits agresivas.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers, segun la model card.
- Latencia y throughput: no disponibles. La activacion de solo 3B parametros y el entrenamiento con MTP deberian reducir el coste por token frente a un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismPatch-35B-A3B (Qwen3.6-35B-A3B) | 35B totales / 3B activos | 262.144 (ext. 1.010.000) | 73,4 | Apache 2.0 | Hugging Face |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | 70,0 | no disponible | Hugging Face |
| Qwen3.5-27B | 27B densos | no disponible | 75,0 | no disponible | Hugging Face |
| Gemma4-31B | 31B | no disponible | 52,0 | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio es una publicacion de un usuario individual (flintglass) que replica pesos de Qwen3.6-35B-A3B; no hay garantia de que los pesos coincidan exactamente con los originales ni de mantenimiento futuro.
- No se registran descargas ni likes, y el repositorio se creo y actualizo en un margen de minutos, lo que sugiere una publicacion reciente y sin validacion comunitaria.
- No se detallan los idiomas soportados; el rendimiento fuera del ingles y de los lenguajes cubiertos por SWE-bench Multilingual es incierto.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde puede producir APIs o funciones inexistentes.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0, la model card enlaza a la licencia del repositorio original de Qwen; conviene verificar los terminos aplicables antes de un uso comercial.
- El contexto extendido hasta 1.010.000 tokens puede degradar la calidad y disparar el consumo de memoria; no se aportan datos sobre el rendimiento en esa configuracion.
- La tabla de benchmarks esta truncada en la informacion proporcionada, por lo que faltan resultados de Terminal-Bench 2.0 y posiblemente de otras categorias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flintglass/PrismPatch-35B-A3B
- Repositorio del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/main/LICENSE
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
