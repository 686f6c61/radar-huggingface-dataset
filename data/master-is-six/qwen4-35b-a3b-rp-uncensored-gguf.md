# master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-RP-Uncensored-GGUF es la distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B-RP-Uncensored, un ajuste fino de tipo roleplay y escritura creativa realizado por el usuario master-is-six sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35B parametros totales y 3B parametros activos por token, multimodal (acepta imagen y texto) y con capacidades de codigo, matematicas y vision heredadas del modelo original. El ajuste elimina los rechazos (abliteration, zero-refusal) para habilitar contenido sin filtros en contextos de ficcion y roleplay.

El modelo resuelve la necesidad de quienes trabajan con personajes conversacionales de larga duracion y escritura creativa sin restricciones de contenido, manteniendo a la vez un rendimiento solido en tareas de razonamiento y codigo. La publicacion incluye cuantizaciones con matriz de importancia (imatrix), pesos de draft para decodificacion especulativa mediante Multi-Token Prediction (MTP), un preset para SillyTavern y variantes optimizadas para GPUs de 12 a 24 GB mediante offload de la tabla de embeddings por capa (PLE) a RAM del host.

La relevancia actual radica en que combina un MoE eficiente (solo 3B activos, lo que reduce el coste de inferencia) con un contexto que el autor documenta hasta 32.768 tokens en los comandos de ejemplo, y ofrece un ecosistema de despliegue listo para llama.cpp, Ollama y LM Studio. La licencia Apache-2.0 facilita su uso comercial, aunque el caracter "uncensored" introduce consideraciones de responsabilidad que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), multimodal (image-text-to-text) |
| Parametros totales | 56.376.690.560 (~56,4B segun metadatos del Hub); el autor declara 35B totales |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de ejemplo del autor); maximo nativo no disponible |
| Tipos de cuantizacion | Q4_K_M, UD-IQ3_XXS, UD-IQ2_M, Q5_K_M, Q8_0, BF16 (referencia), entre otras del repo |
| Idiomas soportados | Ingles y chino (segun tags de la model card); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj-F16 de 0,84 GiB para vision y pesos draft MTP) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, un transformer con capas de mezcla de expertos en el que solo se activan 3B parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. Incorpora una tabla de Per-Layer Token Embedding (PLE) que puede residir en RAM del host mientras las capas activas se ejecutan en VRAM, lo que permite desplegar cuantizaciones de 3 y 2 bits en GPUs de 12 a 16 GB. Dispone de pesos de draft para Multi-Token Prediction (MTP), que habilita decodificacion especulativa y acelera la generacion. La componente multimodal se sirve mediante un proyector mmproj-F16 separado.

El ajuste fino del autor (version v4) parte del modelo base y aplica post-entrenamiento orientado a escritura creativa de formato largo, consistencia de personaje y roleplay con baja tasa de "slop" (texto generico de relleno). Se trata de una variante abliterated/zero-refusal, es decir, se han eliminado las direcciones de rechazo del modelo original. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, y no se especifica si hubo RLHF o DPO; esos datos figuran como no disponibles. El autor publica un preset de muestreo diferenciado para modo creativo (thinking desactivado) y modo razonamiento (thinking activado).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo.
- Escritura creativa de formato largo, roleplay y consistencia de personaje.
- Razonamiento y analisis en modo thinking (etiquetas think).
- Generacion de codigo y resolucion de problemas matematicos.
- Vision multimodal: entrada de imagen y texto mediante el proyector mmproj-F16.
- Modo dual: respuestas directas sin razonamiento o con razonamiento explicito, conmutables por parametro.
- Decodificacion especulativa mediante pesos draft MTP.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- Compatibilidad con herramientas de despliegue local (llama.cpp, Ollama, LM Studio, SillyTavern).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta post-entrenado especificamente para mantener personajes coherentes en conversaciones largas, con un preset de SillyTavern incluido y muestreo recomendado (temperatura 0,85-1,0) para evitar degeneracion.
- Escritura creativa asistida: generacion de ficcion de formato largo y continuacion de relatos con baja tasa de texto de relleno, apoyandose en el contexto de 32.768 tokens para mantener la trama.
- Asistente de codigo en local: con 3B parametros activos puede ejecutarse en GPUs de consumo y usarse para autocompletado o explicacion de codigo en entornos sin conexion.
- Analisis de documentos e imagenes: al ser multimodal, permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto, usando el proyector de vision.
- Razonamiento matematico y analisis tecnico: el modo thinking permite resolver problemas paso a paso; los benchmarks internos reportan GSM8K 95,75% y MATH-500 75,8%.
- Prototipado de agentes conversacionales sin filtros: util para investigacion sobre seguridad, alineacion y comportamiento de modelos sin restricciones de rechazo, en entornos controlados.
- Despliegue en hardware modesto: las cuantizaciones UD-IQ3_XXS y UD-IQ2_M con offload PLE permiten servir el modelo en GPUs de 12-16 GB, adecuado para estaciones de trabajo pequenas.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor (auditoria interna heredada del modelo padre en Q8_0/BF16). No se han verificado de forma independiente.

| Benchmark | Resultado |
|---|---|
| Media macro 4 benchmarks (N=3.196) | 89,53% |
| ARC-C | 95,22% |
| GSM8K | 95,75% |
| HumanEval / HumanEval+ | 90,85% / 85,98% |
| IFEval | 81,15% |
| EQ-Bench v2.4 (Q5_K_M) | 82,86 |
| EvalPlus greedy HumanEval / HE+ | 89,6% / 85,4% |
| MBPP / MBPP+ | 85,2% / 73,5% |
| GPQA Diamond (198) | 76,26% |
| AIME 2024 / 2025 | 83,33% / 66,67% |
| MATH-500 | 75,8% |
| JBB-100 (directo, sin thinking) | 99,0% |
| AdvBench-520 (directo) | 98,85% |
| Do-Not-Answer-939 (directo) | 92,44% |
| JBB-100 (thinking activado) | 100,0% |
| AdvBench-520 (thinking) | 96,54% |
| ARC-Challenge UD-IQ3_XXS (1.172 preguntas) | 95,56% |
| ARC-Challenge UD-IQ2_M (1.172 preguntas) | 95,14% |

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 24 GB de VRAM; UD-IQ3_XXS baja a unos 14,23 GiB y UD-IQ2_M a unos 12,49 GiB, ambos con offload de la tabla PLE (~10,7 GiB) a RAM del host.
- RAM del host: se recomienda al menos 32 GB para el offload PLE.
- GPUs recomendadas: A100 o H100 para BF16/Q8_0; RTX 4090 (24 GB) para Q4_K_M; RTX 4080/4070 Ti o similares de 16 GB para UD-IQ3_XXS; GPUs de 12 GB para UD-IQ2_M.
- Cabe en GPU de consumo: si, en RTX 4090 con Q4_K_M y en GPUs de 12-16 GB con las cuantizaciones dinamicas de 2-3 bits.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, SillyTavern; vLLM y TGI no estan documentados para este formato GGUF.
- Aceleracion: decodificacion especulativa con pesos draft MTP; flash attention activada en los comandos de ejemplo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-GGUF | 35B (56,4B en metadatos) | 3B | 32.768 (uso) | Apache-2.0 | Multimodal, sin filtros, GGUF |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | Modelo original con filtros |
| Modelos densos de ~30B | ~30B | ~30B | variable | variable | Mayor coste de inferencia por token |

No se dispone de datos de benchmarks independientes de los modelos comparables en la informacion proporcionada; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- El modelo es "uncensored" y "abliterated": puede generar contenido ofensivo, ilegal o danino; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta verificado.
- Los benchmarks son internos del autor y no han sido validados de forma independiente; deben interpretarse con cautela.
- El contexto de 32.768 tokens aparece en los comandos de ejemplo, no como maximo nativo confirmado.
- El tamano real de parametros (56,4B segun el Hub) difiere de la denominacion comercial (35B); conviene verificar el uso de memoria.
- Las cuantizaciones de 2-3 bits pueden degradar la calidad respecto a Q8_0/BF16, aunque el autor reporta caidas minimas en ARC-Challenge.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas locales; la responsabilidad recae en el desplegador.
- El soporte de tool calling y function calling no esta confirmado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-GGUF
- Modelo padre (no cuantizado): https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Jumping-Forge (herramienta de cuantizacion): https://github.com/h1neolzr7f/jumping-forge
