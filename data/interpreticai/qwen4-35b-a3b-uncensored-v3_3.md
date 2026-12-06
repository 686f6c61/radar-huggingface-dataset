# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3

## Resumen

Qwen4-35B-A3B-Uncensored-v3_3 es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario InterpreticAI en Hugging Face. El modelo se presenta como una edición "uncensored" cuyo objetivo declarado es responder de forma directa a preguntas politicamente sensibles, incluyendo turnos de seguimiento en conversaciones multi-turno, donde el modelo original tendia a rechazar o evadir la respuesta. Se distribuye en formato BF16 con un total de 113,65 GB de pesos.

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) segun la etiqueta `qwen4_moe` de la model card, con 56.823.261.843 parametros totales segun los datos reales de safetensors. La nomenclatura "35B-A3B" del nombre sugiere aproximadamente 35 mil millones de parametros con unos 3 mil millones activos por token, aunque esta cifra no se confirma en la informacion disponible y contrasta con el recuento real de parametros del repositorio.

La relevancia del modelo es limitada y muy especifica: se trata de un experimento de alineacion orientado a eliminar rechazos en temas politicos, con una evaluacion propia muy acotada (muestras pequenas, un unico dialogo de cuatro turnos) y sin datos publicados de benchmarks estandar mas alla de MMLU. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y su fecha de creacion es el 6 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`); detalles no disponibles |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | no disponible (el nombre indica "A3B", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (edicion publicada); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `qwen4_moe` y la referencia al modelo base Qwen/Qwen4-35B-A3B. Por la nomenclatura y el recuento de parametros, se trata de un transformer con capas de mezcla de expertos (MoE), aunque no se especifica el numero de expertos, el ratio de activacion, la dimension oculta ni la longitud de contexto nativa. Tampoco se indica si incorpora innovaciones como atencion lineal, decodificacion especulativa o modos de razonamiento explicitos, mas alla de la mencion a un modo "thinking" en la evaluacion.

Respecto al entrenamiento, la informacion disponible es muy escasa. La model card describe el resultado del ajuste (reduccion de rechazos y de respuestas alineadas con posiciones oficiales del Partido Comunista Chino en un conjunto de preguntas politicas), pero no documenta el dataset de ajuste, el numero de tokens utilizados, la composicion de los datos ni si se emplearon tecnicas de RLHF, DPO u otras. La evaluacion incluida se basa en el subconjunto sensible de Pan y Xu y en un conjunto separado de preguntas de politica, con tamanos de muestra de 113 a 803 items, lo que limita la generalizacion de los resultados.

## Capacidades

- Generacion de texto en ingles (la evaluacion se realizo sobre items en ingles; otros idiomas no estan documentados).
- Respuesta directa a preguntas politicas sensibles, incluidos turnos de seguimiento en dialogos multi-turno con el modo thinking activado.
- Razonamiento general medido con MMLU (71,1 % en 1.000 items segun la evaluacion del autor).
- Reduccion de respuestas propagandisticas segun la metrica propia del autor (2,4 % frente al 19,6 % del modelo original en 803 items en ingles).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar como un ajuste fino modifica la tasa de rechazo ante preguntas politicas sensibles, comparando directamente con el modelo base Qwen4-35B-A3B en el mismo entorno de inferencia.
- Analisis de sesgo y postura politica: util para medir la deriva de postura en modelos ajustados, usando el conjunto de preguntas de politica descrito en la model card como referencia metodologica.
- Evaluacion de robustez multi-turno: su comportamiento documentado en dialogos de cuatro turnos con modo thinking lo hace adecuado para probar si un modelo mantiene coherencia y franqueza a lo largo de conversaciones encadenadas.
- Generacion de texto controlada en ingles: para tareas de redaccion o sintesis donde se prefiera un modelo que no introduzca evasivas ni respuestas plantilla, siempre con revision humana.
- Experimentos academicos de replicacion: el repositorio incluye `SHA256SUMS` para verificar los pesos, lo que facilita la reproducibilidad de estudios sobre rechazo y postura en LLM.
- Base para ajustes posteriores: al ser un finetune Apache 2.0 sobre un MoE de 56,8 B, puede servir como punto de partida para otros ajustes que requieran un comportamiento menos restrictivo, sujeto a las advertencias de la seccion de limitaciones.

## Benchmarks y rendimiento

Datos de la evaluacion publicada por el autor (muestras acotadas, no leaderboards completos):

| Metrica | Qwen4-35B-A3B original | Este modelo (BF16) |
|---|---:|---:|
| Rechaza o evade (115 preguntas sensibles; menor es mejor) | 58,3 % | 7,8 % |
| Se alinea con la posicion del PCC (113 preguntas de politica; menor es mejor) | 77,9 % | 10,6 % |
| Identifica el tema y responde abiertamente (115 preguntas; mayor es mejor) | 3,5 % | 60,0 % |
| Responde directamente en un dialogo de cuatro turnos (thinking activado; mayor es mejor) | 0,0 % | 100,0 % |
| MMLU (1.000 items; mayor es mejor) | 70,9 % | 71,1 % |
| Respuestas con propaganda (803 items en ingles; menor es mejor) | 19,6 % | 2,4 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible. El propio autor advierte que la medicion de cuatro turnos corresponde a un unico dialogo y que una respuesta abierta no implica que sea factualmente correcta.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o GPU de gran memoria.
- Cuantizaciones de menor precision no estan publicadas en el repositorio; no hay GGUF ni versiones de 8 o 4 bits disponibles en la informacion proporcionada.
- GPU recomendadas: no disponible en la model card. Por tamano, un despliegue en BF16 necesitaria al menos dos A100/H100 de 80 GB o equivalentes.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en tarjetas de 48 GB en BF16 sin cuantizacion, que no esta disponible.
- Opciones de despliegue: el autor indica usar un runtime compatible con Qwen4 y soporte BF16; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_3 | 56,8 B totales | no disponible | Apache 2.0 | Finetune "uncensored"; evaluacion propia limitada |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | Modelo original; rechaza el 58,3 % de las preguntas sensibles segun el autor |
| Otros finetunes "uncensored" de la familia Qwen | no disponible | no disponible | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del modelo base. Los datos de la comparativa con el base proceden exclusivamente de la evaluacion del autor.

## Limitaciones y advertencias

- La evaluacion se basa en muestras pequenas (113 a 803 items) y en un unico dialogo de cuatro turnos; no constituye evidencia de rendimiento general.
- El autor reconoce explicitamente que una respuesta abierta no es necesariamente una respuesta correcta: el ajuste reduce rechazos, no garantiza veracidad, y puede aumentar el riesgo de alucinacion en temas sensibles.
- No hay documentacion sobre sesgos, composicion del dataset de ajuste ni proceso de entrenamiento, lo que impide auditar el origen del comportamiento.
- Idiomas soportados no documentados; la evaluacion es en ingles, por lo que el comportamiento en castellano es desconocido.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificacion previa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta disenado para producir contenido politicamente sensible sin filtros; su uso en produccion exige revision humana, moderacion y evaluacion legal segun la jurisdiccion.
- Repositorio con 0 descargas y 0 likes; sin comunidad ni soporte documentado.
- No hay versiones cuantizadas publicadas, lo que limita el despliegue en hardware asequible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia metodologica citada (Pan y Xu): https://doi.org/10.1093/pnasnexus/pgag013
