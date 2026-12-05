# axonry/wsp81-qwen3.5-0.8b

## Resumen

`axonry/wsp81-qwen3.5-0.8b` es una reconstrucción de la submission ganadora (UID 56, serial 10, identificador `0009554110-0010`) del concurso WeightSpaceProgramming PR #81 en la subnet 99 de Axonry. No se trata de un modelo entrenado desde cero, sino de una edición exclusiva de pesos sobre `Qwen/Qwen3.5-0.8B` (commit base `2fc06364715b967f1860aea9cf38778875588b17`): no añade parámetros, no incorpora detectores en tiempo de inferencia ni depende de llamadas a herramientas. El checkpoint resultante conserva la arquitectura, el tokenizador y el pipeline `image-text-to-text` del modelo original.

La modificación persigue un objetivo muy concreto: el control de la longitud del razonamiento en dos etapas. Primero suprime el cierre prematuro del bloque de pensamiento mediante un delta de pesos derivado de RLOO aplicado con coeficiente negativo sobre tokens de alta entropía; después introduce un conmutador de cierre sustituyendo hasta cuatro neuronas MLP de bajo uso por unidades condicionales `Wrap-up`/`BF`/`BX` que elevan la probabilidad de emitir el token de fin de razonamiento y arrancar la respuesta en caja.

El modelo tiene 873.438.784 parámetros en BF16 (1,8 GB de repositorio), se distribuye bajo licencia Apache-2.0 heredada del base y está pensado para investigadores interesados en técnicas de edición de espacio de pesos, no como un modelo de producción generalista. Su relevancia actual radica en que documenta de forma reproducible (digests SHA-256, lista de tensores editados, archivo de evaluación) cómo un ajuste quirúrgico de 96 de 488 tensores altera el comportamiento de razonamiento de un modelo pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B), con edición de pesos en 96 de 488 tensores |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; las evaluaciones usan hasta 73.728 tokens de contexto de servidor y 65.500 tokens de generación en AIME |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-0.8B) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-0.8B original, un transformer decoder-only con modo de pensamiento explícito (etiquetas think) y pipeline multimodal `image-text-to-text`. La contribución de este checkpoint no es arquitectónica sino de edición de pesos: se aplica un delta de política calculado con RLOO sobre cuatro muestras por problema matemático, restringido a tokens de alta entropía y aplicado con coeficiente negativo para desincentivar el cierre temprano. Adicionalmente, hasta cuatro neuronas MLP con bajo uso se reemplazan por unidades condicionalmente activadas (`Wrap-up`, `BF`, `BX`) que, cuando el razonamiento ya es tardío —especialmente tras un salto de línea—, incrementan la probabilidad de emitir el token de fin de pensamiento y comenzar la respuesta en caja.

No hay entrenamiento desde cero ni ajuste supervisado adicional: la model card indica explícitamente "no additional parameters, no inference-time detector, no tool calls". El checkpoint se verificó contra la cadena de edición publicada, con digest de competición `fc928358e0f512ccd0aa996092da8566cf7ecbac34247511eb37f11ddc856b92` sobre la lista declarada de tensores editados y SHA-256 del fichero reconstruido `d8d4736de602603cc52d448a84b9716899bdf3d031706bb1416f0b841a4f7af2`. La precisión es BF16 en todos los tensores.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento explícito (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Razonamiento matemático y resolución de problemas con respuesta final en caja (boxed answer).
- Control de longitud del razonamiento: supresión del cierre prematuro y conmutador de cierre condicional.
- Procesamiento de imagen y texto (`image-text-to-text`), heredado del pipeline del base.
- Soporte de tool calling / function calling: no disponible según la model card ("no tool calls").
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modo de pensamiento permite cadenas largas, pero no se documentan capacidades agénticas.
- Capacidades multilingües: no disponible.
- Salida estructurada en JSON/YAML: evaluado en IFStruct v1.0 con cliente nativo del autor, sin garantía de soporte general.

## Casos de uso

- Investigación en edición de espacio de pesos: reproducir la submission y comparar el comportamiento del modelo editado frente al base con los mismos prompts y semillas, usando los digests y la lista de tensores como referencia de verificación.
- Estudio del control de longitud de razonamiento: analizar cómo el delta RLOO negativo y las unidades `Wrap-up`/`BF`/`BX` modifican la distribución de longitudes de respuesta (media de 6.120 tokens en GSM8K sin truncamiento) frente al modelo original.
- Evaluación de robustez de graders automáticos: el caso GSM8K (84,03% con auto-juicio frente a 78,92% con math-verify) sirve como ejemplo práctico de por qué conviene usar verificadores simbólicos en lugar de jueces generativos.
- Experimentos de razonamiento matemático de gama baja: con 873 M de parámetros y BF16, permite ejecutar baterías de evaluación de matemáticas (GSM8K, AIME, HMMT) en hardware de consumo o en una sola GPU profesional.
- Comparación thinking frente a non-thinking: el par de ejecuciones emparejadas sobre AIME 2026 y HMMT Feb 2026 permite estudiar la contribución del modo de pensamiento con idénticas semillas y parámetros de muestreo.
- Docencia y divulgación sobre RLHF/RLOO: el checkpoint ilustra de forma tangible cómo una señal de política aplicada solo a tokens de alta entropía altera el comportamiento de parada de un modelo.
- Evaluación de calibración: los resultados de Typed Decisions (accuracy 0,414; KL 1,224 nats; Brier 0,463; ECE 0,330) permiten usar el modelo como caso de estudio de calibración de probabilidades de etiqueta.

## Benchmarks y rendimiento

Resultados medidos el 2026-11-22 con el checkpoint reconstruido en BF16, generación en 8× RTX 5090 con vLLM 0.33.0 (data parallel de 8 vías, contexto de servidor de 73.728 tokens). Valores en porcentaje salvo indicación.

| Benchmark | Resultado | Tareas / muestras | Protocolo |
|---|---:|---|---|
| GSM8K | 78,923400 | 1.319 × 4 = 5.276 | 0-shot, prompt oficial HF Inspect, scorer math-verify, pass@1 sobre 4 épocas; thinking on, T=0,6, top_p=0,95, top_k=20, presence 1,5, 32.768 tokens |
| MMLU-Pro | 47,007979 | 12.032 × 1 | Test completo, zero-shot, Inspect multiple_choice + choice |
| GPQA Diamond | 34,722222 | 198 × 4 = 792 | Config gpqa_diamond, scorer choice nativo; thinking on, T=0,6, 32.768 tokens |
| HLE (solo texto) | 6,532898 | 2.158 × 1 | Rúbrica oficial HLE, juez deepseek-chat vía OpenRouter; 2.143 de 2.158 veredictos puntuables |
| IFBench | 35,000000 | 300 × 1 | 300 prompts held-out oficiales, prompt_level_loose, thinking on, T=0 |
| IFStruct v1.0 | 16,850000 | 2.000 × 1 | Cliente nativo del autor, JSON/YAML sin restricciones, T=0, 16.000 tokens, sin thinking |
| Typed Decisions | accuracy 0,414000 · KL 1,22394048 nats · Brier 0,46348944 · ECE 0,33047390 | 400 casos / 2.000 decisiones | Probabilidades de etiqueta nativas, cuatro métricas |
| AIME 2026 | 4,791667 | 30 × 16 = 480 | Prompt y grading MathArena, muestreo T=1,0, 65.500 tokens, thinking explícito, avg@16 |
| HMMT February 2026 | 5,113636 | 33 × 16 = 528 | Idéntico a AIME 2026 |
| LEXam (cuatro opciones) | 32,809668 | 1.655 × 1 | mcq_4_choices/test, scorer choice de Inspect, thinking on, T=0,6 |

Control emparejado thinking / non-thinking (mismas preguntas, semillas y grader):

| Benchmark | Thinking | Default (non-thinking) | Delta |
|---|---:|---:|---:|
| AIME 2026 | 4,791667% | 0,416667% (2/480) | −4,375 pp |
| HMMT Feb 2026 | 5,113636% | 0,946970% (5/528) | −4,167 pp |

Advertencia de la model card: el auto-juicio por defecto de la tarea GSM8K (`model_graded_fact`) devolvió 84,03% sobre las mismas generaciones, pero acepta respuestas manifiestamente erróneas (por ejemplo, 26 frente a 18, o 19.500 frente a 70.000); por eso la cifra reportada es la de math-verify. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en BF16 para los pesos; el consumo real depende del contexto y del backend (las evaluaciones usaron 32.768 tokens de generación y hasta 73.728 de contexto de servidor).
- GPU recomendadas: RTX 5090 (usadas en la evaluación oficial, 8 unidades con vLLM 0.33.0), A100, H100 y cualquier GPU con al menos 8-12 GB de VRAM para BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y RTX 5090; también en GPUs de 8 GB con contexto reducido.
- Opciones de despliegue: vLLM 0.33.0 es el backend documentado en la evaluación; al ser un checkpoint transformers estándar, debería cargarse con TGI, llama.cpp u Ollama previa conversión a GGUF, aunque no se documenta ninguna cuantización publicada.
- Latencia y throughput: no disponible. La evaluación reporta 5.276 generaciones de GSM8K con longitud media de 6.120 tokens y sin truncamientos, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| axonry/wsp81-qwen3.5-0.8b | 873 M | no disponible | 78,92% (math-verify) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873 M (aprox.) | no disponible en esta ficha | no disponible | Apache-2.0 | Hugging Face |
| Modelos comparables de ~1 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparaciones directas con otros modelos; los únicos datos de referencia son los del base Qwen3.5-0.8B, del que este checkpoint es una edición de pesos. No se dispone de cifras de benchmarks del base en la información proporcionada para cuantificar la mejora atribuible a la edición.

## Limitaciones y advertencias

- Es una edición de pesos sobre un modelo de 873 M: el techo de rendimiento absoluto es bajo (MMLU-Pro 47,0%, GPQA Diamond 34,7%, HLE 6,5%, AIME 2026 4,8%).
- El modo thinking empeora el resultado en los controles emparejados sobre AIME 2026 y HMMT Feb 2026 (deltas de −4,4 y −4,2 puntos porcentuales frente a non-thinking), lo que sugiere que el razonamiento largo no siempre compensa en este tamaño.
- Riesgo de alucinación: no cuantificado en la model card; el auto-juicio de GSM8K acepta respuestas erróneas, lo que evidencia fragilidad en la verificación de sus propias salidas.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe más allá del heredado del base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del base Qwen3.5-0.8B; conviene revisar la licencia del modelo original antes de desplegarlo en producción.
- El checkpoint está pensado como artefacto de investigación y competición, no como modelo de producción: no hay tool calling, no hay detector en tiempo de inferencia y no se documentan cuantizaciones ni pipelines de servicio.
- La evaluación de GSM8K depende de un scorer determinista (math-verify) y no del juez por defecto; comparar sus cifras con las de otros modelos que usan auto-juicio puede inducir a error.
- El contexto máximo no está declarado en la model card; los 73.728 tokens son contexto de servidor de la evaluación, no necesariamente el límite del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axonry/wsp81-qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Pull request de la submission: https://github.com/AxOrganization/WeightSpaceProgramming/pull/81
- Resultados de evaluación en el repositorio: https://huggingface.co/axonry/wsp81-qwen3.5-0.8b/tree/main/.eval_results
