# liodon-ai/Foundation-Sec-8B-FP8

## Resumen

Foundation-Sec-8B-FP8 es una cuantización en FP8 dinámico del modelo base fdtn-ai/Foundation-Sec-8B, publicada por Liodon AI. Se trata de un modelo de generación de texto de 8.031.309.824 parámetros (aproximadamente 8B) con arquitectura Llama, orientado a tareas de seguridad (security foundation model) según el nombre del modelo base. La cuantización reduce el tamaño de los pesos de 16,1 GB a 9,1 GB, manteniendo el modelo ejecutable en GPUs con capacidad de cómputo ≥ 8.9.

La relevancia de esta versión radica en que permite desplegar el modelo en infraestructura más modesta (GPUs Ada/Hopper/Blackwell como RTX 40-series, L4, L40S, H100) con menor huella de memoria y mayor throughput, sin necesidad de un dataset de calibración, ya que el esquema FP8_DYNAMIC cuantiza pesos por canal de forma directa y activaciones por token en tiempo de inferencia. El modelo está pensado para despliegue con vLLM, TGI y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 8.031.309.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) dinámico: pesos por canal, activaciones por token; `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Llama de tipo transformer decoder-only con 8.031.309.824 parámetros. Esta versión es una cuantización realizada con llm-compressor bajo el esquema `FP8_DYNAMIC`: los pesos se convierten a FP8 (formato E4M3) por canal de forma anticipada y las activaciones se cuantizan dinámicamente por token durante la inferencia. Al no requerir dataset de calibración, los pesos cuantizados son un casteo directo de los originales, evitando sesgos introducidos por el conjunto de calibración. La capa `lm_head` se deja sin cuantizar, práctica estándar por su tamaño reducido y su impacto desproporcionado en la calidad si se cuantiza.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas específicas más allá de la cuantización FP8 dinámica.

## Capacidades

- Generación de texto en inglés (idiomas no documentados explícitamente).
- Modelo orientado a tareas de seguridad, según la denominación del modelo base (Foundation-Sec-8B).
- Compatible con tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Despliegue de un modelo de seguridad en producción con vLLM: el formato FP8 dinámico permite servir el modelo con menor consumo de VRAM (9,1 GB de pesos frente a 16,1 GB) en GPUs Ada/Hopper, reduciendo costes de infraestructura.
- Análisis de texto relacionado con seguridad: al estar basado en Foundation-Sec-8B, puede emplearse en tareas de clasificación y generación de contenido de seguridad, aunque las capacidades concretas no están documentadas en la ficha.
- Integración en pipelines de TGI: el modelo es compatible con Text Generation Inference, lo que facilita su despliegue en entornos Hugging Face Endpoints.
- Servicio con SGLang: soporte nativo para lanzar el servidor con `python -m sglang.launch_server`, adecuado para cargas de trabajo de alto throughput.
- Evaluación comparativa de cuantizaciones: al ser un casteo directo sin calibración, sirve como referencia para medir el impacto de FP8 frente al modelo original en tareas concretas.
- Prototipado en GPUs consumer RTX 40-series: la reducción de memoria permite ejecutar el modelo en tarjetas Ada de gama alta (por ejemplo, RTX 4090) con cuantización FP8 nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,1 GB solo para pesos en FP8; con overhead de activaciones y KV cache, se recomienda al menos 16 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA con compute capability ≥ 8.9 (Ada/Hopper/Blackwell): RTX 40-series, L4, L40S, H100, H200, B100, B200, GB10.
- En GPUs anteriores a compute capability 8.9, vLLM/TGI descomprimen el modelo a un formato de mayor precisión, perdiendo las ventajas de velocidad y memoria.
- Cabe en GPU consumer: sí, en RTX 40-series (Ada) con FP8 nativo; en GPUs anteriores se ejecutaría dequantizado.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/Foundation-Sec-8B-FP8`), TGI (contenedor `ghcr.io/huggingface/text-generation-inference`), SGLang (`python -m sglang.launch_server --model-path liodon-ai/Foundation-Sec-8B-FP8`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| liodon-ai/Foundation-Sec-8B-FP8 | 8,03B | no disponible | other | safetensors FP8 | Cuantización FP8 dinámica del modelo base |
| fdtn-ai/Foundation-Sec-8B | 8,03B (aprox.) | no disponible | other | safetensors (BF16/FP16, 16,1 GB) | Modelo base original |
| Otros modelos de 8B (p. ej. Llama-3-8B) | 8B | no disponible | variable | safetensors/GGUF | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para esta cuantización.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados.
- Restricciones de licencia: la licencia es "other"; es necesario consultar los términos del modelo base fdtn-ai/Foundation-Sec-8B antes de uso comercial.
- La cuantización FP8 requiere GPUs con compute capability ≥ 8.9 para aprovechar sus ventajas; en GPUs anteriores se ejecuta dequantizado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.
- No se han publicado benchmarks que permitan evaluar la degradación de calidad introducida por la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/liodon-ai/Foundation-Sec-8B-FP8
- Modelo base: https://huggingface.co/fdtn-ai/Foundation-Sec-8B
- Perfil del autor: https://huggingface.co/liodon-ai
- llm-compressor: https://github.com/vllm-project/llm-compressor
