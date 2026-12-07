# ghostwriter-app/s1-mini-GGUF

## Resumen

S1-mini es un modelo de normalización de texto para salidas de reconocimiento automático del habla (ASR), desarrollado por Superwhisper. Su función no es conversar ni razonar: recibe una transcripción cruda y la reescribe como texto escrito limpio, eliminando muletillas, resolviendo falsos arranques y autocorrecciones, aplicando puntuación y mayúsculas, y convirtiendo números, fechas, horas, divisas y direcciones de correo habladas a su forma escrita. Se distribuye como cuantización GGUF del modelo base `superwhisper/s1-mini`, que a su vez es un ajuste fino de Qwen3-0.6B.

La relevancia práctica está en que resuelve un paso intermedio del pipeline de dictado que habitualmente se resuelve con heurísticas frágiles o con un LLM generalista caro. Con 596,0 millones de parámetros únicos (751,6 millones de elementos tensoriales por el duplicado de `lm_head.weight`), una ventana de contexto de 40.960 tokens y un fichero Q4_K_M de 462 MiB, cabe en CPU de portátil y alcanza un 94,8 % de precisión por token sobre un conjunto de evaluación de 7.519 casos en inglés.

El modelo está especializado exclusivamente en inglés, no es un modelo conversacional y no sigue instrucciones generales: se controla mediante una línea de control al inicio de la entrada con tres ejes independientes (Styling, Structure y Context). Esta ficha describe la build GGUF publicada por `ghostwriter-app` a partir del modelo de Superwhisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, arquitectura `qwen3` (28 bloques, 311 tensores) |
| Parametros totales | 596,0 M únicos (751,6 M elementos tensoriales; el Hub reporta 0,8B por duplicado de embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q4_K_M (recomendada), F16 |
| Idiomas soportados | Inglés |
| Licencia | `s1-mini-license` (categoría "other"; requiere revisión del fichero LICENSE) |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16/safetensors |
| Tamaño de fichero | 462 MB (Q4_K_M), 1,4 GB (F16) |
| Plantilla de chat | Incluida en el GGUF |
| Pipeline declarado | text-generation |
| Tarea real | Normalización de texto post-ASR (puntuación, truecasing, ITN) |

## Arquitectura y entrenamiento

El modelo es un transformer denso con la arquitectura `qwen3` de 28 bloques, derivado de Qwen3-0.6B mediante ajuste fino supervisado por Superwhisper. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada. Lo que sí se documenta es el diseño de la tarea: el modelo fue entrenado con un prompt de sistema fijo y una línea de control con tres ejes (Styling, Structure, Context), y se cubrieron todas las combinaciones de valores durante el entrenamiento. La línea de control y el prompt de sistema forman parte del formato de entrada aprendido, no son opcionales.

En la build GGUF, la cuantización Q4_K_M mantiene 29 de los 311 tensores en Q6_K (los más sensibles a la cuantización) y el grueso en Q4_K, mientras que los parámetros de normalización permanecen en F32 en ambas builds. El modelo base Qwen3-0.6B define `tie_word_embeddings`, pero el checkpoint materializa `lm_head.weight` como copia del embedding de entrada, de ahí la discrepancia entre parámetros únicos y elementos tensoriales. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Normalización de transcripciones ASR: eliminación de muletillas, resolución de falsos arranques y autocorrecciones al valor final que pronuncia el hablante.
- Puntuación y truecasing: aplicación de mayúsculas, comas, puntos y estructura de frase según el registro solicitado.
- Normalización inversa de texto (ITN): conversión de números, fechas, horas, divisas y direcciones de correo habladas a forma escrita.
- Control de registro mediante el eje Styling: `casual`, `semi-casual`, `semi-formal` y `formal`, con distinto grado de capitalización, conservación de contracciones y expansión de coloquialismos.
- Control de estructura mediante el eje Structure: `prose` o `lists`, con conversión a lista solo cuando hay al menos tres elementos enumerables.
- Control de destino mediante el eje Context: `general` o `email`, este último activa el formato de saludo y despedida.
- Manejo correcto de entradas compuestas solo de ruido o muletillas, que producen cadena vacía como resultado válido.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio de forma nativa; es un post-procesador de texto.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Post-procesado en aplicaciones de dictado: integrado tras el motor ASR, el modelo recibe la transcripción cruda con la línea de control adecuada al usuario y devuelve texto listo para insertar en el campo de destino. Su tamaño de 462 MiB en Q4_K_M permite ejecutarlo en el mismo portátil que hace la transcripción, sin GPU.
- Limpieza de actas y notas de reuniones: con `Styling: semi-formal` y `Structure: lists`, convierte transcripciones de reuniones en texto estructurado con enumeraciones cuando el hablante lista elementos, reduciendo el trabajo de edición posterior.
- Redacción de correos por voz: con `Context: email`, el modelo genera el bloque de saludo y despedida y aplica convenciones de correo, lo que permite dictar un mensaje completo y enviarlo con mínima revisión.
- Normalización de subtítulos y transcripciones publicadas: aplica puntuación y truecasing consistentes sobre transcripciones automáticas antes de publicarlas, con un coste de cómputo muy inferior al de pasar cada segmento por un LLM generalista.
- Preprocesado para pipelines de NLP posteriores: al convertir números, fechas y divisas a forma escrita canónica, facilita tareas descendentes como extracción de entidades o análisis de sentimiento sobre transcripciones.
- Despliegue en dispositivos de borde: el fichero Q4_K_M funciona en CPU de portátil y en hardware modesto vía llama.cpp, Ollama o LM Studio, lo que habilita dictado con normalización local sin enviar audio ni texto a la nube.
- Evaluación de calidad de motores ASR: al normalizar la salida de distintos motores con el mismo post-procesador, se comparan transcripciones en igualdad de condiciones y se aísla el error propio del ASR.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Precisión por token (conjunto retenido en inglés) | 94,8 % | 7.519 casos; medido sobre la build Q4_K_M |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas numéricas con otros normalizadores. El único dato de rendimiento documentado es la precisión por token sobre el conjunto retenido.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para Q4_K_M (462 MB de pesos más overhead de contexto); aproximadamente 2 GB para F16 (1,4 GB de pesos).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; el modelo no requiere acelerador dedicado. Funciona en RTX 3060, RTX 4090, A100 o H100, pero no los aprovecha de forma significativa frente a CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna, y también en CPU de portátil según la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime construido sobre llama.cpp. No se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles de forma numérica en la documentación proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S1-mini (esta ficha) | 596,0 M únicos | 40.960 | Normalización post-ASR en inglés | `s1-mini-license` | GGUF en Hugging Face |
| Qwen3-0.6B (base) | 596,0 M únicos | 40.960 | LLM generalista multilingüe | Apache 2.0 | safetensors y GGUF en Hugging Face |
| LLM generalista de 7B en adelante | 7.000 M o más | Variable | Normalización vía prompt | Variable | Variable |

Frente a Qwen3-0.6B, el modelo base, S1-mini sacrifica capacidades generales y multilingües a cambio de una tarea muy acotada con formato de control explícito y una precisión medida. Frente a usar un LLM generalista de mayor tamaño para normalizar, S1-mini reduce el coste de inferencia en uno o dos órdenes de magnitud. No se dispone de datos de benchmarks comparativos con otros normalizadores especializados en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no procesa otros idiomas y no se documenta comportamiento en entradas multilingües.
- No es un modelo conversacional ni sigue instrucciones generales; usarlo como chat produce resultados fuera de su distribución.
- El prompt de sistema y la línea de control son obligatorios y deben enviarse exactamente como se documentan. Omitir uno, alterar la redacción del prompt o enviar valores fuera de los conjuntos entrenados puede provocar alucinaciones o salida corrupta.
- Una salida vacía es un resultado válido para entradas compuestas solo de ruido o muletillas; no debe tratarse como error.
- Riesgo de alucinación documentado por el propio autor cuando se rompe el formato de entrada; con el formato correcto, el riesgo se limita a reescrituras incorrectas del contenido dictado.
- La licencia `s1-mini-license` está catalogada como "other" y el autor remite al fichero LICENSE; es imprescindible revisarla antes de cualquier uso comercial o de redistribución en una aplicación de dictado.
- No se documentan sesgos específicos, pero al ser un ajuste fino sobre Qwen3-0.6B hereda los sesgos del corpus de entrenamiento original, no detallados en la información disponible.
- El tamaño reportado por el Hub (0,8B) difiere del número de parámetros únicos (596,0 M) por el duplicado del embedding; conviene usar la cifra de parámetros únicos en estimaciones de memoria.
- No se documentan latencia ni throughput, por lo que las estimaciones de rendimiento en producción deben medirse sobre el hardware objetivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/s1-mini-GGUF
- Modelo base en BF16: https://huggingface.co/superwhisper/s1-mini
- Build GGUF del autor original (v1): https://huggingface.co/superwhisper/s1-mini-GGUF/tree/v1
- Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Sitio web de Superwhisper: https://superwhisper.com
- Discord de Superwhisper: https://discord.gg/tF98XvJNvB
- Paper de referencia citado en los tags (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
