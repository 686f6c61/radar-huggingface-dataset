# mradermacher/Noctorne-12B-GGUF

## Resumen

Noctorne-12B-GGUF es la versión cuantizada en formato GGUF del modelo Noctorne-12B, desarrollado originalmente por priyansupanda y publicada por mradermacher, un conocido creador de cuantizaciones para la comunidad de inferencia local. El modelo base es un transformer de aproximadamente 11.907 millones de parámetros (unos 12B), orientado específicamente a roleplay, narrativa, escritura creativa y conversación, con un enfoque declaradamente sin censura (uncensored) según las etiquetas de la model card.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 12B en hardware de consumo mediante cuantizaciones que van desde Q2_K (4,9 GB) hasta Q8_0 (12,8 GB), sin necesidad de GPUs de datacenter. Sin embargo, la información publicada es muy limitada: no se detallan la longitud de contexto, la composición del dataset de entrenamiento ni resultados de benchmarks, y el modelo solo declara soporte para inglés.

La ficha se basa exclusivamente en los metadatos de Hugging Face y en la model card del repositorio de cuantización. Cualquier dato no confirmado se indica explícitamente como "no disponible", y no se extrapolan cifras de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; etiqueta gemma4 en la model card) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estáticas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 83,4 GB (incluye todas las cuantizaciones) |
| Modelo base | priyansupanda/Noctorne-12B |
| Libreria | transformers |
| Cuantizador | mradermacher (quantize_version 2) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base. La model card del repositorio de cuantización no incluye descripción del transformer, número de capas, dimensiones ocultas ni mecanismos de atención. La etiqueta "gemma4" sugiere una posible relación con la familia Gemma, pero no se confirma en la documentación disponible, por lo que debe tratarse como una etiqueta orientativa y no como una especificación verificada.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF, DPO o fine-tuning supervisado, ni innovaciones técnicas como decodificación especulativa o atención lineal. El modelo se presenta como un ajuste orientado a roleplay y escritura creativa sobre una base de 12B, pero los detalles del proceso de ajuste no están publicados en la información disponible. El cuantizador indica que se han generado cuantizaciones estáticas (no ponderadas/imatrix) y que no planea publicar variantes imatrix salvo petición en la comunidad.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a diálogos de roleplay y narrativa.
- Escritura creativa: relatos, ficción, storytelling y continuación de textos narrativos.
- Conversación abierta con estilo declaradamente sin censura (uncensored), según las etiquetas del autor.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Roleplay conversacional: el modelo está ajustado específicamente para mantener personajes y diálogos multi-turno, lo que lo hace adecuado para aplicaciones de entretenimiento interactivo y chatbots de personajes. La ausencia de censura declarada permite narrativas adultas, aunque requiere moderación externa en producción.
- Escritura creativa asistida: generación de relatos, borradores de ficción y desarrollo de tramas, aprovechando el ajuste en storytelling. Adecuado para herramientas de escritura que necesiten continuaciones coherentes de texto narrativo en inglés.
- Generación de diálogos para guiones y videojuegos: producción de líneas de diálogo para NPCs o guiones, con la ventaja de ejecutarse localmente en GPUs de consumo gracias a las cuantizaciones Q4_K_M (7,5 GB).
- Prototipado de chatbots locales: despliegue en llama.cpp u Ollama para pruebas de concepto de asistentes conversacionales sin depender de APIs externas, con coste cero por token.
- Investigación sobre modelos sin censura: análisis de comportamientos de modelos uncensored en entornos controlados, comparando respuestas frente a modelos alineados.
- Fine-tuning posterior: el modelo base en safetensors y la licencia Apache 2.0 permiten reentrenar o ajustar el modelo para dominios específicos de narrativa o conversación, partiendo de las cuantizaciones para inferencia y del base para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~4,9 GB; Q3_K_M ~6,2 GB; Q4_K_S ~7,1 GB; Q4_K_M ~7,5 GB; Q5_K_M ~8,6 GB; Q6_K ~9,9 GB; Q8_0 ~12,8 GB. Añadir margen para el contexto KV cache (no cuantificado en estas cifras).
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M y Q5_K_M; RTX 4090 24 GB para Q8_0 con contexto amplio; A100/H100 solo si se requiere throughput alto o contexto muy largo.
- Cabe en GPU de consumo: sí, desde Q2_K en GPUs de 6-8 GB hasta Q8_0 en GPUs de 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que para esos motores habría que usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Noctorne-12B-GGUF | ~11,9B | No disponible | Apache 2.0 | GGUF | Roleplay/creativo, uncensored, solo inglés |
| Modelos de 12-13B de la familia Gemma (referencia por etiqueta) | ~12B | No disponible en esta ficha | Gemma license | Safetensors/GGUF | No se confirma relación directa |
| Alternativas de roleplay de 7-13B en GGUF | 7-13B | Variable | Variable | GGUF | No se dispone de comparación verificada |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; el rendimiento en castellano no está garantizado ni documentado.
- Modelo declarado uncensored: puede generar contenido inapropiado, ofensivo o inseguro; requiere moderación externa en cualquier despliegue público.
- Riesgo de alucinación inherente a modelos de 12B sin benchmarks publicados; no hay evidencia de rendimiento en tareas de razonamiento o matemáticas.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Sin datos de benchmarks: no es posible comparar su calidad frente a alternativas de forma objetiva.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir derechos de terceros si se usa para roleplay con personajes protegidos.
- Las cuantizaciones son estáticas (no imatrix); el autor advierte que no planea publicar variantes ponderadas salvo petición, lo que puede limitar la calidad en cuantizaciones bajas (Q2_K, Q3_K_M marcada como "lower quality").
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema mínimo, sin validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Noctorne-12B-GGUF
- Modelo base: https://huggingface.co/priyansupanda/Noctorne-12B
- Página de descargas del cuantizador: https://hf.tst.eu/model#Noctorne-12B-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
