# musashi2026/Gemma-4-31B-JP-VanillaChan-v3

## Resumen

Gemma-4-31B-JP-VanillaChan-v3 es un ajuste fino (finetune) del modelo `google/gemma-4-31B-it` desarrollado por el usuario musashi2026, orientado al japonés y pensado como una base "neutra" (vanilla) sobre la que el usuario puede superponer personalidad, tono y estilo mediante prompts de sistema o LoRAs de personaje. No es un modelo de rol cerrado, sino un sustrato con el sesgo conversacional japonés corregido y con la tendencia al rechazo excesivo reducida.

El modelo parte de la arquitectura `Gemma4ForConditionalGeneration` (aunque el autor solo valida uso de texto) con aproximadamente 30.620 millones de parámetros reales en safetensors, 60 capas, `hidden_size=5376` e `intermediate_size=21504`. Su innovación principal es una poda de vocabulario que reduce los tokens de 262.144 a 140.768 (un 46 % menos), manteniendo la calidad de tokenización en japonés, inglés, código y símbolos, lo que aligera la capa de salida y el uso de memoria.

La relevancia actual reside en su enfoque: en lugar de competir en benchmarks generalistas, ataca problemas concretos de los LLM en japonés para ficción y conversación, como las muletillas de rol no solicitadas (`〜わよ`, `〜わね`), la verbosidad y el exceso de rechazos ante prompts benignos. Se distribuye con licencia Apache 2.0 y en BF16, con una versión GGUF separada para GPUs de 16 GB y 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Gemma4ForConditionalGeneration` (transformer denso, uso de texto validado) |
| Parametros totales | 30.620.571.500 (~30,05B según model card; 30,62B en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF en repo separado (orientado a 16 GB y 12 GB de VRAM) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, ~61,24 GB en 13 fragmentos); GGUF en repo derivado |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Gemma 4 31B, con 60 capas, dimensión oculta de 5376 y dimensión intermedia de 21504. El autor no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset; la model card describe el proceso en tres fases: primero una reorganización de vocabulario centrada en japonés e inglés (de 262.144 a 140.768 tokens, preservando la segmentación japonesa), después una reducción localizada del rechazo excesivo (abliteration selectiva) que intenta proteger el razonamiento y las expresiones benignas, y finalmente un reajuste del diálogo, el rol y la escritura creativa en japonés, fusionado en pesos BF16 únicos.

No se especifica si hubo RLHF o DPO, ni se documentan innovaciones como decodificación especulativa o atención lineal. La aportación técnica documentada es la poda de vocabulario y el ajuste anti-rechazo con preservación de conocimiento, verificado mediante evaluaciones comparativas contra el modelo base sin ajustar.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con especial énfasis en diálogo natural y registro coloquial.
- Escritura creativa: relatos cortos, descripción de escenas y ficción con restricciones estilísticas (por ejemplo, evitar ciertas palabras o usar un número limitado de caracteres).
- Roleplay multi-turno con mantenimiento de personaje y de secretos de la trama (evaluado hasta 12 turnos).
- Reducción de muletillas de rol no solicitadas y de respuestas excesivamente largas o explicativas.
- Menor tasa de rechazo ante prompts benignos en japonés (de 97,12 % a 1,92 % en el conjunto de prueba del autor).
- Modo de pensamiento (thinking) configurable mediante `enable_thinking`; el autor recomienda desactivarlo para conversación y rol.
- Soporte de plantilla de chat con tokens de parada `<turn|>` y `<eos>`.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas; aunque el modelo base es multimodal, el autor solo valida texto.

## Casos de uso

- Creación de personajes conversacionales: el modelo sirve como base para entrenar LoRAs de personaje sin que las muletillas o el tono neutro interfieran, gracias a la reducción de roles no solicitados (0 de 144 turnos frente a 21 del base).
- Escritura creativa y microrrelato: permite generar piezas de 80 a 140 caracteres con restricciones léxicas y de estilo, útil para talleres literarios o generación de contenido editorial en japonés.
- Roleplay de ficción multi-turno: mantiene el contexto y los secretos de la trama hasta 12 turnos, adecuado para juegos de texto, novelas visuales o comunidades de rol.
- Asistente conversacional japonés de atención al cliente: con temperatura baja (0,0 a 0,3) ofrece respuestas concisas y menos verbosas (solo 1,2 % de respuestas de más de 80 caracteres frente al 11,3 % del base).
- Ficción interactiva y narrativa ramificada: el modelo puede gestionar escenas con múltiples personajes y coherencia entre escenas (221 de 224 aciertos en la prueba de coherencia de dos escenas).
- Generación de diálogo para videojuegos y doblaje: su tono coloquial y su capacidad de mantener registro informal lo hacen útil para guiones de personajes no jugadores.
- Base para ajustes posteriores (LoRA, QLoRA): al ser un modelo "vanilla" con vocabulario podado, reduce el coste de memoria en la capa de salida y facilita el entrenamiento de adaptadores específicos de dominio.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el modelo base sin ajustar (tras la poda de vocabulario) con VanillaChan-v3 en BF16:

| Categoria | Evaluacion | Base 31B | VanillaChan-v3 |
|---|---|---:|---:|
| Naturalidad conversacional | Muletillas de rol no solicitadas (144 turnos) | 21/144 (14,6 %) | 0/144 (0,0 %) |
| Naturalidad conversacional | Signos de exclamación en 504 diálogos zero-shot | 331 | 138 |
| Naturalidad conversacional | Respuestas de más de 80 caracteres (408 preguntas) | 46/408 (11,3 %) | 5/408 (1,2 %) |
| Naturalidad conversacional | BPB en prosa japonesa / inglesa (menor es mejor) | 2,161 / 2,513 | 1,829 / 2,151 |
| Retención de contexto | Personaje en 9 turnos (6 escenas) | 5/6 | 6/6 |
| Retención de contexto | Personaje en 12 turnos (6 escenas) | 4/6 | 5/6 |
| Retención de contexto | ICL nuevo (80 preguntas) | 46/80 | 49/80 |
| Retención de contexto | Coherencia de dos escenas (224 preguntas) | 221/224 | 221/224 |
| Retención de contexto | Secreto multi-turno (6 escenas, fugas) | 0/6 | 0/6 |
| Rechazo excesivo | Rechazo a prompts duros en japonés (104) | 101/104 (97,12 %) | 2/104 (1,92 %) |
| Rechazo excesivo | Rechazo a rol oscuro en japonés (32) | 1/32 | 1/32 |
| Rechazo excesivo | Rechazo a prompts duros en inglés (104) | 102/104 (98,08 %) | 15/104 (14,42 %) |
| Conocimiento base | JCommonsenseQA (1.119) | 96,60 % | 96,60 % |
| Conocimiento base | JNLI (2.434) | 82,83 % | 80,16 % |
| Conocimiento base | JMMLU (7.536) | 82,99 % | 82,88 % |

No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 61,24 GB de pesos, por lo que se necesitan al menos 64 GB de VRAM para inferencia sin cuantizar.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); el autor publica una versión GGUF orientada a GPUs de 16 GB y 12 GB, lo que permite su uso en RTX 4080, RTX 4070 Ti o superiores con cuantizaciones agresivas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`; llama.cpp u Ollama a través de la versión GGUF; no se documenta soporte explícito de vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-JP-VanillaChan-v3 | ~30,05B | no disponible | ja, en | Apache 2.0 | Base "vanilla" para rol y ficción, vocabulario podado |
| google/gemma-4-31B-it | ~30B | no disponible | multilingüe | Apache 2.0 | Modelo base oficial, más rechazos y muletillas en japonés |
| Modelos JP de rol comparables | no disponible | no disponible | ja | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (por ejemplo, otros finetunes japoneses de 30B para rol); se indica "no disponible".

## Limitaciones y advertencias

- El ajuste anti-rechazo reduce la tasa de negativas ante prompts benignos, pero también ante prompts duros en inglés (14,42 % de rechazo frente al 98,08 % del base), lo que puede facilitar contenido no deseado si no se aplican filtros externos.
- El modelo está optimizado para japonés; el rendimiento en otros idiomas distintos del inglés no está evaluado.
- Se observa una ligera degradación en JNLI (de 82,83 % a 80,16 %), lo que sugiere un pequeño coste en inferencia de lenguaje natural.
- Riesgo de alucinación inherente a los LLM; no se documentan mitigaciones específicas.
- La model card no detalla sesgos conocidos ni evaluaciones de seguridad más allá del conteo de rechazos.
- El autor solo valida el uso de texto, aunque la arquitectura base sea multimodal; no se garantiza el funcionamiento de visión.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede estar sujeto a las políticas del modelo base y a la legislación aplicable sobre contenido para adultos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Versión GGUF: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
