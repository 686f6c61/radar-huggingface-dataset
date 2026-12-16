# mradermacher/cole-2b-GGUF

## Resumen

`mradermacher/cole-2b-GGUF` es la colección de cuantizaciones en formato GGUF del modelo `ColeAImodels/cole-2b`, publicada por el usuario mradermacher (nethype GmbH) bajo licencia Apache 2.0. Se trata de un modelo de 2.000 millones de parámetros orientado a tareas de agente y generación de código, etiquetado con la familia `qwen3.5` y construido como adaptador LoRA sobre una base de dicha familia.

El repositorio no contiene el modelo original sino conversiones estáticas a GGUF pensadas para su ejecución en entornos locales con llama.cpp, Ollama, LM Studio y herramientas compatibles. Incluye cuantizaciones desde Q2_K (1,1 GB) hasta f16 (4,0 GB), además de dos ficheros `mmproj` (proyección multimodal) en Q8_0 y f16, lo que indica que el modelo base soporta entrada de imágenes.

Su relevancia radica en que permite desplegar un modelo de 2B con capacidades de agente y código en hardware muy modesto, con tamaños de fichero de entre 1,1 y 2,2 GB para las cuantizaciones prácticas, lo que lo hace apto para GPUs de consumo, portátiles y dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun etiquetas del autor); detalles internos no disponibles |
| Parametros totales | 2B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base `ColeAImodels/cole-2b`) |

## Arquitectura y entrenamiento

El modelo base `ColeAImodels/cole-2b` se etiqueta como perteneciente a la familia `qwen3.5` y se distribuye como adaptador LoRA (tags `lora` y `base_model:adapter`), lo que sugiere un ajuste fino sobre un modelo Qwen3.5 de 2B. La model card del repositorio GGUF no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de este repositorio concreto no está en el entrenamiento sino en la distribución: mradermacher genera cuantizaciones estáticas (sin imatrix) mediante su pipeline de conversión `convert_type: hf`, con `quantize_version: 2` y `output_tensor_quantised: 1`. La presencia de ficheros `mmproj` confirma que el modelo conserva la torre de visión del modelo base, por lo que admite entrada multimodal en los clientes que soportan proyección multimodal (por ejemplo, llama.cpp con `--mmproj`).

## Capacidades

- Generación de texto conversacional en inglés.
- Generación y asistencia de código (tag `coding`).
- Flujos de agente y razonamiento multi-paso (tag `agent`).
- Soporte multimodal de entrada (imágenes) mediante los ficheros `mmproj` Q8_0 y f16.
- Compatibilidad con endpoints (tag `endpoints_compatible`), es decir, puede servirse mediante APIs compatibles con OpenAI.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente de código en local: con cuantizaciones Q4_K_M (1,4 GB) o Q5_K_M (1,6 GB) el modelo cabe en cualquier GPU de 4 GB o incluso en CPU, lo que permite autocompletado y generación de fragmentos de código sin depender de servicios en la nube.
- Agente autónomo ligero en dispositivos de borde: el tag `agent` y el tamaño reducido lo hacen adecuado para orquestar llamadas a herramientas en Raspberry Pi, mini-PC o portátiles sin GPU dedicada.
- Análisis de capturas y documentos con imagen: los ficheros `mmproj` permiten pasar imágenes al modelo para tareas de descripción, extracción de texto o respuesta a preguntas visuales en entornos locales.
- Servidor de inferencia compatible con OpenAI: el tag `endpoints_compatible` facilita integrarlo detrás de clientes que esperan la API de OpenAI (por ejemplo, mediante llama.cpp server o vLLM con soporte GGUF).
- Prototipado de pipelines de agentes: al ser un modelo de 2B, el coste por iteración es bajo, lo que permite experimentar con bucles de razonamiento y tool calling antes de escalar a modelos mayores.
- Educación e investigación: útil para estudiar el comportamiento de modelos pequeños ajustados con LoRA y comparar el impacto de distintas cuantizaciones (Q2_K frente a Q8_0) en tareas de código y agente.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, es apto para procesar código o datos internos sin salida a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): entre 1,1 GB (Q2_K) y 2,2 GB (Q8_0); f16 requiere unos 4,0 GB. Los ficheros `mmproj` añaden 0,5 GB (Q8_0) o 0,8 GB (f16) si se usa la entrada multimodal.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente para cuantizaciones Q4_K_M o Q5_K_M; para Q8_0 se recomienda al menos 6 GB. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en RTX 3050 4 GB, RTX 3060 6/12 GB, RTX 4060, RTX 4090, así como en Apple Silicon con memoria unificada de 8 GB o más.
- También es viable en CPU: las cuantizaciones Q4_K_S y Q4_K_M (1,3-1,4 GB) están marcadas como "fast, recommended" por el autor, lo que sugiere ejecución razonable en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (llama.cpp server con API OpenAI). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones; sería necesario usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `mradermacher/cole-2b-GGUF` | 2B | no disponible | Apache 2.0 | GGUF | Cuantizaciones de `ColeAImodels/cole-2b`, familia Qwen3.5, con soporte multimodal |
| `Qwen/Qwen3.5-2B` (referenciado en license_link) | 2B | no disponible | Apache 2.0 | safetensors | Modelo base de la familia; el enlace de licencia del repo apunta a su LICENSE |
| `ColeAImodels/cole-2b` | 2B | no disponible | Apache 2.0 | safetensors | Modelo original del que derivan estas cuantizaciones |

No se dispone de datos de benchmarks ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría (por ejemplo, Llama 3.2 1B/3B o Gemma 2 2B); la comparación se limita a los metadatos disponibles.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente como inglés (`en`); su rendimiento en castellano no está garantizado.
- Recuento de parámetros no verificado: el tamaño de 2B proviene del nombre del modelo; el autor advierte explícitamente de que el recuento no está verificado y no debe inferirse VRAM a partir de él.
- Cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el propio autor marca Q3_K_M como "lower quality".
- No hay cuantizaciones con imatrix/weighted disponibles en el momento de la publicación, lo que puede afectar a la calidad de las cuantizaciones IQ.
- Riesgo de alucinación: no hay datos publicados sobre tasas de alucinación; en un modelo de 2B es esperable un riesgo elevado en tareas de razonamiento complejo.
- Licencia Apache 2.0: permite uso comercial, pero el enlace de licencia apunta al LICENSE de `Qwen/Qwen3.5-2B`, por lo que conviene verificar las condiciones del modelo base antes de producción.
- Modelo recién publicado (0 descargas, 0 likes en el momento de la consulta): no hay evidencia comunitaria de calidad ni de estabilidad.
- El repositorio ocupa 19,7 GB en total por incluir todas las cuantizaciones; descargar solo el fichero necesario.
- Soporte de tool calling y modo thinking no confirmado en la documentación disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/cole-2b-GGUF
- Modelo base: https://huggingface.co/ColeAImodels/cole-2b
- Licencia referenciada (Qwen3.5-2B): https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Página de descargas del autor: https://hf.tst.eu/model#cole-2b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
