# clownz/Qwen4-35B-A3B-ROCmFPX

## Resumen

Qwen4-35B-A3B-ROCmFPX es un conjunto de cuantizaciones pre-swizzled en formato `rocmfpx_v1` del modelo Qwen4-35B-A3B, publicadas por el usuario clownz. No se trata de un modelo nuevo entrenado desde cero, sino de pesos cuantizados y empaquetados específicamente para ROCmFPX-Engine, un motor de inferencia MIT con soporte nativo para GPUs AMD. El modelo base es un transformer híbrido de 40 capas que combina Gated DeltaNet (GDN) con atención completa, una arquitectura MoE de 256 expertos con 8 activos y embeddings por capa cargados desde NVMe de forma perezosa.

La relevancia de esta publicación radica en que ofrece una vía práctica para ejecutar un modelo MoE de 35B parámetros con contexto nativo de 1.048.576 tokens sobre hardware AMD RDNA4 (Radeon AI PRO R9700, `gfx1201`), algo poco habitual en el ecosistema, dominado por CUDA. Los archivos son autocontenidos: incluyen pesos pre-swizzled, signos de Hadamard-256, escalas por tensor y por experto, configuración del modelo y tokenizador embebido, lo que permite carga directa a VRAM sin preprocesado en CPU.

El repositorio ocupa 118,6 GB e incluye varias variantes de cuantización (Q4_T, Q4_0, Q3_T) más una cabeza MTP externa. Es software en estado alfa: solo verificado en una y dos R9700; los objetivos RDNA2, RDNA3 y RDNA3.5 están incluidos de forma experimental y sin verificación en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas con Gated DeltaNet (GDN) + atención completa, MoE 256E/8A, embeddings por capa con carga perezosa desde NVMe, MTP en `blk.40` |
| Parametros totales | 35B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación A3B del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos (1M) |
| Tipos de cuantizacion | `Q4_T_ROCMFPX`, `Q3_T_ROCMFPX`, `Q4_0_ROCMI4`, `Q8_0_ROCMFPX` (PLE en NVMe); calibradas con imatrix de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (pesos base); motor ROCmFPX-Engine bajo MIT |
| Formato de pesos | safetensors pre-swizzled `rocmfpx_v1` (`AMD_TILE16_SWIZ`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que intercala Gated DeltaNet con capas de atención completa, más una capa MoE de 256 expertos con 8 activos por token. Incorpora embeddings por capa almacenados en NVMe y cargados de forma perezosa, y una cabeza de decodificación especulativa MTP (multi-token prediction) en el bloque 40. El contexto nativo es de 1.048.576 tokens. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada.

La contribución de esta publicación no es el entrenamiento, sino la cuantización: los pesos se convierten a formatos ROCmFPX/ROCmTrellis con transformación Hadamard-256 (signos Prism), escalas por tensor y por experto, y swizzling de tiles (`AMD_TILE16_SWIZ`) orientado a los kernels del motor. Cada archivo es autocontenido. El motor soporta decodificación especulativa MTP con `--spec mtp-greedy` y `--draft-len 5`, además de caché KV cuantizada `q8_0` para ajustar el contexto completo de 1M en VRAM.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Generación de código: los benchmarks HumanEval y HumanEval+ reportados por el autor muestran Pass@1 en torno al 90-94 % según la cuantización.
- Razonamiento multi-paso y modo agente: la arquitectura MoE con 3B parámetros activos favorece el throughput en cargas de agente.
- Decodificación especulativa MTP integrada (cabeza `blk.40`) para acelerar la generación.
- Contexto largo nativo de 1M tokens con recuperación verificada más allá de 330K tokens (Needle-in-a-Haystack).
- Servidor compatible con API OpenAI `/v1` a través del motor ROCmFPX-Engine.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de repositorios completos: con 1M tokens de contexto nativo, el modelo puede ingerir bases de código extensas y responder preguntas de arquitectura o refactorización sin trocear el contexto.
- Asistentes de documentación técnica: procesar manuales, RFCs y especificaciones largas en una sola pasada y generar resúmenes o guías de integración.
- Generación de código en pipelines internos: desplegado con el servidor OpenAI `/v1` del motor, puede integrarse en herramientas de CI/CD o asistentes de IDE que consuman la API.
- Agentes autónomos multi-paso: la combinación de MoE con 3B activos y decodificación MTP reduce el coste por token, adecuado para bucles de razonamiento con muchas llamadas.
- Despliegue en infraestructura AMD: organizaciones con clústeres RDNA4 (R9700) pueden ejecutar el modelo sin depender de CUDA, en una o dos GPUs con tensor parallelism.
- Investigación sobre cuantización: el repositorio sirve como referencia para estudiar el impacto de Q3_T, Q4_T y Q4_0 en perplejidad y KLD frente a BF16.
- Procesamiento de corpus legales o científicos largos: recuperación de información en documentos de cientos de miles de tokens gracias a la ventana de 1M y la caché KV `q8_0`.

## Benchmarks y rendimiento

Datos reportados por el autor sobre AMD Radeon AI PRO R9700:

| Metrica | Q4_T_ROCMFPX | Q4_0_ROCMI4 | Q3_T_ROCMFPX |
|---|---:|---:|---:|
| HumanEval Pass@1 | 93,29 % (153/164) | 93,90 % (154/164) | 90,24 % |
| HumanEval+ (80x) Pass@1 | 89,63 % (147/164) | 88,41 % (145/164) | no disponible |
| WikiText-2 PPL (32 chunks) | 6,0040 ± 0,1741 | 6,3951 ± 0,1873 | 6,0844 ± 0,1775 |
| KLD medio vs BF16 | 0,0557 | 0,1742 | 0,1133 |
| PP4096 (2x TP) | 10.647 tok/s | 11.531 tok/s | 10.641 tok/s |
| TG128 plano (2x TP) | 106,0 tok/s | 139,9 tok/s | 104,7 tok/s |
| Decodificacion MTP K=5 | 210,2 tok/s | 251,4 tok/s (270,1 en 2x TP; 336,8 con refactor) | 204,8 tok/s |

Referencia de perplejidad BF16 en WikiText-2: 6,0325. El autor indica que Q4_T iguala o mejora ligeramente la perplejidad de BF16 en esta medición.

## Requisitos de hardware

- VRAM activa en inferencia: 19,2 GiB (Q4_T, 1 GPU), 19,0 GiB (Q4_0, 1 GPU), 15,1 GiB (Q3_T, 1 GPU); con 2x TP, aproximadamente 10,4 + 10,4 GiB (Q4_T) y 10,1 + 10,1 GiB (Q4_0).
- Almacenamiento: 37,9 GiB (Q4_T), 37,7 GiB (Q4_0), 33,8 GiB (Q3_T), incluyendo 19,7 GiB de PLE en NVMe; la cabeza MTP externa añade 1,1 GiB.
- GPU verificadas: AMD Radeon AI PRO R9700 (`gfx1201`), en configuraciones 1x y 2x con tensor parallelism.
- Objetivos experimentales sin verificar en hardware físico: RDNA2, RDNA3, Strix, Strix Halo y Gorgon (RDNA3.5).
- Contexto completo de 1M: requiere 2x R9700 con `--ctx native --kv-type q8_0`; en 1x R9700 el autor recomienda `--ctx 65536`.
- Despliegue: exclusivamente mediante ROCmFPX-Engine (compilación con CMake/Ninja y compilador HIP de ROCm); incluye CLI, servidor OpenAI `/v1` y un panel web en estado alfa.
- Throughput: hasta 11.531 tok/s de prefill (PP4096, 2x TP, Q4_0) y hasta 336,8 tok/s de decodificación con MTP según el autor.
- No compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `rocmfpx_v1` es específico del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ROCmFPX (esta ficha) | 35B totales / 3B activos | 1M | apache-2.0 | AMD RDNA4 (R9700) | safetensors `rocmfpx_v1` |
| Qwen4-35B-A3B (pesos base) | 35B totales / 3B activos | 1M | apache-2.0 | Genérico (CUDA/ROCm) | safetensors BF16 |
| Otras cuantizaciones GGUF del modelo base | 35B totales / 3B activos | 1M | apache-2.0 | CPU/GPU genérica | GGUF |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada; los únicos números disponibles son los del autor frente a BF16 del propio modelo base.

## Limitaciones y advertencias

- Software en estado alfa: el motor ROCmFPX-Engine está marcado como alpha y solo verificado en R9700; el resto de objetivos son experimentales.
- Dependencia total del motor: los pesos no funcionan en vLLM, llama.cpp, Ollama ni TGI; migrar requiere reconvertir desde los pesos base.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de los benchmarks reportados.
- Los benchmarks los publica el propio autor; no hay replicación externa de HumanEval, perplejidad ni KLD.
- Contexto completo de 1M solo viable en 2x R9700; en configuraciones de una GPU el contexto práctico se reduce (recomendado 65.536 tokens).
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad.
- La licencia apache-2.0 de los pesos permite uso comercial, pero el motor MIT está en alpha y sin garantías; conviene evaluar estabilidad antes de producción.
- El rendimiento depende de la carga perezosa de PLE desde NVMe: un almacenamiento lento degrada la latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clownz/Qwen4-35B-A3B-ROCmFPX
- Motor ROCmFPX-Engine: https://github.com/charlie12345/ROCmFPX-Engine
