# doth4580/Loyal-6GB-Q2-Ternary

## Resumen

Loyal-6GB-Q2-Ternary es un repack cuantizado en safetensors del modelo LoyalAI/loyal-6gb, publicado por el usuario doth4580. Se trata de una versión ternaria de 2 bits (esquema Q2) que reorganiza los pesos originales TQ1_0 del modelo base en el formato nativo 2-bit ternary + H1024 de VeloEngine, una transformación sin pérdida que permite ejecutar el modelo en GPUs NVIDIA Blackwell, incluidas tarjetas de consumo de 16 GB.

El modelo base es una arquitectura híbrida GatedDeltaNet + GQA de 27B parámetros según la model card, aunque los metadatos del Hub indican 8.745.803.264 parámetros almacenados. El repack pesa 11,4 GB y está orientado a inferencia de texto conversacional con contextos declarados de hasta 262.144 tokens.

Es relevante porque demuestra una ruta de despliegue práctica para modelos grandes cuantizados agresivamente a 2 bits: el formato ternario con escalas BF16 por bloque de 256 pesos y transformadas Hadamard H1024 reduce drásticamente la huella de memoria manteniendo, según el autor, transformaciones sin aproximación respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida GatedDeltaNet (GDN) + GQA, segun la model card del modelo base |
| Parametros totales | 8.745.803.264 (metadatos del Hub); el autor declara 27B en el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens declarados en el ejemplo de despliegue |
| Tipos de cuantizacion | Ternaria de 2 bits (valores {-1, 0, +1}) con escalas BF16 por bloque de 256 pesos; embedding y lm_head en BF16 (empaquetado bf12 al arranque) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con reempaquetado custom q2-ternary-h1024 |

## Arquitectura y entrenamiento

El modelo base LoyalAI/loyal-6gb emplea una arquitectura hibrida que combina GatedDeltaNet, un mecanismo de atención lineal con estado recurrente, y GQA (Grouped Query Attention). El repack conserva la arquitectura y realiza únicamente transformaciones exactas sobre los pesos: desempaqueta los bloques TQ1_0 (54 bytes por cada 256 pesos) a códigos ternarios sin signo de 2 bits con escalas BF16, pliega los vectores de signo D de prism.hadamard (modo explicit-post) dentro de los trits, despermuta las cabezas de valor de GDN al layout nativo de VeloEngine y dequantiza embed_tokens y lm_head a BF16.

El resultado permite ejecutar puro H1024(x) (transformada de Walsh-Hadamard) en el runtime CUDA del motor, sin aproximaciones según el autor (0-ULP exacto). Además, el artefacto soporta drafters especulativos externos como z-lab/Qwen3.5-27B-DFlash o doth4580/Qwen3.8-27B-DFlash2-NVFP4-RTNcal-FIXED, junto con mecanismos integrados CopySpan y SuffixDraft en modo temperatura 0 y mayor que 0. No se ha publicado información sobre dataset de entrenamiento, número de tokens, composición ni proceso de alineamiento (RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline text-generation y la plantilla de chat incluida (chat_template.jinja).
- Contexto largo declarado de hasta 262.144 tokens, con caché KV cuantizada k8v4 y prefix caching habilitado en el ejemplo de despliegue.
- Decodificación especulativa mediante drafters externos (DFlash) y mecanismos propios CopySpan y SuffixDraft.
- Transformadas Walsh-Hadamard H1024 aceleradas en kernels CUDA (22_ternary_q2.cuh) para ejecución eficiente catiónica en Blackwell.
- Salida máxima declarada de 65.536 tokens por generación en la configuración de ejemplo.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en DGX Spark o GPU Blackwell de 16 GB: el repack de 11,4 GB cabe en tarjetas como RTX 5080 o RTX 5070 Ti con margen amplio, permitiendo servir un modelo de gran tamaño (hasta 27B según el autor) en hardware de consumo.
- Conversaciones con contexto muy largo: la combinación de GatedDeltaNet (atención lineal) y contexto declarado de 262K tokens lo hace adecuado para resúmenes de documentos extensos, análisis de repositorios completos o historiales longos de chat.
- Inferencia acelerada por especulación: el soporte de drafters DFlash y CopySpan/SuffixDraft reduce la latencia decodificando múltiples tokens por paso en cargas de trabajo interactivas.
- Servidor de chat en red interna: el ejemplo de VeloEngine ofrece API compatible con servidor HTTP (puerto 9000), max-batch 32 y prefix caché, adecuado para equipos pequeños con GPU Blackwell.
- Evaluación de cuantización extrema a 2 bits: útil para investigadores que quieren medir la degradación de calidad de un modelo GDN+GQA tras cuantización ternaria con Hadamard, comparándolo con el modelo base.
- Prototipado rápido en una sola máquina: al caber en una RTX de 16 GB y no requerir infraestructura multi-GPU para modelos de decenas de miles de millones de parámetros, facilita experimentación local con modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repo: 11,4 GB en safetensors, lo que implica una huella de VRAM comparable (con escalas BF16 y embeddings dequantizados) para cargar todo el modelo.
- GPU objetivo según el autor: NVIDIA GB10 (DGX Spark) y GPUs Blackwell discretas, incluidas RTX 5080 y RTX 5070 Ti de 16 GB, con margen amplio.
- Cabida en GPU de consumo: sí, en tarjetas Blackwell con 16 GB o más de VRAM.
- Opciones de despliegue: exclusivamente VeloEngine (velo_inference v0.9.0 o superior) con kernels CUDA propios; no se menciona compatibilidad con llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: no disponible. El motor declara soporte de batching hasta 32 y decodificación especulativa con drafters externos, que reducen latencia en decodificación autoregresiva.
- Caché KV: configurable como k8v4 con kv-pool lazy y prefix-cache on para reducir memoria en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| doth4580/Loyal-6GB-Q2-Ternary | 8.745.803.264 (metadatos Hub); 27B declarados en base | 262.144 (declarado) | safetensors q2-ternary-h1024 | Apache-2.0 | VeloEngine |
| LoyalAI/loyal-6gb | 27B declarados por el autor | no disponible | safetensors / GGUF TQ1_0 | Apache-2.0 | llama.cpp / VeloEngine |
| z-lab/Qwen3.5-27B-DFlash | no disponible | no disponible | drafter especulativo, no modelo completo | no disponible | VeloEngine |
| doth4580/Qwen3.8-27B-DFlash2-NVFP4-RTNcal-FIXED | no disponible | no disponible | drafter NVFP4 | no disponible | VeloEngine |

## Limitaciones y advertencias

- Modelo específico de un único runtime: el formato q2-ternary-h1024 con kernels 22_ternary_q2.cuh requiere VeloEngine v0.9.0+ y GPU Blackwell; no es un safetensors estándar cargable por transformers, vLLM o llama.cpp.
- Metadatos inconsistentes: los metadatos del Hub indican 8.745.803.264 parámetros almacenados frente a los 27B declarados en la model card del modelo base; conviene verificar antes de planificar recursos.
- Cuantización de 2 bits ternaria: aunque el autor describe la transformación como sin pérdida respecto al TQ1_0, la pérdida de calidad estructural respecto al modelo en precisión completa no está medida en la información disponible.
- Sin benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de alucinación publicados, lo que impide comparar objetivamente su calidad.
- Idiomas no especificados: la tarjeta no lista idiomas soportados, por lo que el rendimiento en castellano o lenguas distintas del inglés no está garantizado.
- Sin datos de sesgo ni de entrenamiento: no se documenta composición del dataset ni alineamiento, lo que limita la evaluación de riesgos.
- Ecosistema reducido: 0 descargas y 0 likes en el momento de publicación; proyecto reciente y poco validado por la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero los indicaciones de copyright y atribución del modelo base (LoyalAI) y del repack (Stav Katsoulis) deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/Loyal-6GB-Q2-Ternary
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- VeloEngine (motor de inferencia): https://github.com/sf-stav/VeloEngine
- Drafter DFlash de Qwen3.5-27B: https://huggingface.co/z-lab/Qwen3.5-27B-DFlash
- Drafter Qwen3.8-27B-DFlash2-NVFP4-RTNcal-FIXED: https://huggingface.co/doth4580/Qwen3.8-27B-DFlash2-NVFP4-RTNcal-FIXED
