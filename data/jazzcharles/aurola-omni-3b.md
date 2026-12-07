# Jazzcharles/AuroLA-Omni-3B

## Resumen

AuroLA-Omni-3B es un modelo de embeddings omnicanal (texto, imagen, audio y vídeo) desarrollado por Jazzcharles a partir de Qwen2.5-Omni-3B y del propio AuroLA-3B del mismo autor. No es un modelo generativo al uso: se distribuye como checkpoint compatible con SentenceTransformers bajo la tarea `feature-extraction`, de modo que su salida es un vector normalizado L2 que representa la consulta o el documento multimodal en un espacio compartido. Esto lo convierte en una pieza para sistemas de recuperación multimodal (retrieval) más que en un asistente conversacional.

El modelo reutiliza el *thinker* de Qwen2.5-Omni-3B, un transformer multimodal con encoder de visión, encoder de audio y torre de lenguaje, y lo reorienta hacia la producción de embeddings mediante ajuste fino. Con 4.702.358.528 parámetros reales en safetensors (algo más de los 3B nominales del nombre, por los módulos de visión y audio añadidos), el repositorio ocupa 9,4 GB en BF16. La model card reporta resultados en el benchmark MMEB-V3 con una media de 46,7, con buen rendimiento relativo en imagen (65,1 hit@1) y VisDoc (69,2 ndcg@5) y más flojo en texto puro (32,4 hit@1).

Su relevancia actual radica en la escasez de modelos de embeddings que cubran simultáneamente las cuatro modalidades con una única torre y una API estándar de SentenceTransformers. Para equipos que construyen búsqueda semántica sobre archivos heterogéneos (vídeo, audio, capturas de documentos), ofrece una alternativa unificada frente a pipelines con varios modelos especializados. La licencia no está declarada en la información disponible, lo que supone un bloqueo práctico para uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen2.5-Omni-3B (variante thinker: encoder de visión, encoder de audio y torre de lenguaje) |
| Parametros totales | 4.702.358.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), layout compatible con SentenceTransformers |
| Dimension de embedding | no disponible |
| Modalidades de entrada | texto, imagen, audio y vídeo |
| Tarea | feature-extraction / retrieval multimodal |
| Version minima de transformers | >= 5.6.0 |
| Tamano del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Omni-3B en su componente *thinker*, un transformer que integra percepción visual y auditiva con una torre de lenguaje. Sobre esa base, el autor aplica un ajuste fino para convertir las representaciones internas en embeddings de recuperación: según la model card, el modelo se construye a partir de Qwen2.5-Omni-3B y de AuroLA-3B, con una plantilla de chat específica (`sentence_transformers`) y la extracción del último *hidden state* no enmascarado, seguido de normalización L2. Este detalle es relevante en producción porque obliga a replicar exactamente el pooling y la plantilla si se usa Transformers en crudo en lugar de la clase `SentenceTransformer`.

El entrenamiento se enmarca en la línea de trabajo del paper citado, "Re-purposing Multimodal Large Language Models for Audio-Text Retrieval" (arXiv:2602.18010), que propone reciclar MLLMs como modelos de embeddings en lugar de entrenar torres duales desde cero. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El procesamiento de vídeo se controla mediante parámetros explícitos (`max_pixels`, `do_sample_frames`, `fps`), lo que sugiere un muestreo de fotogramas configurable en lugar de un encoder de vídeo nativo con agregación temporal aprendida.

## Capacidades

- Generación de embeddings conjuntos para texto, imagen, audio y vídeo en un mismo espacio vectorial, aptos para similitud coseno.
- Recuperación multimodal cruzada: consulta textual contra documentos visuales, sonoros o audiovisuales, y viceversa.
- Procesamiento de documentos visuales (VisDoc): capturas de páginas, formularios e infografías, evaluado con ndcg_linear@5.
- Procesamiento de audio: extracción de representaciones de clips de voz y sonido para búsqueda por descripción textual.
- Procesamiento de vídeo con muestreo de fotogramas configurable (`fps`, `max_pixels`, `do_sample_frames`).
- Soporte de *agentic retrieval*: la model card reporta una métrica específica de grupo "Agentic" en MMEB-V3 (36,5 hit@1), orientada a selección de herramientas y recuperación en bucles de agente.
- API dual: clase `SentenceTransformer` con `encode_query`/`encode_document`, o Transformers en crudo con `Qwen2_5OmniThinkerForConditionalGeneration`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que facilita el despliegue como servicio de embeddings.
- No se documentan capacidades de generación de texto libre, tool calling generativo ni modo de razonamiento extendido; el uso previsto es exclusivamente de representación.

## Casos de uso

- Búsqueda semántica sobre archivos corporativos heterogéneos: indexar PDFs escaneados, presentaciones, clips de audio de reuniones y vídeos de formación en un único índice vectorial, y consultar todo con una frase en lenguaje natural. La cobertura de las cuatro modalidades evita mantener cuatro modelos y cuatro índices separados.
- Moderación y clasificación de contenido audiovisual: generar embeddings de clips subidos por usuarios y compararlos contra un conjunto de referencia de contenido prohibido, usando similitud coseno como señal de triaje previo a revisión humana.
- Recuperación aumentada para asistentes con acceso a vídeo: en un sistema RAG sobre grabaciones de clases o webinars, el modelo permite localizar el fragmento exacto a partir de una pregunta textual, con `fps` bajo para controlar coste.
- Detección de duplicados y near-duplicates multimedia: comparar embeddings de imágenes y audio en un catálogo (por ejemplo, un archivo de música o un banco de imágenes) para deduplicar antes de la ingesta.
- Enrutamiento de herramientas en agentes: usar la métrica de recuperación agentic para seleccionar, dada una petición del usuario, la herramienta o documento correcto entre un conjunto descrito en texto, integrándolo en un planificador multi-paso.
- Búsqueda en archivos de audio histórico: transcripción no disponible o costosa; el modelo permite indexar directamente el audio y recuperar por descripción ("una persona cocinando en una cocina"), útil en fondos documentales y hemerotecas.
- Filtrado previo en pipelines de anotación: pre-seleccionar candidatos visualmente similares a un ejemplo etiquetado para reducir el volumen que revisan los anotadores humanos.

## Benchmarks y rendimiento

Resultados publicados por el autor en MMEB-V3:

| Modalidad / grupo | Metrica | Puntuacion |
|---|---|---|
| Imagen | hit@1 | 65,1 |
| Video | hit@1 | 48,9 |
| VisDoc | ndcg_linear@5 | 69,2 |
| Texto | hit@1 | 32,4 |
| Audio | hit@1 | 46,8 |
| Agentic | hit@1 | 36,5 |
| Media | - | 46,7 |

No se han publicado en la información disponible comparaciones directas con otros modelos de embeddings multimodales ni resultados en MMLU, HumanEval o GSM8K, que por otra parte no aplican a un modelo de recuperación.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 9,5-10 GB solo para pesos, más el coste de activaciones y del procesamiento de vídeo, que puede elevar el pico notablemente con `max_pixels` alto y muchos fotogramas. Presupuestar 16-24 GB para inferencia cómoda con lotes pequeños.
- GPU recomendadas: A100 40/80 GB o H100 para indexación por lotes a gran escala; L40S o RTX 6000 Ada como término medio; RTX 4090 (24 GB) viable en BF16 con lotes de 1 y límites estrictos de píxeles y fotogramas.
- GPU de consumo: cabe en RTX 4090 y, con cuantización (no documentada por el autor), potencialmente en tarjetas de 12-16 GB; al no publicarse recetas de cuantización, la vía segura es BF16.
- Despliegue: `sentence-transformers` con `attn_implementation="sdpa"` o `flash_attention_2` si flash-attn está instalado; Transformers en crudo con `Qwen2_5OmniThinkerForConditionalGeneration`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta tarea de embeddings.
- Dependencias específicas: `sentence_transformers[image,audio,video]`, `transformers>=5.6.0` y `qwen-omni-utils`.
- Latencia y throughput: no disponibles. Como referencia cualitativa, la codificación de vídeo es la operación más costosa y escala con `fps` y `max_pixels`; la codificación de texto es la más barata.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuroLA-Omni-3B | 4,70 B | texto, imagen, audio, vídeo | no disponible | no disponible | Hugging Face |
| Qwen2.5-Omni-3B (base) | ~3 B nominales | texto, imagen, audio, vídeo (generativo) | no disponible en esta ficha | Apache 2.0 (modelo base de Qwen) | Hugging Face |
| AuroLA-3B (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación con el modelo base no es directa: Qwen2.5-Omni-3B es generativo y no produce embeddings de recuperación con la misma interfaz, aunque puede usarse extrayendo estados ocultos con el mismo procedimiento. Frente a alternativas especializadas por modalidad (un modelo de texto, uno de imagen y uno de audio), la ventaja aquí es la unificación del espacio vectorial y la simplicidad operativa; la desventaja es que la puntuación en texto puro (32,4 hit@1) queda por debajo de lo que cabría esperar de un modelo de embeddings textual dedicado, por lo que en cargas predominantemente de texto conviene evaluar alternativas específicas.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no hay autorización clara para uso comercial, redistribución ni modificación. Es un bloqueo para producción hasta que el autor la publique.
- Rendimiento débil en texto: 32,4 hit@1 en MMEB-V3 indica que el ajuste multimodal ha podido degradar la capacidad de recuperación textual respecto a modelos de embeddings de texto dedicados.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí riesgo de falsos positivos en similitud: embeddings con alta similitud coseno pueden corresponder a contenidos semánticamente distintos, especialmente en dominios especializados.
- Idiomas no documentados: no se especifica cobertura multilingüe; se desconoce el comportamiento en castellano y en otras lenguas distintas del inglés.
- Longitud de contexto no disponible: no se puede planificar la indexación de documentos largos sin pruebas empíricas.
- Dependencia de una versión muy reciente de Transformers (>= 5.6.0) y de `qwen-omni-utils`, lo que puede complicar la reproducibilidad en entornos con versiones fijadas.
- El procedimiento de pooling es sensible a la implementación: usar la plantilla `sentence_transformers`, `padding_side="left"` y el último token no enmascarado. Cualquier desviación invalida la comparabilidad de los embeddings.
- Ausencia de recetas de cuantización publicadas: el despliegue en GPU de gama media-baja queda sin garantías.
- Adopción muy baja (60 descargas, 3 likes) y autor individual: sin garantías de mantenimiento, soporte ni correcciones.
- El coste de procesar vídeo puede dispararse si no se acotan `max_pixels` y `fps`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jazzcharles/AuroLA-Omni-3B
- Modelo base Qwen2.5-Omni-3B: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- AuroLA-3B (mismo autor): https://huggingface.co/Jazzcharles/AuroLA-3B
- Paper citado: Xu, Thomé, Horak, Xie, Zisserman, "Re-purposing Multimodal Large Language Models for Audio-Text Retrieval", arXiv:2602.18010 — https://arxiv.org/abs/2602.18010
