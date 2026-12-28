# iceysabler/Emotion-Controllable-TTS-1.7B

## Resumen

Emotion-Controllable-TTS-1.7B es un modelo de texto a voz (TTS) derivado por ajuste fino de Qwen/Qwen3-TTS-12Hz-1.7B-Base, publicado por el usuario iceysabler en Hugging Face. Su propósito declarado es la síntesis de voz controlable emocionalmente, es decir, generar audio hablado a partir de texto permitiendo modular la expresividad emocional de la locución. El repositorio se publicó el 28 de diciembre de 2026 y, en el momento de la consulta, registra 0 descargas y 0 likes.

Se distribuye en formato safetensors con un total de 1.928.677.440 parámetros (aproximadamente 1,7 B en la práctica) y un tamaño de repositorio de 4,5 GB. El etiquetado del Hub indica que la arquitectura subyacente corresponde a la familia qwen3_tts y que el modelo está orientado únicamente al idioma chino (zh), por lo que no hay evidencia de soporte multilingüe.

Su relevancia actual es limitada pero no nula: se trata de una de las primeras variantes de control emocional construidas sobre la base Qwen3-TTS-12Hz-1.7B, una arquitectura reciente de síntesis de voz. No obstante, la ausencia de model card descriptiva, de resultados de evaluación publicados y de una licencia explícita, junto con el acceso restringido (gated), condiciona cualquier evaluación en producción. Las siguientes secciones detallan exclusivamente lo que consta en la información disponible del Hub, marcando como "no disponible" todo dato no documentado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_tts (text-to-speech); detalles internos no disponibles |
| Parámetros totales | 1.928.677.440 (aprox. 1,7 B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Otros metadatos: ID `iceysabler/Emotion-Controllable-TTS-1.7B`, pipeline `text-to-speech`, modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` (relación de ajuste fino), tamaño de repositorio 4,5 GB, acceso restringido (gated), creado y actualizado el 28 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo se presenta en el Hub como un ajuste fino del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base, con el sufijo "12Hz" en el nombre del base. La etiqueta de arquitectura `qwen3_tts` apunta a la familia de modelos de síntesis de voz de Qwen3. No se dispone de información pública sobre la arquitectura interna (bloques, mecanismos de atención, códec de audio, tokenizador acústico ni tasa de frames real), ni sobre si el ajuste fino introdujo módulos adicionales para el control emocional.

Tampoco consta información sobre el corpus de entrenamiento o ajuste fino (número de horas de audio, idioma y composición del dataset, hablantes, condiciones de grabación), ni sobre si se emplearon técnicas de optimización como RLHF, DPO o ajuste por preferencias. El control emocional es la innovación principal declarada en las etiquetas del repositorio, pero no se documentan el mecanismo (por ejemplo, condicionamiento por etiquetas de emoción, embeddings de estilo o prompting) ni los parámetros de inferencia asociados. Cualquier afirmación sobre calidad de prosodia, naturalidad o fidelidad al timbre requeriría evaluación propia, ya que no hay documentación técnica ni resultados publicados.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto: es la capacidad principal declarada por el pipeline del Hub.
- Control emocional de la locución: aparece en el nombre del modelo y en la etiqueta `emotion-control`, pero no se especifica qué emociones cubre ni cómo se invocan.
- Idioma: chino (zh), según el campo de idiomas del Hub; no hay indicación de soporte de otros idiomas.
- Generación de texto, razonamiento, código, matemáticas o visión: no disponibles; el modelo es específicamente de audio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidad de clonación de voz o de hablante: no disponible (el modelo base se denomina "Base"; no se documenta si esta variante conserva control de hablante).
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Audiolibros y narración en chino: el modelo puede sintetizar texto en voz con matices emocionales, útil para producir narraciones con cambios de tono y énfasis según el contenido. Es adecuado si la calidad del ajuste emocional se valida previamente en una muestra propia.
- Asistentes de voz en aplicaciones de consumo: permite generar respuestas habladas con un tono más natural y expresivo que un TTS neutro, en aplicaciones dirigidas a usuarios chinos. Su tamaño de ~1,7 B permite despliegue en una sola GPU.
- Prototipado de experiencias interactivas y videojuegos: la variación emocional de la entonación se puede usar para voces de personajes no jugadores en diálogos guionizados en chino, reduciendo el coste de grabación.
- Generación de contenidos para redes y publicidad: creación de locuciones con diferentes emociones para pruebas A/B de anuncios en audio, siempre que se verifique la licencia para uso comercial (actualmente no disponible).
- Accesibilidad y lectura de pantalla expresiva: lectura de textos grandes con cambios de entonación para facilitar la comprensión de contenidos (noticias, documentos) en aplicaciones de accesibilidad en chino.
- Investigación en síntesis emocional: como punto de partida para experimentos comparativos sobre control de emoción en TTS, por su relación explícita con el base Qwen3-TTS-12Hz-1.7B.
- Sistemas de atención telefónica y IVR: generación de avisos y respuestas automatizadas en chino con tono adecuado al contexto; requiere medir latencia y throughput en el hardware objetivo, datos no publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de calidad de audio (MOS, similitud de hablante, CER de transcripción inversa) ni comparativas con otros TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño de los pesos (1,93 B de parámetros en safetensors, repositorio de 4,5 GB), en precisión fp32 los pesos ocuparían unos 7,7 GB, en fp16/bf16 unos 3,9 GB y en int8 unos 2 GB; a estas cifras hay que sumar el coste del códec y de los búferes de audio, no documentados.
- GPU recomendadas: no consta ninguna recomendación oficial. Por tamaño, el modelo es compatible con GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) en fp16 o cuantizado, y con GPUs de datacenter (A100, H100) para servicio agregado.
- ¿Cabe en GPU de consumo? Probablemente sí en fp16 y cuantizado, pero no hay benchmarks ni requisitos publicados que lo confirmen.
- Opciones de despliegue: no documentadas en el repositorio. Al ser un modelo específico de TTS con arquitectura qwen3_tts, llama.cpp u Ollama no son opciones confirmadas; cabría esperar soporte en frameworks de audio (por ejemplo, servidores TTS personalizados), pero no consta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| iceysabler/Emotion-Controllable-TTS-1.7B | 1,93 B | no disponible | sin benchmarks publicados | no disponible | acceso restringido (gated) |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | no documentado en la ficha | no disponible | no disponible | no disponible en la información disponible | modelo base citado en el Hub |
| Otras variantes de Qwen3-TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos numéricos de otros modelos TTS para construir una comparativa cuantitativa; el único comparable identificado es el modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base, del que este repositorio es un ajuste fino y cuyas métricas tampoco se han facilitado.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si se permite el uso comercial, la redistribución o la creación de derivados. No usar en producción sin aclarar este punto.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos; esto puede limitar la reproducibilidad y el uso automatizado en pipelines.
- Idiomas: solo chino (zh) según los metadatos; no hay evidencia de soporte de castellano ni de otros idiomas.
- Control emocional no documentado: no se especifican las emociones soportadas, su intensidad ni el formato de condicionamiento, lo que impide una integración fiable sin pruebas previas.
- Ausencia de model card técnica: no hay datos sobre datos de entrenamiento, sesgos, ni procedencia del audio, lo que dificulta evaluar riesgos de voz sintética (sesgos de hablante, género, región).
- Riesgo de alucinación acústica: en TTS, la no disponibilidad de evaluaciones de inteligibilidad (CER de transcripción inversa) implica que la tasa de errores de pronunciación y omisiones es desconocida.
- Sin benchmarks ni demo pública: no hay métricas objetivas de calidad ni mostra de audio para validar naturalidad y fidelidad.
- Repositorio recién creado y sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay señal de mantenimiento ni de revisión comunitaria.
- Uso responsable: un modelo de voz con control emocional puede emplearse para suplantación o desinformación; conviene aplicar marcas de agua, consentimiento del hablante y controles de uso si se despliega.

## Enlaces

- Hugging Face: https://huggingface.co/iceysabler/Emotion-Controllable-TTS-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base

No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
