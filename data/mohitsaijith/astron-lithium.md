# mohitsaijith/Astron-Lithium

## Resumen

Astron Lithium es un modelo multimodal de razonamiento de 4.000 millones de parametros desarrollado por el usuario mohitsaijith, construido sobre Google Gemma 3 4B IT mediante ajuste fino supervisado (SFT) con trazas de razonamiento destiladas de seis modelos profesor. Forma parte de la serie Astron, siendo el elemento 3 tras Astron Helium (E2), y esta disenado para producir razonamiento estructurado y profundo antes de responder, con soporte de entrada de imagen y texto.

El modelo se entrena sobre aproximadamente 6.000 trazas de razonamiento (4.500 base, 700 de identidad y 800 de razonamiento largo y medio) y se distribuye con plantilla de chat Jinja propia. La innovacion principal es su capacidad emergente de razonamiento multi-turno y de razonamiento visual, heredada del backbone multimodal de Gemma 3, pese a que el ajuste fino se realizo exclusivamente sobre trazas de texto. Se publica bajo licencia Apache 2.0 sujeta a los terminos de uso de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: Gemma 3 4B IT) |
| Parametros totales | 4B (4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); otras no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, sujeta a Gemma Terms of Use |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Astron Lithium parte del backbone multimodal de Gemma 3 4B IT y se ajusta mediante Supervised Fine-Tuning (SFT) sobre trazas de razonamiento destiladas de seis modelos profesor: GPT-OSS, Qwen 3.8 27B y Muse Glimmer 30B (servidos via Groq), y Nemotron 3 Nano-Omni Reasoning 30B, Nemotron 3.5 Super VL 120B y Nemotron 3 Ultra 550B (servidos via NVIDIA). El conjunto de datos, disponible en `mohitsaijith/Astron-Lithium-Data` (licencia MIT), contiene aproximadamente 6.000 trazas en formato de tres columnas, limpiadas de artefactos emoji, problemas de codificacion unicode (incluidos guiones de fecha en 5.181 trazas) y desajustes de token BOS entre entrenamiento e inferencia.

El entrenamiento se realizo en una NVIDIA T4 durante aproximadamente 4,5 horas, con coste cero, y corresponde a la ejecucion numero 3 (las ejecuciones 1 y 2 se descartaron por el desajuste de token BOS). El modelo se distribuye con una plantilla de chat Jinja (`chat_template.jinja`) que separa el razonamiento en un bloque de pensamiento independiente y produce razonamiento mas largo, estructurado y multilinea. Sin esta plantilla, las etiquetas think pueden aparecer en bruto y el razonamiento colapsa a un parrafo corto.

## Capacidades

- Generacion de texto y razonamiento estructurado, con planificacion previa a la respuesta.
- Razonamiento matematico con calculo explicito antes de la respuesta final.
- Razonamiento visual emergente: describe la evidencia visual antes de concluir, pese a no haber recibido SFT especifico de vision.
- Razonamiento multi-turno emergente: mantiene el estado de razonamiento entre turnos y referencia pasos anteriores.
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`).
- Generacion de historias y explicaciones con estructura de planificacion.
- Soporte de tool calling / function calling: no incluido en esta version.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Asistencia en resolucion de problemas matematicos: el modelo muestra el calculo completo antes de la respuesta final, lo que lo hace adecuado para entornos educativos o de verificacion paso a paso.
- Analisis de imagenes con justificacion: al heredar el backbone multimodal de Gemma 3, puede describir la evidencia visual antes de emitir una conclusion, util en tareas de inspeccion o documentacion tecnica.
- Generacion de codigo asistida con razonamiento previo: aunque no incluye tool calling nativo, su planificacion estructurada permite usarlo en pipelines de revision de codigo y explicacion de decisiones.
- Chatbot conversacional multi-turno: su razonamiento multi-turno emergente le permite mantener contexto de pasos anteriores en conversaciones largas, adecuado para soporte tecnico.
- Generacion de contenido estructurado: historias, explicaciones y documentacion con planificacion previa, util para redaccion asistida en ingles.
- Prototipado rapido en hardware modesto: al ser un modelo de 4B con versiones GGUF, puede desplegarse en GPUs de consumo para experimentacion y demos.
- Investigacion en destilacion de razonamiento: sirve como caso de estudio de SFT de bajo coste (T4, 4,5 horas) con trazas destiladas de modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia orientativa para un modelo de 4B, las cuantizaciones GGUF de 4-8 bits suelen requerir entre 3 y 6 GB, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA T4; no se especifican GPU recomendadas para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 6-8 GB o mas segun cuantizacion, aunque no confirmado en la documentacion.
- Opciones de despliegue: Transformers, LM Studio, Ollama (mencionados en la model card); vLLM y TGI no mencionados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Astron Lithium | 4B | No disponible | Apache 2.0 (sujeta a Gemma Terms) | Hugging Face |
| Gemma 3 4B IT (base) | 4B | No disponible | Gemma Terms of Use | Hugging Face |
| Astron Helium (E2) | No disponible | No disponible | No disponible | Hugging Face (serie Astron) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de 4B, las consultas factuales de nicho pueden producir errores ocasionales.
- No incluye plantillas nativas de tool calling ni function calling en esta version.
- Sin la plantilla de chat Jinja incluida, la calidad y el formato del razonamiento se degradan.
- Un desajuste del token BOS entre entrenamiento e inferencia degrada la identidad, el razonamiento y el formato de salida.
- Soporte linguistico limitado al ingles.
- Licencia Apache 2.0 sujeta a los terminos de uso de Gemma, con restricciones adicionales para uso comercial derivadas de la licencia base.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohitsaijith/Astron-Lithium
- Dataset de entrenamiento: https://huggingface.co/datasets/mohitsaijith/Astron-Lithium-Data
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
