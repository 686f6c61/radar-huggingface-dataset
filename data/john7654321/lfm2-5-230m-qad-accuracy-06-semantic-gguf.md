# John7654321/LFM2.5-230M-QAD-accuracy-06-semantic-GGUF

## Resumen

LFM2.5-230M-QAD-accuracy-06-semantic-GGUF es una derivacion cuantizada del checkpoint LFM2.5-230M de Liquid AI, publicada por el usuario John7654321 en Hugging Face. No se trata de un modelo original ni de un lanzamiento oficial de Liquid AI, sino de un fine-tune con adaptadores LoRA sobre el checkpoint QAD (quantization-aware distillation) del modelo base, fusionado y posteriormente exportado a formato GGUF con cuantizacion Q4_0 en el cuerpo y Q6_K en el embedding y la cabeza de salida. El modelo resultante tiene 229.693.184 parametros y esta orientado a generacion de texto conversacional y a tareas de eleccion multiple e instrucciones.

El modelo parte de la familia LFM2.5 de Liquid AI, disenada para despliegue eficiente en dispositivos con recursos limitados. El autor indica que el adaptador LoRA actualiza las proyecciones del cuerpo del transformer y que la normalizacion final incorpora una ganancia fija de salida de cuatro, lo que agudiza las probabilidades de token. Esta modificacion es relevante porque altera la distribucion de salida respecto al modelo original y puede afectar a la calibracion y a la diversidad de las respuestas.

Su relevancia practica es limitada pero concreta: ofrece un modelo de 230 millones de parametros en un unico fichero GGUF de aproximadamente 0,1 GB, lo que permite ejecutarlo en CPU o en GPUs de gama baja con llama.cpp u Ollama. Es util para experimentacion con modelos pequenos, prototipado rapido y tareas de clasificacion o eleccion multiple donde el coste computacional es critico. No obstante, al ser un derivado no oficial, su validacion queda en manos del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LFM2.5-230M, sin detalle adicional disponible) |
| Parametros totales | 229.693.184 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (cuerpo), Q6_K (embedding y cabeza de salida) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en el checkpoint LFM2.5-230M de Liquid AI en su variante QAD (quantization-aware distillation), un proceso en el que el modelo se entrena teniendo en cuenta la cuantizacion posterior para reducir la perdida de calidad. Sobre esa base, el autor aplico un adaptador LoRA que modifica las proyecciones del cuerpo del transformer y fusiono los pesos resultantes. La normalizacion final incluye una ganancia fija de salida de cuatro, un ajuste que incrementa la nitidez de la distribucion de probabilidades de token y que no forma parte del modelo original.

El entrenamiento se realizo con ejemplos de eleccion multiple e instrucciones, con seleccion del checkpoint sobre una particion de validacion separada. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La exportacion a GGUF conserva el tokenizador y la plantilla de chat originales del modelo base, y combina pesos Q4_0 en el cuerpo con Q6_K en el embedding y la cabeza de salida para preservar mejor la calidad en las capas mas sensibles.

## Capacidades

- Generacion de texto conversacional en formato de chat, con plantilla compatible con el modelo base.
- Respuesta a preguntas de eleccion multiple, tarea para la que fue especificamente ajustado.
- Seguimiento de instrucciones basicas derivado del fine-tune.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Clasificacion y eleccion multiple automatizada: el ajuste especifico sobre ejemplos de multiple-choice permite usar el modelo para responder preguntas cerradas con opciones, util en encuestas, tests o etiquetado de datos a bajo coste.
- Prototipado de asistentes conversacionales: al ser un GGUF de 0,1 GB, permite montar un chatbot basico en local con llama.cpp u Ollama para validar flujos de conversacion antes de escalar a modelos mayores.
- Filtrado y enrutado de consultas: un modelo de 230M puede actuar como clasificador previo que decida a que modelo mayor derivar una peticion, reduciendo coste en pipelines de atencion al cliente.
- Experimentacion educativa: sirve para estudiar el efecto de la cuantizacion QAD, la fusion de LoRA y la ganancia de salida sobre la calidad de las respuestas en un modelo pequeno y manejable.
- Generacion de texto en dispositivos con recursos limitados: su tamano permite ejecucion en CPU, Raspberry Pi o telefonos, para tareas de autocompletado o generacion de respuestas cortas sin conexion.
- Evaluacion de derivados no oficiales: util para investigadores que quieran medir como afectan los fine-tunes comunitarios y las cuantizaciones agresivas al rendimiento respecto al modelo base de Liquid AI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con la cuantizacion Q4_0/Q6_K incluida (fichero de aproximadamente 0,1 GB mas overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090) e incluso en GPUs integradas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia tipo Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera baja latencia en CPU y muy alta en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M-QAD-accuracy-06-semantic-GGUF | 229,7M | no disponible | lfm1.0 | GGUF | Derivado comunitario con LoRA y ganancia de salida |
| LiquidAI/LFM2.5-230M-GGUF (base) | 229,7M | no disponible | lfm1.0 | GGUF | Modelo original de Liquid AI, sin fine-tune comunitario |
| Otros modelos de ~200-300M (p. ej. Qwen2.5-0.5B, SmolLM2-360M) | 360-500M | variable | variable | safetensors, GGUF | Alternativas de tamano similar; datos de rendimiento no disponibles en esta ficha |

La comparacion cuantitativa con alternativas no puede realizarse porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- Modelo derivado no oficial: no esta validado ni respaldado por Liquid AI; el autor es un usuario individual y la calidad del fine-tune no esta auditada.
- La ganancia fija de salida de cuatro altera la distribucion de probabilidades y puede reducir la diversidad de las respuestas o aumentar la confianza en tokens incorrectos.
- Riesgo de alucinacion elevado por el tamano reducido (230M) y por el ajuste sobre eleccion multiple, que puede sesgar las respuestas hacia formatos cerrados.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del ingles.
- Longitud de contexto no especificada; no se recomienda su uso en tareas que requieran ventanas largas.
- Licencia lfm1.0 (LFM Open License v1.0): es necesario revisar sus terminos antes de uso comercial, ya que impone condiciones especificas sobre atribucion y uso.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a alternativas.
- Fecha de creacion futura (2026-12-01) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-accuracy-06-semantic-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
- Checkpoint QAD original: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF/tree/main/qad
- Licencia LFM Open License v1.0: incluida en el fichero LICENSE del repositorio
