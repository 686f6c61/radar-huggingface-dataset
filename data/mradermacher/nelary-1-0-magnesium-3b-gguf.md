# mradermacher/Nelary-1.0-Magnesium-3B-GGUF

## Resumen

Nelary-1.0-Magnesium-3B-GGUF es la versión cuantizada en formato GGUF del modelo AuroraSystem/Nelary-1.0-Magnesium-3B, un modelo vision-language bilingüe (inglés y ruso) de aproximadamente 3.429 millones de parámetros. La cuantización la ha realizado mradermacher, un conocido publicador de quants en Hugging Face, manteniendo la licencia Apache 2.0 del modelo original. El modelo está etiquetado como basado en la familia Mistral 3 / Ministral, lo que sitúa su arquitectura en la línea de los transformers de Mistral AI, con soporte multimodal mediante un proyector mmproj.

El modelo está orientado a tareas de escritura creativa, escritura científica, diálogo y ficción, con especial atención al bilingüismo inglés-ruso. Su tamaño compacto (3B) lo hace apto para despliegue en hardware de consumo, y la disponibilidad de múltiples niveles de cuantización (desde Q2_K hasta f16) permite ajustar el equilibrio entre calidad y requisitos de memoria.

La relevancia de esta ficha radica en que se trata de un modelo de nicho con escasa documentación pública: la model card del quantizador es puramente técnica (lista de ficheros y notas sobre cuantización) y no incluye datos de entrenamiento, benchmarks ni detalles de arquitectura más allá de las etiquetas. Por tanto, muchos campos de esta ficha se marcan como "no disponible" conforme a la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiquetado mistral3 / ministral), con proyector mmproj para visión |
| Parámetros totales | 3.429.006.336 (dato real de safetensors) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |
| Tamaño del repo | 32,5 GB (incluye todos los quants) |
| Tamaño de ficheros | desde 1,6 GB (Q2_K) hasta 7,0 GB (f16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas "mistral3" y "ministral", que sugieren una arquitectura transformer decoder-only de la familia Mistral, adaptada para entrada multimodal mediante un proyector (mmproj) que acompaña a los ficheros GGUF. El modelo base es AuroraSystem/Nelary-1.0-Magnesium-3B, del que no se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado.

No se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, mezcla de expertos, etc.) en la información proporcionada. El quantizador indica que se trata de cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que no hay quants ponderados/imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional y multi-turno (etiqueta "conversational").
- Escritura creativa: ficción, narrativa y diálogo (etiquetas "creative-writing", "fiction", "dialogue").
- Escritura científica (etiqueta "scientific-writing").
- Procesamiento vision-language: el modelo incluye proyector multimodal (mmproj), por lo que acepta entrada de imágenes junto a texto.
- Bilingüe inglés-ruso de forma nativa.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Escritura creativa y ficción en inglés o ruso: el modelo está etiquetado específicamente para narrativa y diálogo, por lo que puede emplearse para generar relatos, guiones o continuaciones coherentes de texto literario.
- Redacción científica bilingüe: útil para borradores de secciones, resúmenes o paráfrasis de textos técnicos en inglés y ruso, gracias a su etiqueta "scientific-writing".
- Asistente conversacional ligero: al ser un modelo de 3B, puede desplegarse en local para chatbots de atención básica con contexto multi-turno, siempre que la ventana de contexto (no documentada) sea suficiente.
- Descripción de imágenes en ruso o inglés: gracias al proyector mmproj, puede emplearse para tareas de image captioning o respuesta a preguntas sobre imágenes en entornos con recursos limitados.
- Traducción y adaptación de contenido entre inglés y ruso: su naturaleza bilingüe permite usarlo como base para tareas de traducción o localización de textos creativos y técnicos.
- Prototipado e investigación en entornos de bajo recurso: al caber en GPUs de consumo en cuantizaciones Q4, sirve para experimentar con modelos multimodales pequeños sin infraestructura dedicada.
- Generación de diálogos para videojuegos o narrativa interactiva: su enfoque en ficción y diálogo lo hace adecuado para poblar personajes no jugadores con respuestas variadas en inglés o ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~1,6 GB
  - Q3_K_M: ~1,9 GB
  - IQ4_XS: ~2,1 GB
  - Q4_K_M: ~2,2 GB
  - Q5_K_M: ~2,6 GB
  - Q6_K: ~2,9 GB
  - Q8_0: ~3,8 GB
  - f16: ~7,0 GB
  - Añadir ~0,6 GB (mmproj Q8_0) o ~0,9 GB (mmproj f16) si se usa la entrada multimodal.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor comodidad; A100/H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). El soporte multimodal requiere un runtime que acepte mmproj (llama.cpp con soporte de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Idiomas |
|---|---|---|---|---|---|
| Nelary-1.0-Magnesium-3B (este) | ~3,43B | no disponible | Apache 2.0 | Sí (mmproj) | en, ru |
| Ministral 3B (Mistral AI) | ~3B | no disponible en esta ficha | no disponible | No (texto) | multilingüe |
| Qwen2.5-VL-3B | ~3B | no disponible en esta ficha | no disponible | Sí | multilingüe |
| Llama 3.2 3B | ~3B | no disponible en esta ficha | Llama license | Sí (versión vision) | multilingüe |

Nota: los datos de los modelos comparativos no provienen de la información proporcionada y se incluyen solo como referencia de categoría; no se dispone de benchmarks comparativos para este modelo.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo bilingüe en y ru entrenado con datos no especificados, puede reflejar sesgos culturales y lingüísticos de esas fuentes.
- Riesgo de alucinación inherente a modelos de 3B: la capacidad de razonamiento y factualidad es limitada en comparación con modelos mayores.
- La longitud de contexto no está documentada, lo que impide garantizar conversaciones largas o documentos extensos.
- Solo soporta inglés y ruso de forma declarada; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base podría tener condiciones adicionales no reflejadas en esta ficha; conviene verificar la model card original de AuroraSystem.
- La model card del quantizador no incluye información sobre el proceso de entrenamiento ni evaluación, por lo que no se puede validar la calidad real del modelo.
- El repo incluye todos los quants (32,5 GB); descargar solo el fichero necesario para evitar consumo innecesario de disco.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nelary-1.0-Magnesium-3B-GGUF
- Modelo base: https://huggingface.co/AuroraSystem/Nelary-1.0-Magnesium-3B
- Página de overview del quantizador: https://hf.tst.eu/model#Nelary-1.0-Magnesium-3B-GGUF
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de perplejidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del quantizador: https://www.nethype.de/
