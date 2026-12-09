# bhnoc/AQLight-LoRA

## Resumen

AQLight-LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario bhnoc sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Su propósito específico es la generación de consultas SQL para AWS Athena y Trino, un nicho del text-to-sql orientado a motores analíticos sobre lagos de datos. El adaptador se distribuye como pesos PEFT en safetensors y está pensado para fusionarse con el modelo base en precisión bf16 antes de su uso.

El adaptador tiene rango 32 y alpha 64, y aplica actualizaciones sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) y las proyecciones del bloque MLP (gate_proj, up_proj, down_proj), lo que cubre prácticamente todos los módulos lineales del transformer. Se entrenó sobre una copia cuantizada a 4 bits del modelo base (unsloth/qwen2.5-coder-7b-instruct-bnb-4bit) y posteriormente se fusionó con el base en bf16 para publicar los pesos finales del modelo AQLight.

El modelo hereda del base Qwen2.5-Coder-7B-Instruct una arquitectura transformer decoder-only de aproximadamente 7.600 millones de parámetros, con una ventana de contexto de 32.768 tokens y licencia Apache 2.0. La relevancia de esta ficha radica en que documenta un adaptador de dominio muy concreto (SQL para Athena/Trino) con un recetario de despliegue claro, aunque con escasa información pública sobre su evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder) con adaptador LoRA (rank 32, alpha 64) |
| Parámetros totales | Aproximadamente 7.600 millones en el modelo base; el adaptador LoRA añade un número reducido de parámetros entrenables (no disponible el recuento exacto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantización | El adaptador se distribuye en safetensors; el base admite cuantización a 4 bits (bnb-4bit usada en entrenamiento), GGUF y otras vías de cuantización del ecosistema Qwen |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT); el modelo fusionado se publica como safetensors bf16 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atención causal estándar, RoPE y normalización RMSNorm, cuya ventana de contexto alcanza los 32.768 tokens. AQLight-LoRA introduce actualizaciones de bajo rango (rank 32, alpha 64) en las siete proyecciones lineales principales de cada bloque: las cuatro de atención (q_proj, k_proj, v_proj, o_proj) y las tres del MLP (gate_proj, up_proj, down_proj). Esta cobertura amplia de módulos permite adaptar tanto el comportamiento atencional como el de la capa feed-forward al dominio SQL.

El entrenamiento se realizó sobre una copia del base cuantizada a 4 bits (unsloth/qwen2.5-coder-7b-instruct-bnb-4bit), una práctica habitual para reducir el consumo de VRAM durante el ajuste fino. Los pesos publicados del modelo AQLight se obtuvieron fusionando el adaptador con el base en bf16 correspondiente al commit c03e6d358207e414f1eca0bb1891e29f1db0e242. El archivo adapter_config.json apunta a ese modelo base bf16. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de consultas SQL orientadas a AWS Athena y Trino, incluyendo sintaxis específica de estos motores analíticos.
- Generación de texto general y razonamiento heredados del base Qwen2.5-Coder-7B-Instruct.
- Generación y comprensión de código en múltiples lenguajes (capacidad del base, no específica del adaptador).
- Soporte de tool calling y function calling heredado del base Instruct.
- Capacidad de razonamiento multi-paso y uso en pipelines de agentes (heredada del base).
- Comprensión de esquemas de bases de datos cuando se le proporciona el prompt de esquema obligatorio que menciona la model card del modelo AQLight.
- Capacidades multilingües limitadas al inglés según la model card, aunque el base soporta más idiomas.

## Casos de uso

- Generación de consultas SQL para AWS Athena: el adaptador traduce preguntas en lenguaje natural a sentencias SQL compatibles con Athena, aprovechando el prompt de esquema obligatorio para anclar la generación a las tablas y columnas disponibles.
- Consultas sobre Trino: permite construir queries para motores Trino en entornos de federación de datos, donde la sintaxis y las funciones disponibles difieren de otros dialectos SQL.
- Asistentes de análisis de datos en notebooks: integrado en un cuaderno Jupyter o herramienta de BI, el modelo convierte preguntas de analistas en SQL ejecutable sobre el lago de datos.
- Automatización de informes periódicos: un pipeline puede recibir una plantilla de pregunta y generar la consulta SQL correspondiente para extraer métricas de Athena sin intervención manual.
- Soporte a equipos de datos junior: como copiloto que propone consultas SQL a partir de descripciones en inglés, reduciendo el tiempo de escritura de queries en entornos Athena/Trino.
- Generación de SQL en herramientas de chat internas: desplegado con vLLM o TGI, puede servir como endpoint de generación de consultas para un chatbot de datos corporativo.
- Enriquecimiento de pipelines ETL: generar transformaciones SQL para procesos de limpieza y agregación sobre tablas en el lago de datos, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo fusionado en bf16: aproximadamente 15-16 GB solo para los pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización 4 bits: aproximadamente 5-6 GB para los pesos, lo que permite ejecución en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 o superiores para cuantización 4 bits.
- Cabe en GPU de consumo: sí, en cuantización 4 bits en GPUs con 8 GB o más; en bf16 requiere al menos 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama y transformers con PEFT para cargar el adaptador sin fusionar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AQLight-LoRA (este) | ~7,6 B (base) + LoRA | 32.768 | Text-to-SQL Athena/Trino | Apache 2.0 | Hugging Face (adaptador) |
| Qwen2.5-Coder-7B-Instruct | ~7,6 B | 32.768 | Código general | Apache 2.0 | Hugging Face |
| CodeLlama-7B-Instruct | ~7 B | 16.384 | Código general | Llama 2 custom | Hugging Face |
| SQLCoder-7B-2 | ~7 B | 4.096 | Text-to-SQL genérico | CC BY-SA 4.0 | Hugging Face |

## Limitaciones y advertencias

- La model card solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Requiere un prompt de esquema obligatorio (según la model card del modelo AQLight) para generar SQL correcto; sin él, la calidad puede degradarse notablemente.
- Es un adaptador de dominio estrecho: su especialización en Athena/Trino puede reducir su utilidad para otros dialectos SQL (PostgreSQL, MySQL, BigQuery) en comparación con el base sin ajustar.
- Riesgo de alucinación de tablas, columnas o funciones SQL inexistentes, especialmente si el esquema proporcionado es incompleto.
- No se han publicado métricas de evaluación (exact match, execution accuracy) que permitan estimar su calidad frente a alternativas.
- El adaptador se entrenó sobre una copia cuantizada a 4 bits y se fusionó con el base en bf16; puede existir una ligera discrepancia entre el comportamiento entrenado y el fusionado.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base Qwen2.5-Coder-7B-Instruct (también Apache 2.0).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/bhnoc/AQLight-LoRA
- Modelo fusionado AQLight: https://huggingface.co/bhnoc/AQLight
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Base cuantizado usado en entrenamiento: https://huggingface.co/unsloth/qwen2.5-coder-7b-instruct-bnb-4bit
