# letoan9319/PieDecision-2-2B

## Resumen

PieDecision 2 2B es un modelo de decisión de tipo «System One» bilingüe (inglés y vietnamita) publicado por letoan9319 y construido sobre el backbone Qwen/Qwen3.5-2B (2,0B parámetros). No es un modelo generativo habitual: elimina la cabeza `lm_head` y la sustituye por una cabeza de tipo pointer network que puntúa opciones definidas en tiempo de ejecución, lo que permite clasificación binaria (noul), selección multiclase (choice) y rúbricas ordinales (score) en una única pasada de prefill.

El problema que resuelve es estructural: las cabezas causales basadas en letras (A..Z) sufren sesgo de orden de opciones y de prior de letra, violan el axioma de independencia de alternativas irrelevantes (IIA) y están limitadas a K <= 26 opciones. PieDecision 2 2B elimina esos sesgos con marcadores de frontera aprendidos y un bloque bidireccional permutación-equivariante entre opciones, con masa de probabilidad válida garantizada estructuralmente (valid_mass = 1,0).

Su relevancia actual radica en aplicaciones de enrutamiento, moderación y evaluación automatizada donde se requieren probabilidades calibradas (Brier, JSD, EMD) y no texto libre. El modelo publica resultados en JevBench (coherencia global 79,17 en jevbench-240) y TypeSafe EvalSafe (81,29 % de acuerdo de consenso con N=3.287) con una ventana de contexto de 16.384 tokens y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5-2B: 18 capas Gated DeltaNet + 6 capas de Full-Attention con RoPE 1D causal, más cabeza pointer (CrossOptionBlock bidireccional de 1 capa, 4 cabezas, d=256) |
| Parametros totales | 2,0B (backbone) más cabeza pointer en FP32 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (max_prompt_tokens) |
| Tipos de cuantizacion | no disponible (pesos del backbone en BF16 nativo; cabeza en FP32) |
| Idiomas soportados | inglés (en) y vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (backbone BF16 en `backbone/` + `pointer_head.safetensors` FP32 + `pointer_config.json`) |

## Arquitectura y entrenamiento

El backbone es Qwen/Qwen3.5-2B en modalidad solo texto, con 18 capas Gated DeltaNet y 6 capas de atención completa y RoPE 1D estrictamente causal, lo que según el autor favorece la fidelidad en contextos largos fuera de distribución. La cabeza de lectura sustituye al head de lenguaje e inyecta tres marcadores estructurales aprendidos (`[OPT_START]`, `[OPT_END]`, `[DECIDE]`) a través de `inputs_embeds`, sin redimensionar el vocabulario, lo que hace a las fronteras de opción inmunes a inyección en el prompt. El bloque `CrossOptionBlock` intercala las opciones de forma permutación-equivariante antes del scoring residual bilineal, garantizando simetría entre alternativas y una masa de probabilidad válida igual a 1,0 de forma estructural.

El objetivo de entrenamiento (`p2-b2+`) combina 15.090 filas bilingües (conjunto `pure10k` más 18.090 distribuciones soft derivadas de un profesor Qwen/Qwen3.8-27B en BF16) con augmentaciones de permutación de opciones, fusión de particiones, renorm de subconjuntos y eventos marginales. La pérdida suma KL forward con T=2,0, entropía cruzada sobre el gold (alpha=0,5), Brier (0,25), JSD en espacio logarítmico (0,35) y EMD ordinal (0,15), con warmup de dos fases y learning rates diferenciales. El autor declara que los datos son 100 % disjuntos de los casos y dominios de JevBench y de los flujos de TypeSafe EvalSafe.

## Capacidades

- Puntuación de opciones binarias (noul) con probabilidades calibradas.
- Selección multiclase (choice) con K >= 2 sin límite práctico más allá del presupuesto de contexto.
- Evaluación ordinal con rúbrica (score) mediante modelado de distancia entre niveles.
- Permutación equivariante: el resultado es invariante al orden en que se presentan las opciones.
- Funcionamiento en una sola pasada de prefill, sin decodificación autoregresiva ni muestreo.
- Salida estructurada: probabilidades sobre identificadores canónicos de opción en lugar de texto libre.
- Modelo bilingüe inglés y vietnamita.
- Diseñado para ser servido como servicio de decisión (`POST /v1/systemone`) con el backend pointer de PieDecision.
- No soporta generación de texto libre, tool calling, agentes ni visión, al no disponer de `lm_head`.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo asigna un ticket a una cola (billing, shipping, account) devolviendo una distribución sobre las opciones. El ejemplo de la model card («Customer charged twice for invoice #4821» a billing) ilustra exactamente el flujo con `POST /v1/systemone` y `PointerScoringBackend`.
- Moderación binaria (noul): clasificar un texto como admisible o no admisible con una probabilidad calibrada y un Brier bajo, lo que permite fijar umbrales operativos sin recalibración constante.
- Evaluación de calidad de respuestas con rúbrica ordinal (score): sustituir a anotadores humanos en comprobaciones de prioridad 1-2-3, con la advertencia de que su rendimiento en score es bajo.
- Validación de agentes en pipelines de CI/CD: usar TypeSafe EvalSafe para comprobar que las trayectorias generadas cumplen las condiciones de una política antes de desplegar un prompt nuevo.
- Investigación sobre sesgo de orden: al ser permutación-equivariante y no usar prior de letra, sirve como línea base para medir violaciones de IIA en modelos de decisión lingüísticos.
- Clasificación de conjuntos de etiquetas definidos en tiempo de ejecución sin reentrenamiento: el despliegue no exige fijar la taxonomía a priori; basta con inyectar las opciones en el prompt.
- Asignación a particiones con contexto largo: con 16.384 tokens de ventana, el modelo puede puntuar opciones que dependen de documentos extensos adjuntos en el prompt.
- Evaluación A/B de prompts en investigación en IA: las métricas de calibración (Brier, JSD, EMD) y las opciones ilimitadas permiten comparar configuraciones de forma reproducible.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---:|
| Official JevBench (`jevbench-240`) | Coherencia global | 79,17 |
| `jevbench-240`, dimensiones | REP / BAT / MEA / LOG / CHO | 80,31 / 100,00 / 49,41 / 80,58 / 85,56 |
| Official JevBench (`jevbench-mini`) | Coherencia global | 79,41 |
| JevBench Gold (N=1.938) | Exactitud / Brier | 86,53 % / 0,1798 |
| JevBench Gold, desglose | Noul / Choice / Score | 94,88 % (Brier 0,0760) / 88,69 % (Brier 0,1614) / 41,18 % (Brier 0,7247) |
| TypeSafe EvalSafe, customer-service (N=3.287) | Acuerdo de consenso / Brier | 81,29 % / 0,1658 |
| TypeSafe EvalSafe, desglose | Noul / Choice / Score | 91,77 % (Brier 0,1036) / 75,44 % (Brier 0,2082) / 49,81 % (Brier 0,3429) |

Todos los resultados declarados son en configuración zero-shot con temperatura T=1,0 según el autor. No se han publicado resultados de benchmarks en la informacion disponible que comparen con modelos de categoría similar fuera de las suites propias.

## Requisitos de hardware

- VRAM de inferencia: el repositorio pesa 3,8 GB en BF16 más la cabeza pointer en FP32 (tamaño exacto de la cabeza no disponible). Con contexto de 16.384 tokens el coste de KV cache es adicional y depende del despliegue.
- GPU recomendadas: no disponible en la información publicada; el repositorio proporciona un Dockerfile con `--gpus all` sin especificar arquitectura mínima.
- GPU de consumo: por el tamaño (2,0B en BF16) cabe en tarjetas con 8-12 GB de VRAM si se carga el backbone en BF16 y se cuantiza a posteriori, aunque el autor no documenta recetas de cuantización.
- Opciones de despliegue: servidor propio `scripts/serve_systemone.py` con `--backend pointer`, API Python directa `PointerScoringBackend`, y contenedor Docker `Dockerfile.systemone`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponible.
- Verificación: `jevbench check` y `jevbench eval --suite jevbench-240` contra `http://127.0.0.1:8000/v1/systemone`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PieDecision 2 2B | 2,0B | 16.384 tokens | Pointer scoring con opciones runtime, eliminación de `lm_head` | Apache-2.0 | Hugging Face (letoan9319/PieDecision-2-2B) y GitHub |
| Qwen3.5-2B (backbone) | 2,0B | no disponible en esta ficha | Modelo causal de proposito general con generacion de texto libre | Apache-2.0 | Hugging Face (Qwen/Qwen3.5-2B) |
| Qwen3.8-27B (profesor) | 27B | no disponible en esta ficha | Modelo causal mayor usado como profesor para las distribuciones soft | no disponible | no disponible |

No hay datos de rendimiento de otros modelos de decisión comparables en la información disponible; la única línea base publicada es la de su propia familia (JevBench y TypeSafe EvalSafe).

## Limitaciones y advertencias

- El rendimiento en tareas de tipo `score` (rúbricas ordinales) es bajo: 41,18 % de exactitud y Brier 0,7247 en JevBench Gold, y 49,81 % con Brier 0,3429 en TypeSafe EvalSafe. No es fiable para métricas ordinales de precisión.
- La dimensión `MEA` de jevbench-240 obtiene 49,41, muy por debajo del resto; la coherencia global global (79,17) oculta una degradación marcada en ese eje.
- Cobertura multilingüe limitada a inglés y vietnamita; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: al vulnerar los criterios de opción con textos largos, el modelo puede puntuar contraintuitivamente; la ventana de 16.384 tokens es el techo estructural y no se documenta degradación fuera de él.
- Sesgos: el modelo se entrenó con distribuciones soft generadas por un profesor concreto (Qwen/Qwen3.8-27B), por lo que hereda los sesgos de ese modelo en las decisiones.
- Despliegue: es imprescindible usar `--backend pointer` y la arquitectura `PieDecisionPointerModel`; cargarlo con el pipeline estándar de `transformers` no reproduce el scoring, ya que no hay `lm_head`.
- Diseño de opciones: las opciones deben pasarse con los marcadores estructurales que genera `render_systemone_pointer_prompt`; un formato distinto invalida la calibración.
- Licencia Apache-2.0: permite uso comercial, pero el repo base de Qwen impone igualmente atribución y aviso de licencia.
- Repositorio con 0 descargas y 0 likes en la fecha de publicación; no hay histórico de uso en producción.
- No soporta tool calling, agentes ni generación; integrarlo en pipelines que lo requieran debe envolverse con un orquestador externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/letoan9319/PieDecision-2-2B
- Repositorio GitHub (rama v2): https://github.com/letoan9319/PieDecision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B (referenciado como `base_model` en la model card)
