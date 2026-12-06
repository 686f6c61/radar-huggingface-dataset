# Naphula/FrankenGemma-26B-A4B-v1

## Resumen

FrankenGemma-26B-A4B-v1 es un modelo de lenguaje de tipo merge (fusión) desarrollado por Naphula, construido a partir de once modelos derivados de google/gemma-4-26B-A4B-it. Su propósito es la generación creativa de ficción y el roleplay sin censura: narrativa, terror, romance, ciencia ficción, suspense, generación de tramas y subtramas, y continuación de escenas. No es un modelo de propósito general orientado a tareas de ingeniería o razonamiento formal, sino una especialización deliberada en escritura vívida y conversación de personajes.

Técnicamente se apoya en la arquitectura Gemma 4 de tipo mixture-of-experts con 26B parámetros totales y aproximadamente 4B activos por token (el sufijo A4B del nombre lo indica). La ficha de Hugging Face registra 25.999.063.326 parámetros reales en safetensors y un repositorio de 52 GB, lo que sugiere pesos en formato de alta precisión. La fusión se realizó con mergekit y mergekit-exp, combinando pesos de modelos base con estilos y sesgos distintos para agregar capacidades narrativas.

Su relevancia es acotada pero clara para un nicho concreto: la comunidad de escritura asistida y roleplay busca modelos que no rechacen contenido adulto o violento y que mantengan una prosa consistente en contextos largos. FrankenGemma se posiciona ahí, con licencia Apache 2.0 y pipeline image-text-to-text, aunque la información publicada sobre contexto, datos de entrenamiento y benchmarks es mínima.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (Gemma 4), según tags moe y moe_della |
| Parámetros totales | 25.999.063.326 |
| Parámetros activos | aproximadamente 4B (deducido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Librería | transformers |
| Tamaño del repositorio | 52,0 GB |
| Modelos base | 11 modelos, entre ellos google/gemma-4-26B-A4B-it y derivados de roleplay y ficción |
| Método de fusión | mergekit / mergekit-exp |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento desde cero. Parte de google/gemma-4-26B-A4B-it, un transformer con mezcla de expertos de 26B parámetros totales y unos 4B activos, y combina diez derivados adicionales: Gemory-26B-A4B-SOMPOA, Literotica-Writer-26B-A4B-SOMPOA, Erebus-RP-Engine-26B-A4B, Gemma-4-Irrlicht-Untied-26B-A4B, Vesper-26B-A4B-Nocturne, RPBizkit-Gemma4-v2-26B-A4B, Radiant-Dawn-26B-A4B, waifu-heretic-26b-a4b, Merousis-26B-A4B y Dark-Scarlett-v1.0-26B-A4B-Uncensored. La técnica declarada es mergekit y mergekit-exp, con tags que apuntan a una fusión de tipo MoE (moe_della), aunque la model card no detalla la receta exacta, los hiperparámetros ni la proporción de cada contribuyente.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card menciona Supervised Reward Preferencing (SRP) como recomendación de uso posterior para mejorar la calidad, pero no confirma que se haya aplicado durante la construcción. Tampoco se detallan innovaciones de decodificación o atención. La etiqueta arxiv:2406.11617 aparece en los metadatos y corresponde a un paper de referencia sobre fusión de modelos, no a un informe técnico propio de este modelo.

## Capacidades

- Generación de ficción y narrativa en inglés: relatos, novelas por capítulos, tramas y subtramas.
- Roleplay multi-turno con personajes, incluyendo estilos de romance, terror, suspense y ciencia ficción.
- Continuación de escenas y "scene continue" a partir de un contexto dado.
- Escritura vívida y prosa detallada (tags vivid writing, vivid prosing).
- Modo sin censura: no rechaza contenido violento, erótico explícito ni lenguaje soez (tags uncensored, swearing).
- Capacidad multimodal de entrada imagen-texto según el pipeline image-text-to-text declarado; no se detalla el alcance real de visión en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; no es el objetivo del modelo.
- Capacidades multilingües: limitadas al inglés según el campo language.

## Casos de uso

- Escritura de ficción por capítulos: el modelo mantiene personajes, tono y continuidad narrativa en sesiones largas, adecuado para autores que necesitan borradores rápidos de novela de género.
- Roleplay conversacional: con la plantilla de chat de Gemma 4 y un system prompt de personaje, sirve para sesiones de interpretación de rol multi-turno sin filtros de contenido.
- Generación de tramas y subtramas: útil en fases de preproducción de guiones o videojuegos narrativos, donde se piden sinopsis y arcos secundarios coherentes con un mundo dado.
- Continuación de escenas en pipelines editoriales: integrado en una herramienta de escritura, completa fragmentos inacabados respetando el estilo previo del texto.
- Contenido de terror y suspense: los tags horror, dark writing y suspense indican especialización en atmósferas oscuras y narrativa explícita, apropiada para editoriales de género.
- Prototipado de personajes para videojuegos o chatbots de rol: permite generar diálogos y trasfondos de personajes con voz consistente antes de invertir en ajuste fino.
- Escritura erótica y romance para plataformas de suscripción: el modelo no censura contenido adulto, lo que encaja con plataformas que exigen este tipo de material y operan con control de edad propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, los 26B parámetros ocupan aproximadamente 52 GB, por lo que se necesita al menos una GPU de 80 GB (A100, H100) o dos de 48 GB. En cuantización de 8 bits bajaría a unos 26-28 GB y en 4 bits a unos 14-16 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 80 GB o H100 80 GB para precisión completa; dos RTX 4090 de 24 GB en tensor parallel para FP16; una RTX 4090 o RTX 3090 para cuantizaciones de 4 bits.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en GPUs de 16-24 GB, siempre que se generen los GGUF o AWQ correspondientes, que no están en el repositorio.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving en FP16; llama.cpp, Ollama y LM Studio si se convierten los pesos a GGUF; endpoints compatibles según el tag endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrankenGemma-26B-A4B-v1 | 26B (4B activos) | no disponible | Ficción y roleplay sin censura | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B (4B activos) | no disponible | Propósito general, alineado | Gemma license | Hugging Face |
| Dark-Scarlett-v1.0-26B-A4B-Uncensored | 26B (4B activos) | no disponible | Roleplay sin censura | no disponible | Hugging Face |
| Erebus-RP-Engine-26B-A4B | 26B (4B activos) | no disponible | Roleplay | no disponible | Hugging Face |

La comparación con los derivados se basa en que son modelos base del propio merge, por lo que comparten arquitectura y tamaño; las diferencias están en el ajuste de estilo y en el grado de censura. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Contenido explícito: el modelo puede generar violencia gráfica y erótica explícita; requiere system prompts y filtros de salida adecuados en cualquier despliegue con usuarios finales.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Alucinación: al ser un modelo orientado a ficción, no es fiable para recuperación de hechos, citas o datos verificables.
- Sesgos: no se documentan evaluaciones de sesgo; los datasets de roleplay y ficción sin censura tienden a reproducir estereotipos de género y violencia.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-26B-A4B-it está sujeto a la Gemma license, cuyos términos pueden imponer restricciones adicionales que prevalecen sobre la Apache 2.0 declarada.
- Falta de datos técnicos: no hay información sobre contexto máximo, receta de fusión ni cuantizaciones oficiales, lo que complica la planificación de producción.
- Madurez: cero descargas y cero likes en el momento de la consulta, creado en diciembre de 2026; no hay evidencia de uso en producción ni validación comunitaria.
- Formato: solo safetensors; no hay GGUF ni AWQ publicados, por lo que el despliegue en hardware de consumo exige conversión manual.

## Enlaces

- Hugging Face: https://huggingface.co/Naphula/FrankenGemma-26B-A4B-v1
- Modelo base principal: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper de referencia sobre fusión de modelos: https://arxiv.org/abs/2406.11617
- Discusión sobre Supervised Reward Preferencing citada en la model card: https://huggingface.co/MuXodious/gpt-oss-20b-RichardErkhov-heresy/discussions/23
