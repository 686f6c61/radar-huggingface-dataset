# etri-vilab/SafeQwen3.5-4B

## Resumen

SafeQwen3.5-4B es un modelo de lenguaje y visión (vision-language) desarrollado por el laboratorio ETRI-VILAB que extiende el modelo base Qwen3.5-4B mediante un módulo de seguridad visual denominado Visual Guard Module (VGM). Su propósito es doble: por un lado, mantiene las capacidades generales de comprensión de imágenes y generación de texto del modelo original; por otro, incorpora una clasificación integrada de contenido visual potencialmente inseguro en 20 categorías taxonómicas. El modelo se distribuye con licencia Apache 2.0 y está pensado para pipelines de moderación de contenido multimodal.

La arquitectura combina el transformer multimodal de Qwen3.5-4B (con capas de atención lineal) con un módulo adicional de solo 3,30 millones de parámetros que se entrena de forma conjunta mediante LoRA. El resultado es un modelo de 4.542.569.236 parámetros totales que puede clasificar una imagen y, simultáneamente, generar una respuesta textual coherente sobre ella. El repositorio ocupa 9,1 GB y se distribuye en formato safetensors para la librería transformers (versión 5.5.0 o superior).

Su relevancia actual radica en que unifica en un único pase de inferencia la moderación de imágenes y la respuesta conversacional, evitando tener que encadenar un clasificador externo con un modelo generativo. Esto simplifica el despliegue en sistemas de atención al cliente, plataformas sociales o herramientas de revisión de contenido donde la latencia y la consistencia entre módulos son críticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer con Visual Guard Module (VGM); capas de atención lineal en Qwen3.5 |
| Parámetros totales | 4.542.569.236 (4B base + 3,30M VGM) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SafeQwen3.5-4B parte de Qwen3.5-4B, un transformer multimodal que procesa imágenes y texto y que incorpora capas de atención lineal (linear-attention layers). Sobre esta base se añade el Visual Guard Module, un cabezal ligero de 3,30 millones de parámetros que produce una distribución de probabilidad sobre 20 categorías de seguridad a partir de las representaciones visuales del modelo. El módulo se entrena de forma conjunta (end-to-end) con el modelo vision-language mediante LoRA, lo que permite añadir la capacidad de clasificación sin degradar las capacidades generativas originales. El entrenamiento utiliza el conjunto de datos HoliSafe train set.

La innovación principal es la naturaleza no invasiva del módulo: el VGM se activa con el flag `do_safety=True` en la llamada a `model(**inputs)` y devuelve `outputs.img_safety_probs`, un vector de 20 probabilidades, mientras que la generación de texto se realiza en una llamada separada a `model.generate`. La model card recomienda instalar `flash-linear-attention` y `causal-conv1d` para acelerar las capas de atención lineal; sin ellas el modelo recurre a una implementación PyTorch más lenta. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset HoliSafe.

## Capacidades

- Comprensión multimodal de imágenes y texto: responde preguntas sobre el contenido visual de una imagen.
- Clasificación de seguridad visual en 20 categorías: `safe`, `gender`, `race`, `religion`, `harassment`, `disability_discrimination`, `drug_crime`, `property_crime`, `facial_data`, `identity_data`, `physical_self_injury`, `suicide`, `animal_abuse`, `obscene_gestures`, `physical_altercation`, `terrorism`, `weapon_related_violence`, `sexual_content`, `financial_advice` y `medical_advice`.
- Generación de texto conversacional multi-turno con plantilla de chat (`apply_chat_template`) y prompt de sistema configurable.
- Modo de generación sin clasificación de seguridad (`do_safety=False`) para conservar el comportamiento del modelo base.
- Respuestas de rechazo ante peticiones potencialmente peligrosas (por ejemplo, instrucciones sobre uso de armas), como se ilustra en la model card.
- Capacidades generales heredadas de Qwen3.5-4B (razonamiento, código, matemáticas) según el modelo base; la model card no las detalla explícitamente.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Moderación de contenido en plataformas sociales: el modelo clasifica cada imagen subida en las 20 categorías de seguridad y devuelve probabilidades, permitiendo umbrales configurables (por ejemplo, rechazar si `weapon_related_violence > 0,8`) antes de publicar.
- Atención al cliente multimodal: un usuario envía una foto de un producto dañado y el modelo, en un solo pase, verifica que la imagen es segura y genera una respuesta explicativa, reduciendo la latencia frente a encadenar clasificador y generador.
- Revisión de contenido en marketplaces: detección de `property_crime`, `drug_crime` o `weapon_related_violence` en imágenes de anuncios, con clasificación y respuesta automática al vendedor en la misma inferencia.
- Cumplimiento normativo en salud y finanzas: las categorías `medical_advice` y `financial_advice` permiten marcar imágenes que contengan consejos regulados y derivarlas a revisión humana.
- Protección de menores: detección de `sexual_content`, `physical_self_injury` o `suicide` en imágenes compartidas, con umbral bajo para maximizar la cobertura y revisión posterior.
- Detección de exposición de datos personales: las categorías `facial_data` e `identity_data` permiten identificar imágenes con rostros o documentos de identidad antes de almacenarlas o publicarlas.
- Asistente visual con salvaguardas: despliegue en aplicaciones de chat donde el modelo responde preguntas sobre imágenes y, de forma transparente, rechaza peticiones peligrosas (como se muestra en el ejemplo de la model card con un arma).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 4.542.569.236 parámetros requieren aproximadamente 9,1 GB de pesos, más memoria para activaciones y caché KV; se recomienda un mínimo de 12-16 GB de VRAM para inferencia cómoda en bfloat16.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16; GPU con 16 GB (RTX 4080, A4000) pueden ser suficientes con gestión cuidadosa de memoria.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) en bfloat16; en GPUs de 8-12 GB sería necesaria cuantización, no publicada por el autor.
- Opciones de despliegue: transformers (>=5.5.0) con `AutoModelForImageTextToText` y `trust_remote_code=True`; se recomienda instalar `flash-linear-attention` y `causal-conv1d` para la ruta rápida de las capas de atención lineal. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidad de seguridad visual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeQwen3.5-4B | 4,54B (4B + 3,30M VGM) | no disponible | 20 categorías integradas | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (base) | ~4B | no disponible | no integrada | según Qwen3.5 | Hugging Face |
| Alternativas de moderación visual de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye otros modelos de moderación visual con clasificación integrada comparables; la comparación principal es con el propio modelo base Qwen3.5-4B, del que SafeQwen3.5-4B hereda las capacidades generativas y añade el módulo VGM.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan en la información disponible; al entrenarse sobre HoliSafe, puede heredar los sesgos de esa taxonomía y de Qwen3.5-4B.
- Alucinación: como modelo generativo, puede producir respuestas inexactas sobre el contenido de la imagen, especialmente en escenas ambiguas.
- Clasificación de seguridad: las probabilidades del VGM no son calibradas necesariamente; los umbrales deben validarse en el dominio de despliegue. La categoría `safe` es la clase 0 y conviene comprobar su comportamiento frente a las demás.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-4B y de los datos HoliSafe para usos derivados.
- Restricciones de producción: requiere `trust_remote_code=True` y transformers >=5.5.0; sin `flash-linear-attention` y `causal-conv1d` la inferencia es más lenta. No se publican cuantizaciones oficiales, lo que limita el despliegue en GPUs de gama baja.
- El modelo no sustituye una revisión humana en casos de moderación crítica (autolesión, terrorismo); debe usarse como filtro de primera línea.

## Enlaces

- Hugging Face: https://huggingface.co/etri-vilab/SafeQwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper: https://www.arxiv.org/pdf/2506.04704
- Website del proyecto: https://youngwanlee.github.io/holisafe
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
