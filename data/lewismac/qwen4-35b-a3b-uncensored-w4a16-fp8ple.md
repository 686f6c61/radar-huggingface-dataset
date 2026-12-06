# lewismac/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE

## Resumen

Qwen4-35B-A3B Uncensored W4A16 es una cuantización mixta del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) publicado por el equipo Qwen de Alibaba. La variante la ha producido el usuario lewismac combinando los pesos del modelo base con la ablación direccional de OpenUncensored/Qwen4-35B-A3B-Uncensored, lo que elimina parte de los comportamientos de rechazo alineados del modelo original. El resultado se distribuye en formato compressed-tensors con expertos enrutados en INT4 y el resto de componentes en BF16 o FP8.

El interés de esta ficha reside en que combina tres cosas poco habituales: una arquitectura MoE de 35B parámetros totales con unos 3B activos por token (según el sufijo A3B), una cuantización selectiva W4A16 que reduce el peso del checkpoint a 45,7 GB, y un proceso de abliteración que modifica el comportamiento de seguridad. El contexto, los datos de entrenamiento y los benchmarks del modelo base no se detallan en la información proporcionada.

El repositorio se creó el 5 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones. Está pensado para servirse con vLLM mediante la imagen `vllm/vllm-openai:qwen4`, y el autor lo generó sobre cuatro RTX 3090. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con expertos enrutados y expertos compartidos; incluye cabecera MTP y hyper-connections |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B por token (según sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados INT4 (grupo 32, simétrico, MSE observer); tabla n-gram PLE en FP8 E4M3; resto en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized); 34 shards, 95.849 tensores, 45,7 GB (42,6 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: cada token activa un subconjunto reducido de parámetros (unos 3B de los 35B totales), lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La model card menciona componentes concretos: expertos enrutados, expertos compartidos, atención, routers, hyper-connections, embeddings, lm_head y una cabecera MTP (multi-token prediction). También incorpora una tabla n-gram asociada a PLE, que en esta variante se almacena en FP8 E4M3.

Sobre el entrenamiento del modelo base no se aporta información: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Lo que sí se documenta es el proceso de esta variante. Primero se aplica una ablación direccional procedente de OpenUncensored/Qwen4-35B-A3B-Uncensored mediante el fichero `edit.safetensors`, que modifica direcciones en el espacio de activaciones para atenuar respuestas de rechazo. Después se cuantizan solo los expertos enrutados a INT4 con observador MSE y se copia byte a byte la tabla n-gram desde Qwen/Qwen4-35B-A3B-FP8. El resto de tensores se mantiene en BF16 para preservar precisión en atención, routers y embeddings.

## Capacidades

- Generación de texto y razonamiento multietapa, heredados del modelo base MoE.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), por lo que acepta entradas multimodales.
- Predicción multi-token (cabecera MTP), que puede habilitar decodificación especulativa en servidores compatibles.
- Comportamiento "uncensored": la ablación direccional reduce los rechazos ante peticiones que el modelo original declinaría.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Multilingüe: limitado a inglés según la etiqueta de idioma del repositorio.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteración: comparar las respuestas del modelo base con esta variante permite estudiar qué direcciones de activación codifican los comportamientos de rechazo y cómo afecta la ablación a otras capacidades.
- Despliegue en hardware de gama alta para consumo: al ocupar 45,7 GB en INT4, el checkpoint cabe en cuatro RTX 3090 o dos A100 de 80 GB, lo que facilita servir un MoE de 35B en infraestructura propia sin recurrir a FP16.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o narrativa con temáticas sensibles donde los rechazos del modelo alineado resultan un obstáculo, asumiendo la responsabilidad legal del uso.
- Evaluación de cuantización selectiva: sirve como caso de estudio de cómo afecta cuantizar solo los expertos enrutados a INT4 mientras se mantienen routers y atención en BF16, midiendo la degradación frente al modelo original.
- Procesamiento de documentos con imagen y texto: al declarar el pipeline `image-text-to-text`, puede emplearse en tareas de extracción o descripción de contenido visual combinado con texto, siempre que se valide su calidad real.
- Pruebas de robustez y red teaming: útil para generar respuestas adversariales y evaluar filtros de seguridad en pipelines de producción antes de desplegar modelos alineados.
- Inferencia de alto rendimiento con vLLM: la integración con compressed-tensors y la imagen `vllm/vllm-openai:qwen4` permiten servir el modelo con batching continuo y decodificación especulativa vía MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 45,7 GB solo para los pesos; con caché KV y overhead de vLLM conviene prever entre 55 y 70 GB según longitud de contexto y batch.
- GPU recomendadas: 4x RTX 3090 (configuración usada por el autor), 2x A100 80 GB, 2x H100 80 GB o 1x H200 si se ajusta el batch.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU de 24 GB (cuatro RTX 3090 o 4090). No cabe en una única GPU de consumo.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soporte nativo de compressed-tensors). llama.cpp, Ollama y TGI no están confirmados para este formato.
- Latencia y throughput: no disponibles. Al activar solo ~3B parámetros por token, el throughput debería ser notablemente superior al de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored W4A16 (este) | 35B totales / ~3B activos | no disponible | INT4 expertos + BF16/FP8 resto | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 original | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / ~3B activos | no disponible | BF16 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / ~3B activos | no disponible | FP8 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La ablación direccional puede degradar capacidades generales (razonamiento, instrucciones, coherencia) además de eliminar rechazos; no hay evaluaciones publicadas que cuantifiquen ese daño.
- El modelo "uncensored" puede generar contenido dañino, ilegal o sexualmente explícito; el usuario asume la responsabilidad legal y ética de su despliegue.
- Riesgo de alucinación inherente al modelo base, sin datos específicos sobre su magnitud.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- La cuantización INT4 de expertos puede introducir pérdida de precisión frente al modelo en BF16, especialmente en tareas de código y matemáticas.
- El repositorio tiene 0 descargas y 0 likes, y se creó el 5 de diciembre de 2026; no hay validación comunitaria de su calidad.
- El tamaño del repo figura como 0.0 GB pese a declararse 45,7 GB de pesos, lo que sugiere que los ficheros podrían no estar completamente subidos o que la metadata no se ha actualizado.
- Uso comercial permitido por Apache-2.0, pero la licencia del proceso de abliteración (OpenUncensored) no se detalla; conviene verificar antes de explotación comercial.
- El soporte de tool calling, agentes y modo thinking no está confirmado para esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante uncensored de origen: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
