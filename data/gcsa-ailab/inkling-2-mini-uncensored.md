# GCSA-AiLab/Inkling-2-Mini-Uncensored

## Resumen

Inkling-2-Mini-Uncensored es una variante de la comunidad del modelo vision-language Inkling-2-Mini de Thinking Machines, publicada por GCSA-AiLab. Se trata de un derivado con pesos fusionados (merged) en formato safetensors pensado para cargarse en una build compatible de vLLM, con capacidad de recibir texto e imagenes y devolver texto, codigo o llamadas a herramientas. El modelo original esta disenado para chat multilingue, asistencia de codigo, respuestas basadas en recuperacion (RAG) y uso de herramientas.

La arquitectura del modelo base es un transformer disperso de tipo MoE con 26,4B parametros totales y 128 expertos por capa, de los que se enrutan 8 por token, activando 3,4B parametros por token (equivalentes a 5,4B si se contabilizan los pasos repetidos). La innovacion estructural clave es que las 12 capas centrales de las 24 del decoder comparten pesos y se ejecutan tres veces, lo que da 48 aplicaciones de capa por token. El contexto declarado por el autor original llega hasta 1.048.576 tokens (1M).

Esta variante concreta incorpora la etiqueta "abliterix" en su model card, lo que sugiere un proceso de eliminacion de rechazos (abliteration) sobre el modelo base, y se distribuye bajo licencia Apache-2.0. El repositorio ocupa 20,2 GB e incluye pesos cuantizados en 8 bits (modelopt) ademas de safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con MoE disperso y capas centrales recurrentes (12 de 24 capas compartidas, ejecutadas 3 veces) |
| Parametros totales | 26,4B (segun model card del modelo base) |
| Parametros activos | 3,4B por token (5,4B equivalentes contando los pasos repetidos) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M), segun el modelo base |
| Tipos de cuantizacion | 8-bit (modelopt); pesos safetensors fusionados |
| Idiomas soportados | No disponible (la model card del modelo base menciona soporte multilingue sin listar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (merged), con variante cuantizada 8-bit |

## Arquitectura y entrenamiento

El modelo base emplea un transformer decoder de 24 capas con atencion local y global combinadas, y un bloque MoE disperso en el que cada capa enruta cada token a 8 de 128 expertos. La particularidad arquitectonica es que las 12 capas centrales comparten pesos y se aplican tres veces por token, de modo que el computo efectivo por token corresponde a 48 aplicaciones de capa pese a tener solo 24 capas fisicas. Esto reduce el numero de parametros almacenados sin reducir la profundidad efectiva del calculo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se detalla el procedimiento exacto de "abliteration" aplicado en esta variante de la comunidad. La model card indica que el checkpoint esta fusionado (merged) para ser cargado por una build de vLLM compatible con la arquitectura Inkling.

## Capacidades

- Generacion de texto a partir de entradas de texto e imagen (pipeline image-text-to-text).
- Razonamiento y asistencia de codigo, con salida que puede incluir codigo o llamadas a herramientas.
- Soporte de tool calling / function calling, segun el modelo base.
- Capacidad de uso en agentes y razonamiento multi-paso (declarado para el modelo base).
- Procesamiento multimodal: imagenes y texto combinados en la misma conversacion.
- Soporte multilingue declarado por el modelo base, sin lista explicita de idiomas.
- Variante "uncensored": la model card indica un proceso de abliteration que reduce los rechazos del modelo base.

## Casos de uso

- Asistencia de codigo en IDE: el modelo puede recibir capturas de pantalla de errores o fragmentos de codigo y devolver correcciones o llamadas a herramientas, aprovechando la ventana de contexto de hasta 1M tokens para mantener el historial de un proyecto completo.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta imagenes (facturas, capturas, productos) y el modelo responde en texto, con contexto largo para mantener el hilo de la conversacion.
- RAG sobre documentacion tecnica: ingestion de manuales y documentos extensos dentro del contexto de 1M tokens, con respuestas citando el contenido recuperado.
- Automatizacion de agentes con tool calling: integracion en pipelines donde el modelo decide que herramienta invocar (busqueda, calculo, APIs) y encadena varios pasos de razonamiento.
- Analisis de imagenes en flujos de trabajo: extraccion de informacion de capturas, diagramas o documentos escaneados y generacion de resumenes estructurados.
- Prototipado de investigacion en alineacion: al ser una variante abliterated, resulta util para estudiar el efecto de eliminar rechazos en un modelo MoE multimodal de 26,4B parametros.
- Despliegue en vLLM: el checkpoint fusionado esta pensado para cargarse directamente en una build de vLLM compatible, facilitando servir el modelo con batching continuo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 26,4B parametros totales, en BF16 se requeririan aproximadamente 53 GB solo para pesos; la variante cuantizada en 8 bits del repositorio reduce esta cifra a unos 26-27 GB, mas overhead de KV cache.
- GPU recomendadas: A100 80GB o H100 para la version sin cuantizar; A100 40GB, L40S o RTX 6000 Ada para la version 8-bit con contexto moderado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en 8 bits con contexto largo; podria caber en configuraciones con cuantizacion adicional no incluidas en el repositorio.
- Opciones de despliegue: vLLM (build compatible con la arquitectura Inkling, segun la model card), transformers. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | 26,4B | 3,4B (5,4B equiv.) | 1M | Apache-2.0 | Variante abliterated, multimodal, merged safetensors |
| Inkling-2-Mini (base) | 26,4B | 3,4B (5,4B equiv.) | 1M | Apache-2.0 | Modelo original de Thinking Machines |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de otros modelos MoE multimodales de tamano similar en la informacion proporcionada |

## Limitaciones y advertencias

- Al ser una variante "uncensored" obtenida por abliteration, el modelo puede generar contenido que el modelo base rechazaria; esto implica un mayor riesgo de salidas inapropiadas o daninas en produccion.
- No se han publicado evaluaciones de calidad tras la abliteration, por lo que el impacto en tareas de razonamiento, codigo o seguridad es desconocido.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de benchmarks publicados para esta variante.
- La lista de idiomas soportados no esta disponible; el soporte multilingue se hereda del modelo base sin verificacion en esta variante.
- El contexto de 1M tokens es una especificacion del modelo base; el contexto usable real depende de la memoria disponible y del runtime (vLLM).
- La model card remite a una Acceptable Use Policy de Thinking Machines; conviene revisarla antes de uso comercial, aunque la licencia del checkpoint es Apache-2.0.
- El checkpoint esta fusionado para una build concreta de vLLM; no se garantiza compatibilidad con otras herramientas de inferencia.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuracion oficial: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/config.json
- Archivos del repositorio: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/tree/main
- README en ingles: https://huggingface.co/GCSA-AiLab/Inkling-2-Mini-Uncensored/blob/main/README.en.md
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
