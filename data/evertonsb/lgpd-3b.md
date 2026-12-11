# evertonsb/lgpd-3b

## Resumen

lgpd-3b es un adaptador LoRA (PEFT) publicado por el desarrollador independiente evertonsb bajo el paraguas de la iniciativa IA SDK Brasil. Se monta sobre el modelo base SmolLM3-3B de Hugging Face y está especializado en responder consultas sobre la Ley General de Protección de Datos de Brasil (LGPD), el ECA Digital (Ley 15.211/2025) y normativa correlata, siempre citando la norma, el dispositivo concreto y el texto literal que sustenta la respuesta.

El modelo resuelve un problema muy acotado: dada una pregunta y hasta cinco fragmentos de texto legal proporcionados por el usuario, devuelve un objeto JSON con la respuesta y las citas correspondientes, o bien indica que los fragmentos no permiten responder. Con ello se evita la invención de artículos y se permite actualizar la normativa sin reentrenar, ya que el conocimiento relevante viaja en el contexto y no solo en los pesos.

La versión actual (v3, diciembre de 2026) incorpora preguntas coloquiales de ciudadano, preguntas de encuadre sí/no y una búsqueda con preguntas indexadas. Sobre el modelo base de 3.100 millones de parámetros se entrenaron únicamente 60 millones (adaptador de 242 MB), con contexto de entrenamiento de 5.120 tokens. La licencia es Apache 2.0 y el idioma soportado es exclusivamente portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre SmolLM3-3B; transformer decoder-only con adaptadores de bajo rango |
| Parametros totales | 3.100 millones (modelo base) |
| Parametros activos | no disponible (no es MoE); 60 millones entrenados en el adaptador |
| Longitud de contexto | 5.120 tokens de entrenamiento (contexto nativo del base no especificado en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere cargar el base SmolLM3-3B, revision a07cc9a04f16550a088caea529712d1d335b0ac1) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo aplicado sobre SmolLM3-3B, un transformer decoder-only de 3.100 millones de parámetros. El adaptador pesa 242 MB y entrena 60 millones de parámetros, lo que permite ajustar el comportamiento del base sin replicar los pesos completos. La integración se realiza con la librería PEFT: se carga el base en bfloat16 y se superpone el adaptador.

El entrenamiento se realizó sobre 8.825 ejemplos de pregunta-respuesta construidos a partir del texto oficial de 25 fuentes (LGPD, ECA Digital y Decreto 12.880/2026, Marco Civil da Internet, resoluciones y guías de la ANPD y Constitución Federal), con particiones separadas por dispositivo de origen: 6.460 de entrenamiento, 1.251 de validación y 1.114 de test. Cada ejemplo incluye cinco fragmentos de norma. La distribución del conjunto de entrenamiento es 5.334 ejemplos con apoyo en los fragmentos, 673 sin apoyo (el modelo debe declarar que no responden) y 453 fuera de alcance (debe rechazar). La v3 añadió 1.534 ejemplos, entre ellos 1.596 preguntas nuevas redactadas por agentes Claude simulando docentes a partir de 95 temas de tratamiento de datos, además de corregir 236 etiquetas de "sin apoyo". La innovación principal no es arquitectónica sino de formato: salida JSON estricta con citas literales y comportamiento explícito de abstención.

## Capacidades

- Generación de respuestas jurídicas en portugués sobre LGPD, ECA Digital, Marco Civil da Internet, resoluciones de la ANPD y normativa correlata.
- Salida estructurada en JSON con los campos `resposta` y `citacoes`, donde cada cita incluye `fonte`, `dispositivo` y `trecho` literal.
- Citación verificable: reproduce el texto exacto de la norma a partir de los fragmentos recibidos, lo que reduce la invención de artículos.
- Abstención controlada: indica que los fragmentos no responden a la pregunta en lugar de improvisar.
- Rechazo de preguntas fuera de alcance temático.
- Comprensión de preguntas coloquiales de ciudadano que no nombran la ley explícitamente (incorporado en v3).
- Preguntas de encuadre sí/no.
- Procesamiento de hasta cinco fragmentos normativos por consulta dentro de una ventana de 5.120 tokens.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido según la información disponible.

## Casos de uso

- Asistente legal de primera línea para ciudadanos: el modelo responde en JSON con la norma y el artículo aplicable a partir de fragmentos recuperados, lo que permite construir un chat que muestre siempre la fuente y el texto literal junto a la respuesta.
- Componente de generación en un pipeline RAG jurídico: se integra como paso final tras un recuperador que seleccione los cinco fragmentos normativos pertinentes; el modelo cita únicamente a partir de ellos y declara la ausencia de apoyo cuando la recuperación falla.
- Revisión de avisos de privacidad y políticas de datos: dado el texto de la LGPD y de las guías de la ANPD como fragmentos, el modelo puede señalar el dispositivo que respalda o contradice cada cláusula de un documento.
- Formación interna en protección de datos: con preguntas coloquiales indexadas, sirve para un chatbot de capacitación que responde dudas de empleados citando la norma, sin necesidad de un jurista presente.
- Triaje de consultas en departamentos de compliance: clasifica y responde consultas recurrentes sobre bases legales, datos sensibles o tratamiento de datos de menores, derivando al equipo legal solo los casos que el modelo marca como no cubiertos por los fragmentos.
- Verificación de respuestas generadas por otros sistemas: al exigir citas literales y abstención explícita, puede usarse como comprobador de que una respuesta jurídica está respaldada por el texto normativo recuperado.
- Prototipado rápido en entornos con recursos limitados: al ser un adaptador de 242 MB sobre un base de 3B, se puede desplegar en una única GPU de consumo para demos y pruebas de concepto de productos legales en portugués.

## Benchmarks y rendimiento

| Version | Fecha | Casos de test | Acierto |
|---|---|---|---|
| v3 (actual) | 10/12/2026 | 813 casos compartidos con v2 | 84,4 % |
| v3 (actual) | 10/12/2026 | 1.114 casos del test nuevo | 78,3 % |
| v2 | 09/12/2026 | 826 casos | 84,4 % |
| v1 | 25/11/2026 | 826 casos | 81,7 % |

Datos adicionales reportados para v2: 5 % de acierto sin fragmentos frente a 84,4 % con fragmentos; la tasa de rechazo indebido bajó del 9,2 % al 4,7 % entre v1 y v2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base de 3B en bfloat16 requiere aproximadamente 6-7 GB de pesos; en cuantización de 8 bits alrededor de 4 GB y en 4 bits alrededor de 2,5-3 GB, más el adaptador (242 MB) y el espacio de activaciones y caché KV para 5.120 tokens.
- GPU recomendadas: A100 o H100 para despliegues con concurrencia alta; RTX 4090, RTX 3090 o L4 para servicio individual en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16 (RTX 3070/4060 Ti en adelante) y en tarjetas de 6 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers con PEFT (flujo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI y llama.cpp/Ollama previa conversión del base y fusión del adaptador a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lgpd-3b | 3,1 B (60 M entrenados) | 5.120 tokens de entrenamiento | LGPD y ECA Digital, salida JSON con citas | Apache 2.0 | Hugging Face (adaptador PEFT) |
| SmolLM3-3B (base) | 3,1 B | no disponible en la informacion | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Modelos legales en portugués de propósito general | no disponible | no disponible | Consulta jurídica genérica | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas legales específicas en la información proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente fragmentos normativos en el prompt: sin ellos el acierto cae al 5 % (medido en v2), por lo que no es un modelo de conocimiento jurídico autónomo.
- La calidad depende de la recuperación: para preguntas coloquiales, la búsqueda solo por fragmentos rinde mucho peor que la búsqueda con preguntas indexadas del Space oficial.
- El conocimiento refleja las versiones normativas capturadas en noviembre de 2026; reformas posteriores no están en los pesos, aunque pueden incorporarse vía fragmentos.
- No constituye asesoramiento jurídico: las respuestas deben ser revisadas por la persona responsable del caso.
- Idioma limitado al portugués; no se documenta soporte de otras lenguas.
- Riesgo de alucinación residual: el 78,3 % de acierto en el test nuevo implica que aproximadamente una de cada cinco respuestas es incorrecta, y la tasa de rechazo indebido en v2 era del 4,7 %.
- Sesgos: no documentados por el autor en la información disponible; al entrenarse con preguntas generadas por agentes Claude, puede heredar sesgos de formulación de esos datos sintéticos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución y cumplirse también la licencia del modelo base SmolLM3-3B.
- Para producción conviene fijar la revisión del base (a07cc9a04f16550a088caea529712d1d335b0ac1) y la del adaptador, y validar el comportamiento de abstención con un conjunto propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/evertonsb/lgpd-3b
- Dataset de entrenamiento: https://huggingface.co/datasets/evertonsb/lgpd-3b-dataset
- Demo chat: https://huggingface.co/spaces/evertonsb/lgpd-3b-chat
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Iniciativa IA SDK Brasil: https://iasdkbr.org/
