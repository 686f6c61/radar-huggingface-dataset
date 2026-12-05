# John7654321/LFM2.5-230M-QAD-Residual-32243bcc9d7e-GGUF

## Resumen

LFM2.5-230M-QAD-Residual es una variante podada y cuantizada del checkpoint LFM2.5-230M de Liquid AI, publicada por el usuario John7654321 en Hugging Face. El modelo parte del checkpoint QAD (quantization-aware distillation) de Liquid AI y aplica una poda estructural de ramas residuales en las capas 8 y 11, ademas de una reduccion del vocabulario de salida a un subconjunto fijo de 8.192 filas. El resultado es un fichero GGUF de aproximadamente 0,2 GB con pesos Q4_0 en el cuerpo y tensores Q6_K separados para embeddings de entrada y cabeza de salida.

La relevancia de esta publicacion es fundamentalmente experimental: demuestra una tecnica de compresion agresiva sobre un modelo pequeno (296.802.048 parametros reales en safetensors) manteniendo el tokenizador y la plantilla de chat originales. No obstante, se trata de un artefacto derivado sin descargas ni validacion comunitaria, con una licencia heredada LFM Open License v1.0 y sin resultados de evaluacion publicados.

El modelo conserva la arquitectura del LFM2.5-230M original, orientada a generacion de texto conversacional en dispositivos con recursos limitados. La poda de ramas residuales y la truncacion del vocabulario de salida implican que un runtime compatible debe saltar explicitamente esas ramas y que los tokens omitidos produciran logits cero, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM2.5-230M (base LiquidAI/LFM2.5-230M-GGUF) |
| Parametros totales | 296.802.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuerpo), Q6_K (embeddings de entrada y cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |
| Tamano del repo | 0,2 GB |
| Fichero principal | LFM2.5-230M-QAD-Speed-Q4_0.gguf |
| SHA-256 | 32243bcc9d7e3c7d66397831d3bd52f66eca620ee875ef796a35f27f58d106e3 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM2.5-230M de Liquid AI, un transformer pequeno optimizado para inferencia en el borde. Sobre ese checkpoint QAD, el autor aplica una poda estructural: las proyecciones de salida del mixer en las capas 8 y 11 (indexacion desde cero) y las proyecciones de salida del feed-forward en esas mismas capas tienen escalas a cero. Cada rama residual eliminada pasa su entrada directamente, de modo que un runtime compatible puede omitir esas ramas para cualquier entrada. Las proyecciones retenidas conservan los pesos del fine-tune padre.

Adicionalmente, se trunca la matriz de salida a un subconjunto fijo de 8.192 filas; el resto se rellena con ceros. La seleccion de filas se hizo con texto de entrenamiento independiente, incluyendo formato de chat y tokens de control. Se preservan todas las filas del embedding de entrada original y el tokenizador completo con sus IDs. El autor indica que el modelo deriva de un fine-tune de instrucciones y eleccion multiple sobre el checkpoint QAD, aunque no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla y tokenizador originales preservados.
- Respuesta a instrucciones y a preguntas de eleccion multiple, segun el fine-tune declarado por el autor.
- Soporte de tokens de control y formato de chat en la seleccion del vocabulario de salida retenido.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y uso como agente: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales en dispositivos de bajos recursos: el fichero de 0,2 GB en Q4_0 permite cargar el modelo en moviles, Raspberry Pi o navegadores mediante runtimes GGUF, adecuado para demos de chat sin infraestructura GPU.
- Pruebas de tecnicas de poda y cuantizacion: util como caso de estudio reproducible de poda de ramas residuales y truncacion de vocabulario de salida sobre un checkpoint QAD, comparando comportamiento frente al modelo base.
- Evaluacion de runtimes GGUF personalizados: sirve para validar si un runtime respeta correctamente las escalas a cero y omite las ramas residuales podadas, ya que un runtime no compatible produciria salidas incorrectas.
- Generacion de texto offline en entornos sin conectividad: al caber en memoria de dispositivos embebidos, puede emplearse para tareas de autocompletado o respuestas cortas en aplicaciones de campo.
- Filtrado y clasificacion de texto ligera: con la cabeza de salida truncada a 8.192 filas, puede adaptarse a tareas de eleccion entre opciones limitadas si los tokens relevantes estan dentro del subconjunto retenido.
- Educacion e investigacion sobre compresion de modelos: material para estudiar el impacto de la truncacion de vocabulario en la calidad de generacion y en la perplejidad resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_0 con el fichero de 0,2 GB; suficiente para ejecucion en CPU.
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de memoria libre; tambien valido en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante) e incluso en dispositivos integrados.
- Opciones de despliegue: llama.cpp y runtimes GGUF compatibles; Ollama si acepta el fichero; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M-QAD-Residual (este) | 296.802.048 | no disponible | LFM Open License v1.0 | GGUF Q4_0/Q6_K | Poda de ramas residuales y vocabulario de salida truncado a 8.192 filas |
| LiquidAI/LFM2.5-230M-GGUF (base) | ~230M (nominal) | no disponible | LFM Open License v1.0 | GGUF | Checkpoint original sin poda; referencia directa |
| Modelos de ~250M en GGUF (p. ej. variantes TinyLlama/Qwen pequeños) | variable | variable | variable | GGUF | Alternativas de tamano similar; datos concretos no disponibles en esta ficha |

## Limitaciones y advertencias

- La poda de ramas residuales en las capas 8 y 11 exige un runtime que omita esas ramas; un runtime estandar que no lo haga producira resultados incorrectos.
- La cabeza de salida solo conserva 8.192 filas; los tokens omitidos generan logits cero, lo que puede degradar la generacion en dominios que requieran vocabulario fuera de ese subconjunto.
- No hay resultados de benchmarks ni validacion independiente; el modelo tiene 0 descargas y 0 likes en el momento de la ficha.
- Riesgo de alucinacion inherente a un modelo de 230M de parametros, agravado por la truncacion del vocabulario.
- Sesgos conocidos: no documentados, pero heredados del corpus de entrenamiento del modelo base.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue equilibrado.
- Licencia LFM Open License v1.0: revisar las condiciones de uso comercial antes de desplegar en produccion.
- Fecha de creacion del repositorio (2026-12-05) y ausencia de mantenimiento posterior; considerar el artefacto como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-Residual-32243bcc9d7e-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Checkpoint QAD upstream: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/tree/main/qad
- Licencia LFM Open License v1.0: incluida como LICENSE en el repositorio del modelo
