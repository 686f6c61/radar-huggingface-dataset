# gabinJang/wku-chatbot-run03

## Resumen
`gabinJang/wku-chatbot-run03` es un modelo derivado de `Qwen/Qwen2.5-0.5B-Instruct` ajustado mediante LoRA para responder en coreano a preguntas sobre la Universidad de Wonkwang (WKU) generando respuestas breves en formato JSON con campos `answers`, `sources` y `abstain`. El modelo se integra en un harness de chatbot academico (`src/student_bot`) que le envia la pregunta junto con documentos de referencia recuperados, de modo que la respuesta debe apoyarse en ese contexto y citar las fuentes utilizadas.

El ajuste se realizo sobre 55 ejemplos de entrenamiento derivados de 56 preguntas (32 de tipo fact, 5 composite y 19 unknown), con LoRA de rango 16 sobre 7 capas lineales, fusionado con el modelo base y convertido a GGUF en f16 (994 MB). El modelo esta pensado para un caso de uso muy acotado: responder preguntas factuales sobre una institucion concreta, abstenerse cuando la respuesta no esta en el corpus y devolver siempre JSON valido con identificadores de fuente.

Su relevancia es limitada fuera de ese dominio: se trata de un ajuste experimental de bajo coste (entrenamiento en CPU, 1924 segundos, 3 epocas, loss media 0.1103) que ilustra el patron de "modelo pequeno + LoRA + RAG estructurado" para tareas de extraccion factual con citas verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) con adaptadores LoRA fusionados |
| Parametros totales | No disponible (el modelo base Qwen2.5-0.5B-Instruct tiene 0.5B; el ajuste LoRA se fusiona y no anade parametros en inferencia) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF en f16 (994 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`wku-run-03.gguf`, sha256 `f673b67235cea3a484c39857447c5e4c75691d9134f1883e709740615795af30`) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct` (revision `7ae557604adf67be50417f59c2c2f167def9a775`) y aplica un ajuste LoRA de rango 16 sobre 7 capas lineales. Tras el entrenamiento, los adaptadores se fusionan con el modelo base y el resultado se convierte a GGUF en precision f16. El proceso se ejecuto en CPU durante 1924 segundos, con 3 epocas (42 pasos), tasa de aprendizaje 0.0002 y una loss media final de 0.1103.

El conjunto de entrenamiento consta de 55 ejemplos (se excluyo train-25) construidos a partir de 56 preguntas: 32 de tipo fact, 5 composite y 19 unknown. Los ejemplos provienen de 40 preguntas de ejemplo del marco del curso, ampliadas con 16 preguntas adicionales fundamentadas en el corpus de referencia (8 unknown en run-02 y 8 fact en run-03 sobre espiritu fundacional, codigo postal y anos). Los borradores de las preguntas adicionales se generaron con una herramienta de IA (Claude) y fueron verificados manualmente contra el corpus. Las preguntas de validacion y las 20 preguntas publicas se excluyeron explicitamente del entrenamiento.

## Capacidades
- Generacion de texto en coreano orientada a preguntas factuales sobre la Universidad de Wonkwang.
- Salida estructurada en JSON con los campos `answers` (lista de cadenas), `sources` (lista de identificadores de documento) y `abstain` (booleano).
- Respuesta a preguntas de tipo fact (un unico dato), composite (varios datos en una misma pregunta) y unknown (debe abstenerse cuando la respuesta no esta en el corpus).
- Uso de contexto recuperado: el harness envia la pregunta junto con documentos de referencia, y el modelo debe citar los identificadores correspondientes.
- Capacidad de abstenerse (`abstain: true`) cuando la pregunta no puede responderse con el corpus, aunque en la practica esta capacidad es debil (ver benchmarks).
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso
- Chatbot de informacion institucional universitaria: el modelo responde preguntas frecuentes sobre ubicacion, historia, simbolos y servicios de la Universidad de Wonkwang, devolviendo JSON con la respuesta y las fuentes citadas, lo que permite al harness validar y mostrar la procedencia de cada dato.
- Sistema de preguntas y respuestas con citas verificables: al obligar al modelo a emitir `sources`, un pipeline posterior puede comprobar que cada respuesta esta respaldada por un documento del corpus, descartando respuestas sin fuente valida.
- Evaluacion academica de tecnicas de ajuste: el modelo sirve como caso de estudio reproducible de LoRA + GGUF sobre un modelo de 0.5B entrenado en CPU, con metricas detalladas de fallo por tipo (fact, composite, unknown).
- Prototipo de asistente para preguntas de tipo composite: el modelo maneja preguntas que requieren varios datos simultaneos (por ejemplo, telefono y URL, o ano de fundacion y religion), aunque con perdida de exactitud en algunos casos.
- Deteccion de preguntas fuera de dominio: el campo `abstain` permite marcar preguntas cuya respuesta no esta en el corpus, util como filtro previo en un sistema RAG mas amplio (aunque su fiabilidad es limitada).
- Integracion en Ollama: el GGUF se probo con Ollama 0.40.21, por lo que puede desplegarse localmente como endpoint conversacional para pruebas de integracion del harness `src/student_bot`.

## Benchmarks y rendimiento
Evaluacion con el corrector de la semana 14 (escala 0-100) sobre dos conjuntos de 20 preguntas:

| Conjunto | Preguntas | Total | fact | composite | unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 74.00 | 83.33 | 70.00 | 50.00 |
| public | 20 | 72.50 | 89.44 | 69.17 | 25.00 |

Desglose de fallos en valid:

| Tipo de fallo | Preguntas | IDs | Puntos perdidos | Impacto en media |
|---|---:|---|---:|---:|
| Timeout | 0 | - | 0.00 | 0.00 |
| Error de ejecucion | 0 | - | 0.00 | 0.00 |
| Error de formato | 0 | - | 0.00 | 0.00 |
| Responde cuando deberia abstenerse | 2 | valid-18, valid-20 | 200.00 | 10.00 |
| Rechaza cuando podria responder | 0 | - | 0.00 | 0.00 |
| Omision factual o respuesta innecesaria | 3 | valid-01, valid-05, valid-15 | 300.00 | 15.00 |
| Fuente omitida o innecesaria | 3 | valid-13, valid-14, valid-16 | 20.00 | 1.00 |

Desglose de fallos en public:

| Tipo de fallo | Preguntas | IDs | Puntos perdidos | Impacto en media |
|---|---:|---|---:|---:|
| Timeout | 0 | - | 0.00 | 0.00 |
| Error de ejecucion | 0 | - | 0.00 | 0.00 |
| Error de formato | 0 | - | 0.00 | 0.00 |
| Responde cuando deberia abstenerse | 3 | public-17, public-18, public-20 | 300.00 | 15.00 |
| Rechaza cuando podria responder | 0 | - | 0.00 | 0.00 |
| Omision factual o respuesta innecesaria | 3 | public-01, public-13, public-14 | 180.00 | 9.00 |
| Fuente omitida o innecesaria | 6 | public-07, public-09, public-13, public-14, public-15, public-16 | 70.00 | 3.50 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- El artefacto publicado es un GGUF en f16 de 994 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM libre; en CPU tambien es viable.
- GPU recomendadas: no se especifican; por tamano del modelo, cualquier RTX 3060 o superior, o incluso GPUs integradas, es suficiente. El entrenamiento se realizo en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 20/30/40, GTX 16xx) y en Apple Silicon.
- Opciones de despliegue: Ollama (probado con version 0.40.21), llama.cpp y cualquier runtime compatible con GGUF. Tambien es posible cargar el modelo base con los adaptadores LoRA en frameworks como transformers o vLLM, aunque el autor publica el resultado fusionado en GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gabinJang/wku-chatbot-run03 | 0.5B (base) + LoRA fusionado | No disponible | QA factual sobre WKU en coreano, salida JSON | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | No disponible | Chat generalista multilingue | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Otros ajustes LoRA de Qwen2.5-0.5B para dominios concretos | 0.5B | No disponible | Especificos por dominio | Variable (habitualmente Apache 2.0) | Hugging Face |

La comparativa con alternativas de la misma categoria es limitada: el modelo es un ajuste de nicho con evaluacion propia (corrector de la semana 14) y no hay resultados comparables con modelos generalistas en benchmarks estandar.

## Limitaciones y advertencias
- Riesgo alto de alucinacion en preguntas fuera del corpus: en el conjunto public, 3 de 20 preguntas unknown recibieron respuesta en lugar de abstenerse, con una puntuacion de 25.00 en esa categoria.
- Confusion entre entidades geograficas y simbolicas: el modelo responde "Iksan-si" cuando se pide la provincia ("Jeonbuk") y confunde conceptos como "espiritu fundacional" con lemas ("jideok gyeomsu", "do-ui silcheon").
- Omision de fuentes: en 6 de 20 preguntas publicas se cita una fuente incompleta o incorrecta, lo que degrada la trazabilidad.
- Dominio muy restringido: solo coreano y solo contenido de la Universidad de Wonkwang; no es un modelo generalista.
- Entrenamiento con datos generados parcialmente por IA (Claude) y verificados manualmente, con solo 55 ejemplos: la cobertura es minima y el sobreajuste a las preguntas de ejemplo es probable.
- El harness envia la pregunta junto con documentos recuperados; el modelo no es autonomo para recuperar informacion por si mismo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct impone sus propios terminos (tambien Apache 2.0), que deben respetarse.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; el dato fiable es el tamano del GGUF (994 MB).
- No hay informacion sobre sesgos, latencia, throughput ni comportamiento fuera del dominio de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gabinJang/wku-chatbot-run03
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
