# blindadit/omi-med-stt-uk-room-v1-sherpa-onnx-int8

## Resumen

Omi Med STT v1, UK consulting room (sherpa-onnx INT8) es una exportación cuantizada a INT8 de un modelo de reconocimiento automático del habla (ASR) especializado en conversaciones clínicas en inglés británico. Lo publica el usuario blindadit y deriva del modelo omi-health/omi-med-stt-v1, que a su vez es una adaptación de nvidia/parakeet-tdt-0.6b-v2 de NVIDIA. Su propósito es transcribir audio de consultas médicas simulado en salas de reconocimiento ("consulting rooms") del Reino Unido, con un enfoque en despliegue en dispositivos móviles mediante sherpa-onnx.

La innovación principal respecto al modelo base consiste en un ajuste fino de los adaptadores del codificador sobre voz reproducida en salas de consulta simuladas, seguido de un promediado 50/50 con los adaptadores originales, y en una cuantización más conservadora que deja las convoluciones del codificador en precisión completa. El resultado es una reducción notable del error de transcripción en entornos ruidosos, lo que resulta relevante para aplicaciones de dictado clínico y documentación médica en dispositivos con recursos limitados.

El modelo se distribuye como un paquete sherpa-onnx de aproximadamente 0,7 GB, con licencia CC BY 4.0, y está entrenado únicamente con habla actuada, sin pacientes reales, por lo que no constituye evidencia de seguridad ni precisión en uso clínico real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (transducer con predicción de tokens y duración) |
| Parámetros totales | no disponible (heredados del modelo base de 0,6B, cifra exacta no indicada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (convoluciones del codificador en precisión completa) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (paquete sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Parakeet TDT de NVIDIA, un transducer que combina un codificador, un decodificador y un joiner para la transcripción automática. Sobre la base nvidia/parakeet-tdt-0.6b-v2, Omi Health ajustó los adaptadores del codificador con voz reproducida en salas de consulta simuladas y promedió los pesos resultantes al 50% con los adaptadores originales, con el objetivo de mejorar la robustez frente a las condiciones acústicas de una consulta médica.

Los datos de entrenamiento proceden de consultas actuadas del corpus PriMock57 (CC BY 4.0) y de voces sintéticas generadas a partir del corpus VCTK (CC BY 4.0); no se emplearon pacientes reales. Posteriormente, el modelo se exportó a sherpa-onnx y se cuantizó a INT8 para ejecución en teléfonos, manteniendo las convoluciones del codificador en precisión completa. El decodificador, el joiner y los tokens son los mismos que en la exportación INT8 original.

## Capacidades

- Reconocimiento automático del habla en inglés, orientado a audio de consultas médicas en salas de examen.
- Transcripción de conversaciones multi-hablante actuadas (formato de consulta médica).
- Ejecución en dispositivos móviles gracias a la cuantización INT8 y al runtime sherpa-onnx.
- Robustez mejorada frente a ruido ambiental en sala simulada (ver benchmarks).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio bidireccional o modo de pensamiento.

## Casos de uso

- Dictado clínico en dispositivos móviles: el modelo se ejecuta con sherpa-onnx en teléfonos y transcribe audio de consulta con cuantización INT8, lo que permite documentación médica sin depender de la nube.
- Transcribir consultas simuladas para formación médica: al estar entrenado con consultas actuadas de PriMock57, encaja en simulaciones de entrevista clínica para estudiantes y residentes.
- Evaluación de robustez acústica en entornos de sala: su ajuste con salas simuladas lo hace útil para estudiar el impacto del ruido ambiental en la transcripción médica.
- Prototipado de asistentes de documentación clínica en entornos con recursos limitados: el paquete ONNX de 0,7 GB permite integrarlo en aplicaciones de escritorio o móviles sin GPU dedicada.
- Investigación sobre cuantización y despliegue de ASR médico: sirve como referencia para comparar estrategias de cuantización (INT8 completo frente a convoluciones en precisión completa) en modelos transducer.
- Transcripción offline en zonas con conectividad limitada: al ser un modelo local con runtime ligero, permite procesar audio sin enviar datos a servidores externos.

## Benchmarks y rendimiento

Resultados publicados en la model card: tasa de error de palabras (WER) sobre 14 consultas actuadas de PriMock57 (70 minutos) no usadas en entrenamiento ni ajuste, reproducidas en una sala simulada, en INT8 y con los mismos ajustes:

| Modelo | Despacho, sala silenciosa | Sala ruidosa |
|---|---:|---:|
| Omi Med STT v1, todo en INT8 | 18,2% | 33,5% |
| Este modelo | 15,8% | 29,1% |

El autor señala que parte de la mejora proviene de una cuantización más cuidadosa y que, en la sala ruidosa, el modelo sigue fallando aproximadamente la mitad de los nombres de medicamentos y un tercio de palabras como "no" y "not". Se trata de una prueba pequeña sobre habla actuada y no constituye evidencia de seguridad o precisión en uso clínico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete pesa 0,7 GB en disco, lo que sugiere un consumo de memoria en el orden de 1 GB o menos en INT8.
- GPU recomendadas: no disponible; el formato sherpa-onnx está pensado para ejecución en CPU y dispositivos móviles.
- ¿Cabe en GPU de consumo? Sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el tamaño del paquete (0,7 GB) y la cuantización INT8, aunque no se publican requisitos oficiales.
- Opciones de despliegue: sherpa-onnx (runtime nativo para móvil y escritorio); no se indica soporte para vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato de ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (WER sala ruidosa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (sherpa-onnx INT8, sala UK) | ~0,6B (heredados) | no disponible | 29,1% | CC BY 4.0 | Hugging Face |
| Omi Med STT v1 (todo INT8) | ~0,6B (heredados) | no disponible | 33,5% | CC BY 4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6B | no disponible | no disponible en la información | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha validado para otros idiomas.
- Sesgos conocidos: no disponibles; el entrenamiento usa habla actuada de PriMock57 y voces sintéticas de VCTK, lo que puede no representar la variabilidad real de acentos, edades o patologías del habla.
- Riesgo de alucinación en transcripción: el autor advierte de fallos frecuentes en nombres de medicamentos y palabras de negación ("no", "not") en entornos ruidosos, lo que es especialmente crítico en contexto clínico.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; no obstante, el modelo no está afiliado ni respaldado por Omi Health, NVIDIA ni los autores de PriMock57 o VCTK.
- Caveat para producción: el propio autor indica que los resultados no son evidencia de seguridad ni precisión en uso clínico real y que la prueba es pequeña y sobre habla actuada.
- No hay información sobre longitud de contexto, latencia o throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/blindadit/omi-med-stt-uk-room-v1-sherpa-onnx-int8
- Modelo base Omi Health: https://huggingface.co/omi-health/omi-med-stt-v1
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Corpus PriMock57: https://github.com/babylonhealth/primock57
- Corpus VCTK: no se proporciona enlace en la información disponible
- Runtime sherpa-onnx: no se proporciona enlace en la información disponible
