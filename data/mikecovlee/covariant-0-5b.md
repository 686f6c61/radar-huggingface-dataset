# mikecovlee/Covariant-0.5B

## Resumen

Covariant-0.5B es un modelo de lenguaje causal de tipo base (no ajustado para instrucciones) publicado por mikecovlee, autor del lenguaje de programacion Covariant Script. Se trata del primer lanzamiento publico de la familia Covariant y combina un tronco transformer denso de 0,5B parametros con un componente distintivo denominado N-gram Per-Layer Embeddings (PLE): 1,13B parametros adicionales en tablas de busqueda indexadas por unigramas exactos y contextos de bigramas y trigramas con hash, impregnadas con las estadisticas del corpus de entrenamiento. El checkpoint completo suma 1.728.876.808 parametros (3,22 GiB en bf16).

El modelo se entreno desde cero sobre 8.000 millones de tokens en una sola GPU durante 246,4 horas, con una mezcla de siete dominios de caracter web y aproximadamente un 15% de enfasis matematico. Su relevancia radica en la propuesta arquitectonica: las tablas PLE anaden memoria asociativa sin coste practico de GEMM y crecen por filas a parametros activos fijos, lo que permite almacenar estadisticas del corpus de forma compacta en modelos de escala reducida. Con 2.048 tokens de contexto, licencia MIT y formato safetensors, esta pensado como base de investigacion para experimentar con memoria n-grama en transformers pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con N-gram Per-Layer Embeddings (PLE) |
| Parametros totales | 1.728.876.808 (1,73B); tronco transformer 528.617.728; embeddings y lm_head 65.536.000; PLE 1.134.723.080 |
| Parametros activos | No aplica (modelo denso, sin enrutamiento MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (472 tensores, requiere custom_code) |

## Arquitectura y entrenamiento

El tronco es un transformer denso de 42 capas con dimension oculta 1.024, atencion multi-cabeza (MHA) de 16 cabezas con head_dim 64, RoPE con theta = 1.000.000, RMSNorm pre-norm (epsilon = 1e-6) con QK-norm por cabeza, FFN SwiGLU con dimension intermedia 2.731 y vocabulario de 32.000 tokens con embeddings sin atar. El tokenizador es un sentencepiece BPE de 32K (LlamaTokenizer) con plantilla de chat. El componente PLE (paper arXiv:2612.13575, "Many Sites, Rich Gates") emplea tablas de busqueda por capa indexadas por unigrama exacto y bigramas/trigramas con hash (K=4 cabezas de hash por orden, hash compartido entre capas), con 192.000 filas por orden, d1=128 y dimensiones de cabeza 32. La lectura en cada sitio aplica una compuerta por canal sobre el estado oculto mediante RMSNorm, GELU y una funcion tau.

El entrenamiento cubre 8.000 millones de tokens en 122.071 pasos de 65.536 tokens (batch 8 x secuencia 2.048 x acumulacion de gradiente 4). La mezcla de datos es FineWeb-Edu (40,65%), DCLM (32,52%), FineMath (8,13%), Cosmopedia (8,13%), MegaMath Pro (4,07%), Wikipedia (4,07%) y OpenMathReasoning (2,44%). Se usa un optimizador hibrido: Muon (momento ortogonalizado mediante Newton-Schulz quintico, Jordan et al. 2024, arXiv:2502.16982) para matrices 2D, AdamW para embeddings, cabeza y normas, y Lion con 5x tasa de aprendizaje y sin decaimiento de peso para las tablas PLE. El LR pico es 0,02 con planificador WSD (calentamiento de 2.000 pasos, fase estable y decaimiento lineal en el 10% final), decaimiento de peso 0,1, pesos y estados del optimizador en bf16, entropia cruzada por bloques y semilla 42. Todo el entrenamiento se ejecuto en una unica GPU de consumo durante 246,4 horas (unos 10,3 dias). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base, sin ajuste por instrucciones.
- Modelado de lenguaje y completado de patrones; el autor destaca mejoras en LAMBADA respecto a modelos comparables.
- Razonamiento elemental y preguntas de sentido comun limitadas, con resultados medidos en HellaSwag, PIQA, WinoGrande, ARC y OpenBookQA.
- Enfasis en contenido matematico por composicion del corpus (FineMath, MegaMath Pro, OpenMathReasoning), aunque el rendimiento en tareas de conocimiento factual es bajo.
- Soporte de plantilla de chat en el tokenizador, aunque el checkpoint no esta alineado para conversacion.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Investigacion academica sobre memoria n-grama en transformers: permite reproducir y extender la arquitectura PLE comparando un modelo denso con tablas estadisticas frente a un baseline equivalente, gracias a que los pesos son abiertos y las tablas estan documentadas en detalle.
- Experimentos de ajuste fino sobre dominio en ingles: al ser un modelo base con licencia MIT y 0,5B de tronco, se puede ajustar con recursos modestos para tareas cerradas como clasificacion de texto o extraccion de informacion en un dominio especifico.
- Benchmark de tecnicas de optimizacion de entrenamiento: el checkpoint documenta el uso combinado de Muon, AdamW y Lion con WSD a 8.000 millones de tokens en una sola GPU, lo que lo convierte en referencia reproducible para estudiar recetas de entrenamiento.
- Prototipado educativo de modelos de lenguaje: por su tamano reducido y su licencia permisiva, sirve para ensenar la anatomia interna de un transformer con componentes adicionales de memoria en cursos y talleres.
- Generacion de texto auxiliar en tareas de baja exigencia factual, como completado de plantillas o generacion de ejemplos sinteticos de corta longitud dentro de un pipeline mayor que valide la salida.
- Analisis de escalado de parametros: la diferencia entre tronco (0,5B), backbone denso (594M) y checkpoint completo (1,73B) facilita estudios comparativos sobre parametros almacenados frente a parametros activos efectivos.
- Reproduccion y auditoria de papel: el articulo arXiv:2612.13575 describe el metodo PLE y este checkpoint permite verificar independientemente las cifras de perplejidad y el protocolo de evaluacion publicado.

## Benchmarks y rendimiento

Perplejidad en fragmentos reservados (no usados en entrenamiento):

| Dominio | PPL |
|---|---:|
| Cosmopedia | 9,84 |
| FineMath | 9,94 |
| Wikipedia | 11,92 |
| FineWeb-Edu | 13,23 |
| DCLM | 16,96 |
| Valor de referencia val_web (Wikipedia, 15,6M tokens) | 10,45 |
| Media geometrica (5 dominios) | 12,12 |

Tareas descendentes con lm-evaluation-harness 0.4.12 (0-shot, MMLU 5-shot, bf16, batch 16):

| Tarea | Metrica | Covariant-0.5B | tinymixtral v3.0 | Diferencia |
|---|---|---:|---:|---:|
| HellaSwag | acc_norm | 0,3596 | 0,335 | +0,025 |
| PIQA | acc | 0,6404 | 0,638 | +0,002 |
| WinoGrande | acc | 0,5209 | 0,515 | +0,006 |
| ARC-Easy | acc | 0,5375 | 0,478 | +0,060 |
| ARC-Challenge | acc_norm | 0,2534 | 0,255 | -0,002 |
| OpenBookQA | acc_norm | 0,3020 | 0,296 | +0,006 |
| LAMBADA | acc | 0,3734 | 0,268 | +0,105 |
| Media de 7 tareas | | 0,4267 | 0,3979 | +0,0288 |
| MMLU | 5-shot acc | 22,67 | 23,4 | -0,73 |
| TruthfulQA MC1 | acc | 23,50 | 23,7 | -0,20 |
| TruthfulQA MC2 | acc | 40,02 | 41,7 | -1,68 |

El autor advierte que el modelo mejora en amplitud de tareas (especialmente LAMBADA y ARC-Easy), pero que el conocimiento factual y la veracidad no emergen a esta escala: MMLU y TruthfulQA quedan cerca del nivel de azar en preguntas de opcion multiple de cuatro opciones.

## Requisitos de hardware

- El checkpoint completo ocupa 6,9 GB en el repositorio y 3,22 GiB en bf16, por lo que la inferencia en bf16 requiere aproximadamente 7-8 GB de VRAM teniendo en cuenta buffers y activaciones.
- Cabe en GPU de consumo modernas: RTX 3060 de 12 GB, RTX 4070 Ti o superiores, RTX 4090; en cuantizacion no documentada en la model card, podria entrar en tarjetas de 8 GB segun implementacion.
- Para entrenamiento, el autor uso una sola GPU de consumo durante 246,4 horas, lo que sugiere que el ajuste fino completo es viable en una tarjeta de gama alta consumer con bf16.
- Compatible con la libreria transformers con custom_code; el despliegue en vLLM, llama.cpp o TGI no esta confirmado en la informacion disponible, ya que la arquitectura PLE requiere soporte especifico.
- No se han publicado cifras de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 7 tareas lm-eval | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Covariant-0.5B | 1,73B totales (tronco 0,5B) | 2.048 | 0,4267 | MIT | Hugging Face |
| tinymixtral v3.0 | 477,5M totales / 276,1M activos (MoE) | No disponible | 0,3979 | No disponible | Hugging Face (mikecovlee/tinymixtral) |
| Otros modelos del rango 0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con tinymixtral v3.0 es la unica disponible en la informacion proporcionada; el autor advierte que la perplejidad reportada por tinymixtral v3.0 (15,59) corresponde a un corte de validacion distinto y por tanto no es una comparacion exacta.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no seguira ordenes complejas de forma fiable ni mantendra conversaciones multiturno.
- Riesgo alto de alucinacion en conocimiento factual: MMLU de 22,67 y TruthfulQA cercanos al azar en opcion multiple.
- Ventana de contexto limitada a 2.048 tokens, insuficiente para documentos extensos o razonamiento de multiples pasos con mucho historial.
- Solo entrenado en ingles; el rendimiento fuera de ese idioma no esta evaluado y previsiblemente sera muy limitado.
- Los datos de entrenamiento son mayoritariamente web (FineWeb-Edu y DCLM suman mas del 73%), por lo que puede heredar sesgos y ruido de esas fuentes.
- Licencia MIT permisiva para uso comercial, pero sin garantias de idoneidad para produccion.
- Requiere custom_code y transformers 4.46.3 segun el protocolo de evaluacion; la integracion con frameworks de inferencia habituales no esta verificada.
- Las tablas PLE guardan estadisticas exactas de bigramas y trigramas del corpus: existe riesgo de memorizacion de secuencias cortas y de comportamientos derivados de esas estadisticas.
- Las cifras de rendimiento publicadas provienen del propio autor y no consta una evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikecovlee/Covariant-0.5B
- Modelo comparado tinymixtral v3.0: https://huggingface.co/mikecovlee/tinymixtral
- Paper arquitectura PLE (referenciado en la model card): https://arxiv.org/abs/2612.13575
- Paper optimizador Muon (referenciado en la model card): https://arxiv.org/abs/2502.16982
