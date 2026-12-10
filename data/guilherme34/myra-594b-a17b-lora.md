# Guilherme34/Myra-594B-A17B-LoRA

## Resumen

Myra-594B-A17B-LoRA es un adaptador LoRA de ajuste fino publicado por el usuario Guilherme34 sobre el modelo base thinkingmachines/Inkling-2-Small, orientado a tareas de codificacion agentica y contexto largo. El nombre del repositorio sugiere una arquitectura de mezcla de expertos con 594 mil millones de parametros totales y 17 mil millones activos, aunque esta cifra no se confirma en la informacion disponible y el modelo base declarado es una variante "Small", lo que genera una discrepancia que conviene verificar antes de usarlo en produccion.

El modelo se entrena mediante aprendizaje por refuerzo (pipeline reinforcement-learning) y se distribuye como pesos LoRA en formato safetensors, con un tamano de repositorio de 16,7 GB. La model card afirma que supera al modelo base y a migtissera/Tess-4.5-594B-A17B en varias pruebas de contexto largo, si bien los datos de benchmark presentados son parciales, con recuentos de tareas inconsistentes y referencias a un "Myra-300b" que no coincide con el nombre del repositorio.

Su relevancia actual es limitada pero informativa: se trata de un experimento de la comunidad con pocas descargas (6) y 2 likes, sin licencia declarada ni idiomas especificados, lo que lo hace inadecuado para uso comercial sin aclaraciones previas del autor. Resulta interesante como ejemplo de ajuste por RL sobre modelos de contexto largo, pero no como una opcion estable de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (inferida del nombre 594B-A17B; no confirmada en la model card) |
| Parametros totales | 594B (segun el nombre del repositorio; no confirmado) |
| Parametros activos | 17B (segun el nombre del repositorio; no confirmado) |
| Longitud de contexto | Hasta 256K tokens en las pruebas de LongBench v2 citadas; el modelo base podria soportar mas, no disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene solo pesos LoRA en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA) |
| Modelo base | thinkingmachines/Inkling-2-Small |
| Metodo de ajuste | LoRA con aprendizaje por refuerzo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base thinkingmachines/Inkling-2-Small ni del adaptador. El nombre del repositorio (594B-A17B) apunta a un transformer con mezcla de expertos de 594 mil millones de parametros totales y 17 mil millones activos, pero la model card no lo confirma y el sufijo "Small" del modelo base contradice esa escala. El adaptador se distribuye como LoRA en safetensors, lo que implica que los pesos completos deben obtenerse aplicando el adaptador sobre el modelo base.

El entrenamiento se realizo mediante aprendizaje por refuerzo, segun el pipeline declarado y las etiquetas del repositorio (reinforcement-learning, agentic-coding, long-context). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o RL con verificadores. La model card menciona que los pesos fusionados (merged) se publicarian "manana" y que habria una version sin censura, pero no hay confirmacion de que esos artefactos esten disponibles. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento con un modo de esfuerzo de razonamiento configurable (la model card cita reasoning_effort="xhigh").
- Codificacion agentica: el modelo esta ajustado para tareas de ingenieria de software con multiples pasos, segun la etiqueta agentic-coding.
- Contexto largo: se evalua con ventanas de hasta 256K tokens en LongBench v2, con truncamiento central de prompts superiores a 190K tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: implicito en el ajuste para codificacion agentica, sin documentacion detallada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking explicito): no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Revision de codigo en repositorios grandes: el modelo puede procesar ventanas de hasta 256K tokens, lo que permite analizar varios archivos y su historial de cambios en una sola pasada para detectar inconsistencias entre modulos.
- Resolucion de incidencias de software (issue-to-patch): su ajuste en codificacion agentica lo hace adecuado para generar parches a partir de descripciones de errores y ejecutar pasos intermedios de verificacion, aunque los resultados en SWE-Bench Pro v2 Hard son inferiores a los de Tess-4.5.
- Analisis de documentacion tecnica extensa: con contexto largo puede resumir especificaciones, RFCs o manuales de varias decenas de miles de tokens y responder preguntas concretas sobre ellos.
- Asistente de desarrollo en IDE: integrado como backend de autocompletado y explicacion de codigo, siempre que se despliegue el modelo base con el adaptador LoRA fusionado.
- Experimentacion en investigacion de RL: sirve como referencia para estudiar el efecto del ajuste por refuerzo sobre un modelo base en tareas de contexto largo y codificacion.
- Evaluacion comparativa de modelos de contexto largo: util para reproducir las pruebas de LongBench v2 y AA-LCR citadas en la model card, con la cautela de que los recuentos de tareas no son consistentes.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Las configuraciones son reasoning_effort="xhigh", temperature=1.0 y top_p=0.95. El autor compara con migtissera/Tess-4.5-594B-A17B, pero etiqueta la columna propia como "Myra-300b", lo que no coincide con el nombre del repositorio y resta fiabilidad a la comparacion.

| Benchmark | Tareas | Tess-4.5-594B-A17B | Myra (segun autor) |
|---|---|---|---|
| LongBench v2 (ventana <=256K) | 399 (Tess: 395) | 69,90% | 71,93% (287/399) |
| LongBench v2 (completo, 503) | 503 | 70,20% (tarjeta de 1M) | 70,78% (356/503) |
| SWE-Bench Pro v2 Hard | 51 | 88,24% (45/51) | 82,35% (42/51) |
| AA-LCR v1.1 | 100 | 85,00% | 82,00% (82/100) |

El autor indica que en LongBench v2 su modelo usa hasta 256K de contexto con truncamiento central de prompts superiores a 190K tokens, mientras que Tess-4.5 uso 1M de contexto, por lo que la comparacion no es homogenea. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Si el modelo sigue la nomenclatura 594B-A17B, en cuantizacion de 4 bits los pesos totales rondarian los 300 GB, aunque solo se activen 17B por token; el repositorio de 16,7 GB corresponde solo al adaptador LoRA, no al modelo completo.
- GPU recomendadas: no disponible. Para un modelo de esa escala se requeririan nodos multi-GPU con A100 80GB o H100 80GB; para el modelo base "Small" real habria que consultar su model card, que no se ha proporcionado.
- Cabe en GPU de consumo: no disponible; depende del modelo base efectivo, no del adaptador.
- Opciones de despliegue: el adaptador debe fusionarse con el modelo base antes de servir. Herramientas como vLLM, TGI o llama.cpp podrian usarse tras la fusion, pero no hay documentacion que lo confirme.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LongBench v2 | SWE-Bench Pro v2 Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Myra-594B-A17B-LoRA | 594B totales / 17B activos (segun nombre) | hasta 256K en pruebas | 71,93% (<=256K) | 82,35% | no disponible | adaptador LoRA publico |
| migtissera/Tess-4.5-594B-A17B | 594B totales / 17B activos (segun nombre) | 1M (segun tarjeta) | 69,90% (<=256K) / 70,20% (completo) | 88,24% | no disponible | publico |
| thinkingmachines/Inkling-2-Small | no disponible | no disponible | no disponible | no disponible | no disponible | modelo base publico |

La unica comparacion con datos es frente a Tess-4.5-594B-A17B, y en ella Myra mejora en LongBench v2 pero empeora en SWE-Bench Pro v2 Hard y AA-LCR. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Licencia no declarada: no hay permiso explicito para uso comercial ni condiciones de redistribucion; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas no especificados: se desconoce el soporte real multilingue y el comportamiento fuera del ingles.
- Discrepancia de nomenclatura: el repositorio se llama 594B-A17B pero los benchmarks se atribuyen a "Myra-300b" y el modelo base es "Inkling-2-Small"; la escala real del modelo no esta confirmada.
- Comparaciones de benchmark no homogeneas: Myra uso 256K de contexto con truncamiento central, mientras que Tess-4.5 uso 1M, lo que invalida una comparacion directa en LongBench v2.
- Recuentos de tareas inconsistentes en la tabla de benchmarks (399 frente a 287/399, 503 frente a 356/503), lo que sugiere errores de agregacion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos ajustados por RL en codificacion pueden generar parches plausibles pero incorrectos.
- Pesos fusionados no confirmados: la model card anuncia su publicacion "manana", pero no hay evidencia de que esten disponibles; el usuario debe aplicar el LoRA sobre el modelo base.
- Version sin censura anunciada: implica que el autor planea reducir filtros de seguridad, lo que aumenta el riesgo de contenido inapropiado o peligroso.
- Madurez baja: 6 descargas y 2 likes, creado en noviembre de 2026, sin validacion independiente de los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Guilherme34/Myra-594B-A17B-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Modelo comparado en la model card: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
