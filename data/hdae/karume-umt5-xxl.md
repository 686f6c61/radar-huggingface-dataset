# hdae/karume-umt5-xxl

## Resumen
Karume umT5-XXL es una conversión no oficial del encoder de google/umt5-xxl, publicada por el usuario hdae para el runtime de inferencia WebGPU Karume. No se distribuye el modelo completo: se incluye únicamente el encoder (sin decoder ni lm_head), cuantizado a int8 y empaquetado en el formato de contenedor propietario de Karume (`.krm`), con el tokenizer convertido a una tabla JSON. El objetivo es servir como codificador de texto independiente para aplicaciones que corren en navegador, Node o Deno sobre WebGPU, en particular para pipelines de difusión de vídeo como Wan.

El modelo resuelve el problema de disponer de un encoder umT5-XXL ejecutable en entornos web sin dependencia de PyTorch ni de servidores GPU. La arquitectura subyacente es el encoder de umT5, un transformer bidireccional con atención de posición relativa, 32 buckets y distancia máxima de 128. La salida son los estados ocultos de la última capa, con dimensión 4096 por token, lo que lo hace adecuado como extractor de características y como codificador de prompts para modelos generativos multimodales.

La relevancia actual radica en su integración con el ecosistema Wan: los tensores son bit-idénticos al `text_encoder` en float32 de Wan2.1-T2V-1.3B-Diffusers y equivalen al redondeo bfloat16 del de Wan2.2-TI2V-5B-Diffusers. La licencia Apache 2.0 del modelo base se mantiene, aunque el formato de contenedor no es legible por transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (umT5), atención bidireccional con position bias relativo |
| Parámetros totales | no disponible (solo se distribuye el encoder de umT5-XXL; el recuento exacto del encoder no se indica) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (incluido el token de fin `</s>`) |
| Tipos de cuantización | int8 (pesos de capas lineales y embedding de vocabulario, una escala por canal de salida); bias de posición relativa y pesos RMSNorm en float32 |
| Idiomas soportados | no disponible (el modelo base umT5 es multilingüe, pero la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Karume `.krm` (secuencia de partes; la primera lleva el grafo y los descriptores); tokenizer en JSON (`karume-umt5-tokenizer/1`) |

## Arquitectura y entrenamiento
El modelo es el encoder de umT5-XXL, un transformer con atención multi-cabeza y sesgo de posición relativa tipo T5. La conversión mantiene un único grafo llamado `text_encoder` que recibe los `input_ids` de forma `[1, L]` y los índices de bucket de posición relativa `relative_position_buckets` de forma `[L, L]`, ambos int32, y devuelve los estados ocultos de la última capa en float32 con forma `[1, L, 4096]`. No hay padding ni máscara de atención: la longitud `L` cubre solo los tokens válidos del prompt, entre 2 y 512, incluido `</s>`.

Los índices de bucket se calculan en el host según la regla upstream de T5 para un encoder bidireccional con 32 buckets y distancia máxima de 128. Cada dirección usa 16 buckets: las distancias de 0 a 7 tienen un bucket cada una y las distancias mayores caen en 8 buckets espaciados logarítmicamente que comienzan en 8, 12, 16, 23, 32, 46, 64 y 91. La conversión sustituye `gelu_new` por el equivalente `GELU(approximate="tanh")` y cuantiza a int8 las matrices de las capas lineales y el embedding de vocabulario. No hubo reentrenamiento ni ajuste fino; los pesos proceden de google/umt5-xxl en el commit `66cb9e7e85526fe440a945569e42c72fb6cbc0ad`.

## Capacidades
- Extracción de características de texto: genera estados ocultos de 4096 dimensiones por token, útiles como embeddings contextuales para tareas downstream.
- Codificación de prompts para modelos de difusión: sirve como `text_encoder` en pipelines Wan, dado que sus tensores coinciden con los de Wan2.1-T2V-1.3B-Diffusers y Wan2.2-TI2V-5B-Diffusers.
- Ejecución en navegador, Node y Deno mediante WebGPU, sin dependencia de PyTorch.
- Tokenización integrada: incluye el tokenizer de umT5-XXL como tabla JSON, con vocabulario, scores, tokens añadidos y longitud máxima de 512.
- Manejo de texto multilingüe heredado del modelo base umT5 (aunque la model card no detalla la cobertura idiomática).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder.

## Casos de uso
- Generación de vídeo en el navegador: integrado en pipelines Wan2.1/Wan2.2 que corren sobre WebGPU, el encoder transforma el prompt de texto en embeddings que alimentan el modelo de difusión, permitiendo demos de texto-a-vídeo sin servidor GPU.
- Búsqueda semántica en aplicaciones web: los estados ocultos por token permiten calcular similitudes entre consultas y documentos directamente en el cliente, sin enviar datos a un backend.
- Clasificación de texto en el edge: usar los embeddings de 4096 dimensiones como entrada a un clasificador ligero que se ejecute en el navegador o en Node.
- Clustering y deduplicación de contenido: agrupar documentos o mensajes por similitud de embeddings generados localmente en Deno o Node.
- Sistemas de recomendación ligeros: codificar perfiles de usuario y elementos en el cliente para calcular afinidades sin exponer datos personales.
- Prototipado de pipelines multimodales: emplear el encoder como componente de texto en arquitecturas de difusión o recuperación que se ejecuten íntegramente en WebGPU.
- Análisis de sentimiento o topic modeling en el navegador: extraer representaciones de reseñas o comentarios y procesarlas con modelos pequeños posteriores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio ocupa 5,7 GB en int8; en ejecución, el grafo y los pesos cuantizados deben residir en memoria de la GPU. No se dispone de cifra exacta de VRAM pico.
- GPU recomendadas: cualquier GPU compatible con WebGPU; se espera funcionamiento en GPUs integradas modernas y dedicadas. No se especifican modelos concretos (A100, H100, RTX 4090) en la model card.
- Compatibilidad con GPU de consumo: sí, al estar orientado a WebGPU y cuantizado a int8; cabe en GPUs de consumo con suficiente memoria para alojar los pesos (el tamaño del repo sugiere al menos varios GB).
- Opciones de despliegue: exclusivamente el runtime Karume (`jsr:@karume/models/umt5`), en navegador, Node con implementación WebGPU o Deno. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hdae/karume-umt5-xxl | no disponible (solo encoder de umT5-XXL) | 512 tokens | Contenedor Karume `.krm` (int8) | Apache 2.0 | Hugging Face, runtime Karume |
| google/umt5-xxl | no disponible | 512 tokens | safetensors (modelo completo) | Apache 2.0 | Hugging Face, transformers |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers (text_encoder) | no disponible | 512 tokens | safetensors (float32) | Apache 2.0 | Hugging Face, diffusers |

La comparativa se limita al modelo base y al checkpoint de Wan del que proceden los tensores, ya que no se han identificado alternativas directas de encoder umT5 en formato WebGPU.

## Limitaciones y advertencias
- Solo se distribuye el encoder: no hay decoder ni lm_head, por lo que el modelo no puede generar texto.
- El contenedor `.krm` no es legible por transformers; requiere el runtime Karume y su pipeline `umt5-encoder/1`.
- La longitud máxima es de 512 tokens y no admite padding ni máscara de atención; los textos más largos deben truncarse.
- El tokenizer no aplica limpieza de prompt ni normalización Unicode, lo que puede afectar a la calidad en textos con caracteres especiales.
- Al ser una conversión no oficial, no está afiliada ni respaldada por Google; la model card remite a la documentación de google/umt5-xxl para capacidades, limitaciones y evaluación.
- No se han publicado evaluaciones propias de esta conversión; el rendimiento depende de la cuantización int8 y del runtime.
- Riesgo de sesgos y alucinaciones heredado del modelo base, no documentado en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el formato y el runtime Karume pueden imponer dependencias técnicas adicionales.

## Enlaces
- [Hugging Face: hdae/karume-umt5-xxl](https://huggingface.co/hdae/karume-umt5-xxl)
- [Modelo base: google/umt5-xxl](https://huggingface.co/google/umt5-xxl)
- [Wan-AI/Wan2.1-T2V-1.3B-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers)
- [Wan-AI/Wan2.2-TI2V-5B-Diffusers](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
