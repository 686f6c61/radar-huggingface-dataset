# matched-ports-anon/Llama-3.1-8B-l31code-TN-300k-ro

## Resumen
Checkpoint de referencia (`T_N`) liberado por el autor anónimo `matched-ports-anon` como parte del benchmark del artículo "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (en revisión). El objetivo es proporcionar la referencia nativa contra la que comparar métodos de portado de ajuste instruccional entre modelos emparentados: es decir, el modelo que realmente se entrenó con la receta completa (300 000 ejemplos) frente a aproximaciones que intentan transferir el vector de chat sin reentrenar.

Se construye sobre `tokyotech-llm/Llama-3.1-8B-code-ablation-exp2-LR2.5e-5-MINLR2.5E-6-WD0.1-iter0010000`, un derivado de la familia Llama 3.1-8B preentrenado de forma continua sobre código (objetivo `l31code`). El autor lo describe explícitamente como artefacto de evaluación, no como producto conversacional.

Su relevancia ahora es metodológica: permite reproducir las puntuaciones de referencia del benchmark y comparar de forma justa métodos de portado de ajuste contra un modelo entrenado de verdad. Tamaño de 8.030.261.248 parámetros, pesos en safetensors (bfloat16), repositorio de 16,1 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1-8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (secuencias de entrenamiento truncadas a 1024 tokens) |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos liberados en bfloat16; soporte de cuantización depende de vLLM/llama.cpp) |
| Idiomas soportados | No disponible (el autor indica que los datos de entrenamiento son mayoritariamente en inglés) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors por shards (bfloat16), más `config.json`, `generation_config.json`, tokenizer, `chat_template.jinja` y `SHA256SUMS` |

## Arquitectura y entrenamiento
Arquitectura transformer decoder-only de la familia Llama 3.1-8B (8.030.261.248 parámetros, densa). Parte del target `tokyotech-llm/Llama-3.1-8B-code-ablation-exp2-LR2.5e-5-MINLR2.5E-6-WD0.1-iter0010000` en el commit `f0af949bd9ece3170a417f94a700d2cee5b693d6`, con base de familia `NousResearch/Meta-Llama-3.1-8B` en el commit `1f47e50cdbe801ad8a5174156ec3a0655108fb9f`. Se aplica ajuste supervisado (SFT) de parámetros completos con TRL `SFTTrainer` (transformers 5.17.0): una época, 9 301 pasos de optimizador, batch efectivo 32 (4 por dispositivo × 8 pasos de acumulación), AdamW con betas 0.9/0.999, epsilon 1e-8, sin weight decay, clipping de gradiente a 1.0, learning rate pico 5e-6 con 10 pasos de calentamiento y decaimiento lineal hasta cero. Pesos en float32 con autocast en bfloat16 y gradient checkpointing; se usó una NVIDIA H200 por ejecución y semilla de entrenamiento 0, semilla de datos 0.

Los datos son la mezcla Tulu 3 SFT publicada con OLMo 2 (`allenai/tulu-3-sft-olmo-2-mixture-0225`, split de entrenamiento), mezclada con semilla 0; se toman las primeras 300 000 conversaciones que terminan en turno de asistente y no superan 6000 caracteres, quedando 297 625 tras descartar las que no conservaban tokens de respuesta dentro del límite. Se usa la plantilla de chat de `NousResearch/Meta-Llama-3.1-8B-Instruct` y la pérdida se calcula solo sobre tokens de respuesta, con truncado a 1024 tokens. Respecto a la receta principal (repositorios terminados en `-100k`), esta variante `300k-ro` usa tres veces más datos y máscara de pérdida solo en respuesta. No hay optimización de preferencias (DPO/RLHF) ni ajuste de seguridad.

## Capacidades
- Generación de texto autorregresiva en inglés principalmente, con plantilla de chat Llama 3.1 Instruct.
- Seguimiento de instrucciones con restricciones verificables, medido con IFEval (prompt-level strict) en el 67,1 %.
- Razonamiento conversacional multi-turno dentro de la ventana de contexto modelada durante el entrenamiento (truncado a 1024 tokens; contexto efectivo del modelo base no confirmado en la información disponible).
- Fine-tuning supervisado completo: apto como punto de partida para análisis de diferencias de pesos entre ejecuciones emparejadas.
- Capacidad deseada de servir como referencia nativa `T_N` para puntuar métodos de portado de chat vectors.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento en la información proporcionada.

## Casos de uso
- Reproducción de las puntuaciones del benchmark: cargar el modelo con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 con decodificación greedy y ejecutar los scorers del benchmark para obtener IFEval prompt-level strict y el resto de lecturas.
- Evaluación comparativa de métodos de portado: usar este checkpoint como referencia nativa `T_N` frente a métodos que transfieren el vector de chat al target sin reentrenar, calculando la fracción `(método - sin ajustar) / (este modelo - sin ajustar)`.
- Donante de referencia en experimentos de familia: el repositorio hermano `matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro` sirve como base entrenada con la misma receta (semilla 0) para aislar el efecto del ajuste frente al del preentrenamiento objetivo.
- Análisis de diferencias de pesos entre ejecuciones emparejadas: dado que el autor controla batches y orden, las diferencias de pesos entre este modelo y el donor son atribuibles a la adaptación al target de código, útil en estudios de representaciones internas y vectores de dirección de chat.
- Estudio de sensibilidad a la receta de entrenamiento: comparar con el modelo sin ajustar (25,3 % en IFEval) y con el primero 5 % del entrenamiento (469 pasos, 48,8 %) para analizar la curva de adquisición de capacidades instruccionales.
- Investigación de robustez y calibración de protocolos: emplear los avisos sobre variación entre trabajos (1,7-2,2 puntos en GPU homogénea, hasta 3,0 entre tipos) para diseñar protocolos de puntuación comparables dentro de un mismo trabajo.

## Benchmarks y rendimiento

| Benchmark | Sin ajustar | Primero 5 % (469 pasos) | Este modelo (T_N) |
|---|---|---|---|
| IFEval, prompt-level strict (541 prompts, greedy, respuesta cortada en el primer token end-of-turn, semilla 0) | 25,3 % | 48,8 % | 67,1 % |

No se han publicado otros resultados de benchmarks en la información disponible. El autor advierte que la receta incluye Persona-IF, escrita para los tipos de restricción que evalúa IFEval, por lo que mejora esperable en esa métrica; también que no se conoce el solapamiento entre datos de preentrenamiento del target e IFEval.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente, pero con 8,03 mil millones de parámetros en bfloat16 los pesos ocupan aproximadamente 16 GB, por lo que se necesita una GPU con holgura sobre ese tamaño, además de memoria para KV cache según contexto.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA H200 (bfloat16 autocast, pesos float32, gradient checkpointing). Para inferencia en bfloat16 se requiere una GPU con más de 16 GB de VRAM; en cuantización de 8 bits cabe en GPUs de alrededor de 9-10 GB y en 4 bits en torno a 5-6 GB, aunque no se publican configuraciones validadas.
- Cabe en GPU de consumo con cuantización (RTX 4090 de 24 GB en bfloat16 con holgura; GPUs de 8-12 GB solo con cuantización); el autor no publica cifras validadas.
- Opciones de despliegue: el autor indica explícitamente transformers 5.x (la configuración usa `rope_parameters` y `dtype`) o vLLM; la evaluación se realizó con vLLM 0.31.0 y lm-evaluation-harness 0.4.13 en bfloat16 y decodificación greedy. No se documenta soporte verificado en llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor señala variación de puntuaciones de 1,7-2,2 puntos al rescoring en otro trabajo sobre el mismo tipo de GPU y hasta 3,0 entre tipos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento IFEval (prompt-level strict) | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (`Llama-3.1-8B-l31code-TN-300k-ro`) | 8,03 B | No disponible | 67,1 % | Llama 3.1 Community | Referencia nativa T_N para benchmark de portado |
| Target sin ajustar (`tokyotech-llm/Llama-3.1-8B-code-ablation-exp2-...`) | 8,03 B | No disponible | 25,3 % (sin ajustar) | Depende del target (no disponible) | Punto de partida |
| Primer 5 % de la receta (469 pasos) | 8,03 B | No disponible | 48,8 % | Llama 3.1 Community (presumible) | Estado intermedio de la misma receta |
| `matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro` | 8,03 B | No disponible | No disponible | Llama 3.1 Community (presumible) | Base entrenada con la misma receta (semilla 0), donante de familia |

No se dispone de comparativas frente a Llama-3.1-8B-Instruct original u otros modelos de 8 B en la información proporcionada.

## Limitaciones y advertencias
- Uso previsto restringido: artefacto solo para benchmark, análisis de pesos y reproducción; fuera de alcance como asistente, en productos y en usos médicos, legales o financieros.
- Solo SFT: no hubo optimización de preferencias, ajuste de seguridad ni evaluación de seguridad; puede producir texto falso, dañino u ofensivo.
- Sesgos: no se documentan sesgos específicos; el autor solo advierte de la posibilidad de salidas dañinas.
- Riesgo de alucinación: no se cuantifica; al ser un modelo sin alineamiento de seguridad, el riesgo es relevante en cualquier flujo de usuario final.
- Variabilidad: una sola receta y una sola semilla; cambiar semilla puede mover IFEval hasta 3,2 puntos; rescoring en otro trabajo altera hasta 3,0 puntos entre tipos de GPU; las comparativas solo son válidas dentro de un mismo trabajo de evaluación.
- Contaminación: la receta contiene Persona-IF (escrita para los tipos de restricción de IFEval), lo que infla esa métrica; se desconoce el solapamiento entre datos de preentrenamiento del target e IFEval.
- Idioma y dominio: los datos de entrenamiento son mayoritariamente en inglés; la calidad en el idioma o campo del target no se midió más allá de las tareas reportadas.
- Plantilla de chat: el benchmark puntúa todos los modelos de la familia con la plantilla de `NousResearch/Meta-Llama-3.1-8B-Instruct` en un commit fijado; el `chat_template.jinja` incluido es el guardado con el tokenizador en el momento del entrenamiento.
- Precisión: es una copia en bfloat16 (round to nearest even) de los pesos de entrenamiento en float32; los pesos float32 no se liberan y las diferencias son de redondeo.
- Licencia: Llama 3.1 Community License, con los términos de uso aceptable del modelo base; revisar permisos para uso comercial derivado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-l31code-TN-300k-ro
- Modelo base: https://huggingface.co/tokyotech-llm/Llama-3.1-8B-code-ablation-exp2-LR2.5e-5-MINLR2.5E-6-WD0.1-iter0010000
- Base de familia: https://huggingface.co/NousResearch/Meta-Llama-3.1-8B
- Donante de familia: https://huggingface.co/matched-ports-anon/Llama-3.1-8B-donor-B-300k-ro
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Artículo asociado: "Did the Tuning Arrive? Matched Native References for Chat Vectors on 36 Continually Pretrained Models" (anónimo, en revisión; sin enlace público disponible)
- Nota: no se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
