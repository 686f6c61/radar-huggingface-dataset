# AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat

## Resumen

`AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat` es un modelo de lenguaje conversacional bilingüe urdu-inglés derivado de `Qwen/Qwen2.5-0.5B` mediante un pipeline de preentrenamiento continuado (CPT) seguido de ajuste supervisado (SFT). Lo desarrolla el usuario AhmedIbrahim491 como proyecto de asignatura universitaria, con el objetivo de construir un LLM compacto que cubra urdu e inglés dentro de un presupuesto de parámetros muy reducido.

El modelo parte de la arquitectura Qwen2.5 de 0,5 mil millones de parámetros y amplía su cobertura del urdu con un corpus propio depurado (Wikipedia, noticias, FineWeb-2 `urd_Arab`) mezclado con un buffer de repetición en inglés (FineWeb-Edu y Wikipedia) para mitigar el olvido catastrófico. Después se ajusta con plantilla ChatML sobre una mezcla de instrucciones bilingüe de unas 40 000 muestras.

Su relevancia es acotada pero clara: demuestra un flujo completo y reproducible de adaptación lingüística de un modelo pequeño a un idioma de bajos recursos, con estadísticas detalladas de limpieza de datos, fertilidad del tokenizador y perplejidad en conjuntos de validación. No obstante, se trata de un modelo experimental con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks de tareas publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), con RoPE y atención causal estándar; detalles internos no disponibles |
| Parametros totales | 0,5 mil millones (modelo base Qwen/Qwen2.5-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible explícitamente; heredada del base Qwen2.5-0.5B (32 768 tokens según el modelo original, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (no se publican pesos GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | urdu (ur), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B y se adapta en dos fases. La primera es un preentrenamiento continuado sobre un corpus de urdu depurado y deduplicado (corpus propio de la asignatura, FineWeb-2 `urd_Arab` y Wikipedia en urdu) mezclado con un buffer de repetición en inglés (FineWeb-Edu y Wikipedia) para limitar el olvido catastrófico. El flujo de limpieza se documenta con tasas de aceptación por fuente: por ejemplo, Wikipedia urdu pasa de 16 185 a 13 498 documentos (83,4 %) y FineWeb-2 urdu de 40 000 a 39 600 (99,0 %), con rechazos por documentos demasiado cortos, baja proporción de escritura árabe, duplicados de 5-gramas y marcado residual.

El stream final de entrenamiento en urdu suma 34,95 millones de tokens (42 355 documentos) y el de inglés 31,07 millones (33 861 documentos), con proporciones por fuente detalladas (FineWeb-2 urdu 38 %, Wikipedia urdu 23 %, Wikipedia propia 17 %, UFAL 15 %, noticias 7 %). Se ejecutaron cuatro variantes de CPT con distintas proporciones de urdu (0,5; 0,6321; 0,7 y 0,8), entre 13,6 y 25,0 millones de tokens y 381-390 pasos, con picos de VRAM de 11,89-12,35 GB y entre 4,1 y 7,0 horas de pared.

La segunda fase es un SFT con plantilla ChatML y pérdida solo sobre las respuestas del asistente, sobre 39 980 ejemplos de entrenamiento y 600 de validación. La mezcla cubre tareas de sentimiento, general, QA, traducción, resumen, ética, generación, razonamiento y clasificación, con 22 973 prompts en urdu, 14 789 en inglés, 2 183 mixtos y 35 en otros idiomas. Las fuentes incluyen `large-traversaal/urdu-instruct`, `CohereLabs/aya_dataset`, `yahma/alpaca-cleaned`, Dolly y XLSum en ambos idiomas, con filtros por cambio de código, desajuste de idioma y contaminación. No se documenta RLHF ni DPO.

Un dato técnico relevante es la fertilidad del tokenizador de Qwen2.5: 3,136 tokens por palabra en urdu frente a 1,357 en inglés, lo que reduce de forma notable el contexto efectivo disponible para el urdu.

## Capacidades

- Generación de texto conversacional bilingüe urdu-inglés con plantilla ChatML y mensaje de sistema.
- Instrucciones de un solo turno y conversaciones multi-turno básicas mediante `apply_chat_template`.
- Tareas de QA, resumen (XLSum), traducción, clasificación, análisis de sentimiento y generación incluidos en la mezcla de SFT.
- Razonamiento elemental y respuestas éticas, presentes en la mezcla de instrucciones (1 827 y 3 421 ejemplos respectivamente).
- Cambio de idioma guiado por el prompt: el mensaje de sistema recomienda responder en el idioma de la petición salvo que se solicite traducción.
- Compatible con `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente multi-paso documentadas.

## Casos de uso

- Asistente conversacional en urdu para atención al cliente de bajo coste: el modelo puede gestionar diálogos multi-turno con la plantilla ChatML y responder en el idioma del usuario, aunque su ventana efectiva en urdu queda reducida por la fertilidad del tokenizador (3,136 tokens por palabra).
- Traducción y paráfrasis urdu-inglés en herramientas internas: la mezcla de SFT incluye 3 795 ejemplos de traducción y el mensaje de sistema permite forzar el idioma de salida, lo que lo hace útil para prototipos de traducción asistida.
- Resumen de noticias y artículos en urdu: el modelo se ajustó con XLSum en ambos idiomas (1 500 y 923 ejemplos), por lo que puede resumir textos periodísticos cortos en entornos de demostración.
- Clasificación y análisis de sentimiento de reseñas en urdu: la mezcla contiene 1 603 ejemplos de sentimiento y 1 773 de clasificación, suficiente para tareas de etiquetado simple con prompts cerrados.
- Prototipado educativo e investigación sobre adaptación lingüística: el modelo documenta todo el pipeline (limpieza, CPT con buffer de repetición, SFT con pérdida solo en el asistente), lo que lo convierte en una referencia reproducible para estudiar olvido catastrófico en modelos de 0,5 B.
- Despliegue en entornos con recursos muy limitados: con 0,5 B de parámetros cabe en GPU de consumo y permite experimentar con inferencia local en `transformers` para pruebas de concepto bilingües.
- Generación de contenido breve y borradores en urdu: útil para borradores de texto general (19 863 ejemplos de tarea general en el SFT), siempre con revisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de perplejidad y bits por byte en conjuntos de validación internos. La tabla de perplejidad está truncada en la información proporcionada: solo se muestra la fila del modelo base y parcialmente.

| Modelo | ood_en_belebele PPL / BPB | ood_ur_belebele PPL / BPB | val_en_fineweb_edu PPL / BPB | val_en_wiki PPL / BPB | val_ur_a1_news PPL / BPB |
|---|---|---|---|---|---|
| base | 19,79 / 0,880 | 15,16 / 1,456 | 15,75 / 0,842 | 13,91 / 0,941 | 12,89 / (truncado) |

No hay datos comparativos del modelo ajustado frente al base en la información disponible, ni resultados en `val_ur_a1_wikipedia`, `val_ur_fineweb2` ni `val_ur_wiki` para el modelo final.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1-1,5 GB para los pesos de 0,5 B más overhead de activaciones y caché KV; en cuantización de 8 bits o 4 bits bajaría por debajo de 1 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM; el entrenamiento documentado usó picos de 11,89-12,35 GB, coherente con una GPU de 16 GB (por ejemplo RTX 4080/4090 o A10) en precisión completa con Adam.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para inferencia lenta.
- Opciones de despliegue: `transformers` (soporte oficial), endpoints de Hugging Face (`endpoints_compatible`). No se documentan pesos GGUF, por lo que llama.cpp y Ollama requerirían conversión propia; vLLM y TGI no están verificados en la información disponible.
- Latencia y throughput: no disponibles para inferencia. En entrenamiento se registraron 913-1 037 tokens/s con picos de 11,89-12,35 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat | 0,5 B | no disponible (heredado de Qwen2.5-0.5B) | ur, en | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B (base) | 0,5 B | 32 768 (según el modelo original) | multilingüe, con cobertura limitada de urdu | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 B | 32 768 (según el modelo original) | multilingüe | Apache 2.0 | Hugging Face, muy descargado |
| Modelos urdu dedicados de mayor tamaño (por ejemplo, variantes de 7 B ajustadas a urdu) | 7 B o más | variable | ur, en | variable | no disponible en la información proporcionada |

No se dispone de benchmarks de tareas para comparar el rendimiento real frente a estas alternativas. La ventaja diferencial del modelo es su especialización en urdu con un pipeline documentado; su desventaja es el tamaño reducido (0,5 B), que limita el rendimiento en razonamiento y conocimiento factual.

## Limitaciones y advertencias

- Con 0,5 B de parámetros, los errores factuales y las alucinaciones son frecuentes, especialmente en urdu, según advierte el propio autor.
- No está ajustado en seguridad (no safety-tuned): puede generar contenido inapropiado sin filtros adicionales.
- La fertilidad del tokenizador de Qwen2.5 en urdu (3,136 tokens por palabra frente a 1,357 en inglés) reduce el contexto efectivo disponible para textos en urdu.
- El modelo solo cubre urdu e inglés; no hay soporte documentado para otros idiomas.
- Es un proyecto de asignatura universitaria, sin benchmarks de tareas publicados ni validación externa; no se recomienda su uso en producción sin evaluación propia.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de uso y validación por la comunidad.
- La información de la model card está parcialmente truncada (tabla de perplejidad incompleta), lo que impide verificar la mejora del modelo ajustado frente al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset urdu-instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Alpaca cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
