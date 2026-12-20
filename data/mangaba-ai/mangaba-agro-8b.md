# mangaba-ai/Mangaba-Agro-8B

## Resumen

Mangaba-Agro-8B es un adaptador LoRA de la serie de especialistas sectoriales de Mangaba AI, construido sobre el modelo base Qwen/Qwen3-8B (y, en su version v5, sobre Qwen3.5-9B). Su proposito es responder preguntas de derecho agrario y ambiental brasileño (Codigo Forestal, politica agricola, credito rural, CPR, Ley do Agro y agrotóxicos) en portugués de Brasil, citando articulo y norma a partir de fragmentos recuperados mediante una base de busqueda vectorial.

El modelo no es autonomo: funciona como un sistema RAG en el que un recuperador (bge-m3 + bge-reranker-v2-m3 de BAAI) obtiene los articulos relevantes y el adaptador LoRA genera la respuesta citando la norma exacta. La evaluacion publicada por el autor (60 preguntas fuera de entrenamiento, juez Mangaba Titan 122B) muestra una mejora sustancial frente al modelo base sin adaptador, pasando de un 50% de respuestas correctas con busqueda a un 77% (85% en la version v5). Es relevante por su enfoque de especializacion vertical en un dominio regulado y por su despliegue on-premises en Brasil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B base) con adaptador LoRA (PEFT) |
| Parametros totales | ~8B (modelo base Qwen3-8B); v5 sobre base de 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la model card (compatible con las cuantizaciones de Qwen3-8B) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); el repo ocupa 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones lineales de atencion y MLP de la torre de lenguaje del modelo base. El entrenamiento se realizo en dos etapas: la primera, 3 epocas con preguntas y respuestas generadas a partir de cada articulo y recuperacion del texto del articulo por su numero; la segunda, 1 epoca con la pregunta acompañada de fragmentos recuperados (mezclando el dispositivo correcto con fragmentos parecidos para enseñar al modelo a responder a partir de la evidencia y citar la etiqueta exacta). El entrenamiento se ejecuto en 2x NVIDIA L40S en servidores de Mangaba en Brasil.

La version v5 (diciembre de 2026) se entrena sobre una base de 9B con ~4.000 ejemplos que incluyen fragmentos recuperados, 2 epocas, con LoRA r=32/alpha=64 en atencion y MLP. Las normas cubiertas son texto vigente del Planalto recolectado el 19/10/2026: Ley 12.651/2012 (Codigo Forestal), Ley 8.171/1991 (Politica Agricola), Ley 4.829/1965 (Credito Rural), Ley 8.929/1994 (CPR), Ley 13.986/2020 (Ley do Agro) y Ley 14.785/2023 (Agrotoxicos). La base de busqueda se distribuye en `busca/corpus/` con articulos y embeddings bge-m3.

## Capacidades

- Generacion de texto en portugues de Brasil orientada a consultas legales del sector agropecuario.
- Respuesta fundamentada en fragmentos recuperados (RAG) con cita de articulo y norma.
- Especializacion en derecho agrario y ambiental brasileño (Codigo Forestal, credito rural, CPR, agrotóxicos, politica agricola).
- Generacion conversacional (pipeline text-generation, tag conversational).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al portugues segun los tags del modelo.

## Casos de uso

- Asistencia a productores rurales: el modelo responde consultas sobre obligaciones del Codigo Forestal y creditos rurales citando el articulo aplicable, siempre que el recuperador aporte el fragmento correspondiente.
- Soporte a cooperativas agrarias: atencion de dudas recurrentes sobre Ley do Agro y CPR con trazabilidad de la norma citada, util para auditoria interna.
- Herramientas para agronomos: consulta rapida de requisitos legales en materia de agrotoxicos (Ley 14.785/2023) integrada en un asistente de campo.
- Analisis preliminar en bancos de credito rural: revision asistida de condiciones y normativa aplicable a operaciones de financiamiento agricola.
- Generacion de borradores de respuestas administrativas: redaccion de contestaciones a requerimientos citando la norma y el articulo exacto recuperado.
- Sistemas RAG on-premises: despliegue en datacenter propio en Brasil con vLLM y el adaptador LoRA, sin salida de datos a terceros.
- Formacion y documentacion interna: base de conocimiento interactiva sobre legislacion agraria para equipos juridicos y tecnicos.

## Benchmarks y rendimiento

Evaluacion del autor sobre 60 preguntas fuera de entrenamiento, con juez Mangaba Titan 122B:

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Agro 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 50% | 77% |
| Correcta y con el articulo exacto | 0% | 35% | 73% |
| Cita el articulo correcto | 5% | 85% | 80% |
| Cita la norma correcta | 28% | 100% | 97% |
| Nota media de contenido (1-5) | 1,03 | 3,50 | 4,27 |

Comparativa de la version v5 (mismas 60 preguntas, misma busqueda, respuesta correcta = nota 4 o 5):

| Metrica | Base 9B + busqueda | Mangaba Agro 8B + busqueda | Mangaba Agro v5 + busqueda |
|---|---|---|---|
| Respuesta correcta | 53% | 78% | 85% |
| Cita el articulo correcto | 90% | 80% | 82% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~16 GB en FP16/BF16 para el modelo base de 8B; ~8-10 GB con cuantizacion de 8 bits; ~5-6 GB con cuantizacion de 4 bits (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: NVIDIA L40S (usadas en el entrenamiento), A100, H100 para despliegue en produccion; RTX 4090 viable en cuantizacion de 4 u 8 bits.
- Cabe en GPU de consumo (RTX 3090/4090) si se cuantiza el modelo base; el adaptador LoRA añade un coste marginal.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules agro=...` y `chat_template_kwargs={"enable_thinking": false}`; tambien compatible con llama.cpp, Ollama y TGI aplicando el adaptador sobre Qwen3-8B.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere ademas el corpus de busqueda (`busca/corpus/`) y los modelos de embedding y reranking bge-m3 y bge-reranker-v2-m3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Mangaba-Agro-8B | ~8B (LoRA sobre Qwen3-8B) | No disponible | Derecho agrario brasileño con RAG | Apache-2.0 |
| Qwen3-8B | 8B | No disponible | Generalista multilingue | Apache-2.0 |
| Qwen3.5-9B | 9B | No disponible | Generalista multilingue | Apache-2.0 |
| Modelos legales en portugues | No disponible | No disponible | Generales o juridicos | No disponible |

No se dispone de datos de modelos comparables especializados en legislacion agraria brasileña en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia critica del recuperador: sin el fragmento correcto en la busqueda, la calidad cae mucho, segun el propio autor.
- Cobertura limitada: no incluye normas infralegales ni jurisprudencia; solo las seis leyes listadas en el texto vigente del Planalto.
- No sustituye un dictamen profesional; el autor lo indica expresamente.
- Riesgo de alucinacion en citas si el recuperador devuelve fragmentos parecidos pero incorrectos.
- Restriccion de idioma: entrenado solo en portugues de Brasil; el rendimiento en otras variantes o idiomas no esta documentado.
- Licencia Apache-2.0 en el adaptador, con base Qwen3-8B tambien Apache-2.0; se permite uso comercial, pero la propiedad intelectual del ajuste se atribuye a Mangaba AI (en constitucion, titularidad registrada a nombre del fundador).
- La version v5 requiere Qwen3.5-9B como base, no Qwen3-8B; verificar la correspondencia base-adaptador al desplegar.
- El modelo no documenta soporte de tool calling ni de agentes, por lo que su integracion en pipelines automaticos debe gestionarse externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agro-8B
- Coleccion Especialistas setoriales: https://huggingface.co/collections/mangaba-ai/mangaba-ai-especialistas-setoriais-8b-6b0c19d1294d30cac4a10c8a
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://www.mangaba.ia.br
- Todos los modelos de Mangaba AI: https://huggingface.co/mangaba-ai
