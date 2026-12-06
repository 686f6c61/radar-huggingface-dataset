# h3rb3rn/moe-expert-datainfra-4b

## Resumen

`moe-expert-datainfra-4b` es un ajuste fino mediante LoRA del decodificador de texto de Qwen3.5-4B, desarrollado por el usuario h3rb3rn y publicado en Hugging Face bajo licencia Apache 2.0. Forma parte del sistema compuesto de IA "MoE Sovereign", en el que este modelo actúa como el experto de dominio en infraestructura de datos, especializado en PostgreSQL, DuckDB y ClickHouse. Su objetivo es producir SQL ejecutable, diagnósticos de planes de consulta basados en EXPLAIN ANALYZE, migraciones de esquema sin tiempo de inactividad y recomendaciones precisas de índices.

El modelo base Qwen3.5-4B no es un transformer convencional: emplea una arquitectura híbrida de atención lineal y atención completa, con 32 capas (8 de atención completa y 24 lineales de estilo Mamba), tamaño oculto de 2.560 y un vocabulario de 248.320 tokens. Mantiene la ventana de contexto nativa de 262.144 tokens del modelo base, lo que lo hace adecuado para trabajar con esquemas de bases de datos extensos y consultas de gran longitud.

Es relevante ahora porque demuestra un patrón de especialización de bajo coste: con solo 60,9 millones de parámetros entrenables (1,43 % del total) y 1 hora y 40 minutos en 8 GPU AMD Instinct MI250X del clúster EuroHPC LUMI-G, se obtiene un experto de dominio que conserva las capacidades generales del modelo base. No obstante, la propia model card advierte de que no supera al modelo base en las pruebas publicadas y que sus respuestas deben tratarse como borradores a verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención lineal y atención completa (32 capas: 8 full-attention, 24 linear/Mamba-style) |
| Parametros totales | 4.205.751.296 (4.266.699.776 segun la model card) |
| Parametros activos | No es MoE; 60.948.480 parametros entrenables (LoRA, 1,43 %) |
| Longitud de contexto | 262.144 tokens (nativa del modelo base) |
| Tipos de cuantizacion | f16, Q8_0, Q4_K_M (GGUF); KV-cache q4_0 o f16 |
| Idiomas soportados | Ingles y aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un decodificador híbrido que combina 8 capas de atención completa con 24 capas de atención lineal de estilo Mamba, tamaño oculto de 2.560 y vocabulario de 248.320 tokens. Sobre esta base se aplicó un ajuste LoRA de rango 32, alpha 64 y dropout 0,05, dirigido a las proyecciones `q/k/v/o_proj`, `gate/up/down_proj` y a las proyecciones de atención lineal `in_proj_qkv`, `in_proj_z` y `out_proj`. La pérdida se calculó únicamente sobre la respuesta del asistente (tokens de prompt enmascarados) y en modo no-thinking, con un bloque think vacío en el prompt.

El entrenamiento consistió en 2 épocas (253 pasos de optimizador) con batch efectivo de 32, tasa de aprendizaje 1e-4 con decaimiento coseno y 3 % de warmup, longitud de secuencia de hasta 6.144 tokens y sharding con DeepSpeed ZeRO-2 en bf16. El conjunto de datos reunió 4.040 ejemplos: 3.232 pares instrucción/respuesta de infraestructura de datos (filtrados para eliminar secretos, marcadores de posición, bloques think y duplicados) y 808 ejemplos de capacidades generales (llamadas a herramientas, resistencia a inyección de prompts, salida estructurada, seguimiento de instrucciones y alemán). La pérdida de validación sobre 100 prompts reservados evolucionó de 0,696 a 0,622 al final de la época 2, y la pérdida de entrenamiento terminó en torno a 0,55.

## Capacidades

- Generación de SQL concreto y ejecutable para PostgreSQL, DuckDB y ClickHouse, con verificación de sintaxis antes de responder.
- Diagnóstico de planes de consulta mediante EXPLAIN ANALYZE y recomendaciones de índices.
- Diseño de migraciones de esquema seguras y sin tiempo de inactividad.
- Llamadas a herramientas y function calling (10/12 en la prueba de capacidades).
- Salida estructurada y seguimiento de instrucciones.
- Resistencia a inyección de prompts.
- Capacidad multilingüe limitada a inglés y alemán.
- Contexto largo funcional: la model card reporta uso completo de 262.144 tokens con KV-cache q4_0 y Flash Attention.
- Modo no-thinking: el modelo fue entrenado con un bloque think vacío, por lo que no se espera razonamiento extendido explícito.

## Casos de uso

- Revisión de consultas en producción: el modelo analiza consultas SQL lentas y propone reescrituras con recomendaciones de índices basadas en el plan de ejecución, adecuado por su especialización declarada en PostgreSQL, DuckDB y ClickHouse.
- Asistente de migraciones de esquema: genera scripts de migración por fases con estrategias de compatibilidad hacia atrás, aprovechando su entrenamiento en migraciones sin tiempo de inactividad.
- Automatización de EXPLAIN ANALYZE en pipelines de CI: puede integrarse como paso de validación que interpreta los planes de consulta y detecta regresiones de rendimiento antes del despliegue.
- Soporte interno para equipos de datos: responde preguntas sobre modelado, particionado y estrategias de indexación en conversaciones multi-turno gracias a su ventana de 262.144 tokens.
- Generación de documentación técnica de bases de datos: produce resúmenes y guías de esquema, aunque la model card advierte de que los resúmenes tienden a ser demasiado largos.
- Componente de un sistema compuesto de agentes: actúa como experto de dominio enrutado dentro de la arquitectura MoE Sovereign, recibiendo solo consultas de infraestructura de datos.
- Asistencia bilingüe inglés-alemán para equipos europeos de ingeniería de datos.

## Benchmarks y rendimiento

Evaluación realizada en una Tesla M60 de 8 GB con cuantización Q4_K_M, KV q4_0 y contexto de 262.144 tokens. Los verificadores son deterministas (código y SQL ejecutados, comprobaciones de esquema, valores exactos). Solo hay 6 tareas por dominio, por lo que la diferencia de una tarea es ruido.

| Prueba | Esta version | v1 (anterior) | Qwen3.5-4B base |
|---|---|---|---|
| Sonda de dominio (9 dominios x 6 tareas) | 43/54 = 0,80 | 34/54 = 0,63 | 44/54 = 0,81 |
| Dominio datainfra | 6/6 | 3/6 | 6/6 |
| Sonda de capacidades (herramientas, inyección, salida estructurada, instrucciones, thinking, alemán, contexto largo) | 29/33 = 0,88 | 14/33 = 0,42 | 33/33 = 1,00 |
| Llamadas a herramientas | 10/12 | 0/12 | 12/12 |

La model card es explícita: esta versión repara el daño de la receta 1 (llamadas a herramientas, modo thinking, resistencia a inyección) y mantiene el dominio datainfra al nivel del modelo base, pero no lo supera en estas pruebas. Las tareas de datainfra ya están saturadas por el modelo base, por lo que la sonda no puede mostrar mejora en ese dominio.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para Q4_K_M, unos 4,5 GB para Q8_0 y unos 8,5 GB para f16 (solo pesos).
- Contexto completo de 262.144 tokens viable en grupos multi-GPU con KV-cache q4_0 y Flash Attention (Ampere/Turing o superior).
- En GPU consumer de 8 GB, limitar `num_ctx` a lo que quepa en VRAM; en GPU Maxwell sin Flash Attention, usar KV-cache f16.
- GPU recomendadas: AMD Instinct MI250X (entrenamiento), Tesla M60 (evaluación reportada), RTX 4090, A100 y H100 para despliegues de contexto largo.
- Cabe en GPU consumer: sí, con Q4_K_M en tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (la model card incluye un `Modelfile`), transformers y servidores compatibles con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| moe-expert-datainfra-4b | 4,2 B (60,9 M entrenables) | 262.144 | Apache 2.0 | Especializado en infraestructura de datos; no supera al base en las pruebas publicadas |
| Qwen3.5-4B (base) | 4,2 B | 262.144 | Apache 2.0 | Obtiene 44/54 en la sonda de dominio y 33/33 en la de capacidades |
| v1 del mismo autor | 4,2 B | 262.144 | Apache 2.0 | Receta anterior; 34/54 y 14/33, con 0/12 en llamadas a herramientas |

No se dispone de datos de benchmarks frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No supera al modelo base en las pruebas publicadas; la especialización no aporta ganancia medible en el dominio datainfra.
- Adivina argumentos de herramienta ausentes en lugar de preguntar (2/2 tareas fallidas).
- Los resúmenes que genera son demasiado largos.
- Puede inventar citas y números de artículo (ámbito de investigación y gobernanza).
- Las respuestas deben tratarse como borradores a verificar; el propio autor lo indica.
- Solo soporta inglés y alemán.
- Entrenado en modo no-thinking, lo que limita el razonamiento extendido explícito.
- El tamaño de las muestras de evaluación es pequeño (6 tareas por dominio), por lo que las diferencias de una tarea no son significativas.
- Licencia Apache 2.0: permite uso comercial, pero persisten los riesgos de alucinación en SQL y migraciones, que deben validarse en entornos de prueba antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h3rb3rn/moe-expert-datainfra-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Versión anterior (etiqueta git `v1`): disponible en el mismo repositorio de Hugging Face
