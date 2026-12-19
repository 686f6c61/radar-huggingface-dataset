# Harsha001/Alpie-Seed-9B-ROCmFPX

## Resumen

Alpie-Seed-9B-ROCmFPX es una cuantización en formato GGUF del modelo Alpie Seed 9B de 169Pi AI, publicada por el usuario Harsha001. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) de aproximadamente 8.950 millones de parámetros, post-entrenado mediante SFT y GRPO a partir de Qwen3.5-9B, orientado a razonamiento, programación y comprensión de imágenes en inglés y diez idiomas de la India.

La particularidad de esta publicación es el formato ROCmFPX, una bifurcación de llama.cpp con tipos de pesos de baja precisión optimizados para GPU AMD (Vulkan y HIP/ROCm), pensados para equipos como Strix Halo. El repositorio incluye dos cuantizaciones (8 bits y 6 bits) más un codificador de visión en F16, con métricas de divergencia KL frente al modelo BF16 original.

Es relevante como ejemplo de cuantización de baja precisión para hardware AMD, aunque el propio autor advierte de que los archivos no se han probado en hardware AMD real y de que requieren una compilación específica del fork (posterior al 7 de noviembre de 2026). Además, el autor anunció que los archivos se eliminarán del repositorio en las semanas siguientes al 13 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base deriva de Qwen3.5-9B e incluye proyecciones gated DeltaNet (attn_gate, ssm_out, ssm_alpha, ssm_beta) según la model card |
| Parametros totales | 8.953.803.512 (~8,95 mil millones) |
| Parametros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa -c 32768 |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q6_0_ROCMFPX (6 bits, empaquetado con nombre Q6_K_ROCMFPX), codificador de visión F16 |
| Idiomas soportados | Inglés y diez idiomas de la India: hindi (hi), bengalí (bn), maratí (mr), guyaratí (gu), telugu (te), malayalam (ml), panyabí (pa), canarés (kn), odia (or), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf); cuantizaciones ROCmFPX y mmproj F16 para visión |

## Arquitectura y entrenamiento

El modelo base, Alpie Seed 9B de 169Pi AI, es un modelo de visión-lenguaje post-entrenado con SFT y GRPO a partir de Qwen3.5-9B. La model card de esta cuantización menciona proyecciones de tipo gated DeltaNet (attn_gate, ssm_out, ssm_alpha, ssm_beta), lo que apunta a un componente de atención/estado lineal híbrido en la arquitectura, aunque no se detalla la arquitectura completa. No se proporcionan datos sobre el número de tokens de entrenamiento ni la composición del dataset.

Esta publicación no reentrena el modelo: solo aplica cuantización. El proceso fue: conversión de los safetensors BF16 de 169Pi a GGUF BF16 más codificador de visión F16 con el script convert_hf_to_gguf.py del fork; cálculo de una importance matrix sobre texto general de calibración en fragmentos de 512 tokens; y cuantización con llama-quantize --imatrix y la variable LLAMA_ROCMFPX_TENSOR_SCALE=1. El tokenizador y la plantilla de chat se mantienen sin cambios respecto a los archivos de 169Pi.

La innovación técnica destacada es la corrección del 7 de noviembre de 2026 (commit abdbcde56) en ROCmFPX: el cuantizador omitía las proyecciones gated DeltaNet, lo que degradaba su precisión incluso en 8 bits. Con la corrección, la divergencia KL frente a BF16 bajó de 0,0024 a 0,00039 en 8 bits y de 0,0064 a 0,0025 en 6 bits. Según el autor, el archivo de 8 bits queda algo más cerca de BF16 que un Q8_0 estándar y pesa 0,3 GB menos; el de 6 bits tiene aproximadamente un 45 % menos de deriva que un Q6_K estándar al mismo tamaño. No se publica archivo de 4 bits porque su mejor receta (6,6 GB, KL 0,0153) resultaba mayor que un Q4_K_M estándar con apenas menos deriva.

## Capacidades

- Generación de texto conversacional en inglés y diez idiomas de la India.
- Razonamiento: el modelo "piensa" antes de responder, con bloque de razonamiento previo a la respuesta (etiquetas think).
- Comprensión de imágenes: pipeline image-text-to-text con codificador de visión F16 (mmproj). El autor verificó que el archivo de 8 bits describió correctamente dos imágenes de prueba (una figura de zorro y un casco de bicicleta).
- Programación: el modelo base está orientado a razonamiento y código según la model card.
- Multilingüismo: inglés, hindi, bengalí, maratí, guyaratí, telugu, malayalam, panyabí, canarés, odia y tamil.
- Compatibilidad con endpoints (tag endpoints_compatible) y modo conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en local para hardware AMD: desplegado con llama-server del fork ROCmFPX y el mmproj F16, el modelo responde preguntas sobre imágenes (descripción, preguntas visuales) sin depender de la nube, aprovechando los tipos de pesos de baja precisión para GPU AMD.
- Atención al cliente multilingüe en la India: con soporte para once idiomas, puede gestionar conversaciones multi-turno en hindi, tamil, telugu, etc., usando la plantilla de chat original de 169Pi sin modificaciones.
- Razonamiento y resolución de problemas en inglés: el bloque de razonamiento previo a la respuesta permite usarlo en tareas que requieren cadenas de pensamiento, como análisis de texto o preguntas de conocimiento general (el autor verificó la respuesta correcta a "¿cuál es la capital de Francia?" tras el bloque de pensamiento con decodificación greedy).
- Generación y asistencia de código: el modelo base está post-entrenado para programación; puede integrarse en editores o pipelines locales en equipos con GPU AMD mediante llama-server con la API compatible con endpoints.
- Evaluación de cuantizaciones de baja precisión: este repositorio sirve como referencia metodológica (KL frente a BF16, porcentaje de mismo token top) para investigadores que comparan cuantizaciones ROCmFPX frente a GGUF estándar en wikitext-2.
- Prototipado de visión-lenguaje en Strix Halo: el formato está pensado para APUs AMD Strix Halo (objetivo gfx1151), lo que permite experimentar con un VLM de 9B en memoria unificada sin GPU dedicada.
- Documentación y archivo: dado el aviso de eliminación de archivos, el repositorio queda como documentación del proceso de cuantización ROCmFPX y de la corrección del cuantizador para gated DeltaNet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización medidas con llama-perplexity --kl-divergence frente a un GGUF BF16, sobre 40 fragmentos de 512 tokens de Wikipedia en inglés (wikitext-2), ejecutado en GPU tras expandir cada archivo a F16:

| Archivo | Tamano | KL a BF16 | Mismo token top |
|---|---:|---:|---:|
| Alpie-Seed-9B-Q8_0_ROCMFPX.gguf | 9,3 GB | 0,00039 | 99,5 % |
| Alpie-Seed-9B-Q6_K_ROCMFPX.gguf | 7,4 GB | 0,0025 | 97,7 % |
| mmproj-Alpie-Seed-9B-F16.gguf | 0,9 GB | — | — |
| Q8_0 estándar (llama.cpp) | 9,6 GB | 0,00042 | 99,2 % |
| Q6_K estándar (llama.cpp) | 7,4 GB | 0,0045 | 97,8 % |
| Q4_K_M estándar (llama.cpp) | 5,7 GB | 0,0185 | 94,4 % |

Efecto de la corrección del 7 de noviembre de 2026 (gated DeltaNet):

| KL a BF16 | Antes de la corrección | Después |
|---|---:|---:|
| 8 bits | 0,0024 | 0,00039 |
| 6 bits | 0,0064 | 0,0025 |

El autor advierte de que estas mediciones corresponden a texto general en inglés, no a razonamiento, código ni idiomas de la India.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,3 GB para el archivo de 8 bits más 0,9 GB del codificador de visión F16 (unos 10,2 GB en total); unos 7,4 GB más 0,9 GB (8,3 GB) para el de 6 bits. Son estimaciones basadas en el tamaño de los archivos, no cifras publicadas de consumo real.
- GPU recomendadas: el formato está orientado a GPU AMD con Vulkan o HIP/ROCm. El ejemplo de compilación usa AMDGPU_TARGETS=gfx1151 (Strix Halo) y gfx1100 (RX 7900). No se mencionan GPU NVIDIA.
- Cabe en GPU de consumo: sí, en GPUs AMD con al menos ~10 GB de VRAM utilizable para el archivo de 8 bits con visión; el de 6 bits reduce el requisito a ~8,3 GB. También puede ejecutarse en CPU (el autor hizo una comprobación en CPU con decodificación greedy).
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX (compilación del 7 de noviembre de 2026 o posterior), con llama-server y las banderas -ngl 999 -c 32768 --jinja y --mmproj para visión. No cargan en llama.cpp estándar, LM Studio, Ollama ni otras compilaciones ROCmFPX.
- Latencia y throughput: no disponibles. El autor indica explícitamente que los archivos no se han probado en hardware AMD y solicita a la comunidad que reporte velocidad y calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpie-Seed-9B-ROCmFPX (esta ficha) | ~8,95 B | No disponible (ejemplo con 32768) | KL 0,00039 (8 bits) / 0,0025 (6 bits) frente a BF16 en wikitext-2 | Apache 2.0 | GGUF ROCmFPX en HF; requiere fork HV3002/ROCmFPX; archivos con eliminación anunciada |
| 169Pi/Alpie_Seed_GGUF (oficial) | ~8,95 B | No disponible | No disponible | Apache 2.0 (según modelo base) | GGUF estándar 2, 3 y 4 bits en HF y Ollama (169pi/alpie-seed) |
| 169Pi/Alpie_seed (modelo base) | ~8,95 B | No disponible | No disponible | Apache 2.0 | Safetensors BF16 en HF |
| Qwen3.5-9B (modelo de partida) | ~9 B | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La comparativa directa con otros modelos de la misma categoría (VLM de ~9B) no está disponible en la información proporcionada. La única comparación cuantitativa publicada es frente a las cuantizaciones GGUF estándar del mismo modelo (tabla de benchmarks).

## Limitaciones y advertencias

- Los archivos no se han probado en hardware AMD real; el autor pide a la comunidad que reporte velocidad y calidad. La ejecución en GPU está, por tanto, sin validar.
- Requieren una compilación específica de HV3002/ROCmFPX posterior al 7 de noviembre de 2026. llama.cpp estándar, LM Studio, Ollama y otras compilaciones ROCmFPX no cargan estos archivos.
- El archivo de 6 bits se llama ...-Q6_K_ROCMFPX.gguf por convención de listado de Hugging Face, pero sus pesos son del tipo ROCmFPX Q6_0_ROCMFPX, no un Q6_K estándar.
- Las métricas de fidelidad (KL, mismo token top) se midieron solo sobre texto general en inglés (wikitext-2); no hay datos de deriva en razonamiento, código ni idiomas de la India.
- No existe archivo de 4 bits en este repositorio; para 4 bits hay que usar los archivos oficiales de 169Pi.
- El autor anunció el 13 de diciembre de 2026 que los archivos del repositorio se eliminarán en una o dos semanas; el repositorio y el README permanecerán como documentación.
- Esta publicación no es un lanzamiento oficial de Alpie Seed; todo el crédito del modelo corresponde a 169Pi AI.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas en la información disponible. Al derivar de Qwen3.5-9B y estar entrenado con SFT y GRPO, son aplicables los riesgos habituales de los modelos de lenguaje, pero no hay datos concretos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los archivos oficiales de 169Pi antes de desplegar en producción.
- El autor califica la calidad del modelo de Strix Halo recomendado en el aviso (DeepSeek-V4.1-Flash-1214) como "medida pero no ejecutada aún en GPU Strix Halo"; esa advertencia no aplica a este modelo, pero refleja el estado de validación del ecosistema ROCmFPX.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Alpie-Seed-9B-ROCmFPX
- Modelo base: https://huggingface.co/169Pi/Alpie_seed
- GGUF oficiales de 169Pi: https://huggingface.co/169Pi/Alpie_Seed_GGUF
- Ollama oficial: https://ollama.com/169pi/alpie-seed
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Corrección del cuantizador gated DeltaNet: https://github.com/HV3002/ROCmFPX/commit/abdbcde56
- Aviso de modelo relacionado (DeepSeek-V4.1-Flash-1214 para Strix Halo): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
