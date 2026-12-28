# blindadit/omi-med-stt-uk-v1-sherpa-onnx-int8

## Resumen
Omi Med STT v1 UK-tuned (sherpa-onnx INT8) es un modelo de reconocimiento automático del habla (ASR) en inglés orientado al ámbito médico, derivado de omi-health/omi-med-stt-v1, que a su vez parte de nvidia/parakeet-tdt-0.6b-v2. Lo publica el usuario blindadit y está distribuido en formato sherpa-onnx con cuantización INT8 para su ejecución en dispositivos con recursos limitados, incluidos teléfonos.

El modelo introduce dos modificaciones respecto al original: los adaptadores del encoder se han ajustado (fine-tuning) con consultas telefónicas simuladas del Reino Unido, grabadas con permiso, y el conjunto se ha exportado a sherpa-onnx y cuantizado a INT8. El decoder, el joiner y los tokens coinciden con la exportación INT8 del modelo original.

Es relevante porque ofrece una alternativa ligera y de licencia abierta (CC BY 4.0) para transcripción de audio clínico en inglés británico, con una reducción reportada del error de palabra del 15,6% al 11,0% en un conjunto de prueba de 248 fragmentos de 5 llamadas. El modelo base tiene aproximadamente 0,6 mil millones de parámetros, según su nombre parakeet-tdt-0.6b, y el repositorio ocupa 0,7 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (transducer, variante de arquitectura encoder-decoder con joiner) |
| Parametros totales | No disponible de forma explícita; el modelo base se denomina parakeet-tdt-0.6b-v2 (aproximadamente 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (exportación sherpa-onnx) |

## Arquitectura y entrenamiento
El modelo es una derivación de nvidia/parakeet-tdt-0.6b-v2, un sistema ASR de arquitectura transducer (TDT, token-and-duration transducer) con encoder, decoder y joiner. Sobre esa base, omi-health/omi-med-stt-v1 ajustó los adaptadores del encoder con consultas telefónicas simuladas del Reino Unido, grabadas con permiso del hablante, y esta versión añade la exportación a sherpa-onnx y la cuantización a INT8. El decoder, el joiner y el vocabulario de tokens son idénticos a los de la exportación INT8 del modelo original.

No se dispone de datos sobre el número total de tokens de entrenamiento, la composición del dataset ni la aplicación de RLHF o DPO. La evaluación reportada se realizó sobre 248 fragmentos procedentes de 5 llamadas no incluidas en el entrenamiento, midiendo el error de palabra sin distinguir mayúsculas ni puntuación; estas mismas 5 llamadas se usaron para seleccionar el checkpoint, por lo que la ganancia esperable en grabaciones nuevas es menor.

## Capacidades
- Reconocimiento automático del habla en inglés, orientado a transcripción de audio médico.
- Transcripción de consultas telefónicas, gracias al ajuste con llamadas simuladas del Reino Unido.
- Ejecución en dispositivos con recursos limitados mediante exportación sherpa-onnx y cuantización INT8.
- Integración con el ecosistema sherpa-onnx para inferencia en local.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión, audio bidireccional ni modo de pensamiento.

## Casos de uso
- Transcripción de consultas telefónicas médicas en el Reino Unido: el ajuste específico con llamadas simuladas reduce el error de palabra respecto al modelo base, lo que lo hace adecuado para audio telefónico británico.
- Aplicaciones móviles de notas clínicas: al estar exportado a sherpa-onnx con cuantización INT8 y ocupar 0,7 GB en el repositorio, puede integrarse en aplicaciones de teléfono para transcribir en local sin depender de la nube.
- Dictado de notas de pacientes en consulta: el modelo puede convertir grabaciones cortas de voz en texto para su posterior revisión por el profesional sanitario.
- Sistemas de triaje telefónico: la transcripción en tiempo casi real de llamadas entrantes permite derivar la conversación a un flujo o formulario estructurado.
- Investigación sobre ASR clínico: la licencia CC BY 4.0 y la disponibilidad de pesos ONNX facilitan reproducir y comparar resultados en estudios académicos.
- Accesibilidad sobre dispositivos de bajo coste: la cuantización INT8 y el formato ONNX permiten ejecutar la transcripción en portátiles o dispositivos embebidos sin GPU dedicada.

## Benchmarks y rendimiento
Evaluación reportada por el autor: error de palabra (WER), sin distinguir mayúsculas ni puntuación, sobre 248 fragmentos de 5 llamadas no usadas en el entrenamiento, antes de la cuantización INT8.

| Modelo | Word error rate |
|---|---:|
| Omi Med STT v1 | 15,6% |
| Este modelo | 11,0% |

## Requisitos de hardware
- Repositorio de 0,7 GB en formato ONNX cuantizado a INT8; el espacio en memoria de inferencia será del orden de magnitud del modelo base (aproximadamente 0,6 mil millones de parámetros en INT8).
- No se proporcionan requisitos de VRAM específicos. Para un modelo de ~0,6B en INT8 se espera que quepa en memoria de GPU de consumo, aunque el autor no lo confirma.
- GPUs recomendadas: no disponible.
- Cabida en GPU de consumo: no confirmada explícitamente; el modelo está cuantizado para teléfonos, por lo que se orienta a CPU y dispositivos ligeros.
- Opciones de despliegue: sherpa-onnx (integración en aplicaciones móviles, escritorio y servidores); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blindadit/omi-med-stt-uk-v1-sherpa-onnx-int8 | ~0,6B (base parakeet-tdt-0.6b-v2), INT8 | No disponible | 11,0% en 5 llamadas UK | CC BY 4.0 | Hugging Face (ONNX) |
| omi-health/omi-med-stt-v1 | Base equivalente, sin cuantización INT8 | No disponible | 15,6% en 5 llamadas UK | No disponible en esta ficha | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias
- La evaluación se basa en un conjunto pequeño (248 fragmentos de 5 llamadas), y esas mismas llamadas se usaron para elegir el checkpoint: la ganancia en grabaciones nuevas será menor.
- Los datos de ajuste son llamadas simuladas, no consultas clínicas reales; el autor indica que los resultados no constituyen evidencia de seguridad o precisión en uso clínico.
- No debe usarse como único mecanismo para decisiones clínicas sin revisión humana.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación en transcripciones de audio ruidoso: no cuantificado.
- Idioma limitado al inglés; no se repor tan capacidades multilingües.
- Restricciones de licencia: CC BY 4.0; requiere atribución y no hay implicación ni respaldo de Omi Health ni de NVIDIA.
- El modelo no está afiliado ni respaldado por Omi Health ni por NVIDIA, según el autor.

## Enlaces
- https://huggingface.co/blindadit/omi-med-stt-uk-v1-sherpa-onnx-int8
- https://huggingface.co/omi-health/omi-med-stt-v1
- https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
