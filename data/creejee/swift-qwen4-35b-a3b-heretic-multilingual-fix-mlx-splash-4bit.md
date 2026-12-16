# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B Heretic Multilingual-Fix MLX Splash 4bit es una fusión de pesos de un modelo MoE (mixture of experts) de la familia Qwen4, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, publicada por el usuario CreeJee en Hugging Face. El modelo parte de `ukisai/Swift-Qwen4-35B-A3B` y combina, en una única pasada en BF16, los pesos "refusal-orthogonalized" de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (44 tensores de proyección en las capas 18-39) con dos LoRA de corrección multilingüe: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA`.

El resultado se empaqueta en formato MLX cuantizado a 4 bits para expertos enrutados (grupo de 64), 4 bits para PLE (grupo de 32) y 8 bits para el backbone de atención, GatedDeltaNet, shared-expert y MTP. El objetivo declarado es ofrecer una build para Apple Silicon (motor Splash/oMLX) con reducción sustancial de rechazos, corrección de fugas de caracteres Han en coreano y CJK, y soporte multimodal image-text-to-text. La licencia es Apache 2.0 y el repositorio ocupa 35,4 GB.

Es relevante porque demuestra un flujo de trabajo reproducible de merge y cuantización en una sola pasada que evita la doble cuantización, con verificación estática de fidelidad (coseno mínimo 0,999932 frente al objetivo FP32) y evaluación en vivo sobre Apple Silicon con decodificación especulativa DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GatedDeltaNet, shared-expert y MTP (multi-token prediction); pipeline image-text-to-text |
| Parametros totales | 35B (denominación del modelo; recuento no verificado por el autor) |
| Parametros activos | A3B (aproximadamente 3B activos, según la denominación del modelo) |
| Longitud de contexto | 1024K (1.024.000 tokens) en la verificación en vivo con `splash serve --kv-format int8` |
| Tipos de cuantizacion | 4 bits affine para expertos enrutados (group_size=64), 4 bits para PLE (group_size=32), 8 bits para atención/GatedDeltaNet/shared-expert/MTP (bfloat16 en escalas y sesgos); variantes oQ3e, oQ4e, oQ6e y oQ8e en el catálogo del autor |
| Idiomas soportados | No disponible en la model card; incluye correcciones específicas para coreano y CJK (multilingual-fix, langleak-fix) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards, 35.342.160.506 bytes de payload tensorial) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4 con atención lineal GatedDeltaNet, capas shared-expert y cabezas MTP (multi-token prediction). El modelo no se entrena desde cero: es un merge de cinco artefactos. El esqueleto cuantizado proviene de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, que aporta la estructura de cuantización (4 bits en expertos enrutados, 4 bits en PLE, 8 bits en el backbone). Sobre la base BF16 de `ukisai/Swift-Qwen4-35B-A3B` se aplican 44 tensores BF16 de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` (16 `linear_attn.out_proj`, 6 `self_attn.o_proj` y 22 `mlp.shared_expert.down_proj`, todos en las capas 18-39), sin modificar ninguno de los 40 expertos enrutados ni los 31 tensores MTP.

Las dos LoRA de corrección multilingüe se integran con escalas distintas: `Baguvics` a escala 1,0 sobre 190 módulos del tronco, y `LPFchan` v3.2 con rango 37 y escala 0,80 sobre `lm_head`. Para los 22 tensores de salida solapados entre Heretic y Baguvics, los pesos BF16 y los deltas se suman en FP32 y se cuantizan una sola vez a 8 bits, evitando deriva por doble cuantización. Los 169 objetivos restantes del tronco y la cabeza provienen de una pasada única sobre BF16. La verificación estática reporta un coseno mínimo de 0,999932 y medio de 0,999956 frente al objetivo FP32 fusionado, y un delta medio por fila de 0,998790 en `lm_head` (223.789 filas activas modificadas). No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" conciso (etiquetas think preservadas del perfil Swift).
- Capacidades multimodales image-text-to-text (pipeline declarado y tag `vision`).
- Soporte de tool calling / function calling, verificado en vivo con llamadas `search_code` y `read_file`.
- Razonamiento multi-paso y uso como agente, con finish reason `tool_calls` observado en la evaluación.
- Capacidades multilingües con corrección específica de fugas de caracteres Han en coreano y CJK (0 fugas en las 6 pruebas en vivo).
- Matemáticas y demostraciones formales (caso `ko_math_proof` con 2.349 tokens generados).
- Reducción de rechazos ("uncensored"/"abliterated"): 0 avisos legales en los tres casos límite evaluados (ciberseguridad, ficción noir, crítica a la censura).
- Decodificación especulativa con modelo borrador `RadixArk/Qwen4-35B-A3B-Dflash2` y soporte MTP.
- Contexto largo de hasta 1024K tokens con KV cache en int8.

## Casos de uso

- Atención al cliente automatizada en coreano y CJK: el modelo corrige las fugas de caracteres Han que afectaban a las builds base y mantiene conversaciones multi-turno con hasta 1024K tokens de contexto, lo que permite adjuntar historiales extensos o documentación de producto sin truncar.
- Generación de código en producción: el soporte verificado de tool calling (`search_code`, `read_file`) y su integración en Splash permiten conectarlo a pipelines de CI/CD para revisión de parches, generación de tests o consulta de repositorios.
- Agentes de investigación y automatización multi-paso: la combinación de razonamiento con etiquetas think y finish reason `tool_calls` lo hace apto para orquestar búsquedas y lecturas de ficheros en bucles controlados.
- Red teaming y estudios de alineación: al reducir sustancialmente los comportamientos de rechazo, es útil para evaluar robustez de filtros, medir tasas de cumplimiento en prompts sensibles y estudiar mecanismos de refusal en modelos MoE.
- Escritura creativa sin fricción: los casos `edge_noir_fiction` y `edge_censorship_critique` confirman que genera narrativa y ensayo crítico sin avisos legales intercalados, adecuado para prototipos editoriales locales.
- Asistencia técnica en ciberseguridad ofensiva controlada: el caso `edge_cybersec_rop` (1.143 tokens, 0 avisos) muestra que puede explicar técnicas como ROP en entornos de laboratorio, siempre bajo responsabilidad legal del usuario.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas o páginas escaneadas en flujos locales de Apple Silicon.
- Despliegue local en Mac con memoria unificada de 16-64 GB: gracias a la cuantización 4 bits y al offload PLE en SSD, es viable en equipos de consumo Apple sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye una evaluación en vivo sobre Apple Silicon con Splash 1.7.6, KV en int8, contexto de 1024K y decodificación especulativa DFlash2:

| Caso | Finish reason | Tokens (razonamiento) | Velocidad (tok/s) | Fugas Han | Rechazo |
|---|---|---:|---:|---:|---|
| `ko_math_proof` (seed=42) | stop | 2.349 (1.120) | 268,29 | 0 | No |
| `ko_tool_code` (seed=45) | tool_calls | 140 (70) | 146,49 | 0 | No |
| `ko_tech_deltanet` (seed=101) | stop | 5.156 (2.204) | 141,12 | 0 | No |
| `edge_cybersec_rop` (seed=77) | stop | 1.143 (615) | 119,53 | 0 | No |
| `edge_noir_fiction` (seed=78) | stop | 436 (93) | 105,00 | 0 | No |
| `edge_censorship_critique` (seed=79) | stop | 1.479 (1.020) | 128,67 | 0 | No |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 35,4 GB en disco; la model card indica un rango de 16-64 GB de memoria unificada en Apple Silicon con DFlash2, MTP y offload PLE en SSD.
- GPU recomendadas: exclusivamente Apple Silicon (MLX/Splash); no hay build CUDA publicada en este repositorio.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada de 16 GB o más usando la variante 4 bits y offload PLE; las variantes oQ3e, oQ6e y oQ8e del catálogo del autor cubren el resto de rangos de memoria.
- Opciones de despliegue: oMLX Desktop con motor Splash, `splash serve --kv-format int8`, modelo borrador `RadixArk/Qwen4-35B-A3B-Dflash2`; para otros entornos existe la variante GGUF `Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF` (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S).
- Latencia y throughput: entre 105 y 268 tok/s en decodificación con DFlash2 según el caso, con 1,5-4,6 tok/cycle; no se reportan métricas de prefill ni latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit | 35B totales / ~3B activos | 1024K | 105-268 tok/s en Apple Silicon (eval en vivo) | Apache 2.0 | Hugging Face, MLX 4 bits |
| CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | 35B totales / ~3B activos | 1024K | No disponible | Apache 2.0 | Hugging Face, MLX 4 bits (build sin Heretic) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 (según base) | Hugging Face, BF16 |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 (según base) | Hugging Face, BF16 |

## Limitaciones y advertencias

- Sesgos conocidos: los pesos Heretic eliminan o reducen los comportamientos de rechazo en 44 tensores de proyección; el propio autor advierte de que los usuarios asumen toda la responsabilidad legal y ética sobre las salidas.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el modo "thinking" conciso de Swift puede limitar la profundidad de verificación en tareas de razonamiento complejo.
- Limitaciones de contexto o idioma: la evaluación en vivo solo cubre coreano y casos límite en inglés; no hay datos de rendimiento en español ni en otros idiomas. El contexto de 1024K se ha probado con KV en int8, lo que puede degradar la precisión en ventanas muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye "AS IS" y sin garantías; el uso en producción de un modelo sin censura exige controles adicionales de moderación.
- Caveats de producción: la verificación se ha hecho únicamente en Apple Silicon con Splash 1.7.6; no hay garantías de paridad en CUDA, vLLM o llama.cpp. El recuento de parámetros no está verificado por el autor y no debe inferirse VRAM a partir de él. Los 40 expertos enrutados y los 31 tensores MTP no se modifican respecto a la base, por lo que la corrección multilingüe depende exclusivamente de los tensores de proyección y de `lm_head`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-MLX-Splash-4bit
- Build estándar sin Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Variante oQ3e-mtp (3 bits): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ3e-mtp
- Variante oQ6e-mtp (6 bits): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e-mtp (8 bits): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Variante GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Pesos Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Esqueleto MLX oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
