# darkping1979/qwen35-4b-steam-kg

## Resumen

qwen35-4b-steam-kg es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario darkping1979 sobre el modelo base Qwen/Qwen3.5-4B. Su propósito es especializado: extraer entidades, relaciones y eventos en formato JSON a partir de documentos de Steam siguiendo un esquema predefinido, una tarea conocida como extracción de grafos de conocimiento (KG extraction). El modelo está orientado exclusivamente al idioma coreano (ko), según los metadatos de la model card.

El adaptador se entrenó con PEFT en precisión BF16 usando LoRA con rango 16, alpha 32, dropout 0.05 y configuración all-linear, sobre un conjunto de datos propio denominado darkping1979/steam-kg-v2 (642 filas de entrenamiento, 45 de validación y 41 de test). La model card reporta métricas muy altas en el conjunto de test de Steam (F1 de 0.9878), aunque también muestra resultados mucho más modestos en un conjunto público de desarrollo en formato GGUF (F1 de 0.385), lo que sugiere una fuerte especialización y posibles problemas de generalización.

Es relevante porque ejemplifica el patrón actual de adaptadores LoRA pequeños y especializados que se distribuyen junto al modelo base para tareas de extracción estructurada, con licencia Apache 2.0 y compatibilidad con endpoints y llama.cpp. El repositorio ocupa 4.6 GB e incluye pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible (adaptador LoRA; el tamaño del modelo base no se detalla en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de entrenamiento usa max_length 4096) |
| Tipos de cuantizacion | GGUF (se menciona Q8_0 en el ejemplo de uso); safetensors en BF16 para el adaptador |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo SFT montado sobre el modelo base Qwen/Qwen3.5-4B. La configuración de entrenamiento reportada es BF16, LoRA con r=16, alpha=32, dropout=0.05 y aplicación all-linear. Se entrenó durante 2 épocas con learning rate 1e-4, batch size 2 y longitud máxima de 4096 tokens. La pérdida pasó de 0.0974 al inicio a 0.0229 al final, con una pérdida de validación mínima de 0.0201.

Los datos de entrenamiento provienen del dataset darkping1979/steam-kg-v2, con 642 filas de entrenamiento, 45 de validación y 41 de test, complementados con "datos comunes" según la model card. La tarea consiste en extraer entidades, relaciones y eventos de documentos de Steam y devolverlos como JSON conforme a un esquema. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; tampoco se registran tiempos de entrenamiento ni uso de GPU.

## Capacidades

- Extracción de grafos de conocimiento: genera JSON con entidades, relaciones y eventos a partir de documentos de Steam según un esquema.
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Extracción estructurada en coreano, idioma único declarado.
- Soporte de cuantización GGUF para despliegue con llama.cpp / llama-server.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extracción de entidades y relaciones de reseñas y fichas de Steam: el adaptador convierte texto libre en triples JSON (entidad-relación-entidad) siguiendo un esquema, lo que permite poblar una base de datos de grafos de conocimiento sobre videojuegos.
- Construcción de un grafo de conocimiento de catálogo: procesar descripciones de juegos, DLC y actualizaciones para enlazar desarrolladores, géneros, sagas y eventos de lanzamiento en un grafo consultable.
- Análisis de eventos y actualizaciones: detectar eventos (parches, lanzamientos, promociones) y sus participantes a partir de notas de parche en coreano.
- Enriquecimiento de pipelines de datos: usar el modelo como paso de normalización estructurada dentro de un ETL que ingiere documentos de Steam y produce registros JSON validables contra un esquema.
- Búsqueda semántica sobre grafos: alimentar un índice de grafos con las extracciones para responder consultas complejas (CQ, complex questions) sobre el dominio Steam.
- Despliegue local ligero: servir el adaptador cuantizado en GGUF con llama-server para tareas de extracción en entornos con recursos limitados, dado que el modelo base es de 4B.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Baseline, Validation F1 global | 0.2101 |
| Baseline, Validation F1 Steam | 0.2318 |
| SFT, Validation F1 global | 0.7962 |
| SFT, Validation F1 Steam | 1.0000 |
| Steam Test (41 filas), F1 | 0.9878 |
| Steam Test, entidades | 0.9919 |
| Steam Test, relaciones | 0.9878 |
| Steam Test, triples de eventos | 1.0000 |
| Steam Test CQ (15 preguntas), Coverage | 0.0667 |
| Steam Test CQ, preguntas con ruta de respuesta | 1 de 15 (Coverage 1.0 en esa pregunta) |
| GGUF público dev (129 documentos), F1 | 0.385 |
| GGUF público dev, CQ | 0.192 |
| GGUF público dev, ranking score | 0.289 |
| Loss inicial / final | 0.0974 / 0.0229 |
| Mejor Validation Loss | 0.0201 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base es de 4B parámetros y el adaptador LoRA añade una fracción pequeña; en BF16 el modelo base rondaría los 8 GB de VRAM, y en GGUF Q8_0 aproximadamente 4-5 GB, pero estos valores son estimaciones generales y no datos publicados en la ficha.
- GPU recomendadas: no disponible. Por tamaño del modelo base (4B), cabría en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en cuantizaciones reducidas; no confirmado por el autor.
- Cabe en GPU consumer: probablemente sí en cuantización GGUF (Q8_0 o inferior), según el ejemplo de la model card con llama-server; no confirmado con mediciones.
- Opciones de despliegue: llama.cpp / llama-server (ejemplo oficial: `llama-server -hf <cuenta>/qwen35-4b-steam-kg:Q8_0 --port 8090`), PEFT para cargar el adaptador sobre el modelo base, y compatibilidad con endpoints.
- Latencia y throughput: no disponibles; la model card indica que no se registraron tiempos de entrenamiento ni uso de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-4b-steam-kg | Adaptador LoRA sobre 4B | No disponible (entrenamiento a 4096) | Extracción KG en coreano (Steam) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista multilingüe | No disponible en la información | Hugging Face |
| Otros adaptadores KG-extraction | No disponible | No disponible | Extracción de grafos | Variable | No disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Fuerte especialización: el rendimiento cae de F1 0.9878 en el test de Steam a 0.385 en el conjunto público de desarrollo GGUF, lo que indica poca generalización fuera del dominio y del esquema de entrenamiento.
- Coverage muy baja en preguntas complejas (CQ): 0.0667 en el test de Steam, con solo 1 de 15 preguntas con ruta de respuesta; el modelo no es fiable para responder consultas complejas sobre el grafo.
- Idioma limitado al coreano: no se declara soporte para otros idiomas, por lo que su uso en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en extracción estructurada: como todo modelo generativo que produce JSON, puede inventar entidades o relaciones no presentes en el documento; se recomienda validación contra esquema y verificación factual.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento con datos de Steam puede heredar sesgos del dominio y de la comunidad de la plataforma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen3.5-4B, no detallada en la información proporcionada.
- Caveats de producción: el autor no registra tiempos de entrenamiento ni uso de GPU, y el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación independiente.
- La model card está redactada en coreano y no incluye documentación en inglés ni en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/darkping1979/qwen35-4b-steam-kg
- Dataset: https://huggingface.co/datasets/darkping1979/steam-kg-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
