# letoan9319/PieDecision-0.8B-v1.3

## Resumen
PieDecision-0.8B-v1.3 es un modelo de clasificación binaria y multiclase derivado de Qwen/Qwen3.5-0.8B, desarrollado por el usuario letoan9319. Con 752.393.024 parámetros, funciona como un "System One decision model" bilingüe (inglés y vietnamita) que evalúa decisiones definidas en tiempo de ejecución en un único paso forward, leyendo las log-probabilidades brutas de los tokens correspondientes a las letras canónicas A..Z. Soporta tres tipos de decisión de salida: `noul` (verdad binaria), `choice` (opciones multiclase) y `score` (rúbrica ordinal).

El modelo resuelve problemas de clasificación con probabilidades calibradas y consistencia entre variantes metamórficas de una misma pregunta, mediante un proceso de ajuste fino sobre pares acoplados. Su relevancia radica en que ofrece evaluación determinista y de baja latencia (un solo token de generación) para pipelines de decisión, y en que se publica bajo licencia Apache-2.0 con pesos en safetensors BF16 sin cabezales personalizados. Está pensado para servir mediante la API `POST /v1/systemone` del repositorio PieDecision y evaluarse con los conjuntos JevBench y TypeSafe EvalSafe.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3_5ForCausalLM (base Qwen/Qwen3.5-0.8B) |
| Parámetros totales | 752.393.024 (según metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Inglés, vietnamita |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionados) |

## Arquitectura y entrenamiento
El modelo mantiene la arquitectura estándar `Qwen3_5ForCausalLM` con la innovación destacable en el repositorio base (Gated DeltaNet, según los módulos LoRA indicados). No añade cabezales de clasificación personalizados: la decisión se obtiene leyendo las log-probabilidades brutas de los tokens de opción A..Z en un único forward pass con `enable_thinking=False`. La receta de entrenamiento (`b2+`) utilizó 15.444 filas bilingües: 10.000 ejemplos base etiquetados por el profesor nativo BF16 `Qwen/Qwen3.8-27B` más 5.444 pares metamórficos acoplados en cuatro transformaciones (`option_permutation`, `partition_merge`, `subset_renorm` y `marginal_event`).

El ajuste fino empleó LoRA con 10,8 millones de parámetros entrenables (r=16, alpha=32) aplicado sobre Attention, Gated DeltaNet y MLP, posteriormente fusionado en BF16. La función de pérdida combinó Forward KL con temperatura 2.0, entropía cruzada sobre las etiquetas gold, JSD en espacio logarítmico sobre pares acoplados, Earth Mover's Distance para la componente ordinal y una regularización `valid_mass`. El autor declara que los datos de entrenamiento están 100% disjuntos de los casos y dominios de JevBench y de los flujos TypeSafe EvalSafe, evitando contaminación de los benchmarks cero-shot.

## Capacidades
- Clasificación binaria de verdad mediante opciones A/B (tarea `noul`).
- Clasificación multiclase sobre un conjunto arbitrario de opciones en tiempo de ejecución (tarea `choice`).
- Puntuación ordinal sobre rúbricas (tarea `score`) con distribuciones calibradas sobre letras A..Z.
- Inferencia en un solo paso forward con un único token de salida (`max_tokens=1`), sin thinking mode (`enable_thinking=False`).
- Consistencia entre permutaciones de opciones y particiones equivalentes gracias a los pares metamórficos de entrenamiento.
- Soporte bilingüe inglés y vietnamita.
- Integración con el contrato de prompt `a1-v1` y el backend de log-probabilidades brutas `logprobs_mode="raw_logprobs"`.
- No se documenta soporte de tool calling, visión ni audio.

## Casos de uso
- Moderación y clasificación de contenido: usar el modelo para asignar una probabilidad calibrada de que un texto someta contenido dañino, aprovechando la tarea binaria `noul` y las probabilidades brutas de A/B para fijar umbrales operativos.
- Enrutamiento de peticiones en un gateway LLM: clasificar una instrucción entrante entre categorías predefinidas (tarea `choice`) en un solo token para elegir el modelo downstream adecuado con latencia mínima.
- Evaluación de respuestas en pipelines de red teaming: puntuar con rúbrica ordinal (tarea `score`) la calidad de un conjunto de respuestas candidatas, empleando Earth Mover's Distance como señal de orden entre niveles.
- Sistemas de encuesta y valoración automática: sustituir escalas Likert con un modelo que devuelve distribuciones sobre las opciones y conserva el orden cardinal de las mismas gracias al componente ordinal del entrenamiento.
- Guardarraíles en atención al cliente: el flujo TypeSafe EvalSafe `customer-service` (N=3.287) reporta 75,57% de acuerdo con el consenso y Brier 0,2362, lo que lo hace apto para triaje de reclamaciones o consultas sensibles antes de escalar a un humano.
- Validación de decisiones en agentes: comprobar si dos formulaciones equivalentes de una instrucción (por ejemplo, con opciones reordenadas) producen la misma decisión, lo que permite detectar inestabilidad antes de ejecutar la acción.
- Investigación en calibración: como punto de partida bilingüe (en/vi) para estudiar sesgos de probabilidades en decisiones bajo perturbaciones controladas (`option_permutation`, `partition_merge`, `subset_renorm`, `marginal_event`).

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (T=1.0):

| Benchmark | Métrica | Resultado |
|---|---|---:|
| JevBench (`jevbench-240`) | Coherencia global | 72,55 |
| JevBench (`jevbench-240`) | `REP` / `BAT` / `MEA` / `LOG` / `CHO` | 76,00 / 100,00 / 44,73 / 72,46 / 69,58 |
| JevBench (`jevbench-mini`) | Coherencia global | 73,53 |
| TypeSafe EvalSafe (`customer-service`, N=3.287) | Acuerdo con consenso | 75,57% |
| TypeSafe EvalSafe (`customer-service`, N=3.287) | Brier | 0,2362 |

No se proporcionan comparativas frente a modelos alternativos en la información disponible.

## Requisitos de hardware
- Tamaño del repo: 1,5 GB (pesos BF16 más ficheros auxiliares), lo que da una estimación de partida para planificar VRAM.
- VRAM estimada para inferencia en BF16: no disponible de forma explícita; con 752 millones de parámetros y KV cache en BF16, el orden de magnitud esperado es de 2 a 3 GB, pero el autor no publica cifras.
- GPU recomendadas: no disponibles; el autor menciona soporte de backend vLLM y de Docker con `--gpus all`, sin especificar modelos concretos.
- Cabida en GPU de consumo: no disponible; el tamaño angular de los pesos permite esperar ejecución en GPU de consumo con VRAM moderada (por ejemplo, por debajo de 8 GB en BF16 para los pesos), pero no se ha publicado validación.
- Opciones de despliegue: servicio `scripts/serve_systemone.py` con backend `vllm` o `transformers`, y `Dockerfile.systemone` con `MODEL_ID` y `MODEL_NAME` como variables de entorno.
- Latencia y throughput: no disponibles; el diseño reduce la generación a un único token (`max_tokens=1`), pero no se publican cifras medidas.

## Comparativa con modelos similares
No se dispone de resultados comparados en la información proporcionada. Como referencia estructural, el modelo hereda la arquitectura y parámetros de Qwen/Qwen3.5-0.8B, que es su modelo base y la única alternativa del mismo tamaño mencionada explícitamente.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PieDecision-0.8B-v1.3 | 752.393.024 | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | no disponible (la licencia derivada es Apache-2.0) | Hugging Face |

## Limitaciones y advertencias
- El modelo es un ajuste fino de clasificación decisional, no un chat generalista; no está pensado para generar texto libre ni para razonamiento multi-paso generativo.
- El contrato de prompt está fijado (`a1-v1`, `enable_thinking=False`, opciones A..Z, `logprobs_mode="raw_logprobs"`); consultar las probabilidades con otro formato de prompt invalida la calibración.
- El modelo espera servirse a través del wrapper `POST /v1/systemone` del repositorio PieDecision; la integración directa con clientes que no respeten ese contrato puede dar decisiones erróneas.
- Solo cubre inglés y vietnamita; el comportamiento en castellano u otros idiomas no está documentado.
- Modelo publicado recientemente (0 descargas y 0 likes en el Hub, el mismo día de su creación), sin validación independiente de terceros.
- El propio autor reclama cero contaminación frente a JevBench y TypeSafe, pero no se dispone de auditorías externas que lo verifiquen.
- No se documentan sesgos específicos ni tasas de alucinación; al ser una clasificación probabilística, los resultados dependen del umbral elegido y de la calibración en la distribución de producción.
- La licencia Apache-2.0 permite uso comercial y modificación, pero exige atribución y conservación del aviso de licencia según los términos de la propia licencia.

## Enlaces
- Hugging Face: https://huggingface.co/letoan9319/PieDecision-0.8B-v1.3
- Repositorio PieDecision: https://github.com/letoan9319/PieDecision
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Profesor etiquetado citado en la model card: Qwen/Qwen3.8-27B (referenciado por el autor, sin enlace explícito en la información disponible)
