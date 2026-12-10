# mmssix/LFM2.5-VL-3B-W4A16-ffatconv-g32sym

## Resumen

LFM2.5-VL-3B-W4A16-ffatconv-g32sym es una cuantización GPTQ de 4 bits del modelo vision-language LiquidAI/LFM2.5-VL-3B, publicada por el usuario mmssix. El modelo base, desarrollado por Liquid AI, es un modelo de lenguaje e imagen de 3.123 millones de parámetros que combina un transformer de la familia LFM2.5 con una torre de visión SigLIP2, orientado a despliegues en el borde (edge) y entornos con recursos limitados.

La aportación principal de esta ficha es el empaquetado específico para vLLM con pesos de 4 bits en el modelo de lenguaje, manteniendo la torre de visión, el procesador de imagen, el tokenizer y la plantilla de chat del modelo original. El resultado es un checkpoint que, según las mediciones del autor, sirve un contexto de 32.768 tokens en una GPU de 6 GB (RTX 3050), con 2,61 GiB de pesos y 1,64 GiB de caché KV, lo que permite una concurrencia de 3,26 veces a contexto completo.

Es relevante ahora porque demuestra que es posible ejecutar un modelo multimodal con ventana de contexto larga en hardware de consumo muy ajustado, algo que hasta hace poco requería GPUs de centro de datos. No obstante, se trata de una cuantización de terceros (no oficial de Liquid AI) con licencia LFM1.0 y sin datos de benchmarks de calidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2.5 con torre de visión SigLIP2 (lfm2_vl) |
| Parametros totales | 3.123.483.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servicio probada) |
| Tipos de cuantizacion | GPTQ W4A16, 4 bits enteros empaquetados en int32, grupo 32, simétrico, sin desc_act, dampening 0.2 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | LFM1.0 (other) |
| Formato de pesos | safetensors (checkpoint GPTQ para vLLM/transformers) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-VL-3B combina un modelo de lenguaje de la familia LFM2.5 de Liquid AI con una torre de visión SigLIP2 para el procesamiento de imagen. La arquitectura del lenguaje incluye convoluciones cortas (short-convolution) además de atención, tal como refleja la lista de módulos cuantizados (`in_proj`/`out_proj` de las convoluciones cortas, proyecciones `q/k/v/out_proj` de atención y `w1/w2/w3` de feed-forward). El checkpoint conserva el procesador de imagen, el tokenizer y la plantilla de chat del modelo original.

Esta variante concreta no reentrena el modelo: aplica cuantización GPTQ mediante GPTQModel 7.4.0 sobre el checkpoint LiquidAI/LFM2.5-VL-3B. Se cuantizan a 4 bits las proyecciones del modelo de lenguaje (convoluciones cortas, atención y feed-forward), mientras que embeddings, normas, `lm_head` y la torre de visión permanecen sin empaquetar. Las activaciones y el cómputo se mantienen en 16 bits (BF16 en la configuración vLLM probada). El repositorio incluye `quantize_config.json` y un `quant_log.csv` por capa; el archivo de pesos contiene 1.205 tensores y ocupa 2,8 GB en total.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat del modelo base.
- Comprensión de imágenes (image-text-to-text) mediante torre SigLIP2 y procesador de imagen.
- Razonamiento y respuesta a preguntas sobre contenido visual.
- Soporte multilingüe en 16 idiomas (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Servicio compatible con la API OpenAI (`/v1/chat/completions`, `/v1/models`, `/health`) a través de vLLM.
- Acepta contenido `image_url` en formato compatible con OpenAI (por ejemplo, data URLs con imágenes codificadas en base64).
- Capacidad de servir contexto largo (32.768 tokens) con concurrencia limitada en GPUs pequeñas.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Servicio de visión por computadora en el borde: desplegar el modelo en una RTX 3050 de 6 GB para describir o analizar imágenes localmente, sin depender de la nube, gracias a los 2,61 GiB de pesos y la caché KV de 1,64 GiB medidas.
- Asistente de accesibilidad: procesar capturas o fotos enviadas por el usuario y generar descripciones en castellano u otros 15 idiomas, con latencia de aproximadamente 1,6 s para prompts de imagen de unos 1.800 tokens.
- Moderación de contenido visual: clasificar y describir imágenes en pipelines de revisión, aprovechando la ventana de 32K tokens para incluir contexto textual extenso junto a la imagen.
- Extracción de información de documentos escaneados: combinar una imagen de página con instrucciones de extracción en texto, usando el contexto largo para mantener varias páginas o instrucciones en una sola petición.
- Prototipado de aplicaciones multimodales: servir el modelo con vLLM y la API compatible con OpenAI para iterar rápidamente en un entorno de desarrollo con hardware de consumo.
- Atención al cliente con soporte visual: gestionar conversaciones multi-turno donde el usuario adjunta imágenes (productos, errores de pantalla), con concurrencia de hasta 4 secuencias configurada en el perfil probado.
- Investigación en eficiencia de modelos: usar el checkpoint como referencia para estudiar el equilibrio memoria/velocidad de cuantizaciones W4A16 en modelos vision-language, con métricas de servicio documentadas (33,4 tokens/s de generación, 5,02 GiB de pico en concurrencia de cuatro imágenes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo documenta métricas de servicio medidas en un host concreto:

| Metrica de servicio | Resultado medido |
|---|---:|
| Memoria de pesos reportada por vLLM | 2,61 GiB |
| Caché KV con `--gpu-memory-utilization 0.85` | 1,64 GiB |
| Capacidad de caché KV | 106.902 tokens |
| Concurrencia máxima a 32.768 tokens/petición | 3,26× |
| Límite de secuencias del motor | 4 (`--max-num-seqs 4`) |
| Pico en prueba de concurrencia con cuatro imágenes | 5,02 GiB |
| Ida y vuelta de petición de texto pequeña | ~0,2 s |
| Ida y vuelta de prompt de imagen de ~1.800 tokens | ~1,6 s |
| Cuatro prompts de imagen concurrentes de ~1.800 tokens | todos HTTP 200 en 5,9 s de tiempo de pared |
| Throughput de generación visto en log de vLLM | 33,4 tokens/s |

Estas cifras corresponden a una NVIDIA GeForce RTX 3050 de 6 GB (5,72 GiB utilizables por vLLM), driver 615.71.09, vLLM 0.29.0, PyTorch 2.13.0 y Transformers 5.17.0. No son benchmarks estandarizados de calidad ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,61 GiB de pesos más caché KV; el perfil probado usa 5,02 GiB de pico con cuatro peticiones de imagen concurrentes.
- GPU recomendadas: NVIDIA GeForce RTX 3050 de 6 GB (probada), y por capacidad cualquier GPU con al menos 6 GB de VRAM; GPUs de centro de datos como A100 o H100 no están probadas en la información disponible pero son compatibles por capacidad.
- Cabe en GPU de consumo: sí, según el autor, en una RTX 3050 de 6 GB con contexto de 32K y `--gpu-memory-utilization 0.85`.
- Opciones de despliegue: vLLM 0.29.0 (configuración validada), con soporte de transformers por la librería declarada. No es un checkpoint GGUF, por lo que no está pensado para llama.cpp u Ollama.
- Latencia y throughput estimados: ~0,2 s para texto pequeño, ~1,6 s para prompt de imagen de ~1.800 tokens, 33,4 tokens/s de generación y 5,9 s de tiempo de pared para cuatro imágenes concurrentes en el host probado.
- Requisitos de software: CUDA, PyTorch compatible, `VLLM_USE_FLASHINFER_SAMPLER=0` en la configuración probada; tiempo de arranque de aproximadamente un minuto (más con caché de compilación en frío); timeout de servicio de al menos 600 s recomendado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-3B-W4A16-ffatconv-g32sym (esta ficha) | 3.123 M | 32.768 | GPTQ W4A16 | LFM1.0 | Hugging Face (mmssix) |
| LiquidAI/LFM2.5-VL-3B (base) | 3.123 M | no disponible en la información | BF16 (original) | LFM1.0 | Hugging Face (LiquidAI) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (vision-language de ~3B parámetros) en los datos proporcionados, por lo que la comparativa se limita al modelo base y a esta cuantización.

## Limitaciones y advertencias

- Es una cuantización de terceros (mmssix), no oficial de Liquid AI; la calidad puede diferir del modelo base en BF16.
- No hay benchmarks de calidad publicados: no se puede evaluar la degradación introducida por la cuantización W4A16.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos sobre su magnitud en esta variante.
- La concurrencia de 3,26× es la capacidad de caché KV a contexto completo; cuatro peticiones simultáneas de 32K tokens no caben todas en caché KV.
- El perfil probado usa `--max-num-seqs 4`, lo que limita el paralelismo del motor.
- Licencia LFM1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar (no es Apache 2.0 ni MIT).
- vLLM no tiene autenticación por defecto; el autor advierte de no exponer el servidor en `0.0.0.0` sin protección.
- No es un checkpoint GGUF: no puede usarse directamente con llama.cpp u Ollama.
- Solo se documentan métricas de un único host (RTX 3050); el rendimiento en otras GPUs puede variar.
- No se documenta soporte de tool calling ni modo thinking en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmssix/LFM2.5-VL-3B-W4A16-ffatconv-g32sym
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
- Licencia LFM1.0: https://huggingface.co/mmssix/LFM2.5-VL-3B-W4A16-ffatconv-g32sym/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
