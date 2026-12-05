# John7654321/LFM2.5-230M-QAD-Residual-467dd237333b-GGUF

## Resumen

LFM2.5-230M-QAD-Residual es una variante podada y cuantizada del checkpoint LFM2.5-230M de Liquid AI, publicada por el usuario John7654321 en Hugging Face. El modelo parte del checkpoint QAD (quantization-aware distillation) de Liquid AI y aplica una poda estructural de ramas residuales en las capas 8 y 11 (tanto en las proyecciones de salida del mixer como en las proyecciones de salida del feed-forward), ademas de retener un subconjunto fijo de 24.576 filas de la matriz de embedding/output ligada. El resultado es un GGUF de aproximadamente 0,1 GB con pesos Q4_0 en el cuerpo y Q6_K en el embedding/output.

El modelo conserva el tokenizer y la plantilla de chat originales de LFM2.5-230M, y esta disenado para ejecutarse en runtimes compatibles que puedan saltar las ramas residuales eliminadas. La relevancia practica es la de un modelo conversacional extremadamente pequeno (229,7 millones de parametros) orientado a despliegue en entornos con recursos muy limitados, aunque con perdidas funcionales documentadas por el propio autor (tokens raros sin embedding de entrada y con logits de salida nulos).

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card del autor; no se han publicado resultados de benchmarks ni especificaciones detalladas de entrenamiento mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM2.5-230M (con poda de ramas residuales en capas 8 y 11) |
| Parametros totales | 229.693.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuerpo), Q6_K (embedding/output ligado) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una variante podada del checkpoint QAD de LFM2.5-230M de Liquid AI. La poda afecta a las proyecciones de salida del mixer en las capas 8 y 11 (indices basados en cero) y a las proyecciones de salida del feed-forward en esas mismas capas, cuyas escalas se han fijado a cero. Cada rama residual eliminada pasa su entrada directamente, de modo que un runtime compatible puede omitir esas ramas para cualquier entrada. Las proyecciones retenidas conservan los pesos del fine-tune padre.

Ademas, se retiene un subconjunto fijo de 24.576 filas de la matriz de embedding/output ligada en Q6_K; el resto de filas se ha puesto a cero. La seleccion de filas se realizo con texto de entrenamiento independiente, incluyendo formato de chat y tokens de control. Los IDs de token y el tokenizer completo no cambian. El autor indica que el modelo deriva del checkpoint QAD de Liquid AI mediante un fine-tune de multiple-choice e instrucciones, pero no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat, conservando la plantilla de chat original de LFM2.5-230M.
- Fine-tune orientado a multiple-choice e instrucciones, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.
- Limitacion funcional conocida: los tokens fuera del subconjunto de 24.576 filas pierden su embedding de entrada y producen logits de salida nulos.

## Casos de uso

- Chat conversacional en dispositivos con recursos muy limitados: el modelo ocupa aproximadamente 0,1 GB en GGUF, por lo que puede ejecutarse en moviles, Raspberry Pi o navegadores mediante runtimes GGUF ligeros, siempre que el runtime soporte el salto de ramas residuales podadas.
- Clasificacion y respuesta a preguntas de opcion multiple: el fine-tune declarado incluye multiple-choice, lo que lo hace adecuado para tareas de seleccion entre opciones en entornos embebidos.
- Prototipado rapido de asistentes conversacionales: al conservar la plantilla de chat y el tokenizer originales, se puede integrar en pipelines existentes de LFM2.5-230M sin cambios en el preprocesado.
- Generacion de texto de bajo coste en produccion: su tamano reducido permite desplegar muchas instancias en una sola GPU o CPU, con coste energetico minimo.
- Filtrado y etiquetado de texto en lotes: util para tareas de clasificacion simple o generacion de respuestas cortas donde no se requiere alta precision.
- Educacion y experimentacion: sirve como ejemplo de poda estructural y cuantizacion mixta (Q4_0 + Q6_K) para estudiar el impacto de la poda en modelos pequenos.
- Despliegue en entornos air-gapped o de borde: al ser un unico fichero GGUF, se puede distribuir y ejecutar sin dependencias de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_0/Q6_K, dado que el repo ocupa aproximadamente 0,1 GB y el modelo tiene 229,7 millones de parametros.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso GPUs integradas; tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM libre.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes GGUF; es necesario que el runtime soporte el salto de las ramas residuales podadas para obtener el comportamiento previsto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-230M-QAD-Residual (este modelo) | 229,7 M | no disponible | lfm1.0 | GGUF | Hugging Face |
| LiquidAI/LFM2.5-230M-GGUF (modelo base) | 229,7 M | no disponible | lfm1.0 | GGUF | Hugging Face |
| Otros modelos de ~230 M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Poda estructural: las ramas residuales de las capas 8 y 11 estan anuladas; un runtime que no las omita puede producir resultados incorrectos.
- Tokens raros degradados: los tokens fuera del subconjunto de 24.576 filas pierden su embedding de entrada y tienen logits de salida nulos, lo que puede afectar a vocabulario poco frecuente, idiomas minoritarios o tokens de control especificos.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 230 M de parametros, la fiabilidad factua es limitada.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: LFM Open License v1.0 (lfm1.0); es necesario revisar los terminos para uso comercial.
- Caveat para produccion: el autor no documenta evaluaciones de calidad tras la poda; se recomienda validar el modelo en la tarea concreta antes de desplegarlo.
- Repo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-Residual-467dd237333b-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Checkpoint QAD upstream: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/tree/main/qad
- Licencia LFM Open License v1.0: incluida en el repositorio (fichero LICENSE)
