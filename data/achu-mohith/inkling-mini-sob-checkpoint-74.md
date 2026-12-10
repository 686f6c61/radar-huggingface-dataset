# achu-mohith/inkling-mini-sob-checkpoint-74

## Resumen

Inkling Mini SOB checkpoint 74 es un adaptador LoRA de tipo PEFT que se aplica sobre el modelo base `thinkingmachines/Inkling-2-Mini`, en su revisión `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. Lo desarrolla el usuario achu-mohith en el contexto de la competición White Circle Halo, con el objetivo de mejorar el rendimiento del modelo base en tareas de salida estructurada (structured output benchmark, SOB) sin degradar su capacidad de razonamiento nativo. El adaptador se entrena con el framework Halo y se publica bajo licencia Apache 2.0.

El problema que aborda es concreto: un adaptador previo de salida estructurada había hecho que el modelo dejase de emitir razonamiento nativo (solo 4 de 50 sondas matemáticas producían pensamiento nativo y 5 se resolvían correctamente, frente a 50/50 del modelo base). La receta de este checkpoint mezcla trazas de razonamiento verificadas del modelo base dentro del conjunto de datos de ajuste supervisado, recuperando el pensamiento nativo en 49 de 50 sondas y 49 respuestas correctas.

El adaptador es de rango 16 sobre las capas de atención, con alpha 32 y sin dropout, entrenado durante 148 pasos de optimizador (una época) sobre 3.529 filas. Es relevante ahora porque demuestra que es posible especializar un modelo en extracción estructurada manteniendo el modo de razonamiento, y porque su evaluación oficial lo sitúa estadísticamente empatado con el mejor resultado publicado del benchmark SOB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer; rango 16 en atención, alpha 32, dropout 0 |
| Parametros totales | no disponible (depende del modelo base Inkling-2-Mini) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (secuencias empaquetadas en entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (sujeta además a la política de uso aceptable del modelo base) |
| Formato de pesos | safetensors (`adapter_model.safetensors`, artefacto PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención de rango 16 con alpha 32 y dropout cero, aplicado sobre el modelo base `thinkingmachines/Inkling-2-Mini` y sus tres pasadas. El entrenamiento se realizó con el framework Halo sobre una única GPU H200, durante una época equivalente a 148 pasos de optimizador, con semilla 90902, tasa de aprendizaje inicial de 0,00005, schedule coseno y secuencias empaquetadas de hasta 4.096 tokens. El checkpoint publicado corresponde al paso 74 de ese schedule, por lo que la tasa de aprendizaje efectiva en ese punto depende de la curva coseno definida en la receta.

El conjunto de entrenamiento tiene 3.529 filas compuestas por 1.941 elementos de texto SOB filtrados, 1.059 trazas de razonamiento verificadas del modelo base y 529 conversaciones generales de OpenAssistant. La innovación clave es precisamente esa mezcla: la inclusión de trazas de razonamiento verificadas del modelo original dentro del SFT permite preservar el comportamiento de pensamiento nativo que un adaptador previo de salida estructurada había suprimido. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo (etiquetas think), recuperado en 49 de 50 sondas matemáticas.
- Extracción de valores en salida estructurada: texto, OCR y transcripciones de reuniones a partir de texto de entrada.
- Razonamiento aritmético y matemático en modo thinking.
- Respuesta a preguntas de conocimiento general (evaluado con MMLU).
- Conversación general multi-turno (incluida mediante OpenAssistant en el entrenamiento).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Visión o audio: no soportado; las métricas de OCR y transcripción miden extracción estructurada desde texto suministrado, no entrada de imagen o audio.

## Casos de uso

- Extracción de campos estructurados de documentos: el adaptador está entrenado específicamente para producir salidas estructuradas a partir de texto, con una precisión de valor en texto del 82,36 % y en OCR del 61,61 %, lo que lo hace adecuado para pipelines de parsing de documentos donde la salida debe ajustarse a un esquema.
- Procesamiento de transcripciones de reuniones: aunque la precisión de transcripción es baja (20,94 %), el adaptador puede usarse como primer paso de extracción de entidades y acuerdos a partir de transcripciones, con revisión humana posterior.
- Asistentes que necesitan razonar antes de responder: al conservar el pensamiento nativo en 49 de 50 casos, es apto para tareas donde el modelo debe mostrar su cadena de razonamiento antes de emitir una respuesta estructurada.
- Automatización de formularios y reportes: la combinación de salida estructurada y razonamiento permite rellenar plantillas complejas a partir de texto libre, con la ventaja de que el adaptador no degrada el MMLU del modelo base (233/300 frente a 223/300).
- Investigación sobre olvido catastrófico en fine-tuning: la receta (mezclar trazas verificadas del modelo base en el SFT) es un caso de estudio reproducible para quien quiera especializar un modelo sin perder sus capacidades originales.
- Evaluación comparativa de adaptadores: al publicarse con intervalos de confianza bootstrap y comparación pareada frente a GPT-5.4, sirve como referencia metodológica para equipos que necesiten medir adaptadores con rigor estadístico.
- Clasificación y normalización de datos tabulares extraídos de texto: con precisión de valor en texto superior al 82 %, puede integrarse en procesos de limpieza y normalización de datos con validación por esquema.

## Benchmarks y rendimiento

| Medida | Stock Mini | Checkpoint 74 |
|---|---:|---:|
| SOB Overall oficial | 86,51 % [86,02; 86,96] | 87,12 % [86,70; 87,51] |
| SOB precisión de valor en texto | 82,96 % [82,21; 83,67] | 82,36 % [81,58; 83,14] |
| SOB precisión de valor en OCR | 56,55 % [51,89; 60,87] | 61,61 % [57,56; 65,53] |
| SOB precisión de valor en transcripción | 20,45 % [17,05; 24,05] | 20,94 % [17,22; 24,83] |
| Matemáticas correctas | 50/50 [100,00; 100,00] | 49/50 [94,00; 100,00] |
| MMLU correctas | 223/300 [69,33; 79,33] | 233/300 [73,00; 82,33] |

Los corchetes son intervalos de confianza bootstrap al 95 % sobre ítems, en porcentaje. La evaluación oficial SOB usó thinking desactivado en los 5.324 ítems; las sondas de matemáticas y MMLU usaron thinking activado. Frente a GPT-5.4 (87,02 % [86,62; 87,42]), la diferencia pareada fue de +0,10 puntos porcentuales con intervalo del 95 % de [-0,30; +0,49], que incluye el cero. El criterio congelado de liderato se mantiene en NO-GO porque el límite inferior del adaptador (86,70 %) no supera el 87,42 % de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador en sí; depende del modelo base Inkling-2-Mini, cuyas especificaciones no se detallan en la información proporcionada.
- GPU de entrenamiento: una H200 para 148 pasos de optimizador, según la receta publicada.
- GPU recomendadas para inferencia: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: al ser un artefacto PEFT (`adapter_model.safetensors`), requiere cargarse junto al modelo base mediante la librería `peft`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | SOB Overall | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Checkpoint 74 (este adaptador) | LoRA sobre Inkling-2-Mini | 4.096 (entrenamiento) | 87,12 % [86,70; 87,51] | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (stock) | Modelo base | no disponible | 86,51 % [86,02; 86,96] | según modelo base | Hugging Face |
| GPT-5.4 | Modelo propietario | no disponible | 87,02 % [86,62; 87,42] | propietaria | API |

La comparación con otros adaptadores LoRA de la misma categoría no está disponible en la información proporcionada. El adaptador previo de salida estructurada mencionado en la model card no publica métricas SOB comparables en el texto disponible.

## Limitaciones y advertencias

- El checkpoint 74 no alcanzó el suelo congelado de desarrollo SOB por 0,71 puntos; el criterio de liderato se mantiene en NO-GO.
- Las sondas generales son limitadas: un conjunto aritmético pequeño y 300 ítems de MMLU, insuficientes para conclusiones generales.
- Las puntuaciones oficiales de OCR y transcripción miden extracción estructurada desde texto suministrado, no entrada de imagen o audio real.
- El entrenamiento es solo en inglés; no hay evidencia de comportamiento en otros idiomas.
- La precisión de valor en transcripción es muy baja (20,94 %), por lo que no es fiable para extracción automática de transcripciones sin revisión humana.
- El estudio no estableció un margen formal de equivalencia frente a los modelos comparados.
- Riesgo de alucinación: no cuantificado en la información disponible; se recomienda revisar las salidas antes de uso en producción.
- Sesgos conocidos: no documentados en la información disponible.
- La licencia Apache 2.0 del adaptador convive con los términos del modelo base y su política de uso aceptable, que se aplican al uso del modelo.
- El adaptador depende de una revisión concreta del modelo base; usarlo con otra revisión puede alterar el comportamiento.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/achu-mohith/inkling-mini-sob-checkpoint-74)
- [Modelo base Inkling-2-Mini (revisión fijada)](https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9)
- [Dataset de entrenamiento](https://huggingface.co/datasets/achu-mohith/inkling-mini-sob-gate9c-data)
- [Receta Halo exacta](https://github.com/mohi-devhub/halo/blob/sob/configs/competition/inkling_mini_sob_lora.yaml)
- [Informe del experimento Gate 9c](https://github.com/mohi-devhub/halo/blob/sob/reports/gate9c.md)
- [Resultados completos de la evaluación oficial](https://github.com/mohi-devhub/halo/blob/sob/reports/gate9c.md#full-official-evaluation)
- [Comparación pareada Gate 9d](https://github.com/mohi-devhub/halo/blob/sob/reports/gate9d.md)
- [Comprobación del pipeline (Gate 9d smoke)](https://github.com/mohi-devhub/halo/blob/sob/reports/gate9d-smoke.json)
- [Punto de entrada de reproducción y evaluación](https://github.com/mohi-devhub/halo/blob/sob/competition/SUBMISSION.md)
- [Benchmark SOB publicado](https://interfaze.ai/leaderboards/structured-output-benchmark)
- [Model card del modelo base](https://thinkingmachines.ai/model-card/inkling-2-mini/)
- [Política de uso aceptable del modelo](https://thinkingmachines.ai/model-acceptable-use-policy/)
