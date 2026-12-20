# mangaba-ai/Mangaba-Telecom-8B

## Resumen

Mangaba-Telecom-8B es un adaptador LoRA publicado por Mangaba AI sobre el modelo base Qwen3-8B, orientado a la legislación brasileña del sector de telecomunicaciones. El adaptador está entrenado sobre el texto vigente de la Lei Geral de Telecomunicações (LGT), el Marco Civil da Internet, la LGPD, la Lei das Antenas y el FUST, y está diseñado para funcionar en un patrón RAG: el modelo recibe fragmentos recuperados de la base documental y responde citando el artículo y la norma concretos.

El modelo responde en portugués de Brasil y está pensado para equipos de atención al cliente, NOC y departamentos jurídicos de proveedores de internet (ISP). Su relevancia radica en que combina un ajuste fino de bajo rango (LoRA) con una base de búsqueda de artículos y embeddings (bge-m3), lo que permite respuestas trazables a la norma vigente en lugar de generación libre.

El repositorio ocupa 0,4 GB y contiene únicamente los pesos del adaptador PEFT, no el modelo completo; para su uso es necesario cargar Qwen3-8B y aplicar el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) con adaptador LoRA (r=32, alpha=64) en todas las proyecciones lineales |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-8B tiene 8.000 millones de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones lineales de Qwen3-8B. El entrenamiento se realizó en dos etapas: la primera, durante 3 épocas, con pares de pregunta y respuesta generados por artículo y con recuperación del texto de cada artículo a partir de su número; la segunda, durante 1 época, con la pregunta acompañada de fragmentos recuperados (mezclando el dispositivo correcto con fragmentos similares) para enseñar al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta. El entrenamiento se ejecutó en 2× NVIDIA L40S en servidores de Mangaba AI en Brasil.

La base documental cubre el texto vigente del Planalto, recogido el 19/10/2026, de la LGT (Lei 9.472/1997), el Marco Civil da Internet (Lei 12.965/2014), la LGPD (Lei 13.709/2018), la Lei das Antenas (Lei 13.116/2015) y el FUST (Lei 9.998/2000). La recuperación se apoya en bge-m3 y bge-reranker-v2-m3 (BAAI). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en portugués de Brasil con citación de artículo y norma.
- Respuesta fundamentada en fragmentos recuperados (patrón RAG) sobre legislación de telecomunicaciones.
- Identificación de la norma correcta y del artículo exacto dentro de las cinco leyes cubiertas.
- Modo de razonamiento desactivable mediante `chat_template_kwargs={"enable_thinking": false}` en vLLM.
- Integración con pipelines de búsqueda y reordenación (bge-m3, bge-reranker-v2-m3).
- Conversación multi-turno (pipeline text-generation, conversational).
- No se documentan capacidades de visión, audio, tool calling ni de agentes multi-paso.

## Casos de uso

- Atención al cliente en ISP: el modelo responde consultas de usuarios finales sobre derechos y obligaciones citando el artículo de la LGT o del Marco Civil, siempre que la búsqueda previa recupere el fragmento relevante.
- Soporte jurídico interno: los equipos legales de operadores pueden consultar el texto vigente de las cinco leyes cubiertas y obtener la cita exacta del artículo para fundamentar dictámenes preliminares.
- NOC y cumplimiento normativo: consultas operativas sobre obligaciones de la Lei das Antenas o del FUST con trazabilidad al artículo, útiles en auditorías internas.
- Asistentes RAG sobre normativa propia: el adaptador puede integrarse en un pipeline que recupere fragmentos del corpus `busca/corpus/` y genere respuestas citadas para portales de transparencia.
- Formación interna: generación de materiales de estudio o resúmenes de artículos concretos a partir de los fragmentos recuperados.
- Clasificación y enrutado de consultas regulatorias: el modelo puede etiquetar consultas por norma y artículo aplicable antes de derivarlas a un especialista humano.
- Prototipos de asesoramiento regulatorio en portugués de Brasil con despliegue on-premise en datacenter brasileño, dado el enfoque de soberanía de datos del autor.

## Benchmarks y rendimiento

Evaluación sobre 60 preguntas fuera del conjunto de entrenamiento, con Mangaba Titan 122B como juez:

| Métrica | Qwen3-8B sin búsqueda | Qwen3-8B + búsqueda | Mangaba Telecom 8B + búsqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 50% | 78% |
| Correcta y con el artículo exacto | 0% | 35% | 75% |
| Cita el artículo correcto | 2% | 87% | 93% |
| Cita la norma correcta | 18% | 95% | 97% |
| Nota media de contenido (1–5) | 1,13 | 3,63 | 4,33 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un adaptador LoRA sobre Qwen3-8B, los requisitos son los del modelo base (aproximadamente 16 GB en fp16/bf16, menos con cuantización, aunque el autor no publica cifras).
- GPU recomendadas: el autor entrenó con 2× NVIDIA L40S; para inferencia se sugiere una GPU con al menos 16 GB de VRAM para el modelo base en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (por ejemplo RTX 4080/4090) si se cuantiza el modelo base; no se detallan configuraciones concretas.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules telecom=mangaba-ai/Mangaba-Telecom-8B`; también es compatible con PEFT estándar. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Telecom-8B | Adaptador LoRA sobre Qwen3-8B (8B base) | No disponible | Legislación telecom Brasil (RAG) | Apache-2.0 | Hugging Face (87 descargas) |
| Qwen3-8B (base) | 8B | No disponible en la información | Modelo generalista multilingüe | Apache-2.0 | Hugging Face |
| Qwen3-8B + búsqueda (sin adaptador) | 8B | No disponible | RAG genérico sobre la misma base | Apache-2.0 | Uso directo del base con pipeline RAG |

No se han identificado en la información proporcionada otros adaptadores sectoriales comparables de legislación brasileña de telecomunicaciones.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho según el propio autor.
- Las normas infralegales y la jurisprudencia no forman parte de la base documental.
- El modelo no sustituye un dictamen profesional.
- Solo cubre portugués de Brasil y las cinco leyes enumeradas; no se documenta soporte multilingüe.
- Riesgo de alucinación en citas si la recuperación aporta fragmentos ambiguos o incompletos.
- La licencia Apache-2.0 del adaptador y del modelo base permite uso comercial, pero la propiedad intelectual del ajuste se atribuye a Mangaba AI, entidad en constitución (titularidad registrada a nombre del fundador, Dheiver Santos).
- El repositorio contiene solo el adaptador (0,4 GB); es imprescindible descargar Qwen3-8B por separado.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera del conjunto de 60 preguntas.

## Enlaces

- Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Telecom-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Colección de especialistas sectoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Organización Mangaba AI: https://huggingface.co/mangaba-ai
- Sitio del autor: https://www.mangaba.ia.br
