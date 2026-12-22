# Ambamir/qwen3.5-4b-iranian-legal-epoch2-GGUF

## Resumen

`Ambamir/qwen3.5-4b-iranian-legal-epoch2-GGUF` es una distribucion en formato GGUF de un modelo de lenguaje de 4.326.350.848 parametros (~4,3B) derivado de Qwen 3.5 (4B) y ajustado mediante LoRA sobre documentacion y sentencias judiciales iranies. Lo publica el usuario Ambamir en Hugging Face y esta pensado para ejecucion local en CPU y GPU de gama baja mediante Ollama, LM Studio y llama.cpp.

El ajuste se realizo durante 2 epocas completas (2.016 pasos) sobre un corpus de 8.314 expedientes y decisiones judiciales iranies, incorporando etiquetas think para forzar un razonamiento analitico previo a la respuesta. El modelo resultante, bautizado como "Hokman" en la model card, esta especializado en derecho irani y responde en persa (farsi).

Su relevancia practica radica en que empaqueta un modelo juridico especializado en cuantizaciones Q4_K_M (~2,4 GB) y Q8_0 (~4,2 GB), lo que permite desplegarlo en equipos personales sin GPU dedicada de gran capacidad, algo poco habitual en modelos de dominio legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5), ajuste LoRA sobre base Qwen 3.5 4B |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 y F16 (proyector multimodal `F16-mmproj`) |
| Idiomas soportados | persa (farsi, `fa`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen 3.5 en su variante de 4B parametros y se adapta mediante LoRA (se referencia Unsloth en las etiquetas, lo que sugiere uso de esa libreria para el ajuste eficiente). El entrenamiento cubre 2 epocas completas, equivalentes a 2.016 pasos, sobre un conjunto de 8.314 casos y sentencias judiciales iranies documentadas.

La innovacion principal del ajuste es la inclusion de etiquetas think en el formato de entrenamiento: el modelo genera un bloque de razonamiento analitico antes de la respuesta final, lo que en la model card se asocia a un comportamiento de "modo pensamiento". La distribucion GGUF incluye ademas un proyector multimodal `F16-mmproj.gguf` (~1,4 GB) compatible con el ecosistema Qwen, aunque la model card no detalla que modalidades cubre ese proyector ni si se entreno con datos de vision.

## Capacidades

- Generacion de texto en persa orientada al dominio juridico irani.
- Razonamiento analitico previo a la respuesta mediante etiquetas think.
- Interpretacion y analisis de normativa, sentencias y expedientes judiciales de Iran.
- Capacidad conversacional multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con el ecosistema Ollama (ejecucion directa con `ollama run hf.co/...`).
- Soporte de proyector multimodal `F16-mmproj.gguf` compatible con Qwen (alcance no detallado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues distintas del persa: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia juridica en persa para consultas sobre normativa irani: el modelo puede responder preguntas sobre legislacion y procedimientos gracias a su ajuste sobre 8.314 casos judiciales reales, con un modo de razonamiento visible que ayuda a auditar la respuesta.
- Analisis de expedientes y sentencias: dado su entrenamiento en decisiones judiciales iranies, es adecuado para resumir o clasificar documentos legales en persa en un entorno local.
- Despliegue en despachos y entornos con requisitos de privacidad: al ejecutarse en local via Ollama o llama.cpp con cuantizacion Q4_K_M (~2,4 GB), permite procesar documentacion confidencial sin enviar datos a servicios en la nube.
- Prototipado de asistentes legales en aplicaciones web: la etiqueta `endpoints_compatible` del Hub indica que puede servirse a traves de endpoints compatibles con la API de Hugging Face, facilitando integraciones rapidas.
- Educacion y formacion juridica: el bloque de razonamiento think permite mostrar al usuario el proceso de analisis antes de la conclusion, util en contextos docentes.
- Evaluacion comparativa de modelos especializados: sirve como referencia para medir el efecto de un ajuste LoRA de dominio sobre una base Qwen 3.5 4B en tareas legales en persa.
- Generacion de borradores de escritos o respuestas legales en persa: con temperatura recomendada de 0,3 y top_p de 0,9 (segun el Modelfile de ejemplo), el modelo produce respuestas mas deterministas y documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (segun la model card):
  - `Q4_K_M`: ~2,4 GB de fichero, 4 a 6 GB de RAM recomendados.
  - `Q8_0`: ~4,2 GB de fichero, 8 a 10 GB de RAM recomendados.
  - `F16-mmproj`: ~1,4 GB adicionales para el proyector multimodal.
- GPU recomendadas: no se especifican modelos concretos; el autor enfatiza ejecucion en CPU y GPU de baja capacidad.
- Cabe en GPU consumer: si, en tarjetas con 6-8 GB de VRAM o superiores usando Q4_K_M o Q8_0 respectivamente; tambien en CPU.
- Opciones de despliegue: Ollama (ejecucion directa desde el Hub), LM Studio, llama.cpp y endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ambamir/qwen3.5-4b-iranian-legal-epoch2-GGUF | ~4,3B | no disponible | Derecho irani, persa | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen 3.5 4B (base) | ~4B | no disponible | Generalista | no disponible | no disponible en la informacion |
| Ambamir/qwen3.5-4b-iranian-legal-lora-epoch2 (LoRA) | ~4,3B (base) | no disponible | Derecho irani, persa | Apache 2.0 | Pesos LoRA en Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos legales en persa en la informacion proporcionada para una comparativa cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se centra en derecho irani y el idioma persa; el rendimiento fuera de ese dominio o en otros idiomas no esta documentado.
- Riesgo de alucinacion juridica: como cualquier modelo de lenguaje ajustado, puede generar citas normativas o sentencias inexistentes; no debe usarse como sustituto de asesoramiento legal profesional.
- Sesgos potenciales derivados del corpus de entrenamiento (8.314 casos judiciales iranies), cuya composicion y cobertura no se detallan.
- La longitud de contexto no esta declarada en la ficha, por lo que no se puede garantizar el manejo de documentos largos.
- El proyector multimodal `F16-mmproj.gguf` se distribuye sin documentacion sobre sus capacidades reales tras el ajuste LoRA.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso legal del modelo recae en el usuario.
- Modelo con escasa adopcion publica (773 descargas, 0 likes en el momento de la consulta), sin evaluaciones independientes conocidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Ambamir/qwen3.5-4b-iranian-legal-epoch2-GGUF
- Repositorio LoRA base (epoch 2): https://huggingface.co/Ambamir/qwen3.5-4b-iranian-legal-lora-epoch2
- Perfil del autor: https://huggingface.co/Ambamir
