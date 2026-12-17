# dfurman/Qwen4-35B-A3B-FP8-ORPO-10K

## Resumen

Qwen4-35B-A3B-FP8-ORPO-10K es un adaptador LoRA de rango 16 publicado por el usuario dfurman sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un transformer de arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales y 3.000 millones activos, cuantizado en FP8. El adaptador se ha entrenado con ORPO (Odds Ratio Preference Optimization) sobre 10.000 pares de preferencia para mejorar el comportamiento conversacional, el seguimiento de instrucciones y las conversaciones multi-turno.

El entrenamiento se realizo en una unica instancia RunPod B300 con un coste estimado de 17,06 USD. El repositorio contiene unicamente los pesos del adaptador PEFT (no los del modelo base), por lo que su despliegue requiere cargar primero Qwen/Qwen4-35B-A3B-FP8 y aplicar el adaptador encima.

Su relevancia practica radica en que demuestra un flujo de alineacion de bajo coste sobre un MoE grande: con un presupuesto minimo y un solo acelerador se obtiene un ajuste de preferencias que mejora la calidad de respuesta en tareas de razonamiento aritmetico, formato estructurado y generacion de recetas, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); adaptador LoRA de rango 16 |
| Parametros totales | 35.000 millones (modelo base); adaptador LoRA de rango 16 (tamano exacto no disponible) |
| Parametros activos | 3.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (modelo base); el adaptador se distribuye en safetensors PEFT |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 |
| Datasets de entrenamiento | mlabonne/orpo-dpo-mix-40k, Anthropic/hh-rlhf |
| Pipeline | text-generation |
| Tamano del repo | 0,0 GB (solo adaptador) |
| Descargas / likes | 79 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre el se aplica un adaptador LoRA de rango 16 entrenado con ORPO, un metodo de alineacion que combina el ajuste supervisado y la optimizacion de preferencias en una sola fase sin necesidad de un modelo de recompensa separado.

El entrenamiento utilizo 10.000 pares de preferencia procedentes de los datasets mlabonne/orpo-dpo-mix-40k y Anthropic/hh-rlhf, ejecutado en una instancia RunPod B300 con un coste estimado de 17,06 USD (RunPod aporto creditos de computo). La model card documenta tres respuestas de ejemplo generadas con esfuerzo de razonamiento alto y cinco semillas (42 en H100 SXM, 43-46 en B300): comparacion de decimales (9.11 frente a 9.9, resuelto correctamente en las cinco ejecuciones), conteo de panes con formato de tabla (74 panes, con una etiqueta erronea en la semilla 46) y una receta de margarita picante con cantidades, pasos numerados y consejo de ajuste de picante. Estos ejemplos muestran que el modelo emplea etiquetas think para el razonamiento interno antes de la respuesta final.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en chat multi-turno.
- Razonamiento paso a paso con etiquetas think, activable con esfuerzo de razonamiento alto.
- Aritmetica basica y problemas de varios pasos (comparacion de decimales, problemas tipo GSM8K).
- Formato estructurado: generacion de tablas Markdown y respuestas con pasos numerados.
- Generacion creativa y de recetas con cantidades medidas.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes: no documentado; el entrenamiento ORPO con hh-rlhf apunta a asistencia conversacional, no a agentes.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente conversacional multi-turno: el adaptador se ha afinado especificamente con ORPO sobre pares de preferencia de chat e instrucciones, lo que lo hace adecuado para dialogos donde se prioriza utilidad y seguimiento de formato sobre conocimiento factual.
- Resolucion de problemas aritmeticos de varios pasos: los ejemplos de la model card (conteo de panes, comparacion de decimales) muestran que el modelo descompone el problema en subpasos y produce tablas de procedimiento, util en tutoria educativa o generacion de soluciones explicadas.
- Generacion de contenido con formato estructurado: la capacidad demostrada de completar tablas Markdown y listas numeradas lo hace apto para tareas de extraccion y presentacion de informacion en pipelines donde la salida debe ser parseable.
- Generacion creativa con restricciones: recetas, instrucciones y contenido con requisitos explicitos (cantidades, pasos, consejos) se cumplen de forma consistente en los ejemplos publicados.
- Prototipado rapido de alineacion: al ser un adaptador LoRA de bajo coste (17 USD de entrenamiento), sirve como referencia para equipos que quieran reproducir un flujo ORPO sobre un MoE grande sin infraestructura propia.
- Evaluacion comparativa de tecnicas de alineacion: el repositorio documenta semillas, hardware y prompts de ejemplo, lo que facilita reproducir y comparar el efecto de ORPO frente a otros metodos sobre el mismo modelo base.
- Despliegue en produccion con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se respete la del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tres respuestas de ejemplo cualitativas (comparacion de decimales, conteo de panes y receta de margarita) evaluadas manualmente en cinco semillas; no hay puntuaciones de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- El adaptador LoRA es de rango 16 y ocupa un espacio minimo en disco (el repo figura con 0,0 GB); el requisito real lo marca el modelo base Qwen4-35B-A3B-FP8.
- Con 35.000 millones de parametros totales en FP8, la inferencia requiere del orden de 35 GB solo para los pesos, mas memoria para KV cache y activaciones; no se dispone de cifras exactas de VRAM en la informacion proporcionada.
- GPU recomendadas: el autor menciona H100 SXM y B300 para ejecutar el modelo base; no hay datos sobre GPUs de consumo.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en FP8; requeriria cuantizacion adicional a 4 bits o inferior, no documentada para este modelo.
- Opciones de despliegue: el repo usa la libreria peft, por lo que se carga con transformers + peft; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| dfurman/Qwen4-35B-A3B-FP8-ORPO-10K | 35B totales / 3B activos (MoE) + LoRA r16 | no disponible | Apache 2.0 | Hugging Face (79 descargas) |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Adaptadores ORPO sobre modelos similares | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con el modelo base Qwen/Qwen4-35B-A3B-FP8: mismo tamano y licencia, pero sin el ajuste ORPO sobre 10.000 pares de preferencia que aporta el adaptador. No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: el ajuste ORPO sobre hh-rlhf y orpo-dpo-mix-40k mejora el estilo conversacional pero no garantiza veracidad factual; los ejemplos de la model card son tareas aritmeticas simples.
- Errores en tareas estructuradas: en el ejemplo del pan, la semilla 46 etiqueto mal la ultima fila de la tabla, lo que indica que el formato no es perfecto en todas las ejecuciones.
- No es un modelo autonomo: el repositorio contiene solo el adaptador PEFT; sin el modelo base Qwen4-35B-A3B-FP8 no se puede ejecutar.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue en la model card.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que impide planificar conversaciones largas con seguridad.
- Tool calling y agentes no documentados: no hay evidencia de soporte para function calling ni razonamiento multi-paso con herramientas.
- Requisitos de hardware elevados: el modelo base en FP8 necesita GPUs de datacenter (H100, B300); no es desplegable en hardware de consumo sin cuantizacion adicional no documentada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B-FP8 y de los datasets de entrenamiento (Anthropic/hh-rlhf tiene sus propios terminos de uso).
- Repositorio con muy poca adopcion (79 descargas, 0 likes) y creado en diciembre de 2026: no hay validacion comunitaria ni mantenimiento demostrado.
- El coste de entrenamiento indicado (17,06 USD) fue posible gracias a creditos de RunPod; reproducirlo puede tener un coste distinto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dfurman/Qwen4-35B-A3B-FP8-ORPO-10K
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset mlabonne/orpo-dpo-mix-40k: https://huggingface.co/datasets/mlabonne/orpo-dpo-mix-40k
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
