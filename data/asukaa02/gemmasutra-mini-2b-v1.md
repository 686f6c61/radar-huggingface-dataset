# Asukaa02/Gemmasutra-Mini-2B-v1

## Resumen

Gemmasutra Mini 2B v1 es un ajuste fino (fine-tuning) del modelo Gemma 2 de 2B parámetros, orientado a roleplay (RP) conversacional y publicado originalmente por TheDrummer con el respaldo del equipo BeaverAI. Esta ficha corresponde al espejo subido por el usuario Asukaa02 en Hugging Face, con identificador `Asukaa02/Gemmasutra-Mini-2B-v1`, que replica los pesos del modelo original en formato safetensors para su uso con la librería `transformers`.

El modelo parte de la arquitectura Gemma 2 (transformer denso con atención local/global alternada) y cuenta con 2.614.341.888 parámetros, lo que lo sitúa en la categoría de modelos pequeños capaces de ejecutarse en portátiles de gama media, móviles (mediante Layla) o incluso Raspberry Pi. Su propuesta es ofrecer una experiencia de roleplay satisfactoria con un modelo por debajo de los 3B, un segmento tradicionalmente dominado por modelos de 7B o superiores.

Es relevante porque demuestra que el ajuste fino especializado puede compensar la falta de escala en una tarea concreta, y porque el autor lo distribuye explícitamente sin censura ni alineación de seguridad ("uncensored and unaligned"), lo que condiciona por completo su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 2) |
| Parámetros totales | 2.614.341.888 (~2,6B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; los ejemplos mencionan uso con contexto de 4K |
| Tipos de cuantización | No disponible en este repositorio; existen GGUF, iMatrix GGUF y Q4_0_X_X para ARM en repositorios de terceros |
| Idiomas soportados | No disponible |
| Licencia | Other (no especificada en detalle) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2, un transformer denso con 2.614.341.888 parámetros en formato safetensors. La model card no detalla la configuración interna (número de capas, dimensiones de atención, tamaño de vocabulario) ni si se ha modificado respecto al Gemma 2 base. El repositorio ocupa 5,3 GB, coherente con pesos en precisión bfloat16 o float32.

No se dispone de información sobre el proceso de entrenamiento: el autor no indica el número de tokens utilizados, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste supervisado. Tampoco se documenta ninguna innovación técnica más allá del propio ajuste fino sobre la base. La única indicación operativa es la del uso de la plantilla de instrucciones de Gemma con una modificación para habilitar el rol `system` (por ejemplo, `<start_of_turn>system`), lo que sugiere que el ajuste se realizó con esa variante de plantilla.

## Capacidades

- Generación de texto conversacional orientada a roleplay, con personajes, escenarios y diálogo multi-turno.
- Soporte de conversaciones grupales con múltiples personajes (el autor incluye ejemplos de "Group Character").
- Manejo de contexto de 4K documentado en los ejemplos de la model card.
- Integración con Chat Completion (el autor indica que funciona bien en ese modo).
- Capacidad de sistema mediante la plantilla modificada con rol `system`.
- Ejecución en entornos de baja potencia: móviles con Layla (iOS/Android), Kobold 1.72, Raspberry Pi y portátiles de gama media.
- Modo sin censura ni alineación de seguridad, que permite temáticas NSFW.
- No se documentan capacidades de código, matemáticas, razonamiento, visión, audio ni tool calling; el autor advierte explícitamente "Don't use it for Math".

## Casos de uso

- Roleplay conversacional en local: el modelo está específicamente ajustado para personajes y narrativa interactiva, por lo que se usaría como motor de chat en aplicaciones tipo Kobold o Layla con escenarios definidos en el mensaje de sistema.
- Personajes de compañía en móvil: gracias a los cuantizados Q4_0_X_X para ARM y a Layla, puede ejecutarse en iOS y Android para asistentes conversacionales de personaje con 4K de contexto.
- Prototipado de experiencias de ficción interactiva: con 2,6B de parámetros y 5,3 GB en safetensors, se puede desplegar en una GPU de consumo para iterar rápidamente sobre guiones y personalidades antes de pasar a un modelo mayor.
- Conversaciones grupales con múltiples personajes: los ejemplos de la model card muestran el modelo gestionando turnos con varios personajes, útil para simulaciones narrativas y juegos de texto.
- Experimentación en Raspberry Pi o hardware embebido: el modelo más pequeño de la familia Gemma 2 ajustado para RP permite ejecutar un chatbot local sin GPU dedicada.
- Investigación sobre alineación y contenido NSFW: al ser explícitamente sin censura, sirve como caso de estudio de las diferencias de comportamiento entre modelos alineados y no alineados, aunque requiere controles en entornos de producción.
- Generación de diálogo en aplicaciones educativas de idiomas o narrativa creativa, siempre que se filtre el contenido generado, dado que el autor advierte del carácter no alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de roleplay; solo presenta capturas de conversaciones de ejemplo.

## Requisitos de hardware

- Memoria estimada para inferencia en bfloat16: aproximadamente 5,2 GB para los pesos, más memoria para el contexto de 4K, lo que exige del orden de 6-7 GB de VRAM.
- En cuantización de 4 bits (GGUF Q4): aproximadamente 1,5-2 GB, ejecutable en GPUs de consumo modestas y en CPU.
- GPU recomendadas: RTX 3060 12 GB, RTX 4090, A100 o H100 son sobradas; también funciona en GPUs de 6-8 GB con cuantización.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 y superiores en bfloat16; en tarjetas de 4-6 GB únicamente con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), Kobold 1.72 (verificado por el autor), Layla en móvil, llama.cpp/GGUF mediante los repositorios de terceros enlazados por el autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemmasutra Mini 2B v1 | ~2,6B | 4K documentado en ejemplos | Other | Hugging Face y GGUF de terceros |
| Gemma 2 2B (base) | ~2,6B | 8K | Gemma Terms of Use | Oficial de Google |
| Gemma 2 9B (base) | ~9,2B | 8K | Gemma Terms of Use | Oficial de Google |
| Modelos RP de 7B típicos (p. ej., family Gemmasutra 9B de TheDrummer) | ~9B | hasta 8K | Other | Hugging Face |

No hay datos de benchmarks que permitan comparar el rendimiento de Gemmasutra Mini 2B v1 con el Gemma 2 base ni con el Gemma 2 9B. La comparativa se limita a tamaño, contexto y licencia: este modelo es la opción más ligera de la familia Gemmasutra y la única ejecutable en móvil y dispositivos ARM.

## Limitaciones y advertencias

- El modelo está explícitamente sin censura ni alineación de seguridad ("uncensored and unaligned"), por lo que puede generar contenido NSFW, ofensivo o inapropiado sin filtros.
- Riesgo de alucinación alto en tareas factuales dado su tamaño de 2,6B y su ajuste exclusivo para roleplay.
- El autor advierte que no se use para matemáticas.
- No se dispone de información sobre los idiomas soportados; no hay evidencia de rendimiento en castellano.
- La licencia es "Other" sin texto detallado en la model card de este repositorio, lo que impide determinar las condiciones exactas de uso comercial; habría que revisar la licencia del repositorio original de TheDrummer.
- Al ser un espejo subido por un tercero (Asukaa02), no hay verificación de que los pesos coincidan exactamente con los del repositorio original.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una copia reciente sin validación de la comunidad.
- La longitud de contexto no está documentada formalmente; solo hay ejemplos con 4K.
- Para producción, sería imprescindible añadir filtros de contenido externos y no usar el modelo para tareas de precisión.

## Enlaces

- Repositorio actual: https://huggingface.co/Asukaa02/Gemmasutra-Mini-2B-v1
- Modelo original (TheDrummer): https://huggingface.co/TheDrummer/Gemmasutra-Mini-2B-v1
- GGUF: https://huggingface.co/TheDrummer/Gemmasutra-Mini-2B-v1-GGUF
- iMatrix GGUF (recomendado por el autor): https://huggingface.co/MarsupialAI/Gemmasutra-Mini-2B-v1_iMatrix_GGUF
- Versión móvil ARM (Q4_0_X_X): https://huggingface.co/SicariusSicariiStuff/TheDrummer_Gemmasutra-Mini-2B-v1_ARM
- Kobold 1.72: https://github.com/LostRuins/koboldcpp/releases/tag/v1.72
- Layla (iOS/Android): https://www.layla-network.ai/
- Discord del autor: https://discord.gg/Nbv9pQ88Xb
- Equipo BeaverAI: https://huggingface.co/BeaverAI
