# ahrazzle/SiliGemma-4-E2B-FormA

## Resumen

SiliGemma-4-E2B-FormA es una versión cuantizada y adaptada mediante estrategias de evolución sin retropropagación del modelo google/gemma-4-E2B-it, desarrollada por Moissanite Labs / Foundation-0 bajo el identificador ahrazzle. Se distribuye en el formato propietario siliquant-hf-v1, que combina cuantización de celosía A_16 con un código de Hamming extendido [16, 11, 4] SECDED para almacenar los pesos de las capas lineales de texto con una media de 5,13 bits por peso, manteniendo las embeddings y las normas en BF16 y FP32 respectivamente.

El modelo parte de una arquitectura Gemma 4 con 35 capas de texto y 3.914.129.083 parámetros totales, e incorpora innovaciones técnicas como el anclaje explícito del token bos=2, la poda de 60 tensores KV muertos en las capas L15..34, la fijación en RAM de CPU de las embeddings por capa (PLE) sin consumir VRAM, y un esquema de compartición de KV entre las capas L10..L14 y sus 20 capas consumidoras superiores.

Es relevante ahora porque demuestra que es posible ejecutar un modelo de casi 4.000 millones de parámetros en una GPU de consumo como la RTX 3080 Laptop con 8 GiB de VRAM (5.019,9 MiB de pico asignado) manteniendo una precisión verificable mediante código corrector de errores, con cero errores de síndrome SECDED y cero deriva de NLL en recarga en frío. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 (35 capas de texto, compartición KV L10..L14) |
| Parámetros totales | 3.914.129.083 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | siliquant-hf-v1: A_16 Block-H4 con Hamming extendido [16, 11, 4] SECDED, cuantización de 4 bits para cocientes (qquot), escalas FP16 bit-exactas; embeddings y normas en BF16/FP32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (heredada de google/gemma-4-E2B-it) |
| Formato de pesos | safetensors (model.safetensors, 6.707.744.322 B) |

## Arquitectura y entrenamiento

El modelo se basa en google/gemma-4-E2B-it, un transformer de 35 capas de texto con token bos=2 y tokens de parada [1, 106, 50]. La adaptación se realiza mediante estrategias de evolución sin retropropagación (zero-backprop evolution strategy) sobre 46 capas lineales de las capas L10..27, con dimensión de búsqueda d=638.976 y cero válvulas, usando la semilla 1753 para la release enviada. El proceso de cuantización convierte los 276 lineales de texto activos (1.876.819.968 pesos) en vectores de 16 elementos pertenecientes a la celosía A_16 = 2Z^16 + C_[16,11,4], almacenados mediante qham11 (11 bits de información sistemática que reconstruyen las 5 coordenadas de paridad {0, 1, 2, 4, 8}), cocientes empaquetados en 4 bits y tuplas de desbordamiento CSR dispersas.

Las innovaciones técnicas incluyen: el anclaje explícito de bos=2, que restaura la NLL de WT2_test de 11,101388 a 4,648381 nats (-6,453007 nats); la poda de 60 tensores KV estructuralmente muertos (20 x (k_proj, v_proj, k_norm), 18.880.512 parámetros) en L15..34; la fijación en RAM de CPU de la matriz embed_tokens_per_layer de 262.144 x 8.960 en BF16 (4.697.620.480 B = 4,375 GiB) con 0 B de VRAM reservada y streaming de 17.920 B por token; y el hoisting exacto del prefijo L0..L9 (10 de 35 capas, 28,57%) con 0,0 de error máximo absoluto en logits y una aceleración de sufijo AB/BA de 1,265x-1,266x. Las embeddings BF16 no tocadas y las 262 vectores de norma/escalares FP32 (285.987 parámetros) preservan la precisión de frontera completa.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 4 E2B-it.
- Razonamiento de múltiples pasos y resolución de problemas aritméticos (evaluado en Countdown y GSM8K fuera de distribución).
- Procesamiento de entrada imagen-texto a texto (tag image-text-to-text en el modelo base), aunque la cuantización se aplica solo a los lineales de texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modelo base it está orientado a instrucciones.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución con corrección de errores SECDED verificada: 0 errores de paridad en 117.301.248 bloques, 0 grupos fuera de límites, 276 escalas finitas positivas.

## Casos de uso

- Despliegue en GPU de consumo para prototipado: el modelo cabe en una RTX 3080 Laptop con 8 GiB (5.019,9 MiB de pico asignado) gracias a la fijación de las embeddings PLE en RAM de CPU, lo que permite probar un modelo de casi 4.000 millones de parámetros en hardware asequible.
- Investigación en cuantización de celosía: sirve como referencia reproducible del formato siliquant-hf-v1 con semilla 1753 y hash SHA-256 verificado, útil para comparar técnicas de cuantización con corrección de errores.
- Evaluación de estrategias de evolución sin retropropagación: el modelo documenta la adaptación de 46 lineales en L10..27 con 4 de 4 pasos aceptados en 3 de 3 semillas, lo que lo convierte en un caso de estudio para métodos de optimización sin gradientes.
- Generación de texto conversacional en inglés en entornos con VRAM limitada: al mantener 0 B de VRAM para las embeddings por capa, libera memoria para el contexto y las activaciones en GPUs de 8 GiB.
- Benchmarking de compartición KV: el esquema L10..L14 como hub para 20 capas consumidoras permite medir aceleraciones de sufijo de 1,265x-1,266x en configuraciones AB/BA, útil para investigar eficiencia de atención.
- Validación de integridad de pesos en producción: el código Hamming extendido [16, 11, 4] SECDED permite verificar la integridad de los 117.301.248 bloques cuantizados tras la carga, adecuado para pipelines que requieren detección de corrupción.
- Razonamiento aritmético y tareas de conteo: los resultados en Countdown_test (11,98% Pass@1) y GSM8K_OOD (43,23% Pass@1) lo hacen utilizable para evaluación de razonamiento numérico en inglés, aunque con precisión limitada.

## Benchmarks y rendimiento

Resultados empíricos ejecutados en NVIDIA GeForce RTX 3080 Laptop GPU (8.192 MiB, sm_86) con 0 B de activaciones de retropropagación, +0 B de sidecar de inferencia y 0 errores SECDED, sobre particiones retenidas idénticas (WT2_test 16 x 256, Countdown_test 128, GSM8K_OOD 64):

| Configuración | Alcance adaptado | WT2_test NLL (vs base) | CD_test GT NLL (Pass@1) | GSM8K_OOD Gold NLL (Pass@1) | Notas |
|---|---|---|---|---|---|
| H0_Base_A16 (35L congelado A_16) | 276 lineales activos (2.932,0 MiB VRAM) | 5,116801 | 1,397878 (10,94%) | 1,846517 (45,31%) | FroMSE = 2,742e-6, diff H0 entre ejecuciones 0,0 |
| H1_L10_27_Anchor (media de 3 semillas 1751/1752/1753) | 46 lineales (L10..27, d=638.976, 0 válvulas) | 5,039570 (-0,077231) | 1,253168 (11,98%) | 1,734985 (-0,111532, 43,23%) | 4/4 pasos aceptados en 3/3 semillas (CD CI95 [+0,1282, +0,1616], p=1e-4) |
| H1_L10_27_Anchor (seed=1753, release enviada) | 46 lineales (L10..27, +0 B sidecar) | 4,945025 (-0,171776) | 1,240732 (Pass@1 no disponible en el extracto) | no disponible en el extracto | Release final con SHA-256 verificado |

## Requisitos de hardware

- VRAM estimada para inferencia: 5.019,9 MiB de pico asignado y 5.498,0 MiB de pico reservado en RTX 3080 Laptop (8.192 MiB), con 0 B de VRAM para las embeddings por capa (PLE fijadas en RAM de CPU, 4,375 GiB).
- GPU recomendadas: NVIDIA RTX 3080 Laptop (sm_86) verificada; cualquier GPU con al menos 6 GiB de VRAM libre debería ser suficiente según el envelope medido (<= 5.939,2 MiB asignado, < 6.144,0 MiB reservado).
- Cabe en GPU de consumo: sí, en RTX 3080 Laptop y previsiblemente en RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores con 8 GiB o más.
- Opciones de despliegue: transformers con from_pretrained (Form A, carga estándar); existe un sibling bare-metal sm_86 (Form B Native) para despliegue nativo. vLLM, llama.cpp, Ollama y TGI: no disponible en la información proporcionada.
- Latencia y throughput: 480,72 s de tiempo de GPU en las ejecuciones de benchmark; aceleración de sufijo AB/BA de 1,265x-1,266x con el hoisting L0..L9; streaming de 17.920 B por token para las PLE. Throughput de tokens por segundo: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGemma-4-E2B-FormA | 3.914.129.083 | no disponible | siliquant-hf-v1 (A_16 Block-H4, ~5,13 bpw) | Apache 2.0 | Hugging Face, transformers |
| google/gemma-4-E2B-it (base) | no disponible en la información | no disponible | BF16 original | Apache 2.0 | Hugging Face, transformers |
| SiliGemma-4-E2B-FormB-Native (sibling) | no disponible | no disponible | siliquant bare-metal sm_86 | Apache 2.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 4, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinación: inherente a los modelos generativos; los resultados de GSM8K_OOD (43,23% Pass@1) y Countdown (11,98% Pass@1) indican precisión limitada en razonamiento aritmético.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible; el modelo solo declara soporte de inglés.
- Restricciones de licencia: Apache 2.0 heredada, lo que permite uso comercial, pero se recomienda verificar los términos del modelo base google/gemma-4-E2B-it.
- Caveat de producción: el formato siliquant-hf-v1 es propietario y requiere la librería transformers con soporte para la carga estándar (Form A); el sibling Form B Native está diseñado para sm_86 bare-metal.
- Las embeddings PLE residen en RAM de CPU (4,375 GiB) y se transmiten por PCIe a 17.920 B por token, lo que puede introducir latencia dependiente del ancho de banda del bus.
- La cuantización se aplica solo a los 276 lineales de texto; las capacidades de imagen-texto del modelo base no están verificadas tras la adaptación.
- El modelo fue validado únicamente en una RTX 3080 Laptop; el comportamiento en otras arquitecturas de GPU no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormA
- Colección Siliquant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- GitHub: https://github.com/Moissanite-Labs/siligemma
- Licencia: https://huggingface.co/google/gemma-4-E2B-it/blob/main/LICENSE
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Sibling Form B Native: https://huggingface.co/ahrazzle/SiliGemma-4-E2B-FormB-Native
- Perfil del autor: https://huggingface.co/ahrazzle
