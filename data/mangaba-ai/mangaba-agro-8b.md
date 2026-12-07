# mangaba-ai/Mangaba-Agro-8B

## Resumen

Mangaba Agro 8B es un adaptador LoRA desarrollado por Mangaba AI sobre el modelo base Qwen/Qwen3-8B, especializado en derecho agrario y ambiental brasileño. El modelo responde en portugués de Brasil a preguntas sobre el Código Forestal, la política agrícola, el crédito rural, la Cédula de Producto Rural (CPR), la Ley del Agro y la Ley de Agrotóxicos, citando el artículo y la norma concreta a partir de fragmentos recuperados de la base de búsqueda.

El adaptador se entrena en dos etapas: primero con pares pregunta-respuesta generados por artículo, y después con preguntas acompañadas de fragmentos recuperados (incluyendo distractores similares), para que el modelo aprenda a responder exclusivamente a partir del contexto recuperado y a citar la etiqueta exacta del artículo. El sistema completo combina el adaptador con un corpus de búsqueda (`busca/corpus/`) que contiene el texto vigente de las normas del Planalto y embeddings bge-m3.

El modelo es relevante para el sector agropecuario brasileño porque aborda un nicho normativo muy específico donde los modelos generalistas alucinan con frecuencia: según la evaluación del autor, Qwen3-8B sin búsqueda obtiene un 0% de respuestas correctas en el conjunto de 60 preguntas, mientras que el sistema completo alcanza un 77%. La licencia del adaptador es Apache-2.0, aunque el acceso está sujeto a un formulario de registro (gated) gestionado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el repositorio contiene safetensors del adaptador; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | pt (portugues de Brasil) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |
| Rango LoRA | r=32, alpha=64, en todas las proyecciones lineales |
| Modelo base | Qwen/Qwen3-8B |
| Fecha de creacion | 2026-10-20 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El ajuste LoRA utiliza rango 32 y alpha 64 en todas las proyecciones lineales del modelo base. El entrenamiento se realizo en dos etapas: la primera, durante 3 epocas, con preguntas y respuestas generadas por artículo y recuperacion del texto de cada artículo por su numero; la segunda, durante 1 epoca, con la pregunta acompanada de fragmentos recuperados, mezclando el dispositivo correcto con fragmentos parecidos, lo que ensena al modelo a responder a partir de los fragmentos y a citar la etiqueta exacta del artículo.

El entrenamiento se ejecuto en dos GPU NVIDIA L40S en servidores de Mangaba AI en Brasil. La base de conocimiento cubre el texto vigente del Planalto recolectado el 19/10/2026: Ley 12.651/2012 (Codigo Forestal), Ley 8.171/1991 (Politica Agricola), Ley 4.829/1965 (Credito Rural), Ley 8.929/1994 (CPR), Ley 13.986/2020 (Ley del Agro) y Ley 14.785/2023 (Agrotoxicos). El pipeline de recuperacion emplea bge-m3 y bge-reranker-v2-m3 de BAAI. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil sobre legislacion agraria y ambiental.
- Respuesta fundamentada en contexto recuperado (RAG): el modelo cita el artículo y la norma exacta a partir de los fragmentos proporcionados.
- Razonamiento sobre normativa especifica: Codigo Forestal, politica agricola, credito rural, CPR, Ley del Agro y agrotoxicos.
- Citacion estructurada de dispositivos legales (numero de artículo y norma).
- Integracion con pipelines de recuperacion mediante embeddings bge-m3 y reranker bge-reranker-v2-m3.
- Modo de pensamiento desactivable: el autor recomienda `chat_template_kwargs={"enable_thinking": false}` en el despliegue con vLLM.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Consulta de productores rurales: un productor pregunta por las obligaciones de reserva legal en su propiedad y el sistema recupera los artículos del Codigo Forestal aplicables; el modelo responde citando el artículo exacto, lo que permite verificar la respuesta contra el texto oficial.
- Atencion a cooperativas agrarias: las cooperativas gestionan dudas recurrentes sobre credito rural y CPR; el adaptador responde en portugues de Brasil con citas normativas, reduciendo el tiempo de busqueda manual en el texto legal.
- Asistencia a agronomos: consultas sobre requisitos de la Ley de Agrotoxicos (Ley 14.785/2023) y su aplicacion en la practica; el modelo cita el dispositivo concreto a partir de los fragmentos recuperados.
- Analisis en bancos de credito rural: evaluacion de documentacion y garantias vinculadas a la CPR (Ley 8.929/1994) y la Ley del Agro (Ley 13.986/2020), con respuestas trazables a la norma.
- Sistemas RAG internos de despachos y departamentos juridicos: el adaptador se integra como generador final de un pipeline de recuperacion sobre el corpus del Planalto, mejorando la calidad de la respuesta frente al modelo base sin ajuste (77% frente a 50% de respuestas correctas con busqueda).
- Formacion y divulgacion: explicacion de conceptos de politica agricola (Ley 8.171/1991) a tecnicos y estudiantes, con citas que permiten ampliar la consulta en el texto oficial.
- Evaluacion comparativa de sistemas RAG legales: el modelo sirve como referencia para medir el impacto del ajuste supervisado sobre un modelo base en tareas de respuesta fundamentada con citas.

## Benchmarks y rendimiento

Evaluacion del autor sobre 60 preguntas fuera del conjunto de entrenamiento, con un juez denominado Mangaba Titan 122B:

| Metrica | Qwen3-8B sin busqueda | Qwen3-8B + busqueda | Mangaba Agro 8B + busqueda |
|---|---|---|---|
| Respuesta correcta (nota 5 de contenido) | 0% | 50% | 77% |
| Correcta y con el articulo exacto | 0% | 35% | 73% |
| Cita el articulo correcto | 5% | 85% | 80% |
| Cita la norma correcta | 28% | 100% | 97% |
| Nota media de contenido (1-5) | 1,03 | 3,50 | 4,27 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre Qwen3-8B, los requisitos son los del modelo base (aproximadamente 16 GB en FP16, menos con cuantizacion de 8 o 4 bits, aunque estos valores no los proporciona el autor).
- GPU recomendadas por el autor: el entrenamiento se realizo en 2x NVIDIA L40S; para inferencia se propone vLLM sobre GPU, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; depende del modelo base y de la cuantizacion elegida.
- Despliegue recomendado: `vllm serve Qwen/Qwen3-8B --enable-lora --max-lora-rank 32 --lora-modules agro=mangaba-ai/Mangaba-Agro-8B`, con `chat_template_kwargs={"enable_thinking": false}`.
- Requiere un pipeline de recuperacion externo (corpus `busca/corpus/` con embeddings bge-m3) para funcionar segun lo evaluado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Acceso |
|---|---|---|---|---|---|
| Mangaba Agro 8B | 8B (adaptador LoRA) | no disponible | Legislacion agraria brasilena con RAG | apache-2.0 | Gated (formulario) |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Proposito general | apache-2.0 | Abierto |
| Modelos legales brasilenos especializados | no disponible | no disponible | Dominio juridico general | no disponible | no disponible |

La comparacion directa con otros adaptadores legales brasilenos no esta disponible en la informacion proporcionada. El autor unicamente compara contra el modelo base Qwen3-8B, con y sin busqueda.

## Limitaciones y advertencias

- Dependencia critica del recuperador: sin el fragmento correcto en la busqueda, la calidad cae drasticamente, segun el propio autor.
- Cobertura limitada: solo cubre seis normas federales; las normas infralegales y la jurisprudencia no forman parte de la base.
- No sustituye el parecer de un profesional: el autor lo indica explicitamente en la model card y en el formulario de acceso.
- Riesgo de alucinacion fuera del contexto recuperado: el ajuste ensena a responder a partir de fragmentos, pero no elimina el riesgo cuando la recuperacion falla o el fragmento es ambiguo.
- Idioma unico: solo portugues de Brasil; no se ha evaluado su comportamiento en otros idiomas.
- Acceso restringido: el repositorio es gated y requiere registro con datos personales (nombre, empresa, cargo, correo, WhatsApp, pais y uso previsto), tratados conforme a la LGPD.
- Titularidad en transicion: Mangaba AI esta en constitucion y la titularidad figura a nombre del fundador, Dheiver Santos, hasta la apertura del CNPJ.
- Sin datos publicos de benchmarks estandar ni de latencia/throughput, lo que dificulta la comparacion objetiva con alternativas.
- La evaluacion la realiza un juez propio del autor (Mangaba Titan 122B), lo que introduce un posible sesgo de evaluacion no independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Agro-8B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Sitio de Mangaba AI: https://mangaba.ia.br
- Repositorio de embeddings bge-m3 (BAAI): no disponible en la informacion proporcionada
- Repositorio de reranker bge-reranker-v2-m3 (BAAI): no disponible en la informacion proporcionada
- Paper o blog tecnico del modelo: no disponible en la informacion proporcionada
