# abhishek-tiwari-nitrr/insurellm-qwen2.5-1.5b-instruct

## Resumen

insurellm-qwen2.5-1.5b-instruct es un ajuste fino completo de Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el usuario abhishek-tiwari-nitrr, orientado a responder preguntas sobre seguros en India y otros paises (fundamentalmente Estados Unidos). El modelo no se plantea como un asistente generalista, sino como el componente generativo de un pipeline RAG: recibe extractos numerados de polizas, normativa y guias oficiales, y debe responder citandolos con la notacion `[n]` o rechazar la respuesta con la cadena exacta `INSUFFICIENT_CONTEXT` cuando los extractos no contienen la informacion.

El entrenamiento combina un ajuste de dominio sobre textos de seguros (pretraining adaptativo con replay de texto general para mitigar el olvido catastrofico) y un ajuste de instrucciones con pares pregunta-respuesta sinteticos generados por un profesor LLM, convertidos en ejemplos RAG con extractos distractores, ejemplos de rechazo y ejemplos closed-book. El resultado es un modelo de 1.543.714.304 parametros con licencia Apache 2.0, formato safetensors y un unico idioma declarado (ingles).

Su relevancia practica esta en el nicho: demuestra un patron reproducible de especializacion de un modelo pequeno (1.5B) para dominio regulado con comportamiento de citacion y abstención controlados, algo que los modelos base no garantizan de forma fiable. No obstante, el propio autor lo presenta con evaluacion de smoke test, no como benchmark, y el modelo tiene cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo del modelo base |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; el autor no la declara) |
| Tipos de cuantizacion | No disponible (no se publican variantes GGUF/AWQ/GPTQ en la informacion) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos: tamano del repositorio 3.1 GB, pipeline text-generation, compatible con text-generation-inference y endpoints, region US.

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atencion causal estandar, y aplica un ajuste fino completo (no LoRA ni adaptadores) en dos fases. La primera es un pretraining adaptativo al dominio sobre un corpus de documentos de seguros: wordings de polizas publicas, normativa y guias gubernamentales de India y Estados Unidos (IRDAI, HDFC Ergo, Tata AIG, New India, IFFCO Tokio, Bajaj, Go Digit, Canara HSBC, Medicare, FEHB, SFIP de inundacion, seguro agricola federal, entre otros). Para contrarrestar el olvido catastrofico se intercala replay de texto general procedente de FineWeb-Edu.

La segunda fase es un ajuste de instrucciones con datos sinteticos: un LLM profesor genera pares pregunta-respuesta a partir de las paginas de entrenamiento, y cada par se transforma en ejemplos RAG con extractos distractores, ejemplos de rechazo (para aprender la respuesta `INSUFFICIENT_CONTEXT`) y ejemplos closed-book. El formato de prompt es parte del contrato del modelo: system prompt fijo, extractos numerados desde 1 y pregunta, con instruccion explicita de citar en corchetes y de reproducir importes, plazos y condiciones literalmente. No se documentan innovaciones de decodificacion (decodificacion especulativa, atencion lineal) ni detalles de RLHF/DPO; el ajuste descrito es de tipo supervisado.

## Capacidades

- Generacion de texto extractiva y grounded: responde exclusivamente a partir de los extractos proporcionados, sin apoyarse en conocimiento parametrico cuando se usa el formato entrenado.
- Citacion de fuentes: inserta referencias `[n]` que apuntan al numero de extracto del prompt.
- Abstención controlada: devuelve exactamente `INSUFFICIENT_CONTEXT` cuando los extractos no contienen la respuesta, comportamiento entrenado explicitamente con ejemplos de rechazo.
- Fidelidad literal: instruido para citar importes, periodos y condiciones tal como aparecen escritos.
- Dominio asegurador: cobertura de salud, vida y pensiones, incendio y multirriesgo, viaje, automovil, inundacion (SFIP), Medicare, FEHB y seguro agricola, con foco en India y EE. UU.
- Conversacion multi-turno: el modelo base es instruct y acepta plantilla de chat, aunque el entrenamiento especifico se centra en el formato RAG de un turno.
- Tool calling / function calling: no documentado en la informacion disponible.
- Razonamiento multi-paso y agentes: no documentado; el diseno apunta a respuesta directa sobre extractos, no a planificacion.
- Multilingue: no; solo ingles declarado.
- Vision, audio, modo thinking: no disponibles.

## Casos de uso

- Atencion al cliente en aseguradoras: el modelo responde consultas sobre coberturas y condiciones a partir de los wordings recuperados por el retriever, citando el extracto concreto; el operador o el cliente puede verificar la fuente. Es adecuado porque el comportamiento de citacion esta entrenado y no emerge de forma fiable en el modelo base.
- Asistente interno para agentes de siniestros: integrado en una herramienta interna, permite consultar rapidamente clausulas de exclusiones, franquicias y plazos de declaracion sobre polizas de auto, hogar o viaje, reduciendo el tiempo de busqueda manual en documentos PDF extensos.
- Cumplimiento normativo en India: consultas sobre la Master Circular de salud de IRDAI y requisitos regulatorios, con abstención cuando la circular recuperada no cubre el supuesto, lo que evita respuestas inventadas en un contexto regulado.
- Soporte a la suscripcion de Medicare y FEHB en EE. UU.: explicacion de periodos de inscripcion, copagos y formularios estandar (SFIP dwelling y general property form) a partir de los documentos oficiales recuperados.
- Generacion de FAQs y resumenes de polizas: a partir de fragmentos de un wording nuevo, el modelo puede producir respuestas citadas que alimenten una base de conocimiento, con revision humana posterior.
- Validacion de pipelines RAG: por su tamano (1.5B) y su comportamiento de rechazo, sirve como componente barato para probar recuperadores y medir si los extractos contienen realmente la respuesta antes de escalar a un modelo mayor.
- Filtro de derivacion a humano: cuando devuelve `INSUFFICIENT_CONTEXT`, el sistema puede enrutar la consulta a un especialista, usando la abstención como senal operativa.

## Benchmarks y rendimiento

La unica evaluacion publicada es un smoke test sobre un conjunto QA pequeno del proyecto (`data/eval.jsonl`), con recall por palabras clave y perplejidad. No es un benchmark estandar y no se compara con otros modelos.

| Metrica | Valor |
|---|---|
| QA keyword recall, RAG | 0.78 |
| QA keyword recall, closed book | 0.16 |
| Perplejidad, insurance_val | 6.789 |
| Perplejidad, general_val | 9.876 |
| Bits per byte, insurance_val | 0.615 |
| Bits per byte, general_val | 0.705 |

La diferencia entre recall con RAG (0.78) y closed book (0.16) confirma que el modelo depende de los extractos y no de memoria parametrica, que es el comportamiento buscado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3,1 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB para contexto moderado.
- Cuantizacion: no se publican variantes GGUF, AWQ ni GPTQ; seria necesario generarlas a partir de los safetensors. En 8 bits cabria en torno a 1,6 GB de pesos y en 4 bits alrededor de 0,8 GB.
- GPU consumer: cabe con holgura en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; tambien en GPUs de 8 GB en fp16 con contexto corto.
- GPU de datacenter: A100, H100 y L4 sobredimensionadas para este tamano; el modelo esta pensado para despliegue de bajo coste.
- Opciones de despliegue: transformers (formato nativo documentado), text-generation-inference (el repo declara compatibilidad con endpoints), y previsiblemente llama.cpp/Ollama tras conversion a GGUF, aunque no se ofrece conversion oficial.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| insurellm-qwen2.5-1.5b-instruct | 1,54B | No disponible | Seguros India/EE. UU. con RAG y citacion | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | No disponible en esta ficha | Asistente general e instruct | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos medicos o financieros de ~1-3B afinados | Variable | Variable | Dominio vertical | Variable | Variable |

La comparacion relevante es con el modelo base: este ajuste anade el contrato de citacion y la abstención, a costa de perder generalidad y de un corpus de entrenamiento reducido. Frente a alternativas de dominio no se dispone de datos comparativos publicados; no disponible.

## Limitaciones y advertencias

- No es asesoramiento legal, financiero ni medico; el propio autor lo advierte. Los wordings cambian entre aseguradoras y con el tiempo, por lo que la respuesta debe contrastarse con el documento vigente.
- Entrenado sobre un conjunto pequeno de documentos en ingles, mayoritariamente de India y Estados Unidos; la cobertura de otros paises o idiomas es practicamente nula.
- Riesgo de alucinacion fuera del formato entrenado: si no se usa el system prompt y el layout exactos (extractos numerados, pregunta), el comportamiento de citacion y rechazo puede degradarse.
- Dependencia total del recuperador: un recall bajo del retriever produce `INSUFFICIENT_CONTEXT` aunque la respuesta exista en el corpus, o citas a extractos irrelevantes.
- Evaluacion insuficiente: recall por palabras clave sobre un conjunto pequeno no mide correccion factual, fidelidad de citas ni robustez ante distractores; no hay benchmarks estandar.
- Sesgos: no documentados por el autor; al derivar de Qwen2.5 y de un corpus regulatorio concreto, puede heredar sesgos del modelo base y del sesgo de seleccion documental (solo aseguradoras y reguladores incluidos).
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la exactitud de las respuestas en un dominio regulado recae en el integrador; conviene anadir revision humana en produccion.
- Modelo practicamente sin adopcion (0 descargas, 1 like) y sin mantenimiento documentado; no hay garantia de actualizaciones ni de soporte.
- El repositorio ocupa 3,1 GB para 1,54B parametros, coherente con pesos en precision alta, pero sin variantes cuantizadas oficiales que faciliten el despliegue en entornos limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhishek-tiwari-nitrr/insurellm-qwen2.5-1.5b-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de replay: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Master Circular de salud IRDAI 2024: https://mail.caalley.com/irda24/Master_Circular_on_Health_Insurance_Business_29052024.pdf
- Medicare and You: https://www.medicare.gov/publications/10050-Medicare-and-You.pdf
- SFIP dwelling form (CFR): https://www.govinfo.gov/content/pkg/CFR-2024-title44-vol1/pdf/CFR-2024-title44-vol1-part61-appA1.pdf
- SFIP general property form (CFR): https://www.govinfo.gov/content/pkg/CFR-2024-title44-vol1/pdf/CFR-2024-title44-vol1-part61-appA2.pdf
- Seguro agricola federal (CFR): https://www.govinfo.gov/content/pkg/CFR-2024-title7-vol6/pdf/CFR-2024-title7-vol6-sec457-8.pdf
- FEHB BCBS standard basic 2026: https://www.opm.gov/healthcare-insurance/healthcare/plan-information/plans/pdf/2026/brochures/71-005.pdf
