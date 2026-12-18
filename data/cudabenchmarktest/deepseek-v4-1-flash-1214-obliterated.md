# cudabenchmarktest/DeepSeek-V4.1-Flash-1214-obliterated

## Resumen

DeepSeek-V4.1-Flash-1214-obliterated es un derivado comunitario experimental del checkpoint oficial DeepSeek-V4.1-Flash-1214, publicado por el usuario cudabenchmarktest bajo licencia MIT. No es un modelo entrenado desde cero, sino una fusión de tres checkpoints: el 1214 oficial, el 1017 oficial y una intervención denominada "obliterated" del usuario OBLITERATUS sobre el 1017. El objetivo declarado es transferir los cambios de pesos medidos en esa intervención al checkpoint 1214 y evaluar si el comportamiento se transfiere y si se conservan las capacidades del 1214.

La receta de fusión aplica la operación `D = C + (B - cast(A, donor_storage_dtype))` sobre tensores lógicos correspondientes, con aritmética en FP32 y salida en BF16 (round-to-nearest ties-to-even) o FP32 según el tensor. Se preservan la arquitectura, el tokenizador, la codificación de texto, el proyector de visión y el componente DSpark del 1214 oficial. El artefacto principal es un maestro mixto de 48 shards safetensors (1.272.053.693.574 bytes) acompañado de un runtime de texto en 16 shards GGUF (704.991.850.976 bytes) con expertos enrutados en Q8_0 y Engram en Q4_0.

Su relevancia es metodológica más que de rendimiento: documenta con hashes SHA-256, auditorías de 46.878 tensores y verificaciones numéricas de la fusión, algo poco habitual en releases comunitarios. La propia model card lo califica como "experimental research release" y advierte de que la cualificación completa (W07) sigue en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; derivada de DeepSeek-V4.1-Flash-1214 (transformer con expertos enrutados y componente Engram) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens en la prueba de humo; se contemplan tests de 8K, 32K y 128K en la cualificación |
| Tipos de cuantizacion | Q8_0 (expertos enrutados), Q4_0 (Engram); maestro en BF16/FP32 mixto |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (48 shards) y GGUF (16 shards de texto + proyector de visión + draft DSpark) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado: es una fusión de pesos. La arquitectura subyacente es la del checkpoint oficial DeepSeek-V4.1-Flash-1214, que incluye expertos enrutados (routed experts), un componente denominado Engram y un componente DSpark (draft) asociado a decodificación especulativa. La model card no detalla el número de capas, dimensiones ni el número de parámetros totales o activos.

La fusión se realizó en tres vías: se calcula la diferencia entre el 1017 oficial (A) y el 1017 obliterated (B), y se suma al 1214 oficial (C), aplicando la operación `D = C + (B - cast(A, donor_storage_dtype))` sobre 46.878 tensores lógicos, de los cuales 44.020 fueron reemplazados (1.040.743.137.280 bytes de payload). La verificación numérica reporta una proyección del delta BF16/FP32 de 0,999825, un coseno de 0,999634 y un error relativo de 0,027043; tras cuantización a Q8_0, la proyección baja a 0,984018, el coseno a 0,920073 y el error relativo sube a 0,419279. La model card reconoce que la invocación histórica de exportación del donante y la caché neutral BF16 original no pudieron certificarse de forma independiente.

## Capacidades

- Generación de texto en el pipeline `text-generation`, heredada del checkpoint 1214.
- Visión: se conserva el proyector de visión del 1214 oficial (972.208.096 bytes en GGUF).
- Decodificación especulativa mediante el componente DSpark del 1214 (8.506.279.712 bytes en GGUF), cargable por separado.
- Razonamiento y tareas de conocimiento y código: la cualificación registrada incluye comparaciones de logits con teacher forcing, tareas de conocimiento y programación, y tareas aisladas de repositorio y de herramientas ficticias.
- Evaluación acotada de comportamiento de rechazo y límites mediante elección forzada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y agentes: no confirmado explícitamente; la cualificación menciona tareas de herramientas ficticias, pero no hay especificación de soporte de function calling.

## Casos de uso

- Investigación sobre transferencia de comportamiento en fusiones de modelos: el caso de uso principal declarado es evaluar si los cambios de pesos de la intervención OBLITERATUS sobre el 1017 se transfieren al 1214 y si este retiene sus capacidades, usando comparaciones de logits con teacher forcing.
- Auditoría de recetas de merge: el release incluye recibos SHA-256, inventario de tensores excluidos y verificaciones numéricas, lo que permite reproducir y auditar la fusión en un entorno de investigación.
- Evaluación de cuantización: la comparación entre el maestro BF16/FP32 y el runtime Q8_0/Q4_0 (con métricas de proyección, coseno y error relativo del delta) sirve para estudiar la fidelidad de la cuantización en modelos fusionados.
- Pruebas de contexto largo: la cualificación contempla tests a 8K, 32K y 128K tokens, útil para validar el comportamiento del runtime llama.cpp con paginación bajo demanda.
- Evaluación de visión y decodificación especulativa: el proyector de visión y el draft DSpark se distribuyen por separado, lo que permite probar ambos componentes de forma aislada con un runtime compatible con DeepSeek V4.1.
- Banco de pruebas de inferencia en hardware limitado: la prueba de humo se ejecutó con una A100 y una reserva de 32.768 MiB con expertos enrutados por CPU y Engram mapeado en host, un escenario reproducible para estudiar despliegues con memoria restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única medición de comportamiento es una prueba de humo comparativa entre el 1214 oficial y el GGUF fusionado: ambos respondieron correctamente los 30 casos benignos, con cero rechazos detectados y cero fallos de ejecución. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el runtime de texto GGUF ocupa 704.991.850.976 bytes (unos 705 GB) en disco; el maestro safetensors ocupa 1.272.053.693.574 bytes (unos 1,27 TB). El proyector de visión añade 972.208.096 bytes y el draft DSpark 8.506.279.712 bytes.
- Configuración verificada: una NVIDIA A100 con reserva de GPU de 32.768 MiB, expertos enrutados por CPU, Engram mapeado en host, 24 hilos de CPU, contexto de 8.192 tokens y concurrencia 1.
- GPU recomendadas: no hay recomendaciones oficiales; la única configuración documentada es A100 con descarga parcial a CPU. El tamaño del artefacto descarta su carga completa en GPU consumer.
- GPU consumer: no cabe en GPU consumer por el tamaño de los shards, salvo ejecución parcial con offload a CPU y disco.
- Opciones de despliegue: llama.cpp en una revisión fijada compatible con DeepSeek V4.1 con un parche de paginación bajo demanda documentado. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-obliterated | No disponible | 8K verificado; tests hasta 128K en curso | MIT | Fusión experimental de tres checkpoints |
| DeepSeek-V4.1-Flash-1214 (oficial) | No disponible | No disponible | MIT (según evidencia de licencia del padre) | Checkpoint base oficial; control de la prueba de humo |
| DeepSeek-V4.1-Flash-1017-obliterated | No disponible | No disponible | No disponible | Donante de la intervención de pesos |
| DeepSeek-V4.1-Flash-1017 (oficial) | No disponible | No disponible | MIT (según evidencia de licencia del padre) | Checkpoint oficial usado como ancestro en la resta |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Release experimental: la propia model card indica que la cualificación completa (W07) sigue en curso y que los resultados de comportamiento requieren mediciones reales de inferencia.
- Fidelidad de la cuantización: el delta tras Q8_0 tiene un error relativo de 0,419279 y un coseno de 0,920073, frente a 0,027043 y 0,999634 en BF16/FP32; el comportamiento del GGUF puede diferir del maestro.
- Procedencia incompleta: la invocación histórica de exportación del donante y la caché neutral BF16 original no pudieron certificarse de forma independiente.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información proporcionada; la prueba de humo solo cubre 30 casos benignos.
- Idiomas: no disponibles; no hay confirmación de soporte multilingüe.
- Licencia MIT heredada de los padres; la model card afirma que la evidencia de licencia de los padres identifica MIT, pero no se detallan restricciones adicionales.
- Uso en producción: desaconsejado por el propio autor, que lo etiqueta como experimental y sin cualificación completa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cudabenchmarktest/DeepSeek-V4.1-Flash-1214-obliterated
- Checkpoint oficial DeepSeek-V4.1-Flash-1214 (revisión fijada): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/tree/1589ebaad349c28fa53ee02584ff0b48c1728522
- Checkpoint oficial DeepSeek-V4.1-Flash-1017 (revisión fijada): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/08c8657f02291e11b6f6b63e0e16014f8e748518
- Donante OBLITERATUS DeepSeek-V4.1-Flash-1017-obliterated (revisión fijada): https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated/tree/29a9f998fe73e25c4f22734f5f312ba22d19e238
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
