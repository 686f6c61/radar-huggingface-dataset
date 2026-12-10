# mradermacher/AQLight-GGUF

## Resumen

AQLight es un modelo de lenguaje especializado en la generación de consultas SQL a partir de lenguaje natural (text-to-SQL), afinado mediante LoRA sobre una base Qwen2 de 7.000 millones de parámetros. Lo desarrolla el autor bhnoc y está orientado a dialectos y entornos concretos: Trino, Presto, AWS Athena y el lenguaje de consulta de Zeek/Corelight para análisis de seguridad de red. La versión que aquí se documenta es la cuantización GGUF realizada por mradermacher, que permite ejecutar el modelo en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de traducir preguntas en inglés a SQL ejecutable sobre catálogos de datos y eventos de red, un caso de uso frecuente en equipos de analítica y de operaciones de seguridad (SOC). Su relevancia radica en que combina un tamaño moderado (7,6 mil millones de parámetros) con una especialización vertical, lo que permite desplegarlo en infraestructura modesta sin renunciar a la precisión en dominios técnicos.

La ficha se centra en la versión GGUF, que incluye cuantizaciones estáticas desde Q2_K hasta f16, con licencia Apache 2.0 y soporte únicamente para inglés. No se dispone de información pública sobre la longitud de contexto del modelo base ni sobre resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2) con adaptador LoRA fusionado |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors (modelo base original) |

## Arquitectura y entrenamiento

El modelo base es Qwen2, un transformer decoder-only con atención causal estándar y normalización RMSNorm, sobre el que se aplicó un ajuste fino mediante LoRA (Low-Rank Adaptation) para especializarlo en text-to-SQL. El adaptador se fusiona con los pesos base, dando lugar a un modelo denso de 7,6 mil millones de parámetros. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La especialización cubre dialectos SQL de motores analíticos (Trino, Presto, AWS Athena) y el lenguaje de consulta de Zeek/Corelight, utilizado para interrogar registros de tráfico de red. Esta orientación vertical sugiere un dataset de entrenamiento compuesto por pares pregunta-SQL en esos dominios, aunque no se especifican sus proporciones. Las cuantizaciones GGUF son estáticas (no ponderadas por imatrix), generadas con la herramienta de mradermacher a partir del modelo en safetensors.

## Capacidades

- Generación de consultas SQL a partir de instrucciones en lenguaje natural para Trino, Presto y AWS Athena.
- Generación de consultas en el lenguaje de Zeek/Corelight para análisis de eventos de red y seguridad.
- Conversación multi-turno (el modelo está etiquetado como conversacional).
- Razonamiento técnico orientado a esquemas de datos y sintaxis SQL.
- No se documentan capacidades de tool calling ni de function calling.
- No se documentan capacidades de agente ni de razonamiento multi-paso autónomo.
- Soporte multilingüe limitado al inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Generación de consultas para equipos de analítica de datos: un analista escribe en inglés una pregunta sobre un catálogo y el modelo devuelve la sentencia SQL compatible con Trino o Presto, reduciendo el tiempo de escritura manual de consultas complejas.
- Automatización de informes en AWS Athena: integrado en un pipeline que traduce preguntas de negocio a consultas Athena, el modelo permite construir cuadros de mando que se actualizan con lenguaje natural sin intervención de un ingeniero de datos.
- Análisis de seguridad en un SOC: el modelo traduce preguntas sobre tráfico de red a consultas Zeek/Corelight, lo que permite a analistas de seguridad interrogar registros de conexiones y DNS sin dominar la sintaxis del motor.
- Asistente para ingenieros de datos noveles: al estar especializado en dialectos concretos, sirve como herramienta de aprendizaje que muestra la consulta equivalente a una descripción funcional.
- Generación de consultas en pruebas y entornos de desarrollo: el modelo puede producir consultas de ejemplo para validar esquemas y pipelines antes de desplegarlos en producción.
- Chatbot interno de soporte a analistas: gracias a su naturaleza conversacional, puede mantener un diálogo para refinar una consulta a partir de correcciones sucesivas del usuario.
- Documentación y explicación de consultas: aunque no es su función principal, el modelo puede reformular en inglés el propósito de una consulta SQL existente para facilitar su revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~3,1 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB; Q8_0 ~8,2 GB; f16 ~15,3 GB.
- GPU recomendadas: para cuantizaciones Q4 y Q5 basta una GPU de consumo con 8 GB de VRAM (RTX 3060, RTX 4060, RTX 3070). Para Q8_0 se recomienda 12 GB o más (RTX 4070 Ti, RTX 4080). Para f16 se requiere una GPU de 16-24 GB (RTX 4090, A100 40 GB) o bien dividir el modelo entre varias GPU.
- Cabe en GPU de consumo: sí, en la mayoría de cuantizaciones (Q2 a Q6) con 6-8 GB de VRAM; Q8_0 requiere 12 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El modelo base también puede servirse con vLLM o TGI si se usa el formato safetensors original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| AQLight (esta ficha) | 7,6 mil millones | No disponible | Text-to-SQL (Trino, Presto, Athena, Zeek) | Apache 2.0 | GGUF, safetensors |
| Qwen2-7B-Instruct | 7,6 mil millones | 32.768 tokens (según model card pública de Qwen) | Propósito general | Apache 2.0 | safetensors, GGUF |
| CodeQwen1.5-7B | 7 mil millones | 64.000 tokens (según model card pública) | Código y SQL | Apache 2.0 | safetensors, GGUF |
| SQLCoder-7B | 7 mil millones | No disponible | Text-to-SQL genérico | CC BY-SA 4.0 | safetensors, GGUF |

La comparativa con Qwen2-7B-Instruct y CodeQwen1.5-7B se basa en datos públicos de sus model cards; los valores de contexto de AQLight y SQLCoder-7B no están disponibles en la información proporcionada. AQLight destaca por su especialización en dialectos concretos (Trino, Presto, Athena, Zeek) frente a la orientación generalista de los otros modelos.

## Limitaciones y advertencias

- El modelo solo soporta inglés; las preguntas en castellano u otros idiomas pueden degradar la calidad de las consultas generadas.
- Riesgo de alucinación en la sintaxis SQL: puede inventar funciones, tablas o cláusulas no existentes en el motor de destino, por lo que las consultas deben validarse antes de ejecutarse en producción.
- La longitud de contexto no está documentada, lo que impide planificar su uso con esquemas de datos extensos o conversaciones largas.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar la exactitud de la sintaxis generada; se recomienda Q4_K_M o superior para uso en producción.
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su integración en pipelines autónomos sin validación previa.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen2 y el adaptador original pueden tener condiciones adicionales que conviene revisar en sus respectivas model cards.
- No hay información pública sobre sesgos específicos del ajuste fino; al tratarse de un modelo especializado en dominios técnicos, su comportamiento fuera de esos dominios no está caracterizado.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/AQLight-GGUF
- Modelo base original: https://huggingface.co/bhnoc/AQLight
- Página de resumen de cuantizaciones de mradermacher: https://hf.tst.eu/model#AQLight-GGUF
- Repositorio de peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa patrocinadora de las cuantizaciones: https://www.nethype.de/
