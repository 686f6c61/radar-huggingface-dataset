# CrashOverrideX/Quillan-Ronin-Mini

## Resumen

Quillan-Ronin Mini es un checkpoint de investigación de 0,6B parámetros desarrollado por CrashOverrideX (JD), un creador individual que trabaja en abierto. Se presenta como el miembro pequeño de la familia Quillan-Ronin, una arquitectura cognitiva compacta construida bajo límites estrictos de tamaño, con la idea de que sea la arquitectura —y no el número de parámetros— la que haga el trabajo. Está construido sobre Qwen/Qwen2.5-0.5B-Instruct como modelo base y emplea pesos ternarios BitNet 1.58b, un consejo de 34 expertos con "dense-pull" (todos los expertos contribuyen en cada token) y recurrencia GRT con R=2.

El autor es explícito sobre el estado del modelo: el checkpoint v5.5 está "pipeline-done, not converged", es decir, el entrenamiento se detuvo mientras la pérdida seguía descendiendo y la generación actual es repetitiva. La perplejidad medida en held-out es 247,6 (CE 5,5117), muy lejos del objetivo declarado de PPL ≤ 7. Por tanto, no es un asistente de propósito general utilizable, sino una pieza para inspeccionar la arquitectura, reproducir mediciones y estudiar inferencia ternaria y diseño de consejos/MoE en modelos pequeños.

Su relevancia actual es metodológica: documenta de forma transparente números medidos y fechados, experimenta con adaptadores sin gradiente (WSP/EGGROLL-ES) intercalados con entrenamiento por gradiente, y apunta a inferencia en CPU y GPU Pascal mediante quillan.cpp. La licencia Apache-2.0 facilita su inspección y reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con consejo MoE dense-pull de 34 expertos, pesos ternarios BitNet 1.58b con straight-through estimation (STE) y recurrencia GRT R=2 |
| Parametros totales | 599.064.677 (0,6B) |
| Parametros activos | No aplica en sentido estricto: todos los expertos se activan en cada token (dense-pull, sin routing top-k) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos ternarios nativos BitNet 1.58b ({-1, 0, +1}); el repo incluye safetensors y GGUF |
| Idiomas soportados | Ingles (segun la model card); no se detallan otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

Datos adicionales de arquitectura: dimensión oculta 896, 24 capas, FFN 4864, vocabulario 200.005, 34 expertos de rango 4, factor de escalado MoE 0,05.

## Arquitectura y entrenamiento

La arquitectura combina varios componentes poco habituales en un modelo de este tamaño. El bloque principal es un consejo de 34 expertos con "dense-pull": cada experto contribuye en cada token, sin routing disperso top-k ni saltos de tokens. Los pesos son ternarios BitNet 1.58b con estimación straight-through, lo que reduce la huella de memoria y permite inferencia en CPU y en GPU Pascal a través de quillan.cpp. Además, el bloque central se ejecuta dos veces por token (recurrencia GRT con R=2), lo que según el autor aporta una mejora medida de -0,021 CE frente a una sola pasada. La gobernanza se sitúa a nivel de sistema, integrada en la arquitectura y no como filtros posteriores a la generación.

El entrenamiento se realizó con la arquitectura completa en cada paso, con sondas en held-out y anclas cada 20 pasos, y criterios de parada por meseta, regresión de anclas y bucles de generación. Un segmento de solo adaptadores LoRA midió plano (CE 5,5117 → 5,5136 en 60 pasos, 16 de diciembre de 2026) y se cerró con esa evidencia; en esa fecha estaba en marcha un segmento de entrenamiento de alcance backbone. También se emplea Weight-Space Programming (WSP / EGGROLL-ES), una evolución de adaptadores sin gradiente intercalada con el entrenamiento por gradiente, con rollback monotónico sobre datos held-out. El orden de desarrollo declarado es Mini, después Flagship y después Dragon.

## Capacidades

- Generación de texto en inglés, con pipeline `text-generation` y orientación conversacional según las etiquetas del repo.
- Capacidad de razonamiento, código y matemáticas: no verificada ni documentada; el checkpoint no está convergido.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor menciona un "harness" cognitivo Quillan, pero los benchmarks de frontera asociados pertenecen al harness con modelos de terceros, no a este checkpoint.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: pesos ternarios BitNet 1.58b, consejo dense-pull de 34 expertos, recurrencia GRT R=2 y gobernanza a nivel de sistema. No se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación sobre arquitecturas "scale-in": el modelo sirve para estudiar cómo se comporta un consejo MoE dense-pull de 34 expertos en un presupuesto de 0,6B parámetros, inspeccionando pesos y mediciones reproducibles del checkpoint.
- Estudio de inferencia ternaria: con pesos en {-1, 0, +1} y STE, es un banco de pruebas para medir velocidad y consumo en CPU y GPU Pascal mediante quillan.cpp.
- Reproducción de mediciones de entrenamiento: el autor publica CE, perplejidad y resultados de lm-eval con fechas, de modo que el checkpoint permite replicar esas cifras y validar la metodología de sondas cada 20 pasos.
- Experimentación con adaptadores sin gradiente: WSP/EGGROLL-ES con rollback monotónico sobre held-out es un caso concreto para probar evolución de adaptadores intercalada con gradiente en modelos pequeños.
- Docencia y divulgación técnica: un checkpoint de 0,6B con arquitectura no convencional y estado declarado honestamente es útil para explicar MoE denso, cuantización ternaria y criterios de parada de entrenamiento.
- Base para continuar entrenamiento: al ser Apache-2.0 y estar construido sobre Qwen2.5-0.5B-Instruct, puede usarse como punto de partida para experimentos de continuación de entrenamiento con backbone completo.
- No es adecuado como asistente general en su estado actual, según el propio autor, por la generación repetitiva y la falta de convergencia.

## Benchmarks y rendimiento

| Modelo | Tamano | Held-out CE | Perplejidad | lm-eval (limite 100/tarea) | Estado |
|---|---|---|---|---|---|
| Mini v5.5 | 0,6B | 5,5117 | 247,6 | 0,128 | No convergido |

Objetivo declarado por el autor: perplejidad ≤ 7 (CE ≤ 1,95) con este tamaño fijo; no alcanzado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) para este checkpoint en la información disponible. El autor advierte que cualquier cifra de benchmarks de escala frontera asociada al proyecto corresponde al harness cognitivo Quillan con un modelo de terceros, no a este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 599.064.677 parámetros, los pesos en BF16/FP16 rondarían 1,2 GB y en formatos ternarios/GGUF serían sustancialmente menores; el tamaño del repo es de 3,7 GB, lo que incluye múltiples artefactos.
- GPU recomendadas: no especificadas por el autor. El diseño apunta a inferencia en CPU y en GPU Pascal (por ejemplo, GTX 10xx) mediante quillan.cpp.
- Cabe en GPU de consumo: sí, por tamaño (0,6B) y por el uso de pesos ternarios; no se detallan modelos concretos.
- Opciones de despliegue: quillan.cpp (inferencia ternaria), GGUF (compatible con runtimes tipo llama.cpp), safetensors, y `endpoints_compatible` según las etiquetas del repo. No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles. El autor indica que las cifras históricas de tok/s en el repo están superadas y no corresponden a la arquitectura actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quillan-Ronin Mini v5.5 | 0,6B (599.064.677) | No disponible | CE 5,5117 / PPL 247,6; lm-eval 0,128; no convergido | Apache-2.0 | Hugging Face (CrashOverrideX/Quillan-Ronin-Mini) |
| Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen/Qwen2.5-0.5B-Instruct) |
| Quillan-Ronin Flagship v5.5 (misma familia) | 1,574B (1.574.105.845) | No disponible | CE 3,66983 / PPL 39,2453 | Apache-2.0 | Repo del mismo autor; objetivo canónico 3B |
| Quillan-Ronin Dragon (misma familia) | Mayor que Flagship; cifras nativas sin verificar | No disponible | No disponible | No disponible | Repo del mismo autor |

La comparación con otros modelos de 0,5-0,6B de la misma categoría (por ejemplo, alternativas de Qwen, SmolLM o Gemma de tamaño similar) no está disponible en la información proporcionada. Dentro de la propia familia, Flagship v5.5 muestra una perplejidad de 39,2453 frente a 247,6 de Mini, coherente con su mayor tamaño y con el estado no convergido de Mini.

## Limitaciones y advertencias

- No convergido: el entrenamiento se detuvo con la pérdida aún descendiendo; la generación es repetitiva y el modelo no sirve como asistente general en su forma actual.
- Perplejidad muy alta (247,6) frente al objetivo de ≤ 7; el lm-eval de 0,128 confirma un rendimiento muy bajo.
- Riesgo de alucinación y bucles de generación elevado por el estado de entrenamiento; el propio autor aplica criterios de "kill" por generación en bucle.
- Idiomas: solo inglés declarado; no hay información sobre otros idiomas.
- Longitud de contexto: no disponible, lo que impide planificar usos con ventanas largas.
- Licencia Apache-2.0: permite uso comercial y modificación, pero el estado del checkpoint desaconseja cualquier despliegue en producción sin evaluación previa.
- Las cifras históricas del repo (1,2B/0,5B/1B, PPL ~8, tok/s, routing Gumbel/top-k) están superadas y no describen la arquitectura actual.
- Los benchmarks de escala frontera asociados al proyecto pertenecen al harness Quillan con modelos de terceros, no a este checkpoint.
- El autor no reclama AGI; describe el sistema como "AGI-adjacent in behavior and autonomy only".
- El recuento de parámetros no está verificado de forma independiente y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/CrashOverrideX/Quillan-Ronin-Mini
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de código (quillan.cpp) y demás enlaces del proyecto: no disponibles en la información proporcionada.
