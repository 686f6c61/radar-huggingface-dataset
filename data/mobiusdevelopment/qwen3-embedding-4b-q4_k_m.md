# MobiusDevelopment/Qwen3-Embedding-4B-Q4_K_M

## Resumen

Qwen3-Embedding-4B-Q4_K_M es una cuantización GGUF en formato Q4_K_M del modelo de embeddings Qwen3-Embedding-4B desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto lo mantiene el usuario MobiusDevelopment como espejo estable del archivo original publicado en Qwen/Qwen3-Embedding-4B-GGUF (revisión f4602530db1d), sin modificaciones respecto al mismo. Se trata, por tanto, de una redistribución de conveniencia y no de un modelo nuevo ni de una cuantización propia del autor del repo.

El modelo es un transformer de 4.021.774.336 parámetros (unos 4B) especializado en generación de representaciones vectoriales (embeddings) para tareas de recuperación, búsqueda semántica y similitud textual. Su propósito es producir vectores densos de alta calidad que alimenten sistemas RAG, motores de búsqueda vectorial y pipelines de clasificación o clustering. El tag `endpoints_compatible` sugiere compatibilidad con la infraestructura de endpoints de Hugging Face.

La relevancia de esta ficha radica en su carácter práctico: al estar en GGUF Q4_K_M, el modelo puede ejecutarse en CPU o GPU de gama media mediante llama.cpp, lo que reduce el coste de desplegar un embedder de 4B en entornos con recursos limitados. El repo ocupa 2,5 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings, derivado de la familia Qwen3) |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones en el repo original |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo Qwen3-Embedding-4B-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un modelo de la familia Qwen3 orientado a feature-extraction. El dato real de parámetros (4.021.774.336, procedente de los safetensors del modelo base) confirma un transformer denso de aproximadamente 4B parámetros. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste contrastivo específico para embeddings.

La innovación práctica de este repositorio es la cuantización Q4_K_M, que reduce el peso del modelo a 2,5 GB y permite inferencia con llama.cpp. La model card indica el comando de ejecución con pooling de tipo "last": `llama-server -m Qwen3-Embedding-4B-Q4_K_M.gguf --embedding --pooling last`. No se documentan otras innovaciones técnicas (atención lineal, decodificación especulativa, etc.) en la información proporcionada.

## Capacidades

- Generación de embeddings densos para texto, orientados a búsqueda semántica y recuperación de información.
- Feature-extraction: produce representaciones vectoriales aptas para similitud coseno y motores vectoriales.
- Compatibilidad con llama.cpp mediante el flag `--embedding` y pooling configurable (`--pooling last`).
- Integración con el proyecto Daedalus como fuente estable para su búsqueda en memoria.
- Compatibilidad declarada con endpoints de Hugging Face (tag `endpoints_compatible`).
- Capacidades multilingües: no confirmadas en la información disponible.
- Tool calling, agentes, visión o audio: no disponible (no aplica a un modelo de embeddings).

## Casos de uso

- Búsqueda semántica en aplicaciones RAG: el modelo genera vectores para indexar documentos y consultas, permitiendo recuperar pasajes relevantes en pipelines de generación aumentada. Su tamaño de 4B ofrece mayor capacidad representacional que embedders pequeños, y la versión Q4_K_M lo hace viable en servidores modestos.
- Motor de memoria para agentes: tal como lo usa Daedalus, el modelo puede servir como backend de búsqueda en la memoria de un agente, recuperando interacciones previas por similitud semántica.
- Clasificación de textos por similitud: calcular embeddings de etiquetas y de documentos entrantes para asignar categorías sin entrenamiento adicional.
- Deduplicación y clustering de documentos: agrupar textos similares en grandes corpus mediante distancias entre embeddings.
- Búsqueda en bases de conocimiento internas: desplegar un servicio de embeddings autoalojado con llama.cpp para consultar documentación corporativa sin depender de APIs externas.
- Filtrado de contenido y moderación: comparar embeddings de mensajes con vectores de referencia para detectar contenido similar a patrones conocidos.
- Recomendación de contenido: representar ítems y preferencias de usuario como vectores para calcular afinidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para los pesos Q4_K_M, más overhead de contexto y buffers de llama.cpp (estimación orientativa, no confirmada en la información).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para carga completa; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embedding --pooling last`); otros runtimes compatibles con GGUF no confirmados en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-4B-Q4_K_M (este repo) | 4,02B | no disponible | GGUF Q4_K_M | Apache-2.0 | Hugging Face |
| Qwen3-Embedding-4B (original) | 4,02B | no disponible | safetensors / GGUF | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3-Embedding-4B-GGUF (Qwen) | 4,02B | no disponible | GGUF (varias cuantizaciones) | Apache-2.0 | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo ni de otros embedders de referencia en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es una copia sin modificaciones del GGUF original de Qwen; no aporta mejoras ni garantías adicionales sobre el modelo base.
- El autor del repo no es el desarrollador del modelo; para soporte, actualizaciones o documentación técnica debe consultarse el repositorio original de Qwen.
- No se documentan sesgos conocidos, pero un modelo de embeddings puede heredar sesgos de sus datos de entrenamiento y producir recuperaciones sesgadas.
- Riesgo de alucinación: no aplica directamente a la generación de texto (el modelo produce vectores), pero los sistemas RAG que lo usan pueden recuperar pasajes irrelevantes si la indexación es deficiente.
- Idiomas soportados y longitud de contexto no confirmados; verificar en la model card original antes de usarlo en producción multilingüe o con textos largos.
- La cuantización Q4_K_M introduce una pérdida de precisión respecto al modelo en safetensors; evaluar la degradación en la tarea concreta antes de desplegar.
- Licencia Apache-2.0 permite uso comercial, pero conviene conservar los avisos de atribución al equipo Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MobiusDevelopment/Qwen3-Embedding-4B-Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen3-Embedding-4B-GGUF
- Proyecto Daedalus: https://github.com/PantelisAndrianakis/Daedalus
