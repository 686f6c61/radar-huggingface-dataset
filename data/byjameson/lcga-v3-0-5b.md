# byjameson/lcga-v3-0.5b

## Resumen

LCGA v3 es un checkpoint de investigación que implementa atención block-sparse aprendible sobre el modelo base Qwen2.5-0.5B, cuyos pesos permanecen congelados. Lo desarrolla el autor independiente byjameson y no constituye un modelo de chat ni un checkpoint autónomo de transformers: contiene únicamente el router de conceptos y los pesos LoRA, por lo que requiere el paquete `lcsa` del repositorio del autor para ensamblar el modelo completo. Su relevancia es experimental, orientada a medir si una ruta de atención dispersa aprendida puede preservar la calidad del modelo denso reduciendo el coste computacional.

El mecanismo sustituye la atención densa O(N²) por una selección de bloques guiada por un grafo latente de conceptos: un router puntúa la secuencia con 64 embeddings de concepto aprendibles, agrega las probabilidades por bloque y selecciona los top-M bloques por capa (con rho=0.25 por defecto), aplicando después softmax exacto solo sobre las K/V de los bloques elegidos. El entrenamiento se realizó sobre wikitext-2 con longitud de secuencia 1024, en una única GPU de portátil con 6 GB y batch de 1.

Los resultados medidos son modestos y el propio autor los presenta con cautela: la perplejidad en wikitext-2 empeora de 12.46 (denso) a 16.56 (disperso) con rho=0.25, y en la prueba fuera de dominio TinyStories de 6.09 a 9.16. La ganancia está en velocidad: crossover de prefill en torno a 5k tokens y 1.25× en 16k, con paridad bit a bit en decodificación densa. Es, por tanto, una pieza de investigación sobre eficiencia de atención, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B congelado) con ruta de atención block-sparse aprendible y router de grafo de conceptos |
| Parametros totales | 0.5B en el modelo base (congelado); el checkpoint distribuido pesa 19.1 MB (router + LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con T=1024; el modelo base Qwen2.5-0.5B soporta contextos mayores, pero la evaluación del proyecto se realizó a 1024 |
| Tipos de cuantizacion | No disponible (checkpoint en fp16 para el base; no se documentan cuantizaciones del conjunto router+LoRA) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | `v3_best.pt` (PyTorch, estado por capa de router + LoRA); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-0.5B, un transformer decoder-only estándar, y lo envuelve con un parche de atención dispersa. El router (`lcsa/concepts.py`) proyecta la secuencia sobre K=64 embeddings de concepto aprendibles, convierte esas probabilidades en puntuaciones por bloque, selecciona los top-M bloques por capa con M = round(rho · n_blocks) y rho=0.25 por defecto, y ejecuta softmax exacto únicamente sobre las claves y valores de los bloques seleccionados. La causalidad se define a nivel de slot (kpos <= qpos) en todas las rutas. Los pesos del modelo base permanecen congelados en fp16.

El entrenamiento usa wikitext-2 con T=1024. La versión 1 entrenaba solo el router; las versiones 2 y 3 añaden LoRA y optimizan una combinación de pérdidas LM + KL + MSE + recall-gain. La diferencia entre v2 y v3 es únicamente la tasa de aprendizaje de LoRA (de 1e-3 a 1e-4), ajuste que según el autor corrigió en gran medida el olvido fuera de dominio. La etapa v3 se ejecutó durante 1250 pasos con lr_lora=1e-4. Un ablation con control denso atribuye aproximadamente el 83% de la adaptación a LoRA genérico y solo el 17% a efectos específicos de la dispersión. No se documenta uso de RLHF ni DPO.

## Capacidades

- Modelado de lenguaje autoregresivo sobre texto en inglés, heredado del base Qwen2.5-0.5B congelado.
- Atención block-sparse seleccionable en tiempo de inferencia mediante `set_sparse_enabled`, con presupuesto configurable (rho).
- Router de conceptos con 64 embeddings aprendibles y ranking de bloques por capa.
- Soporte de LoRA sobre atención (r_attn=16 por defecto) y MLP (r_mlp=0 por defecto).
- Decodificación con paridad bit a bit respecto a la ruta densa cuando se usa grafo CUDA completo.
- No es un modelo de instrucciones ni de chat: no hay alineación conversacional documentada.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre eficiencia de atención: permite reproducir el experimento de sustituir atención densa por block-sparse aprendible y comparar perplejidad y latencia con la ruta densa sobre el mismo base congelado.
- Estudio de routers de conceptos: los 64 embeddings de concepto y sus puntuaciones por bloque se pueden analizar para entender qué regiones de la secuencia selecciona el modelo en cada capa.
- Benchmark de prefill a contextos largos: el crossover medido en torno a 5k tokens y la ganancia de 1.25× a 16k lo hacen útil para validar implementaciones de atención dispersa en GPUs modestas.
- Validación de decodificación con CUDA graphs: la paridad bit a bit frente a la ruta densa permite verificar correctitud de kernels personalizados antes de integrarlos en otros proyectos.
- Experimentos de olvido catastrófico: el par v2/v3 con distinta tasa de LoRA y la sonda TinyStories sirven como caso de estudio de cómo el learning rate de adaptadores afecta a la generalización fuera de dominio.
- Docencia y reproducción en hardware limitado: todo el pipeline se ejecutó en una GPU de portátil de 6 GB con batch=1, lo que lo hace accesible para prácticas de ajuste eficiente.
- Prueba de concepto de entrenamiento por streaming: el proyecto remite a `stream-finetune` para ejecutar modelos mayores en VRAM reducida, y este checkpoint sirve como evidencia del enfoque.

## Benchmarks y rendimiento

Datos medidos por el autor en `results/results.jsonl` y `RAPOR.md`, con una GPU de portátil de 6 GB y batch=1:

| Prueba | Denso | Disperso (rho=0.25) |
|---|---|---|
| wikitext-2 test, T=1024, 128 chunks (PPL) | 12.46 | 16.56 |
| TinyStories valid, fuera de dominio (PPL) | 6.09 | 9.16 |
| v1 wikitext-2 (PPL) | 14.30 | 21.84 |
| v2 wikitext-2 (PPL) | 12.88 | 16.73 |
| v2ctl wikitext-2 (PPL) | 12.80 | 17.26 |

| Métrica de eficiencia | Resultado |
|---|---|
| Crossover de prefill | ~5k tokens |
| Aceleración de prefill a 16k | 1.25× (router con CUDA graph en A2) |
| Decodificación con CUDA graph completo | Paridad bit a bit con denso; 1.12–1.27× más rápido que denso con grafo entre 4k y 8k |
| Atribución de la adaptación (ablation v2) | ~83% LoRA genérico, ~17% específico de dispersión |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0.5B en fp16 ocupa aproximadamente 1 GB de pesos; el checkpoint adicional (router + LoRA) pesa 19.1 MB. El proyecto se ejecutó íntegramente en una GPU de portátil con 6 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para reproducir el entorno del autor; tarjetas como RTX 3060, RTX 4060 o superiores son suficientes. Para experimentos a contextos de 16k conviene más memoria por las activaciones.
- Cabe en GPU de consumo: sí, el propio autor documenta ejecución en una GPU de portátil de 6 GB con batch=1.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama de forma directa, ya que requiere el paquete `lcsa` y el helper `load_ckpt` de `experiments/exp3_eval.py`. El flujo es cargar Qwen2.5-0.5B, aplicar `patch_model` y `apply_lora`, copiar el estado del checkpoint por capa y activar la ruta dispersa con `set_sparse_enabled(True)`.
- Latencia y throughput: el autor reporta crossover de prefill en torno a 5k tokens, 1.25× de aceleración a 16k y 1.12–1.27× en decodificación con CUDA graph entre 4k y 8k. No se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LCGA v3 (este) | 0.5B base congelado + router/LoRA | Entrenado a 1024 | Atención block-sparse aprendible | Apache-2.0 | Checkpoint de investigación, requiere código propio |
| Qwen2.5-0.5B | 0.5B | Contexto amplio según model card del base | Transformer denso estándar | Apache-2.0 | Pesos estándar en transformers, ampliamente soportado |
| Modelos con atención dispersa tipo Longformer/BigBird | Variable | Diseñados para secuencias largas | Patrones de atención fijos o híbridos | Según implementación | Implementaciones en transformers |

La comparación con alternativas de atención eficiente no está cuantificada en la información disponible; el autor solo compara su ruta dispersa contra la densa sobre el mismo base. No se dispone de datos de rendimiento frente a otros modelos de 0.5B en benchmarks de tarea.

## Limitaciones y advertencias

- No es un modelo de instrucciones ni de chat; la model card lo describe explícitamente como checkpoint de modelado de lenguaje.
- No es un checkpoint autónomo de transformers: un cargador genérico de Hugging Face no ensamblará base congelado + router + LoRA.
- La calidad medida es inferior a la ruta densa: 16.56 frente a 12.46 de perplejidad en wikitext-2 y 9.16 frente a 6.09 en TinyStories. El autor no reclama calidad densa a menor coste.
- Escala muy limitada: 0.5B, batch=1 y una sola GPU de 6 GB; los resultados no se pueden extrapolar a modelos mayores.
- La evaluación fuera de dominio se reduce a una única sonda con TinyStories; no se sostiene la afirmación de que el modelo "nunca olvida".
- Solo se documenta inglés como idioma soportado.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas, pero al ser un modelo de 0.5B sin alineación conversacional, la generación libre puede producir texto incoherente o factualmente incorrecto.
- Licencia Apache-2.0 en el derivado y en el base, lo que permite uso comercial del código y pesos, pero el estado distribuido carece de sentido sin el paquete `lcsa` del repositorio.
- La model card incluye direcciones de donación en criptomonedas; no implican soporte comercial ni garantías.
- El checkpoint fue creado y actualizado en fechas de 2026 según los metadatos, sin descargas ni likes registrados en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/lcga-v3-0.5b
- Código de investigación, informes y evidencia cruda: https://github.com/byjameson/lcga-local
- Entrenador por streaming (32B en 6 GB): https://github.com/byjameson/stream-finetune
- Calculadora de ajuste en el navegador: https://huggingface.co/spaces/byjameson/will-it-fit
- Paquete del entrenador en PyPI (0.6.3): https://pypi.org/project/streamft/0.6.3/
- Informe principal en turco: https://github.com/byjameson/lcga-local/blob/main/RAPOR.md
- Artículo de lanzamiento: https://dev.to/mycute_97b39c4e34027570f9/running-a-4b-model-in-6-gb-and-
- Demo 130 KB AI: https://huggingface.co/spaces/byjameson/mini-ai
- Demo 1.7 MB accuracy mode: https://byjameson-mini-ai.static.hf.space/max-ai.html
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
