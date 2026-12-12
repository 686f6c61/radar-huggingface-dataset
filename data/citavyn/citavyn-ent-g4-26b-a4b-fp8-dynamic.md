# citavyn/Citavyn-Ent-G4-26B-A4B-FP8-dynamic

## Resumen

Citavyn-Ent-G4-26B-A4B-FP8-dynamic es un checkpoint cuantizado en FP8 dinámico derivado del modelo base google/gemma-4-26B-A4B-it, publicado por el usuario citavyn. Se trata de un ajuste de dominio orientado a flujos de trabajo empresariales: generación aumentada por recuperación (RAG) con fundamentación en fuentes, consultas SQL de solo lectura, uso de herramientas (tool calling) y cumplimiento normativo en entornos nigerianos y globales. El modelo se distribuye como checkpoint listo para producción en vLLM, cuantizado con la librería compressed-tensors.

El modelo base es una arquitectura de mezcla de expertos (MoE) con 25.805.936.206 parámetros totales, de los cuales aproximadamente 4.000 millones están activos por token (según el sufijo A4B de su denominación). El ajuste se realizó sobre el conjunto de datos Citavyn Pilot v1 (train_pilot_v1.jsonl, con hash SHA-256 6261e7262d31...), y según la model card superó las seis puertas de promoción internas del Model-Layer de Citavyn.

Su relevancia actual radica en que combina un modelo base de última generación con una cuantización FP8 dinámica que reduce el coste de inferencia en producción, manteniendo la licencia Apache 2.0 del modelo original. Está pensado para equipos que despliegan asistentes empresariales con requisitos de trazabilidad y cumplimiento, aunque su único idioma declarado es el inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en Gemma 4 (google/gemma-4-26B-A4B-it) |
| Parámetros totales | 25.805.936.206 |
| Parámetros activos | Aproximadamente 4.000 millones por token (según el sufijo A4B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 dinámico (compressed-tensors); otros formatos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint cuantizado FP8, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mezcla de expertos de Gemma 4 en su variante de 26B totales con 4B activos. La cuantización se realizó en FP8 con esquema dinámico mediante la librería compressed-tensors, lo que implica que los factores de escala se calculan en tiempo de ejecución por lote, en lugar de fijarse estáticamente. Este formato está optimizado para el motor de inferencia vLLM y reduce la huella de memoria frente a los pesos en BF16.

El ajuste de dominio se entrenó sobre el conjunto Citavyn Pilot v1 (train_pilot_v1.jsonl, SHA-256 6261e7262d31...), orientado a RAG fundamentado, SQL de solo lectura, tool calling y flujos de cumplimiento normativo. La model card indica que el modelo superó las seis puertas de promoción del Model-Layer de Citavyn, aunque no se detallan los criterios de cada puerta, el número de tokens de entrenamiento ni la composición exacta del dataset. Tampoco se especifica si hubo RLHF, DPO u otras fases de alineación posteriores al ajuste supervisado.

## Capacidades

- Generación de texto conversacional en inglés con soporte multi-turno.
- RAG fundamentado: respuestas ancladas a documentos recuperados, orientado a reducir alucinaciones en contextos empresariales.
- Generación de consultas SQL de solo lectura para interacción con bases de datos.
- Tool calling / function calling para integración con sistemas externos.
- Razonamiento multi-paso orientado a agentes y flujos de trabajo automatizados.
- Flujos de cumplimiento normativo en contextos nigerianos y globales.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades de visión, audio o modo de razonamiento explícito (etiquetas think): no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés con recuperación de documentos internos, manteniendo las respuestas ancladas a fuentes corporativas y reduciendo respuestas inventadas.
- Asistente interno de conocimiento empresarial: integrado en un pipeline RAG, responde preguntas sobre políticas, procedimientos y documentación interna citando las fuentes recuperadas.
- Consultas SQL de solo lectura: permite a usuarios no técnicos formular preguntas en lenguaje natural que el modelo traduce a consultas SQL restringidas a lectura, adecuado para paneles de analítica internos con control de acceso.
- Automatización de flujos de cumplimiento: apoya la revisión de procesos normativos nigerianos y globales, generando resúmenes y comprobaciones sobre documentación regulatoria.
- Agentes de back-office con tool calling: orquesta llamadas a APIs internas (gestión de tickets, consulta de estado de pedidos) en flujos multi-paso, aprovechando su soporte de function calling.
- Despliegue en producción con vLLM: el checkpoint FP8 dinámico está preparado para servirse en vLLM, lo que facilita el escalado horizontal en clústeres con GPU y reduce el coste por token frente a la versión en BF16.
- Generación de informes internos: redacción de resúmenes y borradores a partir de datos recuperados, con trazabilidad hacia las fuentes citadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado en FP8, los pesos ocupan aproximadamente 26 GB (25,8 mil millones de parámetros a 1 byte por parámetro), más overhead de activaciones, caché KV y escalas. Se estima un mínimo de 32-40 GB de VRAM para contexto corto, y 48-80 GB para contextos largos (estimación propia, no confirmada por el autor).
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o L40S (48 GB) para producción; A100 40 GB podría ser insuficiente con contextos largos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin offloading o paralelismo; sería necesario tensor parallelism entre varias GPU o cuantizaciones adicionales no publicadas.
- Opciones de despliegue: vLLM es el motor objetivo declarado (formato compressed-tensors FP8 dinámico). Otros motores como llama.cpp, Ollama o TGI no están confirmados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Citavyn-Ent-G4-26B-A4B-FP8-dynamic | 25,8B totales / ~4B activos | No disponible | Apache 2.0 | safetensors FP8 | Ajuste de dominio para RAG empresarial y cumplimiento |
| google/gemma-4-26B-A4B-it | 25,8B totales / ~4B activos | No disponible | Gemma (términos propios) | safetensors BF16 | Modelo base sin ajuste de dominio; licencia más restrictiva |
| Alternativas MoE de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Idioma: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el modelo base Gemma 4, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Alucinación: aunque está orientado a RAG fundamentado, no se han publicado métricas de fidelidad ni tasas de alucinación verificables.
- Contexto: la longitud máxima de contexto no está especificada, lo que dificulta dimensionar la caché KV en producción.
- Licencia: Apache 2.0 permite uso comercial, pero se mantienen las obligaciones de copyright y aviso del modelo base; conviene revisar también los términos de Gemma 4 subyacentes.
- Madurez: el repositorio tiene 4 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de adopción ni validación independiente.
- Datos de entrenamiento: no se detalla la composición ni el tamaño del dataset Citavyn Pilot v1, lo que limita la evaluación de su cobertura y posibles sesgos de dominio.
- Producción: el checkpoint está pensado para vLLM; su uso en otros motores requeriría conversión y validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/citavyn/Citavyn-Ent-G4-26B-A4B-FP8-dynamic
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
