# FengXi520/mai_replier-9b-v3.1-rl9-GGUF

## Resumen

`mai_replier-9b-v3.1-rl9-GGUF` es una cuantización comunitaria en formato GGUF del modelo `tcmofashi/mai_replier-9b-v3.1-rl9`, publicada por el usuario FengXi520. El modelo base es un modelo multimodal de tipo image-text-to-text de aproximadamente 8,95 mil millones de parámetros, orientado a conversación en chino y especializado en respuestas breves para chats de grupo. La cuantización la realiza la comunidad; el entrenamiento y el ajuste fino corresponden al autor original del modelo base.

El paquete incluye tres artefactos: los pesos principales en Q4_K_M para conversación solo de texto, un codificador visual y capa de proyección en F16 (`mmproj`) que se carga junto al modelo principal para inferencia imagen-texto, y un `Modelfile` con plantilla y parámetros de muestreo para Ollama. La arquitectura se etiqueta como `qwen3_5`, con atención lineal en parte de sus capas, y se ejecuta mediante llama.cpp b13642 o versiones de Ollama compatibles con Qwen3.5 GGUF.

Su relevancia es acotada pero clara: cubre un caso de uso concreto (generación de réplicas cortas y contextualizadas en conversaciones de grupo en chino, con entrada opcional de imagen) y lo hace en un tamaño que cabe en GPU de consumo tras cuantización a 4 bits, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal en parte de las capas, etiquetada como `qwen3_5` |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (pesos principales); F16 para el `mmproj` (codificador visual y proyección) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

La model card identifica el modelo como `qwen3_5`, lo que apunta a una familia de transformers con mecanismos de atención lineal en determinadas capas, si bien no se detalla el número de capas, la dimensión oculta ni la proporción de capas con atención lineal frente a atención completa. El pipeline declarado es `image-text-to-text`, con un codificador visual y una capa de proyección separados que se distribuyen como archivo `mmproj` en F16 y se cargan junto al modelo principal en llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento; el sufijo `rl9` del nombre sugiere una fase de refuerzo, pero no hay documentación que lo confirme. La conversión a GGUF se realizó con llama.cpp b13642 partiendo de los pesos BF16 originales, conservando los tensores de proyección de atención lineal como tensores independientes. La plantilla de chat incluida desactiva el modo de razonamiento por defecto.

## Capacidades

- Generación de texto conversacional en chino, con énfasis en respuestas cortas y contextualizadas para chats de grupo.
- Comprensión de imágenes en modo image-text-to-text mediante el archivo `mmproj` F16 cargado junto al modelo principal (la model card cita como prueba la identificación de un círculo rojo sobre fondo blanco).
- Soporte de conversaciones multi-turno mediante el formato de dos mensajes del modelo base: rol y contexto en `system`, historial y mensaje a responder en `user`.
- Plantilla de chat compatible con llama.cpp (`--jinja`) y con Ollama mediante `Modelfile`.
- Modo de razonamiento desactivable: la plantilla por defecto lo desactiva y el autor recomienda `enable_thinking=false` si el cliente sobrescribe la plantilla.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Réplicas automáticas en chats de grupo en chino: el modelo recibe el historial y el último mensaje en el bloque `user`, y devuelve una respuesta breve con el tono y el rol definidos en `system`. Su ajuste específico para este formato lo hace adecuado frente a modelos generalistas que tienden a respuestas más largas.
- Moderación asistida con contexto visual: combinando el modelo principal con el `mmproj` F16, se puede pasar una imagen publicada en el grupo junto al texto y obtener un comentario o una evaluación en una sola frase.
- Bots de comunidad en Ollama: el `Modelfile` incluido permite crear el modelo con `ollama create` y desplegarlo en local sin infraestructura adicional, con los parámetros de muestreo ya fijados por el autor.
- Integración en clientes compatibles con endpoints: el repo está marcado como `endpoints_compatible`, por lo que puede servirse desde backends que expongan la API de chat completions y consumirse desde aplicaciones existentes.
- Prototipado de asistentes conversacionales en chino en GPU de consumo: la cuantización Q4_K_M reduce el peso a un rango manejable para tarjetas de 8-12 GB, lo que permite iterar sobre plantillas y roles sin coste de nube.
- Evaluación comparativa de cuantizaciones: al publicarse junto a los pesos BF16 de referencia y a un `SHA256SUMS.txt`, sirve para medir la degradación de calidad introducida por Q4_K_M en una tarea conversacional concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo completo ocupa 6,5 GB; el archivo principal Q4_K_M ronda los 5-5,5 GB y el `mmproj` F16 añade aproximadamente 1 GB. Para conversación solo de texto, un presupuesto de 6-8 GB de VRAM es suficiente; para imagen-texto, 8-10 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más para texto (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para imagen-texto con margen, RTX 4080, RTX 4090 o GPUs de datacenter como A100/H100 si se necesita mayor throughput.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM usando Q4_K_M; en GPUs de 6 GB requeriría cuantizaciones más agresivas no publicadas en este repo.
- Opciones de despliegue: Ollama (con el `Modelfile` incluido, solo texto), llama.cpp mediante `llama-mtmd-cli` con `--jinja` y `--mmproj` para imagen-texto, y backends compatibles con endpoints. No se documenta soporte de vLLM ni TGI para esta cuantización.
- Latencia y throughput estimados: no disponibles. La model card solo indica que la inferencia se probó con llama.cpp b13642.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mai_replier-9b-v3.1-rl9-GGUF (este) | 8,95 B | No disponible | Sí (image-text-to-text) | Apache 2.0 | GGUF en Hugging Face |
| tcmofashi/mai_replier-9b-v3.1-rl9 (base) | 8,95 B | No disponible | Sí | Apache 2.0 | Pesos BF16 en Hugging Face |
| Qwen3.5 9B (familia referenciada por el tag `qwen3_5`) | ~9 B | No disponible | Según variante | Apache 2.0 (según familia) | Hugging Face |

La comparativa se limita a estas referencias porque la información disponible no incluye datos de rendimiento ni de contexto que permitan contrastar con alternativas de otros autores.

## Limitaciones y advertencias

- El modelo solo declara soporte de chino (`zh`); su comportamiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Es una cuantización comunitaria, no oficial: la calidad puede diferir de los pesos BF16 originales y el autor de la cuantización no es el autor del entrenamiento.
- La model card no documenta sesgos, tasas de alucinación ni evaluaciones de seguridad; al estar ajustado para respuestas de chat de grupo, puede producir réplicas coloquiales o fuera de tono en contextos formales.
- El modo de razonamiento debe desactivarse explícitamente si el cliente sobrescribe la plantilla; de lo contrario pueden aparecer etiquetas think en la salida.
- La inferencia imagen-texto requiere un backend que cargue el `mmproj` por separado; Ollama con el `Modelfile` incluido solo cubre texto.
- No se documenta longitud de contexto máxima, por lo que no debe asumirse una ventana concreta en producción sin verificarla.
- La licencia Apache 2.0 permite uso comercial, pero no hay información sobre los datos de entrenamiento del modelo base ni sobre posibles restricciones adicionales de los mismos.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/FengXi520/mai_replier-9b-v3.1-rl9-GGUF
- Modelo base: https://huggingface.co/tcmofashi/mai_replier-9b-v3.1-rl9
- Pesos BF16 originales: https://huggingface.co/tcmofashi/mai_replier-9b-v3.1-rl9/tree/e6abb43585de38ef24f75f10f0e222aa9f51c723
- Plantilla de prompt del modelo base: https://huggingface.co/tcmofashi/mai_replier-9b-v3.1-rl9#三prompt-模板复古回复器双消息格式
- Release de llama.cpp b13642: https://github.com/ggml-org/llama.cpp/releases/tag/b13642
