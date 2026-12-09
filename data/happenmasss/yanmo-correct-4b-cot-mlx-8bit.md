# Happenmasss/yanmo-correct-4b-cot-mlx-8bit

## Resumen

Yanmo Correct 4B CoT V17 es un modelo derivado de Qwen/Qwen3.5-4B, ajustado por el autor Happenmasss para una tarea muy concreta: el pulido de texto dictado (text polishing) y la extraccion de terminos corregidos para un lexico personal. El modelo toma transcripciones de voz (potencialmente ruidosas o con errores de ASR) y las reescribe en distintos estilos de salida (mensaje instantaneo, organizacion natural, parrafo de documento o instrucciones personalizadas), ademas de devolver los terminos corregidos para alimentar un diccionario del usuario.

La distribucion publica es una cuantizacion MLX affine de 8 bits (group size 64) pensada para Apple Silicon, empaquetada junto con una cabeza nativa de Multi-Token Prediction (MTP) entrenada en BF16 que actua como decodificacion especulativa. El modelo base tiene 4.205.751.296 parametros (4B) y se distribuye bajo licencia Apache 2.0, con soporte declarado de chino, ingles y japones (aunque los tags de Hugging Face solo listan zh y en).

Es relevante porque combina un caso de uso de productividad personal (dictado asistido) con una tecnica de inferencia eficiente (MTP especulativo nativo de Qwen3.5) optimizada para hardware de consumo Apple. El autor reporta 87,62% de precision en un conjunto de validacion held-out de 210 casos y una tasa de aceptacion de borradores del 79,16% en su banco de pruebas MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con cabeza MTP nativa para decodificacion especulativa |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8 bits, group size 64 (backbone); BF16 (cabeza MTP) |
| Idiomas soportados | chino, ingles, japones (segun model card; tags de HF solo listan zh y en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); backbone `model.safetensors` 4.469.632.533 bytes; cabeza MTP `mtp/model.safetensors` 241.200.736 bytes |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 32 capas. El entrenamiento se realizo en dos etapas. La etapa 1 consistio en un SFT del backbone completo con LoRA de rango 16 y alpha 32 sobre las 32 capas, con schedule coseno, learning rate 1.5e-4 y 3.297 pasos, usando 13.185 ejemplos de entrenamiento y 452 de validacion. El corpus se denomina `thinking-expand-30-50` e incorpora 444 parches auditados de tipo conservador/desambiguacion. La etapa 2 entreno la cabeza MTP nativa de Qwen3.5 sobre el backbone V17 ya fusionado y congelado, durante 1.649 pasos, con `mtp_num_steps=1`, `mtp_loss_type="kl_div"` y `mtp_label_source="teacher"`, exportando la cabeza en BF16.

La innovacion tecnica destacable es la inclusion de una cabeza MTP entrenada especificamente para decodificacion especulativa, en lugar de usar la cabeza base sin ajustar. El autor reporta que esta cabeza mejora la tasa de aceptacion de borradores en 5,31 puntos porcentuales respecto a la MTP base sobre el mismo backbone V17, alcanzando 1,781 tokens por verificacion. El modelo usa etiquetas think para el razonamiento encadenado (CoT) y se distribuye con prompts separados para pulido (`engine/polish.txt`) y para extraccion de terminos de correccion (`engine/correction-terms.txt`).

## Capacidades

- Generacion de texto y reescritura controlada por estilo: produce salidas en formato de mensaje instantaneo, organizacion natural, parrafo de documento o segun instrucciones personalizadas.
- Pulido de transcripciones de dictado: corrige errores de ASR, normaliza puntuacion y reformula manteniendo el significado.
- Extraccion de terminos corregidos: compara texto original y editado para devolver pares de terminos destinados a un lexico personal.
- Razonamiento encadenado (CoT) con etiquetas think, orientado a la estabilidad en tareas de correccion y desambiguacion.
- Decodificacion especulativa nativa mediante cabeza MTP entrenada, con soporte de verificacion multi-token.
- Capacidades multilingues limitadas a chino, ingles y japones segun la model card.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes multi-paso ni de vision o audio.

## Casos de uso

- Dictado asistido en movil o escritorio: el modelo recibe la transcripcion cruda de un motor ASR y la reescribe en el estilo elegido por el usuario; su entrenamiento especifico en pulido y su tamano de 4B lo hacen viable en un Mac con Apple Silicon.
- Mensajeria instantanea: convierte notas de voz transcritas en mensajes concisos y naturales para chats, usando el estilo `即时消息` entrenado explicitamente.
- Redaccion de documentos: transforma dictados largos en parrafos estructurados y legibles, adecuado para actas, correos o borradores.
- Construccion de un lexico personal: mediante el prompt de extraccion de terminos, compara original y editado para generar entradas de diccionario que mejoren futuras transcripciones del usuario.
- Correccion de nombres propios y terminos especializados: el modelo fue entrenado con parches de desambiguacion y proteccion contra falsos reemplazos, lo que lo hace util en dominios con jerga (medico, legal, tecnico) donde el ASR falla sistematicamente.
- Postprocesado en pipelines de ASR: puede integrarse como etapa posterior a un motor de reconocimiento de voz para normalizar salida antes de almacenarla o mostrarla.
- Prototipado local en Apple Silicon: la cuantizacion MLX 8 bits y la cabeza MTP permiten ejecutar el modelo en un Mac sin GPU dedicada, util para demos y pruebas de concepto de asistentes de voz.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Estabilidad de razonamiento (`401-single` y `401-dual`) | 401/401 completados en ambas suites | Elimina el bucle infinito con etiquetas think de V16 en el caso `data-3269` "薄力" y corrige regresiones dual-ASR "鳌鱼" / "voxt" |
| Proteccion contra falsos reemplazos (`ab2` single-stream) | 0/15 (0,00%) | Mejor resultado entre V14 y V17 |
| Precision multi-facet held-out (`val210`) | 87,62% (184/210) | 91,33% en shards 01-10; superior al 86,67% de V14 |
| Decodificacion especulativa MTP (`mtp_bench`, 40 casos, blockSize=2, temp=0) | 79,16% de aceptacion ponderada de borradores | +5,31 pp sobre la MTP base sin entrenar en el mismo backbone V17; 1,781 tokens por verificacion |
| Aceptacion en runtime en vivo (`AcpmRuntime`, prefill de dos niveles, SSE de 5 muestras, temp=0) | 82,25% (139/169) | Sin fallbacks de passthrough |
| Correccion positiva single-stream (`ab2`) | 11/15 | Inferior a V14 (13/15) por el mayor peso de los parches conservadores |
| Coincidencia exacta `hotwords-60` | 55/60, F1 0,9362, 0/19 falsos positivos | — |
| Retencion IM `coverage-120` | 96,91% | Inferior al 100% de V14 |

## Requisitos de hardware

- VRAM/unificada estimada: el backbone en MLX 8 bits ocupa aproximadamente 4,47 GB en disco; la cabeza MTP en BF16 anade unos 0,24 GB. En memoria unificada de Apple Silicon se debe prever margen adicional para el contexto y el runtime MLX.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX. No es ejecutable directamente en CUDA sin conversion.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada, aunque se recomienda 16 GB o mas para contextos largos.
- Opciones de despliegue: libreria MLX (`mlx-lm`), runtime propio `AcpmRuntime` mencionado por el autor con prefill de dos niveles y SSE. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia; la tasa de aceptacion MTP del 79-82% implica una reduccion del numero de pasos de verificacion respecto a decodificacion autoregresiva estandar, con 1,781 tokens aceptados por verificacion en el banco de pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanmo Correct 4B CoT V17 (este) | 4B | no disponible | Pulido de dictado + extraccion de terminos, MLX 8 bits con MTP | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Modelo generalista multilingue | Apache 2.0 (segun modelo base) | Hugging Face, multiplataforma |
| Modelos de pulido de texto genericos (p. ej. variantes de Qwen2.5 instruct) | 1,5B-7B | variable | Reescritura general, sin extraccion de lexico | variable | Hugging Face, GGUF/MLX |

La comparativa con alternativas especializadas en pulido de dictado es limitada porque no se dispone de datos publicos de benchmarks comparables en la informacion proporcionada. El modelo base Qwen3.5-4B es la referencia natural, pero no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante.

## Limitaciones y advertencias

- El modelo esta especializado en pulido de dictado y extraccion de terminos; su rendimiento en tareas generales de razonamiento, codigo o matematicas no se ha evaluado y probablemente sea inferior al del Qwen3.5-4B original.
- El autor reconoce un sesgo conservador derivado del mayor peso de los parches durante el SFT: en correcciones positivas de nombres en single-stream obtiene 11/15 frente a 13/15 de V14, y en retencion IM 96,91% frente al 100% de V14.
- Riesgo de alucinacion en la reescritura: al reformular texto dictado puede introducir terminos o estructuras no presentes en el original, especialmente con entradas ambiguas o ruidosas.
- Idiomas: solo se declaran chino, ingles y japones; el rendimiento en castellano no esta documentado y no deberia asumirse.
- Formato exclusivo MLX: no es directamente utilizable en CUDA, ROCm ni CPU sin conversion, lo que limita su despliegue en servidores tradicionales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad.
- El repo ocupa 27,1 GB, muy por encima del peso de los safetensors principales, probablemente por artefactos de entrenamiento o copias adicionales; conviene revisar el contenido antes de descargar.
- No se documentan resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la comparacion con otros modelos se limita a las metricas internas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Happenmasss/yanmo-correct-4b-cot-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio TRL (usado en la etapa 1): https://github.com/huggingface/trl
- Repositorio Unsloth (usado en la etapa 2, `UnslothMTPTrainer`): https://github.com/unslothai/unsloth
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales del autor.
