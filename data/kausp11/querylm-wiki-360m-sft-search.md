# Kausp11/querylm-wiki-360m-sft-search

## Resumen

QueryLM 360M (Wikipedia), variante search fine-tuned, es un modelo de lenguaje causal de 361,8 millones de parámetros desarrollado por el usuario Kausp11 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino supervisado (SFT) del modelo base Kausp11/querylm-wiki-360m, entrenado desde cero sobre texto de Wikipedia en inglés con bloques de búsqueda insertados en línea. La innovación principal es que el modelo aprende a emitir consultas de búsqueda y a leer pasajes recuperados como parte de la generación de texto ordinaria, usando tokens especiales delimitadores.

El modelo sigue la configuración arquitectónica de SmolLM2-360M (32 capas, anchura 960, 15 cabezas de atención) con una longitud de contexto de 4.096 tokens. Su vocabulario es el tokenizador de SmolLM2 ampliado con cuatro tokens especiales para delimitar consultas y respuestas de búsqueda, alcanzando 49.156 entradas. Carga directamente con `transformers` como `LlamaForCausalLM`, sin código personalizado.

Es relevante ahora porque propone un paradigma de aumento por recuperación (RAG) nativo: en lugar de un pipeline externo que inyecta contexto, el propio modelo decide cuándo buscar y formula la consulta, delegando la recuperación en un retriever externo que el desarrollador controla. Con 127 descargas y sin likes en el momento de la consulta, es un modelo de investigación de nicho, no un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (configuración SmolLM2-360M: 32 capas, anchura 960, 15 cabezas) |
| Parametros totales | 361.824.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la configuración de SmolLM2-360M, entrenado desde cero sobre texto de Wikipedia en inglés. El preentrenamiento usó 4.885.877 artículos (con 54.582 reservados para evaluación), anotados con bloques de búsqueda por un modelo anotador (Gemma 4 E4B-it con adaptador LoRA). El anotador marca posiciones donde una búsqueda sería útil (probabilidad de inserción ≥ 0,05, separación mínima de 40 caracteres) y redacta una consulta de hasta 24 tokens. Los pasajes provienen de recuperación BM25 sobre el corpus web público Sphere y se acortan mediante limpieza extractiva; una inserción solo se conserva si el pasaje solapa con el texto posterior del documento (ROUGE-1 F1 ≥ 0,1 contra los siguientes 260 caracteres).

El preentrenamiento empleó AdamW con LR pico de 5e-4, weight decay 0,1, lotes de 256 secuencias de 4.096 tokens (1.048.576 tokens por actualización), calentamiento del 2 % y decaimiento coseno durante 4 épocas: 31.860 actualizaciones, 33,4B tokens procesados (16,0B tokens de documento), 6,31e19 FLOPs en bf16. El ajuste fino SFT partió del modelo base con un AdamW nuevo, LR pico de 2e-5, calentamiento del 3 %, decaimiento coseno y 134 actualizaciones de 64 secuencias (una época), sobre 35,2M tokens empaquetados en secuencias de 4.096. Los datos de SFT son unas 53.000 conversaciones usuario-asistente: 64 % de habilidades de chat general (subconjuntos de SmolTalk), 15 % de tool calling (subconjuntos de SmolTalk2) sin búsqueda, y 21 % de conversaciones SmolTalk con turnos del asistente anotados con bloques de búsqueda (38.436 bloques en 9.713 conversaciones). La pérdida cubre el texto, la consulta y las etiquetas de consulta; las etiquetas de respuesta y el pasaje no llevan pérdida, de modo que el modelo no genera pasajes: los aporta el llamador.

## Capacidades

- Generación de texto causal en inglés, con formato de chat en texto plano mediante prefijos `System:`, `User:` y `Assistant:`, sin plantilla de chat (`apply_chat_template` no aplica).
- Emisión de consultas de búsqueda delimitadas por los tokens `<WEB_QUERY>` (id 49152) y `</WEB_QUERY>` (id 49153), con una longitud de consulta de hasta 24 tokens.
- Lectura de pasajes recuperados insertados entre `<WEB_RESPONSE>` (id 49154) y `</WEB_RESPONSE>` (id 49155) para continuar la generación condicionada al contexto recuperado.
- Uso como modelo causal estándar sin búsqueda, desactivando el token de apertura de consulta mediante `bad_words_ids`.
- Habilidades de chat general y tool calling adquiridas en el ajuste fino (subconjuntos de SmolTalk y SmolTalk2), aunque el tool calling no se combina con búsqueda en los datos de entrenamiento.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Respuesta a preguntas con recuperación controlada: el modelo genera la consulta, el desarrollador ejecuta su propio retriever (BM25, API de búsqueda web) e inserta el pasaje; el modelo redacta la respuesta condicionada al pasaje. Adecuado por su bajo coste computacional y porque el control de la fuente de verdad queda en el pipeline externo.
- Prototipado de pipelines RAG nativos: sirve para experimentar con arquitecturas en las que el modelo decide cuándo buscar, sin necesidad de un orquestador externo que detecte la intención de búsqueda.
- Asistentes de documentación técnica interna: con un índice BM25 sobre manuales o wikis corporativas, el modelo formula consultas y responde citando el pasaje recuperado, con contexto de 4.096 tokens suficiente para pasajes cortos.
- Evaluación de estrategias de anotación de búsqueda: el modelo y su pipeline de datos (anotador Gemma 4 E4B-it con LoRA, filtro ROUGE-1) sirven como referencia reproducible para investigar inserción de bloques de búsqueda en corpus.
- Generación de consultas de búsqueda como componente aislado: el paso 1 del script de la model card (generar solo la consulta con parada en `</WEB_QUERY>`) puede usarse como módulo de query generation en sistemas de recuperación existentes.
- Despliegue en entornos con recursos muy limitados: con 361,8M parámetros en bfloat16 (aproximadamente 0,7 GB de pesos), cabe en CPU y en GPU de consumo para tareas de chat o generación de consultas de baja latencia.
- Filtrado y enriquecimiento de conversaciones: las capacidades de chat general y tool calling permiten usarlo en tareas de clasificación o reescritura de turnos, aunque con calidad limitada por su tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente la salida de un script de ejemplo en CPU con bfloat16, torch 2.8.0 y transformers 4.56.0, que muestra la mecánica del pipeline (generación de consulta, inserción de pasaje y respuesta) pero no mide precisión: el propio autor advierte que la salida muestra el funcionamiento, no la exactitud del modelo. En ese ejemplo, la respuesta generada contiene errores factuales (afirma que Canberra es la ciudad más grande de Australia y la capital del Territorio del Norte), lo que ilustra el riesgo de alucinación incluso con pasaje recuperado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB en bfloat16 (361,8M parámetros × 2 bytes); alrededor de 0,35 GB en float16 si se convierte, y menos aún con cuantización de 8 o 4 bits, aunque el autor no documenta pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el ejemplo del autor se ejecutó en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090, etc.), así como en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte nativo, sin código personalizado); la model card menciona compatibilidad con text-generation-inference y endpoints compatibles en las etiquetas del repositorio. Para llama.cpp u Ollama sería necesaria una conversión a GGUF no documentada por el autor.
- Latencia y throughput: no disponibles de forma medida. El ejemplo del autor se ejecutó en CPU con bfloat16 y generación determinista (`do_sample=False`), sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| QueryLM 360M (SFT search) | 361,8M | 4.096 | Apache 2.0 | Hugging Face, 127 descargas | Búsqueda nativa con tokens especiales; solo inglés |
| SmolLM2-360M | 361,8M | 8.192 (según su model card pública) | Apache 2.0 | Hugging Face, ampliamente usado | Misma configuración arquitectónica; sin búsqueda nativa; datos de entrenamiento distintos |
| SmolLM2-135M | 135M | 8.192 (según su model card pública) | Apache 2.0 | Hugging Face | Alternativa más pequeña de la misma familia para entornos aún más limitados |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Hugging Face | Mayor contexto y multilingüismo; sin búsqueda nativa integrada |

La comparación con SmolLM2-360M es la más directa por compartir configuración, pero los datos de entrenamiento y el tokenizador difieren (QueryLM añade cuatro tokens especiales y amplía el vocabulario a 49.156). No se dispone de benchmarks comparativos publicados para QueryLM 360M.

## Limitaciones y advertencias

- Riesgo alto de alucinación: el ejemplo de la propia model card contiene afirmaciones factuales incorrectas sobre Canberra pese a disponer de un pasaje recuperado correcto.
- El modelo no genera pasajes: solo emite consultas; el llamador debe proporcionar el retriever y el pasaje, y la calidad final depende críticamente de la recuperación externa.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo inglés: no hay soporte multilingüe documentado.
- Sin plantilla de chat: requiere construir manualmente el formato con prefijos `System:`, `User:` y `Assistant:` separados por línea en blanco; `apply_chat_template` no funciona.
- El tool calling se entrenó sin búsqueda y la búsqueda se entrenó en conversaciones SmolTalk; la combinación de ambas capacidades en un mismo turno no está validada.
- Tamaño muy reducido (361,8M) para tareas de razonamiento complejo o código; no se documentan capacidades de matemáticas avanzadas ni generación de código en los datos de entrenamiento.
- Modelo de nicho con 127 descargas y 0 likes: sin validación comunitaria ni benchmarks publicados; no recomendable como componente crítico de producción sin evaluación propia.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento (Wikipedia, corpus Sphere, subconjuntos de SmolTalk) debe verificarse para cumplir con las condiciones de cada fuente.
- La fecha de creación del repositorio (2026-11-19) y la referencia arXiv 2611.26809 deben tratarse con cautela; no se ha verificado el contenido del paper en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kausp11/querylm-wiki-360m-sft-search
- Modelo base: https://huggingface.co/Kausp11/querylm-wiki-360m
- Corpus Sphere (Facebook Research): https://github.com/facebookresearch/Sphere
- Referencia arXiv citada en las etiquetas: arxiv:2611.26809 (no verificado)
- SmolLM2 (familia arquitectónica de referencia): no se proporciona enlace en la información disponible
- SmolTalk / SmolTalk2 (datos de ajuste fino): no se proporciona enlace en la información disponible
