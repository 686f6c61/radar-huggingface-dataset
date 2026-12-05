# John7654321/LFM2.5-230M-QAD-Residual-2451ad059a13-GGUF

## Resumen

Este repositorio contiene una versión modificada y cuantizada del modelo LFM2.5-230M de Liquid AI, publicada por el usuario John7654321. Se trata de un artefacto GGUF derivado del checkpoint QAD (quantization-aware distillation) original, al que se le han aplicado dos transformaciones adicionales: una poda estructural de ramas residuales en determinadas capas y una reducción del vocabulario de salida a un subconjunto fijo de 12.288 filas. El resultado es un modelo de generación de texto conversacional de pequeño tamaño, pensado para ejecución eficiente en entornos con recursos limitados.

El modelo conserva el tokenizer y la plantilla de chat del modelo base, así como las dimensiones de embedding de entrada, pero introduce matrices de salida parcialmente anuladas: las filas del output head fuera del subconjunto seleccionado producen logits cero, lo que implica que el modelo solo puede generar tokens pertenecientes a ese vocabulario reducido. Las proyecciones de salida del mixer en las capas 8 y 11, y las proyecciones de salida del feed-forward en esas mismas capas, tienen escalas a cero, de modo que las ramas residuales correspondientes se comportan como conexiones identidad.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo entrenado desde cero, sino de una variante podada y cuantizada de un modelo existente, publicada sin métricas de evaluación ni documentación sobre el impacto de las modificaciones en la calidad. El interés principal reside en el análisis técnico de la poda aplicada y en las precauciones que un desarrollador debe tomar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM2.5 (modelo base LiquidAI/LFM2.5-230M), con poda de ramas residuales en capas 8 y 11 |
| Parametros totales | 296.802.048 (según safetensors del modelo base; el GGUF podado no reporta recuento propio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 para el cuerpo, Q6_K para embeddings de entrada y output head |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (fichero LFM2.5-230M-QAD-Speed-Q4_0.gguf) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-230M es un transformer de pequeño tamaño desarrollado por Liquid AI, del que este repositorio hereda la arquitectura general, el tokenizer y la plantilla de chat. Sobre ese checkpoint QAD, el autor aplica una poda estructural: las proyecciones de salida del mixer en las capas 8 y 11, así como las proyecciones de salida del feed-forward en esas mismas capas, tienen escalas a cero, por lo que las ramas residuales correspondientes se comportan como conexiones identidad y pueden omitirse en tiempo de inferencia con un runtime compatible.

Adicionalmente, el output head se reduce a un subconjunto fijo de 12.288 filas seleccionadas mediante texto de entrenamiento independiente que incluye formato de chat y tokens de control; las filas restantes se anulan, de modo que los tokens omitidos producen logits cero. No se documenta en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; tampoco se detalla el procedimiento de destilación con cuantización del checkpoint QAD original más allá de la referencia al repositorio upstream. La innovación técnica destacable es precisamente la combinación de poda de ramas residuales y reducción del vocabulario de salida para acelerar la inferencia, aunque no se aportan mediciones de latencia ni de throughput que respalden la ganancia.

## Capacidades

- Generación de texto conversacional, heredada del fine-tune de instrucciones del modelo base.
- Soporte de formato de chat mediante la plantilla original del tokenizer de LFM2.5.
- Generación restringida al subconjunto de 12.288 tokens del output head; los tokens fuera de ese conjunto no pueden generarse.
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling / function calling: no documentado.
- Razonamiento multi-paso y uso como agente: no documentado.
- Modo thinking, visión o audio: no documentado.

## Casos de uso

- Prototipado de chatbots ligeros en local: el tamaño reducido del GGUF (0,2 GB) permite cargar el modelo en entornos con poca memoria y probar flujos conversacionales básicos antes de migrar a un modelo mayor.
- Experimentación con técnicas de poda: sirve como caso de estudio para investigar el impacto de anular ramas residuales y reducir el vocabulario de salida en la calidad de generación.
- Inferencia en dispositivos de borde: la cuantización Q4_0 del cuerpo y el reducido número de parámetros lo hacen candidato para ejecución en CPU o GPUs de gama baja, siempre que el vocabulario truncado sea suficiente para la tarea.
- Generación de respuestas acotadas a un dominio cerrado: si los tokens necesarios para la tarea están dentro del subconjunto de 12.288 filas, puede usarse para plantillas de respuesta o clasificación generativa.
- Pruebas de compatibilidad de runtimes GGUF: útil para validar si un runtime concreto soporta la omisión de ramas residuales con escalas a cero.
- Benchmarking de artefactos derivados: permite comparar el rendimiento de una variante podada frente al modelo base original en tareas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_0, dado el tamaño del repositorio (0,2 GB) y los 296,8 M de parámetros del modelo base.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; también es viable en CPU.
- Cabe en GPU consumer: sí, en modelos como GTX 1650, RTX 3050, RTX 4060 o superiores, así como en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían conversión.
- Latencia y throughput estimados: no disponibles; la model card no aporta mediciones pese al nombre "Speed" del fichero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| John7654321/LFM2.5-230M-QAD-Residual (este) | 296,8 M (base) | no disponible | lfm1.0 | GGUF Q4_0/Q6_K | Poda de ramas residuales y vocabulario de salida reducido |
| LiquidAI/LFM2.5-230M-GGUF | 296,8 M | no disponible | lfm1.0 | GGUF | Modelo base sin poda; referencia directa |
| Otros modelos de ~250-300 M (p. ej. variantes pequeñas de Qwen o SmolLM) | ~250-300 M | variable | variable | GGUF, safetensors | Alternativas de tamaño comparable; datos concretos no disponibles en la información proporcionada |

## Limitaciones y advertencias

- El vocabulario de salida está truncado a 12.288 tokens; cualquier token fuera de ese subconjunto produce logits cero, lo que puede degradar gravemente la calidad en tareas que requieran vocabulario amplio o idiomas distintos del cubierto por la selección.
- La poda de ramas residuales en las capas 8 y 11 altera el comportamiento del modelo respecto al original; no se aportan evaluaciones del impacto en calidad.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin información sobre su dataset de entrenamiento, los sesgos del original se heredan sin cuantificar.
- Riesgo de alucinación: no evaluado; en modelos de este tamaño es habitual, pero no hay datos específicos.
- Restricciones de licencia: la LFM Open License v1.0 puede imponer condiciones para uso comercial; debe revisarse el fichero LICENSE del repositorio antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día, sin validación comunitaria.
- No hay garantía de que los runtimes GGUF estándar omitan correctamente las ramas con escalas a cero; es necesario verificar el comportamiento en el runtime elegido.
- No se dispone de información sobre longitud de contexto ni idiomas soportados, lo que limita la planificación de despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-Residual-2451ad059a13-GGUF
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Checkpoint QAD upstream: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/tree/main/qad
- Licencia LFM Open License v1.0: fichero LICENSE del repositorio
