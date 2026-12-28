# letoan9319/PieDecision-4B-v1.3

## Resumen

PieDecision-4B-v1.3 es un modelo de decisión bilingüe (inglés y vietnamita) desarrollado por el usuario de Hugging Face letoan9319, derivado mediante fine-tuning de Qwen/Qwen3.5-4B. Se presenta como un "System One decision model": en lugar de generar texto libre, evalúa decisiones definidas en tiempo de ejecución de tres tipos —`noul` (verdad binaria), `choice` (opciones multiclase) y `score` (rúbrica ordinal)— leyendo directamente las log-probabilidades de los tokens canónicos A..Z en un único forward pass con `max_tokens=1` y `enable_thinking=False`.

El modelo tiene 4.205.751.296 parámetros (BF16 fusionados, sin cabezales personalizados) y se distribuye en formato safetensors con un tamaño de repositorio de 8,4 GB. Su relevancia estriba en el enfoque: sustituye la generación autoregresiva de texto por una lectura calibrada de probabilidades sobre opciones, lo que permite obtener decisiones consistentes y comparables (coherencia, calibración) evaluadas con los benchmarks JevBench y TypeSafe EvalSafe.

La información publicada no detalla el pipeline de entrenamiento completo ni los resultados frente a modelos alternativos; los datos disponibles se limitan a los benchmarks propios y a la receta de fine-tuning descrita en la model card. A fecha de la consulta el repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3_5ForCausalLM (base Qwen/Qwen3.5-4B), con módulos Attention, Gated DeltaNet y MLP; safetensors BF16 fusionados sin cabezales personalizados |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE; no disponible si la base introduce rutado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos distribuidos son BF16; no se documentan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (en) y vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, una arquitectura `Qwen3_5ForCausalLM` que integra capas de atención clásica, bloques Gated DeltaNet y capas MLP. Sobre esa base se aplicó un fine-tuning con LoRA de rango 16 y alpha 32 (32,5 M de parámetros entrenables) aplicado sobre Attention, Gated DeltaNet y MLP, posteriormente fusionado en BF16 nativo dentro de los pesos del modelo. No se modifican cabezales: las decisiones se obtienen leyendo las log-probabilidades brutas de los tokens A..Z en una sola pasada.

La receta de entrenamiento, denominada `b2+`, empleó 15.444 filas bilingües: 10.000 ejemplos base etiquetados por el profesor nativo en BF16 Qwen/Qwen3.8-27B y 5.444 pares metamórficos acoplados que cubren `option_permutation`, `partition_merge`, `subset_renorm` y `marginal_event`. La función de pérdida combina Forward KL con temperatura 2,0, entropía cruzada sobre la etiqueta dorada (Gold CE), consistencia entre pares acoplados mediante JSD en espacio logarítmico, Earth Mover's Distance ordinal y regularización de `valid_mass`. El autor declara cero contaminación de benchmarks: los casos y dominios de JevBench y los flujos TypeSafe EvalSafe son disjuntos del conjunto de entrenamiento.

## Capacidades

- Clasificación de texto con probabilidades calibradas sobre opciones canónicas A..Z.
- Decisión binaria (`noul`): verdadero/falso en una sola pasada.
- Decisión multiclase (`choice`): selección entre opciones definidas en tiempo de ejecución.
- Puntuación ordinal (`score`): asignación de valores dentro de una rúbrica ordenada.
- Inferencia en un único forward pass (`max_tokens=1`, `enable_thinking=False`), sin cadena de razonamiento generada; las etiquetas think se desactivan explícitamente.
- Bilingüe inglés/vietnamita.
- Integración por API mediante el wrapper `POST /v1/systemone` del repositorio PieDecision, compatible con clientes JevBench y TypeSafe.
- Soporte de tool calling y agentes: no disponible en la información proporcionada (el pipeline declarado es text-classification).

## Casos de uso

- Enrutado de solicitudes en producción: el modelo puede clasificar una petición entrante entre un conjunto fijo de intenciones o departamentos (`choice`) con una sola pasada, lo que reduce latencia y evita generar texto intermedio.
- Verificación de hechos binaria en un pipeline de moderación o QA: dado un enunciado previamente extraído, el modelo devuelve una probabilidad calibrada sobre `noul` (verdadero/falso) que puede compararse con un umbral configurable.
- Evaluación de calidad con rúbricas ordinales (`score`): útil para puntuar respuestas de asistentes o resúmenes en categorías ordenadas (por ejemplo, 1 a 5) sin necesidad de parsear texto libre.
- Consistencia en la toma de decisiones sensibles a la permutación de opciones: la receta con pares metamórficos (`option_permutation`) está pensada para APIs que necesitan que la decisión no cambie al reordenar las alternativas, un caso habitual en clasificadores de riesgo o seguros.
- Atención al cliente en inglés y vietnamita: el benchmark TypeSafe EvalSafe (`customer-service`, N=3.287) sugiere uso en flujos de decisión de servicio al cliente donde se requiere una respuesta de clasificación por turno con acuerdo objetivo superior al 84%.
- Validación de sistemas de agentes: al compatible con el contrato `POST /v1/systemone` de JevBench, el modelo sirve como árbitro o evaluador de decisiones de otros agentes, produciendo una probabilidad comparable entre ejecuciones.
- Investigación en calibración de modelos: la combinación de Forward KL, JSD en espacio logarítmico y regularización `valid_mass` lo convierte en un caso de estudio reproducible para experimentos sobre consistencia de log-probabilidades.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (cero-shot, T = 1,0):

| Benchmark | Métrica | Resultado |
|---|---|---:|
| JevBench oficial (`jevbench-240`) | Overall Coherence | 82,02 |
| JevBench `jevbench-240` (dimensiones) | REP / BAT / MEA / LOG / CHO | 86,69 / 100,00 / 64,61 / 87,67 / 71,11 |
| JevBench oficial (`jevbench-mini`) | Overall Coherence | 82,69 |
| TypeSafe EvalSafe (`customer-service`, N=3.287) | Acuerdo de consenso / Brier | 84,23 % / 0,1179 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni puntuaciones en MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información publicada. Como referencia por tamaño, 4,205.751.296 parámetros en BF16 requieren aproximadamente 8,4 GB solo de pesos, cifra que coincide con el tamaño del repositorio; el autor no confirma requisitos de GPU ni memoria adicional para el wrapper `POST /v1/systemone`.
- GPU recomendadas: el autor menciona `vLLM` como backend recomendado para latencia en GPU y también soporta `transformers`, pero no indica modelos concretos de tarjeta.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por tamaño de pesos en BF16, el modelo sería marginal en tarjetas de 8 GB y no se documentan versiones cuantizadas.
- Opciones de despliegue: `vLLM` o `transformers` mediante `scripts/serve_systemone.py` del repositorio PieDecision; imagen Docker GPU (`Dockerfile.systemone`); `llama.cpp`, Ollama y TGI no aparecen documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Como referencia estructural, el propio modelo se define frente a su base:

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia |
|---|---:|---|---|---|
| PieDecision-4B-v1.3 | 4.205.751.296 | No disponible | Log-probabilidades sobre opciones A..Z (una pasada) | Apache-2.0 |
| Qwen/Qwen3.5-4B (base) | No disponible en la ficha | No disponible | Generación autoregresiva de texto | Apache-2.0 (heredada) |

No hay datos de terceros alternativos (clasificadores fine-tuned de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 0 likes en el momento de la consulta; no está validado por terceros.
- Restricción de idioma: solo inglés y vietnamita; el uso en castellano no está documentado.
- No es un modelo generativo de texto libre: requiere exactamente el contrato `a1-v1` (letras A..Z, `enable_thinking=False`, `logprobs_mode="raw_logprobs"`). Fuera de ese contrato las probabilidades no están garantizadas como calibradas.
- No se documenta la longitud de contexto, por lo que no se puede garantizar el procesamiento de entradas largas.
- Riesgo de alucinación no evaluado en la model card; al ser un clasificador, el modo de fallo relevante sería la asignación incorrecta de probabilidad ante entradas fuera de distribución.
- No se describen sesgos medidos ni evaluaciones de equidad en la documentación disponible.
- Licencia Apache-2.0: permite uso comercial con atribución, pero cualquier red libre de código (salvo advertencia de patente por la que Qwen puede aportarse), no garantiza alineamiento seguro; el aviso de empresa no obliga a expresa aprobación.
- No confirman cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en GPU con poca VRAM.
- La dimensión MEA de JevBench (`jevbench-240`) es la más baja (64,61), lo que indica posible debilidad relativa en la dimensión de medida o calibración frente a las dimensiones BAT (100,00) o LOG (87,67).
- Los benchmarks publicados son de autor, incluyendo el arnés JevBench y TypeSafe EvalSafe, además de aislados del conjunto de entrenamiento; se recomienda replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/letoan9319/PieDecision-4B-v1.3
- Repositorio de código, scripts de entrenamiento y arnés de evaluación: https://github.com/letoan9319/PieDecision
