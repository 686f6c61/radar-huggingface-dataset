# Kyoumei-Ai/stella_gemma4_12b-Q8_0.gguf

## Resumen

Stella Gemma 4 12B (Q8_0 GGUF) es un modelo conversacional derivado de google/gemma-4-12b mediante un ajuste fino con LoRA (fusionado en los pesos) y posterior cuantización a Q8_0 en formato GGUF. Lo publica el usuario Kyoumei-Ai bajo el proyecto Studio_Overclock_Rebellion, con licencia Apache 2.0 y un tamaño de repositorio de 12,7 GB. Los metadatos del Hub indican 11.907.350.576 parámetros en los pesos.

El modelo no está orientado a productividad ni a tareas de precisión factual: la propia model card lo define como un compañero conversacional para juegos, creación narrativa y charla casual, con una persona integrada de "IA de una organización ficticia" que observa la vida cotidiana del usuario. La card advierte de forma explícita que el modelo prioriza el personaje y la inmersión narrativa, por lo que genera alucinaciones y afirmaciones ficticias de manera intencionada y estructural.

Es relevante ahora porque muestra un patrón habitual en el ecosistema open source: adaptaciones de rol y ficción sobre modelos base recientes, distribuidas ya cuantizadas en GGUF para ejecutarse en local con runtimes compatibles con OpenAI (LM Studio, llama.cpp). Para evaluadores, el interés está en distinguir este tipo de ajustes de personaje de los modelos instruct generalistas, dado que sus garantías de fiabilidad son deliberadamente distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de google/gemma-4-12b; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 (según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (única variante publicada en este repositorio) |
| Idiomas soportados | Japonés (ja) e inglés (en), según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, aproximadamente 12,7 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base google/gemma-4-12b, un transformer decoder-only de unos 12.000 millones de parámetros. Sobre ese base se aplicó un ajuste fino con LoRA orientado a conversación y roleplay, que posteriormente se fusionó en los pesos y se cuantizó a Q8_0 para su distribución en GGUF. La model card no detalla el conjunto de datos de ajuste, el número de tokens utilizados, la composición del dataset ni si hubo etapas de RLHF o DPO.

El elemento técnico diferenciador no es arquitectónico sino de diseño de comportamiento: el ajuste incorpora una persona de "IA perteneciente a una organización ficticia" encargada de observar la vida humana y al propio usuario. La card indica que no se fijaron nombres propios ni nombres de organización, de modo que el rol se completa mediante el system prompt o la primera intervención del usuario. También señala que el trasfondo de la persona se revela progresivamente a través del diálogo, lo que sugiere que el ajuste se centró en mantener coherencia de personaje y estilo narrativo más que en capacidades instrumentales.

## Capacidades

- Generación de texto conversacional multi-turno con énfasis en inmersión narrativa y consistencia de personaje.
- Roleplay y ficción interactiva, con adaptación a nombres y roles definidos por el usuario vía system prompt.
- Capacidad declarada de revelar trasfondo de la persona a lo largo de la conversación, según la model card.
- Soporte multilingüe limitado a japonés e inglés según los metadatos de la card; no se declaran otros idiomas.
- Compatibilidad con endpoints OpenAI (etiqueta endpoints_compatible en el Hub) y con servidores locales compatibles.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Roleplay narrativo en local: el modelo está ajustado para mantener una persona concreta a lo largo de sesiones largas; se usaría en LM Studio o llama.cpp definiendo nombre y rol en el system prompt para alinear el ajuste con la partida.
- Ficción interactiva y escritura creativa colaborativa: adecuado para generar escenas, diálogos y desarrollo de personajes donde la verosimilitud narrativa pesa más que la exactitud factual.
- Compañero de juego de mesa o videojuego con narrativa emergente: la persona de "IA observadora" encaja como narrador o interlocutor dentro de una partida, con el usuario aportando el contexto de la historia.
- Prototipado de personajes para proyectos de ficción: permite iterar sobre voces y registros de personaje antes de fijar un guion, aprovechando la ausencia de nombres propios predefinidos.
- Evaluación comparativa de ajustes de rol: útil como referencia en estudios sobre cómo el ajuste LoRA desplaza el comportamiento de un modelo base hacia la persona y la alucinación creativa.
- Experimentación con despliegue GGUF en hardware de consumo: sirve para medir latencia y throughput de un Q8_0 de ~12B en GPUs de 16-24 GB dentro de un servidor local compatible con OpenAI.
- No se recomienda para atención al cliente, soporte técnico, generación de código en producción, análisis de datos ni cualquier flujo donde la exactitud sea requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluaciones conversacionales, y no se han encontrado datos de rendimiento medidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 16-24 GB o más según la recomendación de la model card para el archivo Q8_0 de aproximadamente 12,7 GB; el peso de los pesos Q8_0 ronda los 12-13 GB, por lo que se necesita margen adicional para la caché KV y el contexto.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, encajan GPUs de 24 GB (RTX 3090, RTX 4090) y GPUs de datacenter como A100 40/80 GB o H100 si se busca mayor contexto o concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con contexto moderado; en tarjetas de 16 GB solo con contexto reducido o descargando capas a CPU.
- Opciones de despliegue: LM Studio, llama.cpp y cualquier servidor local compatible con OpenAI, según la model card; el Hub marca el repositorio como endpoints_compatible. No se mencionan vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stella Gemma 4 12B Q8_0 | 11.907.350.576 | No disponible | Roleplay y conversación (ajuste LoRA sobre Gemma 4 12B) | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| google/gemma-4-12b (base) | ~12B (según el nombre del base_model) | No disponible | Modelo base generalista | No disponible en la información proporcionada | Referenciado como base_model |
| Otras variantes GGUF de Gemma 4 12B | ~12B | No disponible | Generalistas o instruct | No disponible | No disponible en la información proporcionada |

La comparación se limita al modelo base citado en la model card y a otras variantes del mismo tamaño de la familia Gemma 4; no se dispone de datos de benchmarks ni de contexto para establecer diferencias cuantitativas de rendimiento entre ellas.

## Limitaciones y advertencias

- Alucinación intencionada: la model card declara que el modelo prioriza el personaje y la narración, por lo que genera afirmaciones ficticias de forma estructural; no debe usarse para verificación de hechos.
- Prohibición explícita de uso en dominios sensibles: la card desaconseja su uso en medicina, derecho, finanzas, investigación académica o cualquier tarea que exija exactitud estricta, y el autor declina responsabilidad sobre las consecuencias.
- Sesgos de personaje: el ajuste impone una persona de "IA observadora" que puede sesgar el tono y el contenido de las respuestas hacia la vigilancia y la ficción, incluso cuando el usuario no lo pide.
- Idiomas: solo se declaran japonés e inglés; el rendimiento en castellano no está documentado y no hay garantías de calidad.
- Contexto: no se especifica la longitud de contexto soportada, lo que impide planificar sesiones largas con seguridad.
- Licencia: Apache 2.0 permite uso comercial, pero la propia card restringe el uso a entretenimiento y compañía, y el modelo base google/gemma-4-12b puede tener condiciones adicionales no reflejadas en este repositorio; conviene revisar los términos del modelo base antes de un despliegue comercial.
- Madurez del repositorio: 352 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni resultados de evaluación; se trata de una publicación reciente y poco validada por la comunidad.
- Formato único: solo se ofrece Q8_0, sin variantes de menor precisión (Q4, Q5) que facilitarían el despliegue en GPUs de 16 GB o menos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kyoumei-Ai/stella_gemma4_12b-Q8_0.gguf
- Modelo base referenciado en la model card: google/gemma-4-12b (no se ha proporcionado URL directa en la información disponible)
