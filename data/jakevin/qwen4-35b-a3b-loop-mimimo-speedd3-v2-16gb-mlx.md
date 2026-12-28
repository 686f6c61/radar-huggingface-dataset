# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX

## Resumen

Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX es una variante optimizada para Apple Silicon (mediante la librería MLX) del modelo Qwen4-35B-A3B en su versión "looped" MiMiMo, publicada por el usuario Jakevin. El modelo parte del checkpoint de Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16 y aplica una cuantización mixta 4/3/2 bits con rotación Hadamard block-128 y streaming BF16 del módulo PLE sin uso de RAM, con el objetivo de reducir el repositorio a 16,9 GB y permitir la inferencia en equipos Apple Silicon de gama alta.

La propuesta técnica se apoya en un "looped LLM" MoE de la familia Qwen4 con arquitectura híbrida denominada "GDN+QSA+4-HC", en el que se ejecutan pasadas adicionales por un tramo de capas (loop span) para mejorar el razonamiento. El autor incluye un sidecar BF16 de parámetros completos con puerta fija g=1 y un router dinámico de profundidad basado en bandits contextuales (RL-1), que activa la segunda pasada solo en una fracción de los tokens.

El modelo resulta relevante para desarrolladores que quieran experimentar en local con inferencia de un MoE de aproximadamente 35B parámetros totales y unos 3B activos en hardware de consumo Apple, sacrificando parte de la calidad por cuantización a cambio de velocidad, memoria acotada y la posibilidad de extender la ventana a 128K mediante paginación KV en NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida "GDN+QSA+4-HC" con bloques "looped"; tag `qwen4_moe`; nombres de tag `expert-tied` y `looped-llm`; tipo `qwen4` |
| Parametros totales | 35B (según el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (según el identificador del modelo) |
| Longitud de contexto | 128K indicado en la documentación del soporte Loop-HKV (paginación KV en NVMe) |
| Tipos de cuantizacion | Cuantización mixta 4/3/2 bits en MLX con Block-128 Hadamard RHT; sidecar BF16 de 713,22 MB (parámetros completos con puerta fija g=1) |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La arquitectura declarada en la model card es una MoE híbrida de tipo "GDN+QSA+4-HC" con atención y residuales propios, sobre la que se aplica un esquema "looped": el modelo de 40 capas base extiende su profundidad a 48 capas ejecutando dos veces el tramo de capas L16..L23. Este tipo de diseño permite aumentar la capacidad efectiva de cómputo sin incrementar el número de parámetros, a coste de latencia.

El proceso de adaptación combina varios componentes publicados por el autor. Por un lado, un sidecar BF16 (`mimimo_optB_mlx_bf16.safetensors`, 713,22 MB) que contiene pesos de segunda pasada con puerta fija g=1 y que, según la model card, mejora PPL, precisión y velocidad de decodificación frente a la variante anterior con puerta dinámica. Por otro, la cuantización Speed-D3 v2 con mezcla 4/3/2 bits, rotación Hadamard block-128 y streaming sin RAM del módulo PLE en BF16, para mantener el espacio en disco y en memoria acotado. La model card también menciona un router RL-1 de "contextual bandit" (exact policy gradient, 5-fold OOF) que decide dinámicamente si aplicar la pasada 2 token a token, con un script adjunto `adaptive_loop_router.py` y pesos `rl_bandit_router_weights.json` implementados solo con la librería estándar `math`.

Los detalles completos de datos de entrenamiento originales (número de tokens, composición del dataset, procedimiento de RLHF/DPO) no aparecen en la información proporcionada; el modelo es un fine-tune publicado por Jakevin sobre el checkpoint base BF16 del mismo autor.

## Capacidades

- Generación de texto autoregresiva en formato MoE con 3B parámetros activos por token.
- Razonamiento extendido mediante la "segunda pasada" sobre las capas L16..L23 activada por el sidecar BF16 de puerta fija.
- Enrutado dinámico de profundidad mediante el router RL-1 de bandit contextual (script `adaptive_loop_router.py`).
- Soporte de contexto largo hasta 128K mediante el componente Loop-HKV v0.1.1 (paginación KV en NVMe con capa 12 de HorizonKV, caché QSA sin cifrar de 61,41 MiB a 128K).
- Posibilidad de reanudación cifrada AES-256-GCM de una sesión de 32K, con 0,074 s de carga + 0,488 s de respuesta frente a 78,7 s en frío.
- Ejecución en Apple Silicon vía MLX, con opción de cuantización mixta 2/3/4 bits.
- Capacidades evaluadas en benchmarks: conocimiento STEM, razonamiento común y de opción múltiple (MMLU-STEM, ARC-C, MC-400).
- Lo que no se menciona en la información proporcionada: tool calling, function calling, agentes multi-paso, visión, audio, ni modo "thinking" explícito.

## Casos de uso

- **Inferencia local en Mac de gama alta**: el modelo cabe en ~16 GB con cuantización Speed-D3 v2, lo que permite usarlo en un M4 Pro de 64 GB y, presumiblemente, en Mac Studio o portátiles con 24-32 GB, sin GPU dedicada.
- **Prototipado de routers dinámicos de profundidad**: el script `adaptive_loop_router.py` permite experimentar con enrutamiento RL-1 a nivel token para equilibrar calidad y velocidad (con cifras de la model card, 82,15% de precisión a un 3,1% de activación de pasada 2 y 1,539× de aceleración).
- **Sesiones de contexto largo en local**: la extensión Loop-HKV permite mantener conversaciones de 128K con coste cero de disco aparente en memoria de GPU gracias a la paginación NVMe (61,41 MiB de caché QSA en GPU).
- **Reanudación rápida de conversaciones**: la reanudación cifrada de un contexto de 32K en menos de 0,6 s es útil para asistentes que retoman hilos muy largos sin recomputar todo el prompt.
- **Investigación en arquitecturas "looped" sobre MoE**: útil para reproducir y comparar los estudios 3-seed entre OLMoE-1B-7B, Qwen1.5-MoE-A2.7B y Qwen4-35B-A3B documentados por el autor.
- **Evaluación de estrategias de cuantización mixta**: el paquete Speed-D3 v2 sirve como caso de estudio reproducible de cuantización 2/3/4 bits con rotación Hadamard para modelos MoE.

## Benchmarks y rendimiento

Resultados declarados en la model card (hardware Apple Silicon M4 Pro de 64 GB):

| Modelo | WT-2 20c PPL | MMLU-STEM-200 | ARC-C-200 | MC-400 | Decode |
|---|---|---|---|---|
| Speed-D3 v2 (`40L stock`) | 8,7787 | 70,50% | 87,00% | 78,75% | 43,75 tok/s |
| Old Std MLX (`OptB` dyn.) | 7,7289 | 71,00% | 89,00% | 80,00% | 34,20 tok/s |
| **New Std MLX (`v2 g=1`)** | **7,6895** | **73,00%** | **90,50%** | **81,75%** | **35,75 tok/s** |

Estudio cruzado 3-seed y router RL-1 (extracto de la model card):

| Arquitectura | Loop span | Stock | Full-Tied | Untied (MiMiMo) | RL-1 Bandit (5-fold OOF) |
|---|---|---|---|---|---|
| OLMoE-1B-7B | L6..9 (16→20L) | 50,75% | 50,75±3,03% | 51,08±0,63% | 55,29% @ 43,0% |
| Qwen1.5-MoE-A2.7B | L8..13 (24→30L) | 57,75% | 58,83±0,80% | 58,25±1,75% | 64,00% @ 18,6% |
| Qwen4-35B-A3B (GGUF) | L16..23 (40→48L) | 82,15% | 82,52% | 86,17% (MC-1070) | 85,51% @ 19,9% (60,59 tok/s) |
| Qwen4-35B-A3B (MLX) | L16..23 (40→48L) | 81,31% | — | 82,62% (MC-1070) | 82,15% @ 3,1% (1,539× speedup) |

Datos como MMLU completo, HumanEval, GSM8K o MT-Bench no se han publicado en la información disponible.

## Requisitos de hardware

- **VRAM/unified memory estimada**: aproximadamente 16 GB según la nomenclatura y el tamaño del repo (16,9 GB), compatible con cuantización mixta Speed-D3 v2; la segunda pasada BF16 añade 713,22 MB de sidecar.
- **GPU recomendadas**: hardware Apple Silicon; los benchmarks se midieron en un M4 Pro de 64 GB. No se han publicado resultados para GPUs NVIDIA.
- **Compatibilidad con GPU de consumo**: está pensado para macOS con Apple Silicon; no se declara compatibilidad con GPUs de consumo x86 (RTX 4090 etc.) en los archivos distribuidos.
- **Opciones de despliegue**: MLX (`mlx`), `mimimo_full_mlx.py` para inferencia con sidecar BF16, `adaptive_loop_router.py` para el router RL-1, Loop-HKV v0.1.1 para contexto largo con paginación KV en NVMe. No se distribuyen pesos GGUF en este repo.
- **Latencia y throughput**: 43,75 tok/s con Speed-D3 v2 (40 capas base); 35,75 tok/s con la variante v2 g=1 BF16. El router RL-1 reporta hasta 1,539× de aceleración con 3,1% de activación de pasada 2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX** | 35B / 3B activos | 128K (Loop-HKV) | 82,15% MC-1070 (MLX stock) / 81,75% MC-400 v2 g=1 | Apache 2.0 | HF (MLX safetensors) |
| Qwen4-35B-A3B GGUF (referencia del estudio) | 35B / 3B activos | 128K | 82,15% stock, 86,17% untied MC-1070 | Apache 2.0 | Repo del autor / Qwen |
| OLMoE-1B-7B | ~6,9B / 1,3B activos | 4K nativo | 50,75% stock en la metodología del autor | Apache 2.0 | HF / AllenAI |
| Qwen1.5-MoE-A2.7B | 14,3B / 2,7B activos | 32K | 57,75% stock en la metodología del autor | Apache 2.0 (según el procedimiento estándar de Qwen) | HF |

Los números de OLMoE y Qwen1.5-MoE provienen del mismo estudio del autor y usan el mismo protocolo (WT-2 PPL, MC-400, etc.), por lo que no son comparables directamente con leaderboards públicos.

## Limitaciones y advertencias

- Es un **fine-tune comunitario** sobre Qwen4-35B-A3B; no existe validación independiente de los resultados y las cifras provienen del autor en una única máquina (M4 Pro de 64 GB).
- El recuento de parámetros (35B totales / 3B activos) no está verificado; solo proviene del identificador y los tags.
- La cuantización mixta 4/3/2 bits degrada la calidad (PPL 8,78 en Speed-D3 v2 frente a 7,69 con la variante v2 g=1), por lo que Tokens de baja precisión pueden producir respuestas menos fiables.
- **Riesgo de alucinación** típico de los MoE de ~35B sin validación específica publicada; la model card no documenta mitigaciones de seguridad.
- La ventana de 128K depende de **Loop-HKV v0.1.1** (paginación KV en NVMe), un componente externo con cifrado propio; sin él, el contexto efectivo queda limitado a lo que quepa en memoria.
- La reanudación AES-256-GCM de 32K se anuncia como "end-to-end encrypted", pero no se ha publicado auditoría externa del esquema.
- La compatibilidad práctica está restringida a **Apple Silicon con MLX**; no se distribuyen pesos GGUF ni versiones para CUDA.
- Los modelos base de Qwen suelen tener restricciones de uso en algunas jurisdicciones; Apache 2.0 permite uso comercial, pero el autor no detalla condiciones adicionales.
- Los números de "contexto" (loop span) y de "profundidad dinámica" se refieren a un esquema propio del autor, no a un mecanismo estándar; reproducciones independientes pueden diferir.
- No se especifican idiomas soportados ni evaluación multilingüe, por lo que su uso en tareas en castellano está sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX
- Modelo base BF16: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Colección (5 releases): https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-loop-mimimo-6b2e8c01ddc4d4b8846c6757
- Preprint Zenodo v8: https://zenodo.org/records/25677659 (DOI: https://doi.org/10.5281/zenodo.25677659; Concept DOI: 10.5281/zenodo.25646608)
- Repositorio Loop-HKV: https://github.com/Jakevin/loop-hkv
