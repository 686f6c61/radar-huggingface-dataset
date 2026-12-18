# checki333/Wicked-Artemis

## Resumen
Wicked-Artemis (también referido en la model card como Wicked-Artemis-Della) es un modelo de lenguaje de 31.273.088.876 parámetros obtenido mediante fusión (merge) con mergekit de dos modelos base: TheDrummer/Artemis-31B-v1.2 y ReadyArt/Wicked-Stuff-31B-Final. Lo publica el usuario checki333 en Hugging Face bajo licencia Apache 2.0 y está orientado a roleplay y conversación en inglés. La arquitectura declarada en los metadatos es gemma4, con pipeline image-text-to-text, lo que indica soporte multimodal de entrada (imagen y texto) heredado de la familia Gemma.

El objetivo declarado del merge es combinar la inteligencia emocional (EQ) y coherencia de Artemis con un estilo de prosa menos florido, manteniendo además la longitud de salida de Artemis frente a las respuestas más concisas de Wicked-Stuff. Las capas 0–29 provienen al 100 % de Artemis, lo que según el autor elimina la abliteración presente en el base de Wicked-Stuff (Scotoma-2). El modelo se publica en formato safetensors con un tamaño de repositorio de 62,6 GB, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer multimodal, segun metadatos del Hub) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es el resultado de una fusión de pesos con mergekit entre TheDrummer/Artemis-31B-v1.2 y ReadyArt/Wicked-Stuff-31B-Final, ambos de aproximadamente 31B parámetros. Según la model card, las capas 0–29 se toman íntegramente de Artemis, mientras que el resto de la mezcla incorpora componentes de Wicked-Stuff. El autor justifica esta decisión indicando que la abliteración de Wicked-Stuff (procedente de Scotoma-2) se elimina al conservar las capas bajas de Artemis, y argumenta que la abliteración en modelos Gemma es poco útil porque un personaje no jugador (NPC) en roleplay tampoco debería poder rechazar peticiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones técnicas propias más allá del procedimiento de merge. Los metadatos del Hub indican la arquitectura gemma4 y el pipeline image-text-to-text, por lo que se asume herencia de las capacidades multimodales de la familia base, aunque la model card no las detalla.

## Capacidades
- Generación de texto conversacional en inglés, orientada a roleplay y diálogo multi-turno.
- Estilo de prosa menos florido que Artemis puro, según el autor, conservando su coherencia y su inteligencia emocional.
- Longitud de salida similar a la de Artemis, evitando las respuestas excesivamente concisas de Wicked-Stuff.
- Entrada multimodal imagen-texto según el pipeline declarado (image-text-to-text) y la arquitectura gemma4, aunque no se documentan detalles de uso.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el campo language.
- Modo de razonamiento (etiquetas think), visión o audio: no documentado en la model card.

## Casos de uso
- Roleplay conversacional en inglés: el modelo está diseñado explícitamente para mantener personajes coherentes en conversaciones multi-turno, con un equilibrio entre coherencia emocional y prosa contenida, adecuado para plataformas de chat con personajes.
- Simulación de NPC en videojuegos o experiencias interactivas: el autor menciona el uso en RP con NPC; el modelo puede gestionar diálogos de personaje sin rechazos derivados de la abliteración eliminada, manteniendo respuestas de longitud media.
- Asistente de escritura creativa: para generar diálogos y escenas con tono natural, aprovechando la longitud de salida de Artemis sin el exceso de floritura.
- Evaluación de técnicas de merge de modelos: como caso de estudio reproducible de mergekit con selección selectiva de capas (0–29 de Artemis) para eliminar características no deseadas de un base.
- Investigación sobre abliteración y refusal: permite comparar el comportamiento de un modelo con abliteración eliminada por sustitución de capas frente a su base original.
- Despliegue experimental en pipelines de transformers: al publicarse en safetensors con library_name transformers y ser compatible con endpoints, puede integrarse en entornos de prueba de inferencia multimodal imagen-texto.
- Fine-tuning posterior para dominios conversacionales específicos en inglés: al estar bajo Apache 2.0, es apto como punto de partida para ajustes adicionales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 31,27B parámetros, en fp16 se requerirían aproximadamente 62,5 GB de VRAM solo para pesos, y en cuantización de 8 bits alrededor de 31 GB; en 4 bits, aproximadamente 16 GB (estimaciones basadas en el recuento de parámetros, no en datos publicados).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un modelo de 31B en precisión completa requiere GPUs de clase A100 80 GB o H100 80 GB, o múltiples GPUs.
- Cabe en GPU de consumo: no hay datos publicados; en cuantizaciones bajas (4 bits) podría caber en GPUs de 24 GB como la RTX 4090, pero no se confirma ni se ofrecen pesos cuantizados.
- Opciones de despliegue: transformers (library_name declarado) y endpoints compatibles según los tags del Hub; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| checki333/Wicked-Artemis | 31,27B | no disponible | no disponible | apache-2.0 | Hugging Face, safetensors |
| TheDrummer/Artemis-31B-v1.2 | ~31B (base del merge) | no disponible | no disponible | no disponible | Hugging Face |
| ReadyArt/Wicked-Stuff-31B-Final | ~31B (base del merge) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoría (modelos de roleplay de ~31B). La comparación se limita a los dos modelos base declarados.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al estar entrenado solo en inglés, el sesgo cultural y lingüístico queda restringido a ese idioma.
- Riesgo de alucinación: no evaluado; los modelos de roleplay tienden a priorizar coherencia narrativa sobre veracidad factual.
- Limitaciones de contexto o idioma: solo inglés según el campo language; la longitud de contexto no está publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los modelos base (Artemis-31B-v1.2 y Wicked-Stuff-31B-Final) tienen licencias no especificadas en esta ficha, por lo que conviene verificar sus términos antes de un uso comercial.
- La model card menciona explícitamente la eliminación de la abliteración de Wicked-Stuff; esto puede afectar al comportamiento de rechazo del modelo en contextos sensibles.
- No se ofrecen pesos cuantizados ni datos de rendimiento, lo que dificulta la planificación de despliegue en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- El repositorio ocupa 62,6 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.

## Enlaces
- Hugging Face: https://huggingface.co/checki333/Wicked-Artemis
- Modelo base 1: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Modelo base 2: https://huggingface.co/ReadyArt/Wicked-Stuff-31B-Final
- Imagen de portada citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/67baedc1fba514bef74273e0/QDmjHUNuwSB-yyEDCDsdP.jpeg
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
