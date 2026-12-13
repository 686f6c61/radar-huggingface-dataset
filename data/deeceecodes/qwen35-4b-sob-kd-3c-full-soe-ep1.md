# deeceecodes/qwen35-4b-sob-kd-3c-full-soe-ep1

## Resumen

qwen35-4b-sob-kd-3c-full-soe-ep1 es un checkpoint fusionado en BF16 del modelo Qwen/Qwen3.5-4B, publicado por el usuario de Hugging Face deeceecodes. No se trata de un modelo preentrenado desde cero, sino de un ajuste fino (fine-tuning) sobre la base Qwen3.5-4B, orientado a generacion de salida estructurada (structured output) y a tareas conversacionales con plantilla de chat de razonamiento siempre activa. El autor lo describe como el resultado de la ejecucion 3C de un pipeline que combina "Consolidated Adaptive Thinking", destilacion de conocimiento (KD) desde un modelo denominado Qwen4 con top-32, y SFT sobre ground truth.

El modelo tiene 4.539.265.536 parametros totales segun los pesos en safetensors, lo que lo situa en la categoria de modelos pequenos (aproximadamente 4,5B), adecuados para despliegue en hardware de consumo y para tareas de inferencia de baja latencia. Su pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla la arquitectura de vision ni los datos multimodales empleados.

La relevancia de esta ficha es limitada: se trata de un checkpoint de investigacion con cero descargas y cero likes en el momento de la consulta, sin licencia declarada, sin idiomas declarados y sin resultados de benchmarks publicados. Es util como referencia para quienes sigan el ecosistema de ajustes finos sobre Qwen3.5, pero no debe considerarse un modelo listo para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 4.539.265.536 (aprox. 4,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5B parametros. El checkpoint publicado es una fusion (merge) en BF16 de un ajuste fino, no un modelo entrenado desde cero. El autor describe el proceso como "Consolidated Adaptive Thinking + Top-32 Qwen4 KD + GT SFT (Run 3C, +1x SOE, full multiwoz22+tatqa low_2048 KD, Epoch 1)".

De esa descripcion se deduce lo siguiente: se aplico SFT (supervised fine-tuning) sobre ground truth, combinado con destilacion de conocimiento desde un modelo denominado Qwen4 con seleccion top-32 (probablemente destilacion de logits o de distribuciones sobre las 32 clases mas probables). Los datasets mencionados son MultiWOZ 2.2 (dialogo orientado a tareas) y TAT-QA (razonamiento numerico sobre tablas y texto), con una configuracion "low_2048" que sugiere truncamiento o ventana de 2048 tokens durante el entrenamiento. Se menciona tambien "+1x SOE" y "Epoch 1", lo que indica una sola epoca y un componente adicional no detallado (SOE). La plantilla de chat emplea etiquetas think siempre abiertas, es decir, el modelo razona de forma explicita en cada turno.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion "Consolidated Adaptive Thinking" mas alla del nombre.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat que activa razonamiento explicito mediante etiquetas think en cada respuesta.
- Salida estructurada (structured output), segun el tag declarado por el autor; orientado a generar JSON u otros formatos parseables.
- Razonamiento sobre tablas y texto numerico, derivado del entrenamiento con TAT-QA.
- Dialogo orientado a tareas, derivado del entrenamiento con MultiWOZ 2.2 (reserva de restaurantes, hoteles, informacion turistica, etc.).
- Procesamiento image-text-to-text segun el pipeline declarado, aunque no se detallan las capacidades de vision concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el modo de razonamiento siempre activo puede facilitar cadenas de pasos, pero no hay documentacion al respecto.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.

## Casos de uso

- Extraccion de datos estructurados de documentos: el modelo puede recibir texto o pares imagen-texto y devolver JSON con campos definidos, gracias a su orientacion a structured output. Adecuado para pipelines de digitalizacion de facturas o formularios.
- Razonamiento sobre tablas financieras: entrenado con TAT-QA, puede responder preguntas que requieren operar sobre valores numericos en tablas, util en herramientas de analisis de informes.
- Dialogo de reservas y atencion al cliente: el ajuste sobre MultiWOZ 2.2 lo hace apto para prototipos de asistentes de reserva con estados de dialogo, aunque requiere validacion propia por la falta de benchmarks.
- Prototipado de asistentes con razonamiento visible: la plantilla con etiquetas think siempre abiertas permite depurar el razonamiento del modelo en entornos de investigacion y educacion.
- Generacion de respuestas con formato controlado en integraciones internas: al producir salida estructurada, puede conectarse a validadores de esquema en pipelines de datos.
- Experimentacion academica sobre destilacion de conocimiento: el checkpoint sirve como referencia para estudiar el efecto de KD top-32 y SFT sobre ground truth en modelos de 4,5B.
- Despliegue en hardware de consumo para demos: con 4,5B parametros, es viable en GPUs de gama alta de consumo mediante cuantizacion, aunque el autor no publica variantes GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 5-6 GB; en 4 bits: alrededor de 3-4 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para produccion en BF16 con lotes grandes; RTX 4090 o RTX 3090 para inferencia en BF16 de una sola instancia.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16, y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servidores; llama.cpp y Ollama requeririan conversion a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen35-4b-sob-kd-3c-full-soe-ep1 | 4,5B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint de investigacion, sin benchmarks |
| Qwen/Qwen3.5-4B (base) | 4,5B | no disponible en esta ficha | la del modelo base | Hugging Face, ampliamente disponible | Modelo oficial de referencia |
| Qwen2.5-3B / Qwen2.5-7B | 3B / 7B | 32K en la familia Qwen2.5 | Apache 2.0 en la mayoria de variantes | Hugging Face | Alternativas de tamano comparable con licencia conocida |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con vision |

La comparacion con Qwen2.5 y Llama 3.2 se ofrece como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o consultar la licencia del modelo base Qwen3.5-4B antes de cualquier despliegue.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, lo que impide recomendar el modelo para produccion sin una evaluacion propia.
- Cero descargas y cero likes: no hay senal de validacion por parte de la comunidad.
- Entrenamiento de una sola epoca sobre MultiWOZ 2.2 y TAT-QA con ventana de 2048: posible sobreajuste a dominios de dialogo y tablas, y degradacion fuera de ellos.
- El modo de razonamiento siempre activo (etiquetas think abiertas) incrementa el consumo de tokens y la latencia en cada respuesta.
- Riesgo de alucinacion inherente a los modelos de 4,5B, especialmente en tareas numericas y de conocimiento factual.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles de los datasets de entrenamiento.
- Capacidades de vision declaradas por el pipeline pero no documentadas: no se especifica que tareas multimodales resuelve ni con que calidad.
- Al ser un merge en BF16, no se publican variantes cuantizadas oficiales; la conversion a GGUF o AWQ correria por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deeceecodes/qwen35-4b-sob-kd-3c-full-soe-ep1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset MultiWOZ 2.2 (referencia): https://huggingface.co/datasets/multi_woz_v22
- Dataset TAT-QA (referencia): https://huggingface.co/datasets/next-tat/TAT-QA
