# AhoosAI-Research/solen-1-agent

## Resumen

Solen 1 Agent es un modelo multimodal de tipo image-text-to-text desarrollado por AhoosAI-Research, obtenido por fine-tuning del modelo base Mistral Small 3.2 24B Instruct (2506). La innovación principal reside en que no se modifican los pesos del modelo base: en su lugar se añaden dos bloques decodificadores nuevos (1,1B de parámetros adicionales) entrenados mediante el método QuBE del propio autor, alcanzando un total de 24,7B de parámetros y 42 capas. El modelo está orientado a tareas de agente, tool calling, razonamiento bajo demanda y tratamiento cuidadoso del persa (edición, medios espacios y conversión de números a palabras).

Se distribuye principalmente en formato GGUF cuantizado Q4_K_M (15,5 GB) junto con un codificador de visión separado (mmproj en F16, 0,88 GB) y los dos bloques nuevos en safetensors bf16 (4,45 GB). Soporta inglés y persa, mantiene el resto de idiomas del modelo base y conserva la licencia Apache 2.0. Su contexto nativo es de 128K tokens, aunque en el servicio online se ofrece con 32K.

Es relevante porque demuestra una vía de especialización de bajo coste sobre un modelo base congelado: en lugar de reentrenar el modelo completo, se inyectan bloques adicionales entrenados con QuBE, lo que permite mejorar competencias concretas (persa, identidad propia, agentes) sin degradar el conocimiento original del base. Según las mediciones del autor, mejora a su base en tareas de persa y razonamiento, aunque los datos de benchmarks son limitados y de origen propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Mistral Small 3.2) con dos bloques decodificadores adicionales insertados tras las capas 19 y 29 del base |
| Parametros totales | 24,7B (23,6B del base + 1,1B en los dos bloques nuevos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo; 32K en el servicio online |
| Tipos de cuantizacion | GGUF Q4_K_M (base) con bloques en Q8_0; bloques sueltos en bf16; mmproj en F16 |
| Idiomas soportados | Ingles y persa (farsi); se conservan los demas idiomas del base |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) y safetensors (bf16 para los bloques QuBE) |

## Arquitectura y entrenamiento

El modelo parte de Mistral Small 3.2 24B Instruct, un transformer decoder-only con 40 capas, anchura 5.120, 32 cabezas de atención (8 cabezas KV) y vocabulario Tekken de 131K tokens. Sobre esta base congelada se añaden dos bloques decodificadores nuevos entrenados con QuBE, el método de AhoosAI, que se insertan después de las capas 19 y 29 del modelo original según el archivo `qube/qube.json`. El codificador de visión y el proyector son los propios de Mistral Small 3.2, sin modificar, lo que permite el procesamiento de imágenes.

El entrenamiento se orientó explícitamente a trabajo de agente y tool calling, seguimiento de instrucciones, razonamiento bajo demanda (thinking mode), persa cuidadoso (edición, medios espacios, números en palabras) e identidad propia del modelo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el esquema QuBE de inyección de bloques sobre pesos congelados, que evita el coste de reentrenar los 23,6B de parámetros del base.

## Capacidades

- Generación de texto y razonamiento en inglés y persa, con modo de pensamiento opcional activable mediante instrucción en el mensaje de sistema.
- Procesamiento de imágenes (image-text-to-text): lectura de diagramas, gráficos y capturas con descripción o respuesta en inglés o persa.
- Tool calling y function calling en formato nativo de Mistral, compatible con la API estilo OpenAI mediante `--jinja`.
- Razonamiento multi-paso y comportamiento de agente para flujos encadenados de herramientas.
- Edición de texto en persa: medios espacios, letras persas y puntuación.
- Conversión de números a palabras en persa (cheques, riales y tomanes).
- Identidad propia del modelo (responde como Solen 1 Agent sin system prompt).
- Capacidades multilingües adicionales heredadas del base, aunque el foco declarado es inglés y persa.

## Casos de uso

- Atención al cliente en persa: el modelo gestiona conversaciones multi-turno con contexto de hasta 32K tokens en el servicio online y aplica corrección de medios espacios y puntuación, adecuado para soporte por chat en Irán.
- Agentes con tool calling en producción: integrable vía API compatible con OpenAI, permite que el modelo decida cuándo invocar funciones (clima, bases de datos, APIs internas) y encadenar llamadas dentro de un pipeline de automatización.
- Procesamiento de documentos financieros persas: la conversión de números a palabras (88,0 frente a 59,3 del base en la prueba del autor) lo hace útil para generar cheques, facturas y recibos con importes escritos en texto.
- Edición y corrección de textos en persa: revisión de medios espacios, letras y puntuación en publicaciones, traducciones o contenidos editoriales, con una mejora reportada de +25,7 puntos en la prueba de editor persa.
- Análisis de imágenes con texto en persa o inglés: lectura de gráficos, diagramas y capturas para extraer conclusiones o responder preguntas, usando el codificador de visión del base.
- Asistentes de razonamiento bajo demanda: el modo thinking permite activar cadena de razonamiento solo en consultas complejas (matemáticas, lógica) y responder de forma directa en el resto, controlando coste y latencia.
- Despliegue local en estación de trabajo: con el GGUF Q4_K_M cabe en una GPU de 24 GB con contexto de 32K, útil para prototipos y entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Datos de evaluación propios del autor, con la misma cuantización Q4_K_M para Solen y su base, llama.cpp y puntuación basada en reglas (sin juez de IA). Los números entre paréntesis indican el número de preguntas.

| Benchmark | Mistral Small 3.2 | Solen 1 Agent | Diferencia |
|---|---|---|---|
| AhoosNTLB — habilidades en persa y thinking (640) | 59,6 | 75,5 | +15,9 |
| Editor persa: medios espacios, letras persas, puntuación (120) | 47,2 | 72,9 | +25,7 |
| Números a palabras: cheques, riales y tomanes | 59,3 | 88,0 | +28,7 |
| Identidad, sin system prompt | 0,0 | 36,7 | +36,7 |
| Thinking en GSM8K | 92,0 | 93,3 | +1,3 |

No se han publicado en la información disponible resultados de benchmarks estándar independientes (MMLU, HumanEval, etc.) más allá de los anteriores, que son de elaboración propia y no permiten comparación directa con otros modelos.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M (15,5 GB) más el mmproj F16 (0,88 GB) cabe en una GPU de 24 GB con contexto de 32K, según el autor.
- GPU recomendadas: RTX 4090 (24 GB) o A100/H100 para contextos mayores o mayor throughput; una RTX 3090 de 24 GB también sería suficiente para el Q4_K_M con 32K.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con la cuantización Q4_K_M; con contextos de 128K o cuantizaciones mayores se requiere más memoria.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/AhoosAI-Research/solen-1-agent:Q4_K_M`), LM Studio, y Transformers con el paquete `qube` para cargar los bloques sobre el base.
- Latencia y throughput: no disponibles en la información proporcionada.
- Para el modo visión es necesario cargar además el archivo `solen-1-agent-mmproj-F16.gguf` con `--mmproj`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Solen 1 Agent | 24,7B (23,6B base + 1,1B nuevos) | 128K (32K online) | Apache 2.0 | EN, FA (+ base) | Fine-tuning QuBE sobre Mistral Small 3.2, orientado a agentes y persa |
| Mistral Small 3.2 24B Instruct | 24B | 128K | Apache 2.0 | Multilingüe | Modelo base; referencia directa en los benchmarks del autor |
| Mistral Small 3.1 24B Instruct | 24B | 128K | Apache 2.0 | Multilingüe | Versión anterior de la familia, sin foco específico en persa ni agentes |
| Qwen2.5-32B-Instruct | 32B | 128K | Apache 2.0 | Multilingüe (incluye persa parcial) | Alternativa de tamaño similar con buen rendimiento en tool calling |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los únicos datos numéricos son los del autor frente a su propio base.

## Limitaciones y advertencias

- Los benchmarks publicados son de elaboración propia (AhoosNTLB), con puntuación basada en reglas y sin validación independiente; deben tomarse con cautela.
- El foco lingüístico es inglés y persa; el rendimiento en otros idiomas depende del base y no se ha evaluado específicamente.
- El modo thinking requiere una instrucción explícita en el mensaje de sistema; no se activa por defecto.
- El contexto online se limita a 32K aunque el modelo soporte 128K, lo que puede afectar a tareas de contexto muy largo en el servicio alojado.
- Riesgo de alucinación inherente a los modelos de 24B, especialmente en dominios especializados no cubiertos por el fine-tuning.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Mistral Small 3.2 y de sus dependencias (Tekken, codificador de visión).
- El despliegue en Transformers requiere el paquete `qube` y los archivos de bloques; no es un checkpoint autónomo completo en safetensors.
- No se dispone de información sobre sesgos específicos medidos, datos de entrenamiento ni evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhoosAI-Research/solen-1-agent
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Demo de chat: https://huggingface.co/spaces/AhoosAI-Research/solen-1-agent-chat
- Benchmarks e introducción: https://ahoos-ai.site/news/int-pages/solen-1-agent-benchmarks.html
- Método QuBE: https://ahoos-ai.site/news/int-pages/qube.html
- Código QuBE: https://github.com/AhoosAI/qube
- Studio online: https://ahoos-ai.site/services/studio/
- Documentación de API: https://ahoos-ai.site/docs/api.html
- Claves de API: https://ahoos-ai.site/services/platforme/
- Sitio del autor: https://ahoos-ai.site
