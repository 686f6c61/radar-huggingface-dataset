# lougic/Xiaozhuang-35B-DPO-Checkpoints

## Resumen

Xiaozhuang-35B-DPO-Checkpoints es un repositorio de checkpoints intermedios de adaptadores LoRA entrenados mediante DPO (Direct Preference Optimization) sobre el modelo base Qwen/Qwen3.5-35B-A3B-Base. Lo publica el usuario lougic como parte de un estudio no oficial de dialogo de personaje (character-dialogue) centrado en Zhuang Fangyi, personaje de Arknights: Endfield. El repositorio no contiene un modelo completo, sino cuatro instantaneas de un adaptador LoRA acumulativo correspondientes a las rondas de preferencia 170, 184 y 187 (esta ultima con dos directorios: paso 55 y paso final).

Cada adaptador consta de 130 pares de matrices F32 en rango 64 y alpha 128, lo que suma 57.016.320 parametros entrenables. Las rondas encadenan datos de preferencia sobre el mismo backbone: 5.000 pares en la ronda 170, 5.074 en la 184 y 1.732 en la 187, con un total documentado de 740 actualizaciones en training.csv. La relevancia practica reside en que permite reproducir y auditar la evolucion del ajuste por preferencias sobre un MoE de 35B con 3B activos, aunque el propio autor advierte de que no se ejecuto ningun benchmark generativo nuevo sobre estos checkpoints.

El idioma declarado es exclusivamente chino (zh) y el uso previsto es investigacion y generacion de texto en un formato de prompt de dos campos con plantilla original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Qwen3.5-35B-A3B (clase Qwen3_5MoeForCausalLM, MoE) |
| Parametros totales | 57.016.320 parametros en el adaptador (130 pares de matrices F32, rango 64, alpha 128); los del modelo base no se detallan en la informacion disponible |
| Parametros activos | No disponible (el nombre del base sugiere un esquema A3B de aproximadamente 3B activos, pero no se confirma en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se distribuyen en F32 |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible para el adaptador; el modelo base es Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El repositorio publica factores LoRA (PEFT) de rango 64 con alpha 128, aplicados sobre el backbone MoE Qwen3.5-35B-A3B-Base en su revision fijada 0f0813072d2358973511097385626f21fcb6d422. Cada adaptador tiene 130 pares de matrices en F32, 57.016.320 parametros en total, y las cuatro carpetas representan fases acumulativas de una cadena de DPO: la ronda 170 parte de un SFT R64 (5.000 pares, 313 pasos); la 184 continua desde 170 (5.074 pares, 318 pasos); la 187 se entrena sobre 184 con 1.732 pares repartidos en 109 pasos, con una copia intermedia en el paso 55. Los alias del ultimo paso de 184 y 187 eran identicos byte a byte y se deduplicaron.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o SFT fuera de la mencionada. El archivo training.csv contiene 740 filas con perdida de preferencia, margen y tasa de acierto por lote, pero el propio autor advierte que hay solapamiento de datos entre rondas y que esas cifras no permiten establecer un ranking de calidad. Se indica que se debe usar el backbone de texto junto con la plantilla original de dos campos, mostrando solo la linea hablada al receptor.

## Capacidades

- Generacion de texto en chino orientada a dialogo de personaje (rasgo declarado en las etiquetas del repositorio: character-dialogue).
- Ajuste por preferencias (DPO) en varias rondas sucesivas sobre un mismo adaptador acumulativo.
- Ejecucion sobre el modelo base Qwen3.5-35B-A3B, heredando capacidad conversacional y de razonamiento de ese backbone en la medida en que se conserve tras el cambio de distribucion inducido por el DPO.
- Uso de una plantilla de prompt de dos campos con la plantilla original del base; solo se muestra la linea hablada.
- Capacidades de vision, audio o tool calling: no disponibles en la documentacion publicada.
- Capacidades multilingues distintas del chino: no disponibles.

## Casos de uso

- Estudio comparado de DPO en rondas encadenadas: cargar las carpetas dpo170, dpo184, dpo187-step55 y dpo187 por separado y medir como evoluciona la adherencia al personaje sobre un mismo conjunto de evaluacion, aprovechando que cada adaptador es acumulativo y no requiere reentrenar.
- Reproduccion de la curva de entrenamiento: usar training.csv (740 actualizaciones con perdida, margen y win rate intra-lote) para analizar la dinamica del aprendizaje por preferencias sobre un MoE de 35B con 3B activos.
- Prototipado de personajes conversacionales en chino: desplegar el adaptador dpo187 con el backbone Qwen3.5-35B-A3B-Base para dialogos de personaje con la plantilla de dos campos, mostrando unicamente la linea hablada al usuario.
- Auditoria de linaje de pesos: verificar con check.py y WEIGHTS.sha256 la integridad de cada checkpoint antes de usarlo en un experimento o en una comparacion A/B.
- Integracion en pipelines de investigacion con PEFT: los factores se cargan con PeftModel.from_pretrained sobre el base en revision fija, lo que permite servir distintas rondas desde un mismo despliegue del backbone.
- Evaluacion de degradacion por overfitting: comparar dpo187-step55 con dpo187 (misma ronda, 55 frente a 109 pasos) para detectar si el entrenamiento prolongado perjudica la calidad del dialogo, algo que el autor no verifico generando respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto ningun benchmark generativo nuevo sobre estos checkpoints y que las metricas de training.csv (perdida de preferencia, margen, tasa de acierto intra-lote) no constituyen una comparativa de calidad.

## Requisitos de hardware

- El adaptador ocupa 0.9 GB en el repositorio; cada conjunto de factores suma 57.016.320 parametros en F32, aproximadamente 228 MB en precision completa si se declara en float32.
- La VRAM de inferencia la determina practicamente en su totalidad el modelo base Qwen3.5-35B-A3B en modo MoE, no el adaptador; no se detalla en la informacion disponible el presupuesto concreto de memoria del backbone.
- GPUs recomendadas: no disponibles en la documentacion. Para un MoE de ese tamano conlleva, como orientacion general, GPU de centro de datos con mayor VRAM; no se confirma en la ficha.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: se documenta la via transformers + PEFT (Qwen3_5MoeForCausalLM.from_pretrained con device_map="auto" y PeftModel.from_pretrained). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lougic/Xiaozhuang-35B-DPO-Checkpoints | LoRA DPO sobre Qwen3.5-35B-A3B | 57.016.320 en adaptador | No disponible | Sin benchmark publico | No disponible (base Apache-2.0) | Publico en HF |
| lougic/Xiaozhuang-35B-DPO224-LoRA | LoRA DPO (version recomendada por el autor) | No disponible | No disponible | No disponible | No disponible | Publico en HF |
| Qwen/Qwen3.5-35B-A3B-Base | Backbone MoE | No disponible en la ficha | No disponible | No disponible | Apache-2.0 | Publico en HF (revision fijada 0f081307...) |

La unica alternativa directamente comparable es la version recomendada del mismo autor (DPO224) y el propio backbone, ya que no se documenta el rendimiento de ninguno de ellos en esta informacion.

## Limitaciones y advertencias

- No se ha ejecutado ningun benchmark generativo sobre estos checkpoints; el autor lo advierte explicitamente.
- Los datos de preferencia se solapan entre rondas 170, 184 y 187, por lo que las metricas de training.csv no permiten ordenar la calidad de los checkpoints.
- El adaptador esta entrenado exclusivamente en chino y su comportamiento en otros idiomas no se documenta.
- Los adaptadores son acumulativos: hay que cargar exactamente uno; cargar dos simultaneamente no esta previsto por el autor.
- La licencia del adaptador no esta disponible; aunque el modelo base es Apache-2.0, la documentacion indica que "los terminos originales del adaptador permanecen sin cambios", sin concretarlos.
- Estudio no oficial: Zhuang Fangyi proviene de Arknights: Endfield y los derechos del personaje y de los materiales originales pertenecen a Hypergryph y a otros titulares; el repositorio no transmite derechos sobre ellos.
- El repositorio no incluye textos de entrenamiento, conversaciones privadas ni los pesos del modelo base.
- El idioma del prompt debe seguir la plantilla original de dos campos y solo se debe mostrar al lector la linea hablada; ignorar esa convencion puede degradar el comportamiento del adaptador.
- Al ser un ajuste DPO orientado a un personaje concreto, cabe esperar sesgo hacia ese registro de voz y riesgo de alucinacion en consultas factuales, dado que no se documenta ninguna evaluacion de factualidad.
- Uso comercial: no se especifica, por lo que no puede darse por permitido.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/lougic/Xiaozhuang-35B-DPO-Checkpoints
- Version recomendada por el autor: https://huggingface.co/lougic/Xiaozhuang-35B-DPO224-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base (revision fijada: 0f0813072d2358973511097385626f21fcb6d422)
- Repositorio de experimentos y uso: https://github.com/2485384996-bit/xiaozhuang-35b/tree/main/releases/dpo224
- Checksums de pesos: https://huggingface.co/lougic/Xiaozhuang-35B-DPO-Checkpoints/blob/main/WEIGHTS.sha256
- Registro de entrenamiento: https://huggingface.co/lougic/Xiaozhuang-35B-DPO-Checkpoints/blob/main/training.csv
- Licencia del modelo base: https://huggingface.co/lougic/Xiaozhuang-35B-DPO-Checkpoints/blob/main/BASE_LICENSE.txt
