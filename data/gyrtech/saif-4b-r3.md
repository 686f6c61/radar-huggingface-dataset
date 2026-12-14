# GyrTech/saif-4b-r3

## Resumen

Saif 4B r3 es un modelo de decisión tipada desarrollado por GyrTech, construido mediante técnicas avanzadas de merging (extrapolación de task vectors) sobre varios modelos de decisión entrenados de forma independiente, todos ellos con licencia Apache-2.0. Su base es Qwen/Qwen3.5-4B, un transformer de 32 capas con 2560 dimensiones ocultas y embeddings de salida atados, con 4.205.751.296 parámetros totales.

A diferencia de los modelos generativos convencionales, Saif 4B r3 no produce texto: recibe un estado (un correo, ticket, factura, log de chat, traza de agente o fila tabular) junto con una o varias preguntas de tipo `choice` o `noul`, y devuelve probabilidades calibradas para cada opción en un único forward pass. Para convertir los logits de lenguaje en decisiones es necesario el motor de decisión incluido en el propio repositorio (`engine/`).

El modelo resulta relevante porque propone un enfoque alternativo a los LLM generativos para tareas de clasificación y toma de decisiones estructuradas: en lugar de generar texto y parsearlo, puntúa directamente códigos de opción de un solo token en la última posición. El autor reporta una puntuación de 72,93 en el panel público de Decision Index 0.3 (raw score 79,33) sobre 140.178 peticiones puntuadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5: 32 capas, 2560 hidden, tied output embeddings) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Saif 4B r3 es un merge de varios modelos de decisión entrenados independientemente, combinados mediante extrapolación de task vectors que amplifica la contribución conjunta de las fuentes más allá de un promediado simple. El backbone es Qwen3.5-4B, con 32 capas, 2560 dimensiones ocultas y embeddings de salida atados, operando en bfloat16. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El funcionamiento del modelo es peculiar: emite logits de modelado de lenguaje estándar, y el motor de decisión incluido en el repositorio renderiza un prompt de chat por pregunta, permite que las capas de atención completa lean todo el prompt y puntúa cada opción mediante el logit de su código de opción de un solo token en la última posición. No se trunca nada y ninguna opción se descarta: si un prompt excede el contexto del modelo, se reporta como no soportado en lugar de responderse.

## Capacidades

- Clasificación y toma de decisiones tipadas: responde preguntas de tipo `choice` (elección entre opciones) y `noul` (con opciones no disponibles) devolviendo probabilidades calibradas por opción.
- Procesamiento de estados heterogéneos: correos, tickets, facturas, logs de chat, trazas de agente y filas tabulares.
- Puntuación en un único forward pass por pregunta, sin generación de texto.
- No soporta tool calling ni function calling de forma nativa (no es un modelo generativo).
- No soporta agentes ni razonamiento multi-paso en el sentido convencional: la traza de agente puede ser la entrada, pero no el mecanismo de razonamiento.
- Capacidad multilingüe limitada al inglés (`en`).
- No dispone de modo de pensamiento (thinking), visión ni audio.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto del ticket y una pregunta `choice` con categorías (por ejemplo, facturación, técnico, cuenta), devolviendo la probabilidad de cada categoría para enrutar automáticamente al equipo adecuado.
- Clasificación de correos entrantes: dado un correo como estado y una pregunta de tipo `choice` sobre su intención o departamento destino, el modelo puntúa cada opción en un solo forward pass, lo que permite procesar volúmenes altos con baja latencia.
- Validación de facturas: a partir de una fila tabular o el texto de una factura, se formulan preguntas `noul` para detectar campos ausentes o inconsistentes y obtener probabilidades calibradas de cada anomalía.
- Enrutamiento en trazas de agente: el modelo puede tomar una traza de agente como estado y decidir la siguiente acción entre un conjunto cerrado de opciones, integrándose en pipelines de orquestación donde no se requiere generación de texto.
- Moderación y etiquetado de logs de chat: clasificación de conversaciones por categoría de riesgo o tema mediante preguntas tipadas, aprovechando que las probabilidades permiten aplicar umbrales ajustables por política.
- Análisis de encuestas o formularios estructurados: cada fila tabular se evalúa contra preguntas de opción múltiple, obteniendo distribuciones de probabilidad agregables para informes.
- Sistemas de decisión con umbrales: al devolver probabilidades calibradas por opción, el modelo permite construir reglas de negocio con umbrales de confianza y derivar a revisión humana las peticiones con baja certeza.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Decision Index 0.3, panel público (motor del autor) | 72,93 |
| Raw score | 79,33 |
| Peticiones puntuadas | 140.178 (`complete: true`) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La puntuación de Decision Index corresponde a una ejecución propia del autor con el motor incluido en el repositorio; cada entrada del índice se puntúa con el motor que el autor del modelo envía, y los resultados completos por pregunta se publican con la sumisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.205.751.296 parámetros en bfloat16 (aproximadamente 8,4 GB de pesos) se requiere del orden de 9-10 GB de VRAM para cargar los pesos, más el espacio de activaciones y KV cache según la longitud del prompt.
- GPU recomendadas: no especificadas por el autor; por tamaño, encajan GPU con 16 GB o más (RTX 4090, A100, H100) para bfloat16 sin cuantizar.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas con 12-16 GB o más en bfloat16; no se han publicado configuraciones cuantizadas.
- Opciones de despliegue: el autor documenta el uso con `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`, `dtype="bfloat16"`, `device_map="cuda"`) y el motor de decisión `engine/saif_di_panel_engine.py` junto con el repositorio `decision-index`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GyrTech/saif-4b-r3 | 4,2 B | no disponible | Clasificación/decisión tipada (merge de modelos de decisión) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | LLM generativo | Apache-2.0 | Hugging Face |
| Otros modelos de decisión del ecosistema Decision Index | no disponible | no disponible | Clasificación/decisión tipada | no disponible | no disponible |

La comparativa se limita al modelo base y a la categoría general de modelos de decisión del índice; no se dispone de datos suficientes sobre alternativas concretas de la misma categoría para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un merge de modelos existentes: hereda su comportamiento, incluidos los sesgos que estos arrastren.
- No genera texto: cualquier uso que requiera salida lingüística necesita un modelo generativo adicional.
- No se incluyen ficheros de calibración ni de temperatura; las probabilidades son un softmax plano sobre los códigos de opción, por lo que la calibración efectiva puede variar según la tarea.
- Si un prompt excede el contexto del modelo, se reporta como no soportado en lugar de responderse; el límite exacto de contexto no está documentado.
- Idioma soportado únicamente inglés (`en`), lo que limita su uso en castellano u otros idiomas.
- La licencia Apache-2.0 cubre los pesos, pero los modelos de decisión upstream listados en NOTICE pueden tener términos propios que apliquen a las partes derivadas.
- El modelo está pensado para funcionar con el motor de decisión del repositorio; usarlo con otro pipeline de inferencia puede producir resultados distintos a los reportados.
- Sin descargas ni likes en el momento de la consulta y creado en diciembre de 2026: ecosistema y validación externa muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/GyrTech/saif-4b-r3
- Repositorio Decision Index: https://github.com/apolinario/decision-index
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor de decisión incluido en el repo: `engine/saif_di_panel_engine.py` (dentro del repositorio de Hugging Face)
