# Me-Daniel/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la versión cuantizada en formato GGUF del modelo Nanbeige4.3-3B, publicada por el usuario Me-Daniel para su uso con llama.cpp. El modelo base, desarrollado por Nanbeige, emplea una arquitectura de transformer con bucles (looped transformer): sus 22 capas se ejecutan dos veces por cada token, de modo que un modelo de 3B parámetros realiza efectivamente el trabajo computacional de uno de 6B. Esta publicación ofrece dos ficheros cuantizados optimizados con imatrix y ajuste tipo GPTQ para acercarse al modelo original en BF16.

La relevancia de esta ficha radica en el trabajo de cuantización: el autor demuestra mediante métricas de divergencia KL que sus ficheros de 2,46 GB y 2,07 GB quedan más cerca del original que alternativas del mismo tamaño (IQ4_XS, IQ3_XXS, IQ3_M) en siete conjuntos de datos distintos, incluyendo texto, código, chino, prosa, conversaciones con tool calling y respuestas generadas por el propio modelo. Los ficheros no son más grandes que sus competidores en disco ni en memoria de GPU.

El modelo está pensado para generación de texto conversacional, tool calling y razonamiento con modo thinking, con licencia Apache 2.0 que permite uso comercial. Su tamaño compacto (2-2,5 GB) lo hace desplegable en hardware de consumo, incluyendo teléfonos según el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 22 capas ejecutadas dos veces por token |
| Parámetros totales | 4.169.800.704 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (2,46 GB) e IQ3_S (2,07 GB), con imatrix y ajuste GPTQ-style |
| Idiomas soportados | no disponible en la model card (los benchmarks incluyen inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer con bucles: sus 22 capas se ejecutan dos veces por cada token, lo que duplica el cómputo efectivo por token respecto a un transformer convencional de 22 capas. El autor de la cuantización lo describe como un modelo de 3B que hace el trabajo de uno de 6B. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación técnica de esta publicación reside en el proceso de cuantización. Para el fichero de 2,07 GB (IQ3_S), el autor aplica un reparto asimétrico de bits: reduce la precisión de la salida de atención en todas las capas (-52 MB) y aumenta la de las proyecciones gate y up del feed-forward en las capas 4 a 17 (+43 MB), lo que deja el fichero 8,6 MB más pequeño que el IQ3_XXS de referencia. Los códigos de 3 bits se ajustan al original con método GPTQ. Para el fichero de 2,46 GB (Q4_K_M) se emplea imatrix. El autor congeló los textos de test antes de construir los ficheros y seleccionó cada uno sobre texto de selección separado.

## Capacidades

- Generación de texto conversacional multi-turno, con modo thinking (etiquetas think) activable.
- Tool calling y function calling: evaluado con BFCL v3 simple (200 tool calls) y verificación de esquemas JSON (JSONSchemaBench, 60 esquemas).
- Seguimiento de instrucciones: evaluado con IFEval (300 prompts, estricto).
- Razonamiento matemático: evaluado con GSM8K (300 problemas).
- Generación de código: incluido como conjunto de evaluación de la cuantización.
- Capacidades multilingües: los benchmarks incluyen inglés y chino (Wikipedia en ambos idiomas), aunque la model card no declara una lista formal de idiomas.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional en dispositivos móviles: el fichero IQ3_S de 2,07 GB está pensado explícitamente para escenarios donde cada GB cuenta, como teléfonos, con llama.cpp como motor de inferencia.
- Tool calling en producción: el fichero Q4_K_M mantiene el rendimiento del original en BFCL simple (85,0% frente a 86,0%) y supera al original en verificación de esquemas JSON (83,3% frente a 80,0%), lo que lo hace adecuado para pipelines de agentes que invocan APIs.
- Generación de JSON estructurado: con un 83,3% en JSONSchemaBench, puede usarse para rellenar esquemas en integraciones de backend donde se requiere salida válida conforme a un esquema.
- Razonamiento matemático en entornos con recursos limitados: con un 92,7% en GSM8K (Q4_K_M), supera ligeramente al original en BF16 (91,7%), útil para tutores o asistentes educativos desplegados en hardware modesto.
- Despliegue en portátiles y equipos sin GPU dedicada: al ocupar 2-2,5 GB, cabe en memoria de sistema y puede ejecutarse con llama.cpp en CPU con cuantización de 3-4 bits.
- Prototipado rápido de agentes conversacionales: el formato GGUF y la compatibilidad con llama.cpp permiten iterar localmente sin infraestructura de GPU, con tool calling y modo thinking disponibles.
- Evaluación de cuantizaciones en investigación: los datos de divergencia KL publicados (siete conjuntos, intervalos de confianza al 95%) sirven como referencia para estudiar el impacto de la cuantización en modelos con arquitectura de bucles.

## Benchmarks y rendimiento

Evaluación con decodificación greedy y thinking desactivado (10-11 de diciembre). BFCL v3 simple: 200 tool calls con verificador simplificado; JSON schema: 60 esquemas de JSONSchemaBench; IFEval: 300 prompts en modo estricto; GSM8K: 300 problemas.

| Tarea | Original (BF16) | 2,46 GB (Q4_K_M) | 2,07 GB (IQ3_S) | IQ3_XXS (AtomicChat, 2,08 GB) | IQ3_M (prithivMLmods, 2,08 GB) |
|---|---|---|---|---|---|
| BFCL simple | 86,0% | 85,0% | 87,5% | 85,5% | 84,5% |
| JSON schema | 80,0% | 83,3% | 86,7% | 76,7% | 83,3% |
| IFEval | 55,7% | 56,0% | 47,7% | 50,0% | 48,7% |
| GSM8K | 91,7% | 92,7% | 90,0% | 90,3% | 89,3% |

Divergencia KL media respecto al modelo BF16 en texto retenido (16 ventanas de 2.048 tokens por conjunto; menor es mejor):

| Conjunto | 2,46 GB | IQ4_XS (maternion, 2,48 GB) |
|---|---|---|
| Wikipedia en inglés | 0,168 | 0,195 |
| Código | 0,211 | 0,250 |
| Wikipedia en chino | 0,287 | 0,319 |
| Prosa de libros | 0,120 | 0,166 |
| Chats con tool calls | 0,214 | 0,284 |
| Tool calls escritos por el modelo | 0,015 | 0,021 |
| Chat escrito por el modelo (thinking on) | 0,033 | 0,051 |
| Mismo token top que BF16 (documentos) | 81-91% | 79-90% |

| Conjunto | 2,07 GB | IQ3_XXS (AtomicChat, 2,08 GB) | IQ3_M (prithivMLmods, 2,08 GB) | IQ3_M (Xylolabs, 2,08 GB) |
|---|---|---|---|---|
| Wikipedia en inglés | 0,324 | 0,423 | 0,449 | 0,319 |
| Código | 0,385 | 0,477 | 0,575 | 0,494 |
| Wikipedia en chino | 0,496 | 0,710 | 0,875 | 0,683 |
| Prosa de libros | 0,186 | 0,323 | 0,346 | 0,247 |
| Chats con tool calls | 0,429 | 0,593 | 0,722 | 0,592 |
| Tool calls escritos por el modelo | 0,032 | 0,052 | 0,055 | 0,049 |
| Chat escrito por el modelo (thinking on) | 0,086 | 0,115 | 0,114 | 0,092 |
| Mismo token top que BF16 (documentos) | 74-88% | 68-85% | 67-85% | 71-86% |

El fichero de 2,46 GB queda un 12-36% más cerca del original que el IQ4_XS en los siete conjuntos, con todos los intervalos de confianza al 95% por debajo de "igual". El fichero de 2,07 GB queda un 20-43% más cerca que el IQ3_XXS en los siete conjuntos, y frente al IQ3_M de Xylolabs es mejor en código (0,77 veces), chino (0,73), prosa (0,75), chats con tool calls (0,74) y tool calls del modelo (0,68), mientras que en Wikipedia en inglés (0,95) y chat del modelo (0,95) los intervalos incluyen 1 y se consideran empatados.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5 GB para el fichero Q4_K_M y 2,1 GB para el IQ3_S, más el overhead del contexto y del runtime de llama.cpp.
- El fichero de 2,07 GB ocupa 67 MB menos de memoria de GPU que el IQ3_M de Xylolabs.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), así como en Apple Silicon con memoria unificada.
- GPU profesionales: A100, H100 y similares no son necesarias para este tamaño; funcionan pero están sobredimensionadas.
- Despliegue: llama.cpp (librería declarada), y por extensión Ollama y otros frontends compatibles con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación con las cuantizaciones alternativas del mismo modelo base y tamaño:

| Modelo | Tamaño | KL en tool calls del modelo | KL en chat del modelo | Licencia |
|---|---|---|---|---|
| Nanbeige4.3-3B-2.46G-Q4_K_M (este) | 2,46 GB | 0,015 | 0,033 | Apache 2.0 |
| IQ4_XS (maternion) | 2,48 GB | 0,021 | 0,051 | Apache 2.0 (modelo base) |
| Nanbeige4.3-3B-2.07G-IQ3_S (este) | 2,07 GB | 0,032 | 0,086 | Apache 2.0 |
| IQ3_XXS (AtomicChat) | 2,08 GB | 0,052 | 0,115 | Apache 2.0 (modelo base) |
| IQ3_M (prithivMLmods) | 2,08 GB | 0,055 | 0,114 | Apache 2.0 (modelo base) |
| IQ3_M (Xylolabs) | 2,08 GB | 0,049 | 0,092 | Apache 2.0 (modelo base) |

No se dispone de comparación con modelos de otros desarrolladores del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- El fichero IQ3_S de 2,07 GB deriva más que el Q4_K_M y sigue peor las instrucciones de formato: IFEval cae al 47,7% frente al 55,7% del original, por lo que el autor lo desaconseja cuando el seguimiento de formato es crítico.
- El fichero Q4_K_M iguala al original en IFEval (56,0% frente a 55,7%), pero el original ya parte de un 55,7%, lo que indica margen de mejora en seguimiento de instrucciones estricto.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos de 3B.
- Sesgos conocidos: no documentados en la model card.
- Idiomas: la model card no declara lista formal de idiomas; los benchmarks cubren inglés y chino, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto: no disponible; los tests usaron ventanas de 2.048 tokens, lo que no garantiza buen comportamiento en contextos más largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia del modelo base Nanbeige4.3-3B por si impone condiciones adicionales.
- Los benchmarks de tareas se ejecutaron con thinking desactivado y decodificación greedy; el rendimiento con thinking activo o muestreo no está cuantificado en tareas.
- El autor indica que el verificador de BFCL es una versión simplificada, por lo que los resultados no son directamente comparables con el leaderboard oficial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
