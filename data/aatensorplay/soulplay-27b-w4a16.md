# AATensorPlay/SoulPlay-27B-W4A16

## Resumen

SoulPlay-27B-W4A16 es la edición cuantizada en INT4 de pesos con activaciones en BF16 del modelo SoulPlay-27B, desarrollado por AATensorPlay e incubado en el ecosistema TensorPlay Mega. El modelo base está construido sobre Qwen/Qwen3.8-27B y está orientado a generación de texto conversacional con un enfoque declarado en inteligencia emocional y capacidades multimodales (visión).

La particularidad de esta edición es su formato de empaquetado propio, denominado `.mega` (megatensors), con shards binarios alineados a páginas de 4096 bytes y carga zero-copy mediante el motor MegaInfer. La cuantización utiliza esquema W4A16 con `group_size=128`, manteniendo en BF16 completo los pesos de visión, los embeddings y las capas de normalización. El repositorio ocupa 18,12 GiB distribuidos en 5 shards, frente a los 51,75 GiB de la versión BF16.

Su relevancia práctica radica en que permite ejecutar un modelo de 27B parámetros en una única GPU de 24 GB o en aceleradores domésticos MetaX C550, con profundidad de razonamiento por defecto ajustada a `reasoning_effort="medium"`. La licencia Apache-2.0 facilita el uso comercial, aunque el formato propietario `.mega` limita la portabilidad a herramientas estándar como llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8), multimodal con torre de visión; detalles internos de capas no disponibles |
| Parametros totales | 27B (según nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 (INT4 en pesos, BF16 en activaciones), `group_size=128`; visión, embeddings y norms en BF16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | TensorPlay `.mega` (megatensors), 5 shards binarios alineados a 4096 bytes, con `model.mega.index.json`; 18,12 GiB |

## Arquitectura y entrenamiento

El modelo es una cuantización posterior de SoulPlay-27B, que a su vez deriva de Qwen/Qwen3.8-27B. La arquitectura corresponde a la familia Qwen3.5/Qwen3.8, con componentes multimodales: la model card indica que los pesos de visión, los embeddings y las capas de normalización permanecen en BF16, mientras que las capas lineales se cuantizan a INT4 con activaciones en BF16.

La cuantización emplea agrupación de 128 elementos por grupo y un formato de almacenamiento propietario diseñado para carga zero-copy y acceso paginado en memoria. La inferencia se realiza con el runtime MegaInfer, orientado a GPUs NVIDIA Ampere o superiores y a los aceleradores domésticos MetaX C550. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card menciona una profundidad de razonamiento por defecto fijada en `reasoning_effort="medium"`, lo que sugiere un modo de razonamiento configurable, aunque no se detalla su implementación.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento con profundidad configurable (`reasoning_effort="medium"` por defecto).
- Capacidades multimodales de visión, con torre de visión mantenida en BF16.
- Orientación declarada a inteligencia emocional, según las etiquetas del repositorio.
- Servidor compatible con la API de OpenAI mediante `megainfer-server`.
- Inferencia offline desde Hugging Face o desde el espejo en ModelScope.
- No se documenta explícitamente soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documentan capacidades de audio.

## Casos de uso

- Asistente conversacional multilingüe (chino-inglés): el modelo genera respuestas naturales en ambos idiomas, lo que permite desplegarlo como backend de chat con la API compatible de OpenAI que ofrece `megainfer-server`.
- Atención al cliente con matiz emocional: el enfoque declarado en inteligencia emocional y la etiqueta `conversational` lo hacen adecuado para interacciones de soporte donde el tono y la empatía importan, siempre que se valide el comportamiento real.
- Análisis de imágenes en entornos con restricciones de memoria: al mantener la torre de visión en BF16 e cuantizar solo las capas lineales, se puede usar en tareas de descripción o preguntas sobre imágenes en una GPU de 24 GB.
- Despliegue en hardware doméstico MetaX C550: es uno de los pocos puntos de la ficha con soporte explícito del runtime MegaInfer, lo que lo convierte en opción para entornos con aceleradores de esa familia.
- Prototipado de aplicaciones en mercados de habla china: el espejo en ModelScope y el soporte nativo de chino facilitan el acceso y la distribución desde China continental.
- Evaluación de esquemas de cuantización W4A16: investigadores que comparan la pérdida de calidad entre BF16 (51,75 GiB) y W4A16 (18,12 GiB) pueden usar ambas ediciones como par de referencia.
- Servicio de generación de texto en infraestructura propia: la carga zero-copy y el formato paginado reducen el tiempo de arranque en servidores con disco NVMe, útil para despliegues con reinicios frecuentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18,12 GiB de pesos más el overhead de activaciones y contexto; encaja en GPUs de 24 GB.
- GPU recomendadas: NVIDIA Ampere o superiores (A100, H100, RTX 4090, etc.); soporte explícito para MetaX C550.
- Cabe en GPU de consumo: sí, en configuraciones de 24 GB como la RTX 4090, según indica la model card.
- Opciones de despliegue: MegaInfer (`python -m megainfer`, `megainfer-server`) con el formato `.mega`; para otros runtimes (Ollama, llama.cpp, vLLM, TGI) habría que usar la edición GGUF publicada aparte, no este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| SoulPlay-27B-W4A16 | 27B | No disponible | W4A16 (INT4) | Apache-2.0 | `.mega` (MegaInfer) |
| SoulPlay-27B (BF16) | 27B | No disponible | BF16 | Apache-2.0 | Safetensors, 51,75 GiB |
| SoulPlay-27B-GGUF | 27B | No disponible | Q4_K_M–Q8_0 + mmproj-F16 | Apache-2.0 | GGUF (llama.cpp/Ollama) |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible | No disponible | No disponible |

Las tres ediciones de SoulPlay comparten modelo base y licencia; difieren en formato, tamaño de descarga y motores de inferencia compatibles. No se dispone de datos de rendimiento para comparar calidad tras la cuantización.

## Limitaciones y advertencias

- Solo se declaran soporte de chino e inglés; el comportamiento en castellano u otros idiomas no está garantizado.
- No hay benchmarks publicados: el impacto de la cuantización W4A16 en calidad, razonamiento y visión debe validarse antes de producción.
- El formato `.mega` es propietario y exige el runtime MegaInfer; sin él, el repositorio no es utilizable y habría que recurrir a la edición GGUF o BF16.
- Riesgo de alucinación inherente a modelos generativos de este tamaño; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no especificada, lo que impide planificar aplicaciones con ventanas largas sin medirla previamente.
- El repositorio aparece con 0 descargas y 0 likes y tamaño declarado de 0,0 GB en la ficha de Hugging Face, en contradicción con los 18,12 GiB citados en la model card; conviene verificar la integridad de los archivos antes de usarlo.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen3.8-27B, cuyo texto de licencia no se ha verificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AATensorPlay/SoulPlay-27B-W4A16
- Modelo base BF16: https://huggingface.co/AATensorPlay/SoulPlay-27B
- Edición GGUF + visión: https://huggingface.co/AATensorPlay/SoulPlay-27B-GGUF
- Espejo en ModelScope: https://modelscope.cn/models/TensorMind/SoulPlay-27B-W4A16
- Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Ecosistema TensorPlay Mega: https://www.tensorplay.cn/
- Runtime MegaInfer: https://github.com/ohtensorplay/megainfer
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
