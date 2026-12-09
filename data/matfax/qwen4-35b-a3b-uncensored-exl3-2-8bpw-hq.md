# matfax/Qwen4-35B-A3B-Uncensored-exl3-2.8bpw-hq

## Resumen

El modelo `matfax/Qwen4-35B-A3B-Uncensored-exl3-2.8bpw-hq` es una cuantización EXL3 de 2,8 bits por peso (bpw) publicada por el usuario matfax sobre un modelo base denominado Qwen4-35B-A3B, según se deduce del propio identificador. Por la nomenclatura, se trataría de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 35 mil millones de parámetros totales y unos 3 mil millones de parámetros activos por token, presumiblemente derivado de la familia Qwen. El sufijo "Uncensored" indica que el modelo base ha sido sometido a algún proceso de fine-tuning o ablación de alineamiento para reducir los rechazos ante peticiones que los modelos alineados convencionalmente bloquean.

La relevancia de esta publicación es fundamentalmente práctica: el formato EXL3 es un esquema de cuantización de precisión ultra-baja orientado a inferencia eficiente en GPUs de consumo, lo que permitiría ejecutar un modelo de 35B en hardware relativamente modesto a costa de cierta pérdida de calidad. El repositorio, sin embargo, presenta un nivel de documentación prácticamente nulo: la model card se limita a la declaración de licencia Apache 2.0, sin especificaciones, sin datos de entrenamiento, sin benchmarks y sin instrucciones de uso. El modelo registra cero descargas y cero likes en el momento de la consulta, y no se ha publicado información adicional verificable.

Debe señalarse que la información disponible es insuficiente para validar la existencia, procedencia o características reales del modelo base Qwen4-35B-A3B, por lo que los datos que siguen se derivan de la nomenclatura del identificador y de las convenciones habituales de la familia Qwen y del ecosistema EXL3, y se marcan explícitamente como no disponibles cuando no pueden confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | presumiblemente transformer con Mixture of Experts (MoE), no confirmado |
| Parametros totales | aproximadamente 35B (según identificador), no confirmado |
| Parametros activos | aproximadamente 3B (según identificador), no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,8 bits por peso (único formato publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3), no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base. El identificador sugiere un diseño MoE con 35B parámetros totales y 3B activos, patrón habitual en la familia Qwen (por ejemplo, variantes tipo A3B). El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineamiento. El sufijo "Uncensored" implica que el modelo base fue modificado para reducir comportamientos de rechazo, pero el autor no describe el método empleado ni el alcance del proceso.

La contribución técnica del repositorio es la cuantización EXL3 a 2,8 bpw, un esquema de cuantización de pesos orientado al motor ExLlamaV3 que permite reducir drásticamente la huella de memoria de modelos grandes. El sufijo "hq" sugiere una variante de alta calidad dentro de los presets del cuantizador, pero no se aportan métricas de perplejidad ni comparaciones con otros niveles de cuantización.

## Capacidades

- Generación de texto y razonamiento: capacidades presumibles del modelo base, no verificadas.
- Generación de código y matemáticas: no confirmado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.
- Visión o audio: no disponible.
- Comportamiento "uncensored": el autor indica que el modelo reduce rechazos, pero no se documenta el alcance ni los riesgos asociados.

## Casos de uso

- Experimentación con cuantización de precisión ultra-baja: el modelo sirve para evaluar la pérdida de calidad de EXL3 a 2,8 bpw frente a cuantizaciones de 4 u 8 bits en un modelo MoE de 35B, midiendo perplejidad y calidad de generación en tareas controladas.
- Despliegue en GPU de consumo: con 35B parámetros a 2,8 bpw la huella teórica ronda los 12-13 GB de pesos, lo que permitiría cargar el modelo en GPUs de 16-24 GB de VRAM mediante ExLlamaV3, siempre que el contexto se mantenga moderado.
- Investigación sobre alineamiento y rechazo: útil para estudiar diferencias de comportamiento entre un modelo alineado y su variante "uncensored" en tareas de evaluación de seguridad.
- Prototipado de asistentes conversacionales: si el modelo base conserva las capacidades de la familia Qwen, podría emplearse en entornos de desarrollo para generar respuestas multi-turno, aunque la falta de benchmarks impide garantizar calidad.
- Generación de texto creativo sin filtros: escenario típico de las variantes uncensored, orientado a escritura de ficción o guiones donde los modelos alineados aplican rechazos.
- Pruebas de integración con ExLlamaV3: el repositorio puede servir como caso de prueba para pipelines de inferencia basados en este motor, verificando compatibilidad de kernels y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-13 GB solo para pesos a 2,8 bpw; añadir 2-6 GB adicionales para caché KV según longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) para contextos cortos, A100 o H100 para contextos largos o mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs de 16 GB o más con contexto moderado; en 12 GB requeriría reducir contexto o usar offloading.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3); no compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matfax/Qwen4-35B-A3B-Uncensored-exl3-2.8bpw-hq | ~35B (MoE, ~3B activos) | no disponible | EXL3 2,8 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Modelo base Qwen4-35B-A3B | ~35B (MoE, ~3B activos) | no disponible | safetensors originales | no disponible | no verificable |
| Variantes Qwen MoE de generaciones previas | ~30B (MoE) | 32K-128K según versión | safetensors, GGUF, AWQ | Apache 2.0 en la mayoría | ampliamente disponible |

La comparativa con alternativas concretas no puede completarse con rigor: no se dispone de datos verificables del modelo base ni de benchmarks que permitan situarlo frente a modelos MoE de tamaño similar.

## Limitaciones y advertencias

- Documentación inexistente: la model card solo declara la licencia; no hay instrucciones, specs ni validación de calidad.
- Procedencia no verificable: no se confirma que exista un modelo base Qwen4-35B-A3B ni sus características reales.
- Riesgo de alucinación: sin benchmarks ni evaluación, no puede estimarse la fiabilidad del modelo.
- Cuantización agresiva: 2,8 bpw es un nivel muy bajo que típicamente degrada razonamiento, código y matemáticas; no se aportan métricas de perplejidad.
- Variante "uncensored": puede generar contenido dañino, ofensivo o inexacto; no apta para producción orientada al usuario sin filtros adicionales.
- Licencia Apache 2.0 declarada, pero la cadena de licencias del modelo base no está documentada; conviene verificar antes de uso comercial.
- Compatibilidad limitada: el formato EXL3 solo funciona con ExLlamaV3, lo que restringe opciones de despliegue.
- Idiomas y contexto desconocidos: imposible planificar su uso multilingüe o con ventanas largas.
- Cero tracción comunitaria: sin descargas ni likes, no hay evidencia de que el modelo haya sido probado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/matfax/Qwen4-35B-A3B-Uncensored-exl3-2.8bpw-hq
