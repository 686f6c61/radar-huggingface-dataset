# mangaba-ai/Mangaba-Tributario-8B

## Resumen

Mangaba Tributario 8B es un adaptador LoRA sobre Qwen3-8B desarrollado por Mangaba AI, orientado a derecho tributario brasileño. Resuelve el problema de la consulta normativa especializada: en lugar de que un modelo generalista improvise sobre legislación fiscal, este adaptador aprende a responder a partir de fragmentos normativos recuperados por un sistema de búsqueda (RAG) y a citar el artículo y la norma exactos. El modelo cubre la Reforma Tributaria del consumo (IBS, CBS e Impuesto Selectivo), el Código Tributario Nacional, el ICMS (Ley Kandir) y el Simples Nacional.

Técnicamente es un adaptador PEFT (LoRA con r=32 y alfa=64 aplicado a todas las proyecciones lineales) sobre el modelo base Qwen3-8B, que aporta la arquitectura transformer densa y la ventana de contexto del original. El repositorio pesa 0,4 GB, coherente con un adaptador y no con pesos completos. El entrenamiento se realizó en dos etapas: primero preguntas y respuestas generadas por artículo, y después preguntas acompañadas de fragmentos recuperados, incluyendo distractores, para enseñar al modelo a ceñirse a los textos recuperados.

Su relevancia actual radica en la evaluación publicada por el autor: con búsqueda, el adaptador alcanza un 78 % de respuestas correctas frente al 38 % del Qwen3-8B base con la misma búsqueda, y cita la norma correcta en el 100 % de los casos. Es un ejemplo de adaptación vertical de un modelo abierto para un dominio regulado, con acceso controlado mediante formulario y licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer denso Qwen3-8B |
| Parametros totales | No disponible (adaptador de 0,4 GB; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugues de Brasil (pt-br) |
| Licencia | Apache-2.0 (modelo base); el autor reclama propiedad intelectual sobre el ajuste |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alfa 64 insertado en todas las proyecciones lineales del Qwen3-8B, un transformer denso de 8 000 millones de parámetros. No modifica la arquitectura del modelo base ni añade mecanismos de atención nuevos; toda la especialización se concentra en los pesos del adaptador. El entrenamiento se hizo en dos etapas sobre 2 GPU NVIDIA L40S en servidores de Mangaba en Brasil.

La primera etapa consistió en 3 épocas con preguntas y respuestas generadas por artículo, más la recuperación del texto de cada artículo por su número. La segunda etapa añadió 1 época con la pregunta acompañada de fragmentos recuperados, mezclando el fragmento correcto con fragmentos parecidos (distractores), para que el modelo aprenda a responder a partir de los textos y a citar la etiqueta exacta. La base de búsqueda (`busca/corpus/`) contiene artículos y embeddings bge-m3; el reranking usa bge-reranker-v2-m3 de BAAI. Las normas cubiertas son EC 132/2023, LC 214/2025, CTN (Ley 5.172/1966), LC 87/1996 (Ley Kandir) y LC 123/2006 (Simples Nacional), con texto vigente del Planalto recogido el 19/10/2026.

## Capacidades

- Generación de texto especializada en derecho tributario brasileño, con respuesta en portugués de Brasil.
- Respuesta fundamentada en fragmentos recuperados (RAG): el modelo cita artículo y norma a partir de los textos que recibe.
- Citación estructurada de la norma y del artículo exactos (100 % de acierto en la norma citada según la evaluación del autor).
- Modo sin razonamiento explícito: la configuración recomendada usa `enable_thinking: false` en el chat template.
- Uso conversacional multi-turno mediante el pipeline de text-generation.
- Integración con vLLM mediante `--enable-lora` y `--lora-modules`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Consulta normativa asistida para contadores: el modelo recibe los artículos recuperados por bge-m3 y responde citando la norma y el artículo, lo que permite verificar la respuesta contra el texto vigente.
- Atención al cliente en despachos tributarios: conversaciones multi-turno sobre IBS, CBS, Simples Nacional o ICMS, con respuestas acotadas a los fragmentos recuperados para reducir improvisaciones.
- Generación de borradores de memorandos internos: a partir de los artículos pertinentes, el adaptador redacta explicaciones con referencia normativa que el profesional revisa antes de firmar.
- Formación y enseñanza: el modelo explica la Reforma Tributaria del consumo apoyándose en los textos de la EC 132/2023 y la LC 214/2025, con cita explícita para que el alumno pueda consultar la fuente.
- Clasificación y resumen de dudas fiscales: dado un corpus de consultas, el sistema recupera los artículos aplicables y el adaptador resume la respuesta con la referencia correcta.
- Integración en pipelines RAG existentes: al ser un adaptador LoRA sobre Qwen3-8B, se puede servir junto al modelo base en vLLM y enrutar solo las consultas tributarias al adaptador, compartiendo infraestructura.
- Verificación de citas en documentos: el modelo puede señalar si un artículo citado en un texto coincide con la norma recuperada, gracias al entrenamiento con distractores y etiquetas exactas.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre 60 preguntas fuera del conjunto de entrenamiento, con Mangaba Titan 122B como juez:

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Tributario 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0 % | 38 % | 78 % |
| Correcta y con el articulo exacto | 0 % | 32 % | 75 % |
| Cita el articulo correcto | 3 % | 88 % | 95 % |
| Cita la norma correcta | 5 % | 97 % | 100 % |
| Nota media de contenido (1-5) | 1,00 | 3,10 | 4,30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,4 GB; el modelo base Qwen3-8B requiere cargarse completo en memoria.
- VRAM estimada para el modelo base en FP16: en torno a 16 GB; en cuantización de 8 bits, alrededor de 8-9 GB; en 4 bits, en torno a 5-6 GB (estimaciones para Qwen3-8B, no publicadas por el autor).
- GPU recomendadas: las usadas en el entrenamiento fueron 2× NVIDIA L40S; para inferencia basta una GPU con al menos 16 GB en FP16 (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantización del modelo base.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules tributario=mangaba-ai/Mangaba-Tributario-8B`; también es viable con TGI o llama.cpp si se fusiona el adaptador con el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba Tributario 8B | Adaptador sobre Qwen3-8B | No disponible | Derecho tributario brasileño + RAG | Apache-2.0 (base) | Acceso mediante formulario |
| Qwen3-8B | 8B | No disponible en esta ficha | Generalista | Apache-2.0 | Abierto en Hugging Face |
| Modelos legales en portugués de dominio público | No disponible | No disponible | Variable | Variable | No disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin el fragmento correcto en la búsqueda, la calidad cae mucho; el rendimiento depende críticamente del recuperador y del corpus.
- Las normas infralegales y la jurisprudencia no forman parte de la base de conocimiento.
- No sustituye un dictamen profesional; el propio autor lo advierte en la model card.
- Solo responde en portugués de Brasil; no se documenta soporte multilingüe.
- El acceso está restringido mediante formulario con datos personales (nombre, empresa, cargo, correo, WhatsApp, país) y tratamiento conforme a la LGPD.
- La titularidad del ajuste se registra a nombre del fundador hasta la constitución de la empresa, lo que puede afectar a la claridad contractual en uso comercial.
- Riesgo de alucinación en citas cuando los fragmentos recuperados son ambiguos o incompletos, pese al 95-100 % de acierto reportado en la evaluación del autor.
- No se documentan sesgos específicos ni evaluaciones de seguridad independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Tributario-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio del autor: https://mangaba.ia.br
