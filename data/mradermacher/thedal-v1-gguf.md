# mradermacher/thedal-v1-GGUF

## Resumen

thedal-v1 es un modelo de embeddings de recuperación (retrieval) especializado en tamil y tanglish (tamil escrito con alfabeto latino), desarrollado originalmente por Zhagaram Labs y cuantizado a GGUF por mradermacher. El modelo resuelve un problema concreto: la recuperación de información entre distintos sistemas de escritura, es decir, alinear representaciones de texto en tamil nativo con sus transliteraciones en alfabeto latino para que las búsquedas semánticas funcionen independientemente de cómo se escriba la consulta.

Con 277.451.520 parámetros (aproximadamente 277 millones), se trata de un modelo compacto basado en la familia E5, adaptado al dominio del tamil mediante un dataset específico de recuperación (zhagaramlabs/thedal-tamil-retrieval). No es un modelo generativo, sino un encoder de frases para feature-extraction: produce vectores densos para tareas de búsqueda semántica, clustering y recuperación aumentada.

Su relevancia actual radica en cubrir un nicho poco atendido: el tamil es una lengua con más de 80 millones de hablantes y una comunidad digital activa que alterna entre escritura nativa y transliteración latina. Esta versión GGUF permite desplegar el modelo en CPU o GPU de consumo mediante llama.cpp u Ollama, con cuantizaciones desde Q2_K (0,3 GB) hasta f16 (0,7 GB), lo que facilita su integración en pipelines de recuperación sin infraestructura pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo E5 (no disponible el detalle exacto de capas) |
| Parametros totales | 277.451.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | tamil (ta), ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base zhagaramlabs/thedal-v1 es un encoder de embeddings construido sobre la familia E5, según indican las etiquetas del repositorio. Se trata de un transformer bidireccional orientado a feature-extraction, no a generación de texto. El modelo ha sido ajustado específicamente para recuperación cross-script, es decir, para que una consulta escrita en alfabeto latino (tanglish) recupere documentos escritos en tamil nativo y viceversa.

El entrenamiento se apoyó en el dataset zhagaramlabs/thedal-tamil-retrieval, un conjunto de pares de recuperación en tamil. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada. La innovación técnica destacable es precisamente el enfoque cross-script: alinear el espacio de embeddings entre dos sistemas de escritura para una misma lengua.

La versión aquí descrita es una cuantización estática realizada por mradermacher mediante conversión HF a GGUF. El autor indica que no hay cuantizaciones ponderadas con imatrix disponibles por el momento.

## Capacidades

- Generación de embeddings de frases para tareas de recuperación y búsqueda semántica.
- Recuperación cross-script: empareja consultas en tanglish (alfabeto latino) con documentos en tamil nativo.
- Búsqueda semántica monolingüe en tamil.
- Búsqueda semántica en inglés (según los idiomas declarados).
- Feature-extraction para clustering y deduplicación de textos.
- Base para sistemas RAG (retrieval-augmented generation) en dominios tamil.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no un LLM generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en sitios web tamil: indexar documentos en escritura nativa y permitir consultas tanto en tamil como en tanglish, usando los embeddings del modelo para calcular similitud coseno.
- RAG sobre corpus tamil: recuperar pasajes relevantes de una base documental en tamil para alimentar a un LLM generativo, aprovechando la capacidad cross-script para aceptar preguntas en alfabeto latino.
- Atención al cliente en tamil: un chatbot puede recuperar respuestas de una base de conocimiento aunque el usuario escriba en tanglish y las FAQ estén en tamil nativo.
- Deduplicación y clustering de contenido: agrupar noticias o publicaciones en tamil por similitud semántica, normalizando variaciones de escritura.
- Moderación y clasificación de contenido: usar los embeddings como entrada a clasificadores ligeros para detectar duplicados o contenido similar en foros y redes.
- Búsqueda en aplicaciones móviles con recursos limitados: al pesar entre 0,3 y 0,7 GB en GGUF, el modelo puede ejecutarse en dispositivos de gama media o servidores pequeños mediante llama.cpp.
- Investigación lingüística: estudiar la alineación entre escritura nativa y transliteración comparando distancias en el espacio de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,3 GB (Q2_K a Q5_K_M) y 0,7 GB (f16) para los pesos; el consumo real en inferencia es ligeramente superior por el contexto y los buffers.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; tarjetas de consumo como GTX 1650, RTX 3060 o superiores son más que suficientes. Para alto throughput, A100 o H100 no son necesarias dado el tamaño.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, transformers con sentence-transformers o TEI (Text Embeddings Inference).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (277M parámetros) se espera baja latencia en CPU moderna y muy alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| thedal-v1 (este) | 277M | no disponible | ta, en | MIT | GGUF, safetensors |
| multilingual-e5-base | ~278M | 512 tokens | multilingue (incluye ta) | MIT | safetensors, GGUF |
| multilingual-e5-small | ~118M | 512 tokens | multilingue (incluye ta) | MIT | safetensors, GGUF |
| LaBSE | ~471M | 256 tokens | 109 idiomas (incluye ta) | Apache 2.0 | safetensors |

La comparativa se basa en características públicas de modelos de embeddings multilingües de tamaño similar; no se dispone de resultados de benchmarks comparativos directos con thedal-v1. La ventaja diferencial de thedal-v1 es su ajuste específico para recuperación cross-script tamil/tanglish, que los modelos multilingües genéricos no cubren de forma explícita.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto ni responde preguntas directamente.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con un dataset específico de tamil, puede reflejar los sesgos de dicho corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en dominios fuera de distribución.
- Limitaciones de idioma: solo declara tamil e inglés; su rendimiento en otros idiomas no está garantizado.
- Longitud de contexto: no disponible; conviene verificar en el modelo base antes de indexar documentos largos.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero se recomienda conservar la atribución.
- Cuantizaciones muy agresivas (Q2_K, Q3_K_S) pueden degradar la calidad de los embeddings; para producción se recomienda Q4_K_M o superior.
- El autor de la cuantización indica que no hay versiones imatrix/ponderadas disponibles, lo que puede afectar la calidad frente a cuantizaciones ponderadas de otros modelos.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema pequeño, poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/thedal-v1-GGUF
- Modelo base: https://huggingface.co/zhagaramlabs/thedal-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/zhagaramlabs/thedal-tamil-retrieval
- Página de descargas del cuantizador: https://hf.tst.eu/model#thedal-v1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
