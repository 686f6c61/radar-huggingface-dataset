# anionex/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una conversión cuantizada a 4 bits del checkpoint oficial Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario anionex para su ejecución en Apple Silicon mediante MLX. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros nominales y 3 mil millones de parámetros activos por token, orientado a generación de texto e imagen-a-texto (pipeline image-text-to-text). Esta versión concreta aplica cuantización afín de 4 bits con grupos de 64 pesos sobre el modelo de lenguaje y los embeddings de n-gram, mientras que los routers del MoE y el codificador de visión conservan la precisión original.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de escala media-alta en hardware de consumo de Apple con memoria unificada, algo que el checkpoint BF16 original no permite de forma práctica. El repositorio ocupa 32,2 GB y contiene 2.604 tensores, con 32.154.633.936 bytes de datos tensoriales. La conversión se realizó localmente verificando los 33 shards de origen contra sus hashes SHA-256 del repositorio ModelScope.

Se trata de una conversión de comunidad (0 descargas, 0 likes en el momento de la consulta) bajo licencia Apache 2.0, que hereda las capacidades del modelo base pero omite la cabeza opcional de predicción multi-token. Su interés es fundamentalmente práctico: despliegue local en Mac con MLX-LM, inferencia multimodal y texto autorregresivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal (texto + imagen) |
| Parametros totales | 55.964.573.296 (dato safetensors); nominal 35B en el nombre del modelo base |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín MLX, grupos de 64 pesos (modelo de lenguaje y embeddings de n-gram); routers MoE y codificador de visión en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 2.604 tensores, 32.154.633.936 bytes de datos tensoriales |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35 mil millones de parámetros nominales y 3 mil millones activos por token, según la nomenclatura A3B. Esta conversión MLX mantiene la arquitectura del modelo de lenguaje y del codificador de visión, aplicando cuantización afín de 4 bits con grupos de 64 pesos al modelo de lenguaje y a los embeddings de n-gram, mientras que los routers del MoE y el codificador de visión permanecen en su precisión de origen. La conversión se realizó con mlx-lm (PR 2141, commit 9e1accb) y MLX 0.32.5, verificando cada uno de los 33 shards de origen contra su SHA-256 de ModelScope antes de convertir.

Esta versión omite la cabeza opcional de predicción multi-token del modelo base y no incluye detalles sobre el dataset de entrenamiento, el número de tokens, la composición de datos ni las fases de alineación (RLHF/DPO) del modelo original. El repositorio incluye el tokenizador y la plantilla de chat de compatibilidad del upstream. La model card menciona un modo de razonamiento controlable mediante un parámetro de plantilla de chat (etiquetas think desactivables), pero no se documentan innovaciones de decodificación especulativa ni atención lineal específicas de esta conversión.

## Capacidades

- Generación de texto autorregresiva en local sobre Apple Silicon.
- Entrada de imagen (pipeline image-text-to-text): el codificador de visión se conserva en precisión original, lo que permite tareas de descripción, VQA y razonamiento sobre imágenes.
- Modo de razonamiento controlable: la plantilla de chat admite desactivar las etiquetas think para respuestas directas.
- Conversación multi-turno mediante la plantilla de chat incluida.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades multilingües: no disponibles (el ejemplo de la model card usa chino, lo que sugiere cobertura al menos de chino e inglés, pero no se confirma).
- Predicción multi-token: omitida en esta conversión.
- Servidor compatible con API OpenAI (`/v1/chat/completions`) vía `mlx_lm.server`.

## Casos de uso

- Inferencia local multimodal en Mac: ejecutar el modelo con `mlx_lm.server` en un Apple M5 Pro con 48 GiB de memoria unificada permite prototipar asistentes que reciben imágenes y texto sin depender de la nube, aprovechando los 32 GB de pesos cuantizados.
- Descripción y análisis de imágenes en local: el codificador de visión en precisión original permite tareas de captioning y VQA para catalogación de imágenes o accesibilidad, con la ventaja de que ningún dato sale del equipo.
- Asistente conversacional de escritorio: la plantilla de chat y el servidor compatible con la API de OpenAI permiten integrar el modelo en aplicaciones de escritorio que ya hablan el protocolo de OpenAI, sin reescribir el cliente.
- Evaluación de modelos MoE en Apple Silicon: investigadores pueden medir el comportamiento de un MoE de 35B/3B activos en hardware de consumo, usando los benchmarks de prefill y decode publicados como referencia (1.026 tok/s de prefill a 512 tokens de entrada, 44,83 tok/s de decode).
- Generación de texto con razonamiento controlable: el parámetro `enable_thinking` de la plantilla de chat permite alternar entre respuestas directas y cadenas de razonamiento según la tarea, útil en pipelines donde la latencia importa.
- Prototipado offline y entornos air-gapped: al ser una conversión local con pesos verificados por hash, encaja en entornos sin conexión donde se requiere trazabilidad de la procedencia de los pesos.
- Desarrollo de aplicaciones MLX: sirve como referencia para portar otros checkpoints Qwen4 a MLX-LM y validar la paridad de tokens greedy y log-probabilidades entre la implementación base y la optimizada.

## Benchmarks y rendimiento

La model card solo publica un benchmark de inferencia local en Apple M5 Pro (16 núcleos GPU, 48 GiB de memoria unificada, macOS 26.6, MLX 0.32.5), con medianas de tres ejecuciones en caliente y caché de secuencia vacía. El prefill se mide hasta el primer token generado y el decode cubre los siguientes 128 intervalos autorregresivos. El tamaño de chunk de prefill medido fue de 2.048 tokens.

| Tokens de entrada | Prefill (tok/s) | Decode (tok/s) | Tiempo al primer token (s) |
| ---: | ---: | ---: | ---: |
| 512 | 1026,84 | 44,83 | 0,499 |
| 2048 | 1399,88 | 43,00 | 1,463 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: los pesos cuantizados ocupan aproximadamente 32,2 GB (32.154.633.936 bytes de datos tensoriales), por lo que se necesita un Mac con al menos 48 GiB de memoria unificada para dejar margen a la caché KV y al contexto.
- Hardware probado: Apple M5 Pro con 16 núcleos GPU y 48 GiB de memoria unificada.
- GPUs NVIDIA: no aplicable directamente; esta conversión es específica de MLX y no se distribuye en GGUF ni en formato compatible con CUDA.
- ¿Cabe en GPU de consumo? No en GPUs NVIDIA de consumo con 24 GB o menos; sí en Mac con memoria unificada de 48 GiB o superior.
- Despliegue: `mlx_lm.server` (API compatible con OpenAI) con MLX 0.32.5 y mlx-lm en el commit 9e1accb (PR 2141). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.026–1.400 tok/s y decode de 43–45 tok/s en el hardware de referencia; tiempo al primer token de 0,5 s (512 tokens) y 1,46 s (2.048 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (esta ficha) | 55,96B (safetensors) / 35B nominal | 3B | no disponible | safetensors MLX 4-bit | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base, BF16) | 35B nominal | 3B | no disponible | safetensors BF16 | Apache 2.0 | ModelScope / Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones de contexto del modelo base en la información proporcionada, por lo que no es posible una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Conversión de comunidad sin validación oficial por parte de Alibaba Qwen: aunque se verificaron los hashes de los shards de origen, no hay garantía de paridad funcional completa con el modelo base.
- Se omite la cabeza de predicción multi-token, por lo que cualquier funcionalidad que dependa de ella no estará disponible.
- Solo funciona en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni compatibles con CUDA en este repositorio.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad para esta conversión.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base, no evaluados aquí.
- Idiomas soportados no declarados oficialmente; el ejemplo de la model card está en chino, lo que no garantiza cobertura multilingüe amplia.
- Longitud de contexto no disponible: no se puede planificar el uso con documentos largos sin consultar la model card original.
- Requiere versiones muy específicas del runtime (MLX 0.32.5 y un commit concreto de mlx-lm), lo que complica la reproducibilidad a medio plazo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la calidad de la cuantización recae en el usuario.
- Con 0 descargas y 0 likes, no hay evidencia de uso en producción ni reportes de la comunidad sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anionex/Qwen4-35B-A3B-MLX-4bit
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen4-35B-A3B
- PR de mlx-lm para Qwen4: https://github.com/ml-explore/mlx-lm/pull/2141
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
