# llmsforall/Millie-2-Flash-Preview-2026-12-05

## Resumen

Millie-2-Flash-Preview-2026-12-05 es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario llmsforall y publicado en Hugging Face. Su objetivo es adaptar el modelo base para generación de texto en dispositivo (on-device), empaquetando los pesos en formato GGUF cuantizado junto con un router lookahead entrenado, de modo que el conjunto completo ocupe 26,75 GB y pueda ejecutarse en hardware de consumo, incluidos iPhone y Apple Silicon.

El modelo hereda la arquitectura del Qwen4-35B-A3B (un transformer con mezcla de expertos, MoE, según la nomenclatura A3B del modelo base) y aplica una cuantización agresiva: Q4_0 para pesos de atención, feed-forward y merger, BF16 para las matrices de hiperconexión y pesos simétricos de dos bits para los embeddings n-gram. Incluye además un codificador de visión opcional en un GGUF separado que proyecta imágenes a embeddings de 2.048 dimensiones.

La relevancia actual del modelo radica en su enfoque de despliegue local: un runtime específico (Millie Runtime) con soporte para Apple Silicon, un router lookahead entrenado de rango 8 y una política de residencia de expertos adaptada a la memoria física del dispositivo (24, 48 o 64 expertos elegibles según el iPhone). La licencia Apache 2.0 facilita su uso comercial, aunque el modelo es una preview con cero descargas y un solo like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en Qwen/Qwen4-35B-A3B; incluye hiperconexiones y router lookahead entrenado |
| Parametros totales | 447.567.008 (según safetensors); el modelo base Qwen4-35B-A3B declara 35B en su nomenclatura |
| Parametros activos | No disponible (el nombre A3B sugiere 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 1.048.576 tokens (capacidad del runtime) |
| Tipos de cuantizacion | Q4_0 (atención, feed-forward, merger), BF16 (matrices de hiperconexión), 2 bits simétricos (embeddings n-gram), FP32 (patch/position embeddings, normalización y biases del codificador de visión), FP8 mencionado en metadatos heredados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (8 shards) + SHA256SUMS; visión opcional en GGUF separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. El finetune introduce un router lookahead entrenado de rango 8 que decide qué expertos residen en memoria según el dispositivo: en iPhones con menos de 7 GB de memoria física se habilitan 24 expertos elegibles por capa con un sesgo de residencia de +1,5 y una excepción de experto frío; en dispositivos de 7 a menos de 9 GB se usan 48 expertos; y en dispositivos de al menos 9 GB se usan 64 expertos, ambos con sesgo de +0,5 y cero excepciones. Las matrices de hiperconexión se almacenan directamente en BF16, mientras que los pesos de expertos enrutados usan Q4_0 con escalas entrenadas en grupos de 32 y los embeddings n-gram usan pesos simétricos de dos bits en grupos de 32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que algunos metadatos GGUF heredados del modelo base describen FP8 y entrada de imagen, pero los ocho shards principales solo soportan generación de texto; la visión se ofrece como un GGUF opcional independiente (`Millie-2-Flash-preview-vision-Q4_0.gguf`, 268,38 MB) que contiene el codificador de visión del padre de 35B.

## Capacidades

- Generación de texto en streaming mediante peticiones de chat a un endpoint compatible con la API de OpenAI (`/v1/chat/completions`).
- Razonamiento y generación de código y matemáticas: no se detalla explícitamente en la model card, pero se heredan las capacidades del modelo base Qwen4-35B-A3B.
- Procesamiento de imágenes opcional: el GGUF de visión proyecta imágenes a embeddings de 2.048 dimensiones; la app actual para iPhone solo admite entrada de texto.
- Ejecución on-device con gestión dinámica de expertos según la memoria física del dispositivo.
- Contexto de hasta 1.048.576 tokens soportado por el runtime.
- Muestreo estándar durante la generación.
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso en la información proporcionada.

## Casos de uso

- Asistentes de chat locales en iPhone: el modelo está diseñado para ejecutarse en la app de iPhone con BF16 en hiperconexiones, caché KV de ocho bits y router lookahead de rango 8, lo que permite conversaciones multi-turno sin conexión a la nube.
- Procesamiento de texto en Apple Silicon: el runtime `bin/millie-chat` con la opción `--flash-hc bf16` permite servir peticiones de chat en streaming en `http://127.0.0.1:28297/v1/chat/completions`, adecuado para prototipos y herramientas de escritorio.
- Análisis de documentos largos: con una capacidad de contexto de 1.048.576 tokens, el modelo puede ingerir documentos extensos y responder preguntas sobre ellos en local.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse on-device, los datos no salen del dispositivo, lo que encaja en escenarios sanitarios, legales o corporativos con restricciones de confidencialidad.
- Prototipado rápido de aplicaciones de IA generativa: la licencia Apache 2.0 y el formato GGUF facilitan la integración en pipelines de desarrollo sin costes de licencia.
- Investigación sobre eficiencia de modelos MoE: el router lookahead entrenado y la política de residencia de expertos por umbral de memoria ofrecen un caso de estudio para técnicas de inferencia adaptativa.
- Análisis de imágenes en local (con el GGUF de visión opcional): proyección de imágenes a embeddings de 2.048 dimensiones para tareas multimodales, aunque la app de iPhone actual no lo soporta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el conjunto de pesos ocupa 26,75 GB (8 shards GGUF + router lookahead); el GGUF de visión opcional añade 268,38 MB. El runtime requiere 5 GB para Flash.
- GPU recomendadas: Apple Silicon (mencionado explícitamente para el runtime `millie-chat`); no se especifican GPU NVIDIA o AMD en la información proporcionada.
- Dispositivos de consumo: iPhones con menos de 7 GB, de 7 a menos de 9 GB y de al menos 9 GB de memoria física, con configuraciones de 24, 48 y 64 expertos elegibles respectivamente.
- Opciones de despliegue: Millie Runtime (`bin/millie-chat`) con endpoint compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Millie-2-Flash-Preview-2026-12-05 | 447.567.008 (safetensors); base 35B-A3B | 1.048.576 | Apache 2.0 | GGUF | Finetune on-device con router lookahead |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B (A3B) | No disponible | Apache 2.0 | No disponible | Modelo original sin cuantización on-device |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de información sobre otros modelos comparables |

## Limitaciones y advertencias

- Modelo en estado preview: cero descargas y un solo like en el momento de la consulta, lo que sugiere poca validación comunitaria.
- Los metadatos GGUF heredados del modelo base describen FP8 e entrada de imagen, lo que puede inducir a error; los ocho shards principales solo soportan texto.
- La app actual para iPhone solo admite entrada de texto; la visión requiere el GGUF opcional y no está integrada en la app.
- El rendimiento depende críticamente de la memoria física del dispositivo: en iPhones con menos de 7 GB solo se habilitan 24 expertos por capa, lo que puede degradar la calidad frente a configuraciones mayores.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse para confirmar compatibilidad.
- Es necesario mantener los nueve archivos juntos con sus nombres originales y verificar la descarga con `shasum -a 256 -c SHA256SUMS`.
- No se mencionan soporte de tool calling ni agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/llmsforall/Millie-2-Flash-Preview-2026-12-05
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
