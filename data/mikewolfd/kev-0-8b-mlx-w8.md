# mikewolfd/kev-0.8b-mlx-w8

## Resumen

Kev-0.8B MLX W8 es una cuantización de 8 bits (group size 64) en formato MLX del checkpoint `jaredpalmer/kev-0.8b`, publicado por el usuario `mikewolfd`. El modelo base deriva de `Qwen/Qwen3.5-0.8B-Base` con un adaptador LoRA denominado Kev, y este repositorio distribuye la versión ya fusionada (pre-merged), de modo que no es necesario descargar el modelo base ni aplicar el adaptador localmente.

El objetivo del repositorio es servir de artefacto de inferencia para el proyecto `fast-silicon` (`fast-decision-models`), una librería orientada a Apple Silicon. Con 0,8 GB de tamaño de repositorio y un único fichero de pesos de 801 MB, el checkpoint está pensado para ejecutarse en GPU integrada de Mac (M4 Pro, M5) con latencias bajas en cargas de clasificación y decisión de una sola pregunta por estado.

Su relevancia radica en la optimización de inferencia: la model card reporta mejoras de hasta 2,971x frente a `mlx-lm` estándar en cargas con pasajes compartidos mediante una estructura `PrefixTree`, manteniendo hasta 1.024 tokens de estado y 2.048 tokens combinados de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B-Base (familia Qwen3.5); detalles internos no disponibles |
| Parámetros totales | 0,8B (según el nombre del modelo; recuento exacto no disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.024 tokens de estado y 2.048 tokens combinados (según la model card) |
| Tipos de cuantización | W8 (8 bits, group_size=64) en MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), fichero `model_w8.safetensors` de 801 MB |

## Arquitectura y entrenamiento

El checkpoint es una cuantización MLX de 8 bits con `group_size=64` del modelo `jaredpalmer/kev-0.8b`, que a su vez se describe en la model card como `Qwen/Qwen3.5-0.8B-Base` más un adaptador Kev. Este repositorio no contiene el adaptador por separado: los pesos ya están fusionados (pre-merged), lo que elimina los pasos de descarga del base y de merge de LoRA en tiempo de carga.

La inferencia se apoya en las primitivas nativas de MLX, en concreto `mx.fast.gated_delta_update` (con `Apple10` NAX `C=16` en M5), lo que sugiere el uso de mecanismos de atención con estado recurrente o delta en lugar de atención completa clásica. La model card menciona además una optimización de prefijos compartidos (`PrefixTree`) con `_MIN_LCP_GROUP_TOKENS=128` y ordenación determinista de colas de candidatos, que evita recalcular pasajes repetidos entre consultas. No se proporcionan datos sobre volumen de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y clasificación de decisión de una sola pregunta por estado (el caso de uso principal documentado).
- Razonamiento de tipo decisión sobre pares pregunta-respuesta, con puntuaciones de recompensa (la model card reporta métricas EOT y accuracy en `RewardBench-2`).
- Procesamiento de contexto compartido entre múltiples consultas mediante reutilización de prefijos (`PrefixTree`), con hasta 1.024 tokens de estado y 2.048 combinados.
- Ejecución en lote (`B=8`) con perfil de inferencia `interactive`.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación y enrutado de consultas en atención al cliente: el modelo puede evaluar pares pregunta-respuesta de una sola vuelta (como en los conjuntos CLINC150 y RB2 citados) para decidir la intención o la ruta de escalado, con hasta 1.024 tokens de estado por consulta.
- Evaluación de recompensas en pipelines de RLHF: la model card reporta métricas sobre `RewardBench-2`, por lo que el modelo puede usarse como reward model ligero en Mac para puntuar respuestas candidatas.
- Detección de alucinaciones en RAG: el conjunto `RAGTruth` aparece en las pruebas de Tier-1, lo que indica uso como clasificador de fidelidad de respuestas generadas frente a pasajes recuperados.
- Servicio de decisión de baja latencia en local: con 27,65 q/s en M5 con `PrefixTree` y `B=8` (289,3 ms por lote), es adecuado para aplicaciones de escritorio en Mac que necesiten decisiones en tiempo real sin depender de la nube.
- Procesamiento por lotes de preguntas sobre un mismo documento: la reutilización de prefijos compartidos reduce el coste de recalcular el pasaje en cada consulta, útil para extracción de información sobre contratos, informes o documentación técnica.
- Prototipado de agentes de decisión en Apple Silicon: al integrarse con `fast-silicon` (`fast-decision-models`), permite validar flujos de decisión multi-paso en local antes de desplegarlos en infraestructura mayor.
- Benchmarking de cuantizaciones: sirve como referencia reproducible para comparar W8 MLX frente a Core ML FP16 (la model card reporta 4,35 q/s de FluidInference Core ML FP16 frente a 11,40 q/s de esta versión en M5).

## Benchmarks y rendimiento

La model card incluye métricas de throughput y calidad de decisión, no benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K no aparecen).

| Carga | Host | `mlx-lm` 8-bit GPU | `fast-decision-models` W8 sin caché | W8 + `PrefixTree` | Notas |
|---|---|---|---|---|---|
| Tier-1 (1.400 ítems, mayoritariamente fríos) | Base M5 | 9,62 q/s (145,5 s; 0,5236 acc; 5,039 EOT) | — | 11,40 q/s (122,8 s; 0,5264 acc; 6,000 EOT; 2,20 GB) | 1,18x frente a `mlx-lm`; FluidInference Core ML FP16: 4,35 q/s (321,7 s) |
| Pasaje compartido con `PrefixTree` (`B=8`, perfil `interactive`) | Base M5 | 9,31 q/s (859,5 ms) | 16,64 q/s (480,7 ms; 1,79x) | 27,65 q/s (289,3 ms); `B=1`: 18,45 q/s (54,2 ms) | 2,971x frente a `mlx-lm`; 1,662x frente a sin caché; diferencia de logits frío-caliente 0,0; pico 2,91 GB |
| Tier-1 (1.400 ítems) | M4 Pro | 6,21 q/s (225,3 s; 0,5229 acc; 3,249 EOT) | — | 6,51 q/s (215,2 s; 0,5250 acc; 3,415 EOT; 2,29 GB) | FluidInference Core ML FP16: 3,22 q/s (435,4 s; 0,5207 acc; 1,674 EOT); reejecución con contención: 5,73 q/s |
| Lote de fixtures cortos (`B=8`) | Base M5 / M4 Pro | 62,13 q/s (M4 Pro) | — | 163,88 q/s (M5) / 101,5 q/s (M4 Pro con contención) | Sonda previa en M4 Pro con 64 fixtures: 54,52 q/s |

## Requisitos de hardware

- VRAM/unificada estimada: el fichero de pesos ocupa 801 MB; la model card reporta picos de 2,20 GB (Tier-1 en M5), 2,29 GB (Tier-1 en M4 Pro) y 2,91 GB (pasaje compartido con `PrefixTree` en M5).
- GPU recomendadas: Apple Silicon con memoria unificada; los datos publicados corresponden a Base M5 y M4 Pro.
- Cabe en GPU de consumo: sí, en chips Apple Silicon de gama M4 Pro y M5; no hay datos para GPUs NVIDIA.
- Opciones de despliegue: `fast-silicon` (`fast-decision-models`) con backend MLX; la comparativa de la model card usa `mlx-lm` como referencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,65 q/s con `B=8` y `PrefixTree` en M5 (289,3 ms por lote); 18,45 q/s con `B=1` (54,2 ms); 163,88 q/s en lotes de fixtures cortos en M5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Tier-1, M5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kev-0.8B MLX W8 (este) | 0,8B | 1.024 estado / 2.048 combinado | 11,40 q/s (sin caché); 27,65 q/s con `PrefixTree` | Apache 2.0 | Hugging Face, formato MLX |
| Kev-0.8B MLX W8 sobre `mlx-lm` estándar | 0,8B | no disponible | 9,62 q/s (Tier-1); 9,31 q/s (pasaje compartido) | Apache 2.0 | Hugging Face / librería `mlx-lm` |
| FluidInference Core ML FP16 | no disponible | límite de 1.024 tokens totales en exportaciones públicas Core ML | 4,35 q/s (321,7 s) en M5; 3,22 q/s en M4 Pro | no disponible | Core ML |
| `jaredpalmer/kev-0.8b` (base + adaptador sin fusionar) | 0,8B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base es Qwen3.5-0.8B-Base y no se documenta ningún análisis de sesgo.
- Riesgo de alucinación: no evaluado en la información disponible; el uso en `RAGTruth` sugiere que se emplea para detectar alucinaciones, no para generarlas, pero no hay métricas de generación libre.
- Limitaciones de contexto: el estado se limita a 1.024 tokens y el contexto combinado a 2.048; no es adecuado para documentos largos sin troceado.
- Idiomas: no se especifican; no se puede asumir soporte multilingüe más allá del modelo base.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B-Base y del adaptador Kev por separado.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes y fue creado en noviembre de 2026; no hay evidencia de mantenimiento ni de validación comunitaria. Las métricas de rendimiento provienen únicamente de la model card del autor.
- Dependencia de hardware: está optimizado para Apple Silicon con MLX; no hay datos de funcionamiento en CUDA ni en CPU x86.
- El pipeline no está declarado en Hugging Face, por lo que las herramientas automáticas de la plataforma no podrán inferir la tarea.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mikewolfd/kev-0.8b-mlx-w8
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Proyecto `fast-silicon`: https://github.com/mikewolfd/fast-silicon
- Modelo Qwen3.5-0.8B-Base (referenciado en la model card): https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
