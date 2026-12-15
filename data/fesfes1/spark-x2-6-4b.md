# fesfes1/Spark-X2.6-4B

## Resumen

Spark-X2.6-4B es un modelo de lenguaje compacto de 4.112.079.360 parametros desarrollado por XHToken (con un repositorio espejo o derivado publicado por el usuario fesfes1 en Hugging Face). Se presenta como la ultima generacion de la familia Spark-X2.6, orientada al despliegue en dispositivo ("on-device") para tareas de agentes en el mundo real, y toma como base el checkpoint XHToken/Spark-X2.6-4B-Base.

El modelo mantiene exactamente la misma arquitectura que Spark-X2.5-4B y obtiene sus mejoras de capacidad mediante un post-entrenamiento refinado, con avances declarados en programacion, flujos agente, contexto largo, multilingue y razonamiento. Se distribuye en formato Hugging Face Transformers con pesos safetensors, licencia Apache 2.0 y soporte declarado de ingles y chino.

Su relevancia actual radica en que propone un modelo de ~4B parametros con modo de razonamiento configurable ("thinking budget") y guias detalladas para su uso como subagente en pipelines de extraccion estructurada, lo que lo situa en la categoria de modelos pequenos para agentes locales con requisitos de hardware modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura identica a Spark-X2.5-4B; detalles internos no disponibles) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en esta ficha; el autor publica una variante GGUF en XHToken/Spark-X2.6-4B-GGUF y menciona cuantizacion INT8 en informes de subagentes |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La model card indica que Spark-X2.6-4B conserva exactamente la misma arquitectura que Spark-X2.5-4B, por lo que las ganancias de capacidad provienen del post-entrenamiento y no de cambios estructurales. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion (lineal o estandar), ni sobre el volumen o composicion de los datos de entrenamiento.

El modelo deriva del checkpoint base XHToken/Spark-X2.6-4B-Base mediante ajuste fino (finetune). La model card menciona un modo de razonamiento con presupuesto ("thinking budget") configurable, con niveles como Off y Low, y advierte de que el razonamiento y el texto final comparten la asignacion de generacion, lo que puede producir respuestas finales vacias si el razonamiento agota el presupuesto. Tambien se documentan problemas conocidos en subagentes (repeticion de decisiones) y la necesidad de validar evidencias y codigos de salida antes de aceptar una completitud. No se especifica si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo "thinking" configurable y presupuesto de razonamiento (niveles Off y Low documentados).
- Programacion y tareas de codigo, con mejoras declaradas respecto a Spark-X2.5-4B.
- Flujos agente y razonamiento multi-paso, orientado a su uso como subagente.
- Extraccion estructurada de informacion con verificacion de evidencias y fuentes citadas.
- Capacidades de contexto largo (mejoras declaradas, sin longitud concreta disponible).
- Capacidades multilingues limitadas a en y zh.
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Extraccion estructurada de datos: el modelo puede procesar documentos y devolver campos estructurados con citas de evidencia; la model card recomienda iniciar con thinking en Off para extracciones cortas y validar el motivo de parada y la respuesta final.
- Subagente en pipelines de agentes: puede actuar como subagente con presupuesto de razonamiento acotado para tareas de verificacion estrechas, comprobando evidencias y codigos de salida antes de aceptar la completitud.
- Asistencia de programacion en local: con 4.1B parametros y licencia Apache 2.0, es adecuado para autocompletado y generacion de codigo en entornos de desarrollo sin conexion.
- Atencion al cliente en ingles y chino: gestiona conversaciones multi-turno en esos dos idiomas, aunque la longitud de contexto no esta documentada.
- Razonamiento verificable en entornos con recursos limitados: el modo thinking con presupuesto permite equilibrar coste de generacion y calidad de respuesta en tareas de verificacion.
- Despliegue en dispositivo ("on-device"): orientado explicitamente a agentes locales en hardware modesto, con variante GGUF para ejecucion mediante llama.cpp.
- Procesamiento de documentos largos: las mejoras declaradas en contexto largo permiten resumir o consultar documentos extensos, siempre que se valide la ventana real soportada.

## Benchmarks y rendimiento

La model card incluye una imagen de comparativa de benchmarks (`benchmark_spark26_4b.svg`), pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.112.079.360 parametros, en BF16 se situaria en torno a 8,2 GB de pesos (el tamano del repositorio es de 8,2 GB), y en cuantizaciones de 4 bits en torno a 2-3 GB, aunque estos calculos son estimaciones y no datos publicados.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente si en cuantizacion de 4 bits (estimacion, no confirmada por el autor).
- Opciones de despliegue: transformers (fijado a `transformers==4.57.1` con el codigo publicado), llama.cpp / llama-server (via la variante GGUF XHToken/Spark-X2.6-4B-GGUF), y runtime local documentado en el wiki del proyecto. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible. Se documenta una prueba independiente de inferencia en CPU con PyTorch `2.15.0+cpu` y el checkpoint BF16, con decodificacion greedy y thinking Off, que produjo 4/4 salidas esperadas en las versiones de transformers probadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B | 4.112.079.360 | no disponible | apache-2.0 | en, zh | Sucesor de Spark-X2.5-4B; mismo arquitectura, mejor post-entrenamiento |
| Spark-X2.5-4B | no disponible | no disponible | no disponible | no disponible | Generacion anterior; el modelo actual declara mejoras en codigo, agentes, contexto largo, multilingue y razonamiento |
| Spark-X2.6-4B-Base | no disponible | no disponible | no disponible | no disponible | Checkpoint base del que deriva este modelo |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de respuesta final vacia: el razonamiento y el texto final comparten la asignacion de generacion; la model card recomienda iniciar extracciones cortas con thinking en Off y validar el motivo de parada.
- Repeticion de decisiones en subagentes: se documenta que el razonamiento puede revisitar la misma decision; conviene detener el paso repetido y reintentar contra la evidencia concreta.
- Compatibilidad de transformers: se recomienda fijar `transformers==4.57.1`; con la version 5.0.0 y un parche candidato anterior (`b2072c5`) el modelo repetia un unico token en las cuatro ejecuciones por reinicializacion de pesos en `_init_weights`.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Longitud de contexto no documentada en la informacion disponible.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la model card insiste en verificar evidencias y citas antes de aceptar resultados.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero deben revisarse las obligaciones de la licencia.
- El repositorio fesfes1/Spark-X2.6-4B tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Hugging Face (repositorio consultado): https://huggingface.co/fesfes1/Spark-X2.6-4B
- Checkpoint base: https://huggingface.co/XHToken/Spark-X2.6-4B-Base
- Variante GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Guia de presupuesto de razonamiento: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/THINKING-BUDGET.md
- FAQ de extraccion estructurada: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/FAQ.md#structured-extraction-and-source-evidence
- Problemas conocidos en subagentes: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/SUBAGENT-KNOWN-ISSUES.md
- Discusion sobre compatibilidad con transformers: https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/69
- Notas de version: https://huggingface.co/XHToken/Spark-X2.6-4B/blob/main/RELEASE-NOTES.md
- Wiki del proyecto: https://github.com/XHToken/Spark-X2.6/wiki/FAQ
- CI independiente: https://github.com/FenjuFu/Spark-X2.5/actions/runs/49456398589
