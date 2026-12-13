# achu-mohith/inkling-mini-sob-checkpoint-74

## Resumen

Inkling 2 Mini SOB checkpoint 74 es un adaptador LoRA de tipo PEFT publicado por el usuario achu-mohith sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo, sino de un artefacto de entrenamiento (`adapter_model.safetensors`) que modifica únicamente las capas de atención del modelo base mediante un adaptador de rango 16. Su propósito declarado es participar en la competición White Circle Halo y mejorar la precisión en extracción estructurada (structured output) sin degradar el razonamiento nativo del modelo base.

El adaptador se entrenó con la receta Halo sobre una sola GPU H200 durante una época (148 pasos de optimizador), partiendo de la revisión fija `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9` del modelo base. Los datos de entrenamiento combinan 1.941 elementos de texto SOB filtrados, 1.059 trazas de razonamiento verificadas del modelo stock y 529 conversaciones generales de OpenAssistant, con secuencias empaquetadas de hasta 4.096 tokens.

Es relevante ahora porque demuestra una técnica de ajuste fino ligero para recuperar capacidades de razonamiento (etiquetas think) que se pierden al entrenar adaptadores de salida estructurada, y porque publica una evaluación comparativa con intervalos de confianza bootstrap frente a modelos propietarios como GPT-5.4 en el benchmark SOB (Structured Output Benchmark).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer del modelo base Inkling-2-Mini; adaptador de atención de rango 16, alpha 32, dropout 0 |
| Parámetros totales | no disponible (solo se publica el adaptador; el recuento del modelo base no figura en la información) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la ficha del adaptador; el entrenamiento usó secuencias empaquetadas de hasta 4.096 tokens |
| Tipos de cuantización | no disponible (el artefacto se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (se aplican además los términos y la política de uso aceptable del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 con alpha 32 y dropout cero sobre las capas de atención del modelo base Inkling-2-Mini, que según la model card opera con "tres pasadas" (three passes). El entrenamiento se realizó con la herramienta Halo en una sola GPU H200 durante una época, lo que equivale a 148 pasos de optimizador, con semilla 90902, tasa de aprendizaje inicial de 0,00005, schedule coseno y secuencias empaquetadas de hasta 4.096 tokens.

El conjunto de entrenamiento contiene 3.529 filas: 1.941 elementos de texto SOB cribados, 1.059 trazas de razonamiento verificadas del modelo stock y 529 conversaciones generales de OpenAssistant. La innovación técnica destacable es la mezcla de trazas de razonamiento verificadas dentro del SFT para restaurar el pensamiento nativo (etiquetas think) que un adaptador previo de salida estructurada había suprimido: según la model card, el adaptador anterior producía pensamiento nativo en solo 4 de 50 pruebas matemáticas y resolvía 5, mientras que el checkpoint 74 recuperó pensamiento nativo en 49 de 50 y 49 respuestas correctas.

## Capacidades

- Generación de texto en inglés con soporte de razonamiento nativo (etiquetas think) cuando se solicita.
- Extracción estructurada de valores en texto (SOB text value accuracy) y en OCR (SOB OCR value accuracy) a partir de texto suministrado.
- Extracción estructurada de transcripciones de reuniones (SOB transcript value accuracy).
- Razonamiento matemático básico (50 pruebas aritméticas en la evaluación).
- Conocimiento general evaluado mediante MMLU (300 ítems).
- Conversación general, gracias a la mezcla de datos de OpenAssistant.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio; la model card indica explícitamente que los resultados no cubren entrada de imagen ni audio en bruto.

## Casos de uso

- Extracción de campos estructurados en documentos textuales: el adaptador mejora la precisión de valores en texto SOB (82,36% frente a 82,96% del stock, dentro del intervalo) y puede integrarse en pipelines de parsing de formularios y contratos donde se requiera salida JSON validada.
- Procesamiento de OCR post-procesado: con una precisión de 61,61% en valores OCR frente al 56,55% del modelo stock, es adecuado para tareas de normalización de texto extraído por OCR antes de su validación humana.
- Resumen estructurado de transcripciones de reuniones: aunque la precisión es baja (20,94%), puede usarse como primer paso en un flujo con revisión humana para extraer acuerdos y asistentes de transcripciones.
- Asistente conversacional en inglés con razonamiento visible: al recuperar las etiquetas think en 49 de 50 pruebas, sirve para prototipos donde se necesita auditar el razonamiento intermedio del modelo.
- Evaluación comparativa de técnicas de ajuste: el checkpoint y su receta reproducible (148 pasos, semilla y datos publicados) permiten reproducir experimentos de LoRA sobre modelos de razonamiento para investigación en ajuste fino eficiente.
- Filtrado y clasificación de contenido estructurado en inglés: los 1.941 elementos SOB cribados y la mezcla con datos generales permiten usarlo en tareas de etiquetado y normalización dentro de dominios acotados.
- Prototipado en una sola GPU: al ser un adaptador LoRA de bajo rango sobre un modelo Mini, se puede cargar junto al modelo base en hardware de una sola GPU para pruebas de concepto.

## Benchmarks y rendimiento

| Medida | Stock Mini | Checkpoint 74 |
|---|---:|---:|
| SOB Overall oficial | 86,51% [86,02; 86,96] | 87,12% [86,70; 87,51] |
| SOB text value accuracy | 82,96% [82,21; 83,67] | 82,36% [81,58; 83,14] |
| SOB OCR value accuracy | 56,55% [51,89; 60,87] | 61,61% [57,56; 65,53] |
| SOB transcript value accuracy | 20,45% [17,05; 24,05] | 20,94% [17,22; 24,83] |
| Math correct | 50/50 [100,00; 100,00] | 49/50 [94,00; 100,00] |
| MMLU correct | 223/300 [69,33; 79,33] | 233/300 [73,00; 82,33] |

Los corchetes muestran intervalos de confianza bootstrap al 95% en porcentaje. La evaluación oficial SOB usó pensamiento desactivado en los 5.324 ítems; las pruebas de matemáticas y MMLU usaron pensamiento activado. Frente a GPT-5.4 (87,02% [86,62; 87,42]), la diferencia emparejada fue de +0,10 puntos porcentuales con intervalo del 95% de [-0,30; +0,49], que incluye cero. La afirmación de liderazgo congelado queda en NO-GO porque el límite inferior del adaptador (86,70%) está 0,72 puntos por debajo del límite superior de GPT-5.4 (87,42%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; depende del modelo base Inkling-2-Mini, cuyo tamaño no se publica en esta ficha.
- GPU recomendadas: el entrenamiento se realizó en una sola NVIDIA H200; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible (el adaptador LoRA es pequeño, pero el modelo base determina el requisito real).
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, se carga con la librería `peft` junto al modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | SOB Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini SOB checkpoint 74 | Adaptador LoRA sobre Inkling-2-Mini | no disponible | 87,12% [86,70; 87,51] | Apache 2.0 | Hugging Face (adaptador) |
| Inkling-2-Mini stock | Modelo base completo | no disponible | 86,51% [86,02; 86,96] | según modelo base | Hugging Face |
| GPT-5.4 | Modelo propietario | no disponible | 87,02% [86,62; 87,42] | propietaria | API |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint 74 no alcanzó el suelo congelado de desarrollo SOB por 0,71 puntos porcentuales.
- Las pruebas generales se limitan a un conjunto aritmético pequeño y 300 ítems de MMLU, por lo que la evidencia estadística es limitada.
- Las puntuaciones oficiales de OCR y transcripción miden extracción estructurada a partir de texto suministrado, no entrada de imagen o audio en bruto.
- El entrenamiento usa material en inglés y los resultados no cubren casos de razonamiento no relacionados.
- El estudio no estableció un margen formal de equivalencia, por lo que la comparación con GPT-5.4 no permite afirmar superioridad.
- Riesgo de alucinación no cuantificado en la información disponible; se recomienda revisar las salidas generadas antes de su uso en producción.
- Se aplican los términos del modelo base y su política de uso aceptable, además de la licencia Apache 2.0 del adaptador.
- La precisión en transcripciones (20,94%) es baja y no apta para uso autónomo sin verificación humana.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/achu-mohith/inkling-mini-sob-checkpoint-74)
- [Modelo base fijado](https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9)
- [Dataset de entrenamiento](https://huggingface.co/datasets/achu-mohith/inkling-mini-sob-gate9c-data)
- [Receta Halo exacta](https://github.com/mohi-devhub/halo/blob/sob/configs/competition/inkling_mini_sob_lora.yaml)
- [Informe Gate 9c](https://github.com/mohi-devhub/halo/blob/sob/reports/gate9c.md)
- [Resultados medidos (Gate 9c)](https://github.com/mohi-devhub/halo/blob/sob/reports/gate9c.md#full-official-evaluation)
- [Comparación emparejada (Gate 9d)](https://github.com/mohi-devhub/halo/blob/sob/reports/gate9d.md)
- [Comprobación del pipeline (Gate 9d smoke)](https://github.com/mohi-devhub/halo/blob/sob/reports/gate9d-smoke.json)
- [Puntuaciones de desarrollo congeladas](https://github.com/mohi-devhub/halo/blob/sob/reports/gate9c-selection.json)
- [Punto de entrada de reproducción y evaluación](https://github.com/mohi-devhub/halo/blob/sob/competition/SUBMISSION.md)
- [Benchmark SOB publicado](https://interfaze.ai/leaderboards/structured-output-benchmark)
- [Model card del modelo base](https://thinkingmachines.ai/model-card/inkling-2-mini/)
- [Política de uso aceptable del modelo](https://thinkingmachines.ai/model-acceptable-use-policy/)
