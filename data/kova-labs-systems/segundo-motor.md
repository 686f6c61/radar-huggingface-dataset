# kova-labs-systems/segundo-motor

## Resumen

Segundo Motor es un repositorio de inferencia en formato ONNX con cuantización int8 del modelo de reconocimiento automático de voz Cohere Transcribe 2.0 Nano, publicado por el usuario kova-labs-systems. No se trata de un modelo entrenado desde cero, sino de una copia sin modificar de los ficheros int8 empleados por la aplicación Transcriptor Live, derivada del export ONNX de istupakov sobre el modelo original de CohereLabs.

El modelo resuelve la transcripción de voz a texto en cuatro idiomas (inglés, español, francés y portugués) con un tamaño de repositorio de 0,5 GB, lo que lo hace apto para despliegues ligeros en CPU o GPU de gama baja mediante la librería onnx-asr. Su relevancia radica en ofrecer una alternativa compacta y de licencia Apache 2.0 para pipelines de ASR en producción, aunque con un ecosistema muy limitado (26 descargas, 0 likes) y sin documentación técnica propia más allá de la referencia al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0 Nano, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | en, es, fr, pt |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (cuantizado int8) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Cohere Transcribe 2.0 Nano en la documentación proporcionada. El repositorio es una exportación ONNX cuantizada a int8 del modelo original de CohereLabs, realizada por el usuario istupakov (revisión `f9ea5867af8688f80787dc1eac46125de7d4d30b`) y redistribuida sin modificaciones por kova-labs-systems.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas específicas más allá de la propia cuantización int8 para reducir el tamaño del repositorio a 0,5 GB.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés, español, francés y portugués.
- Inferencia mediante la librería onnx-asr, orientada a ejecución con ONNX Runtime.
- Ejecución con pesos cuantizados a int8, lo que reduce requisitos de memoria y permite despliegue en entornos con recursos limitados.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación automática, marcas de tiempo ni tool calling.

## Casos de uso

- Transcripción de reuniones y llamadas en español, francés, portugués o inglés: el modelo puede integrarse en aplicaciones de grabación que envíen audio a un servicio ONNX Runtime y devuelvan texto transcrito, con un consumo de memoria reducido gracias a la cuantización int8.
- Subtitulado de vídeo en tiempo casi real: al ser un modelo compacto (0,5 GB), puede ejecutarse en servidores modestos o incluso en equipos locales para generar subtítulos en los cuatro idiomas soportados.
- Atención al cliente con transcripción de llamadas: permite convertir grabaciones de soporte telefónico a texto para su posterior análisis, búsqueda o archivado, sin depender de APIs externas de ASR.
- Accesibilidad para personas con discapacidad auditiva: integrado en aplicaciones de videoconferencia, transcribe en directo las intervenciones de los participantes en los idiomas cubiertos.
- Pipelines de análisis de contenido multimedia: alimentar sistemas de búsqueda semántica o indexación de podcasts y vídeos transcribiendo previamente el audio con este modelo.
- Despliegue en dispositivos con recursos limitados: la versión int8 en ONNX permite ejecutar ASR en CPU sin GPU dedicada, útil para prototipos, entornos edge o aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,5 GB en disco con pesos int8, por lo que la memoria en inferencia será del orden de ese tamaño más el overhead de ONNX Runtime.
- GPU recomendadas: no se especifican; al ser un modelo int8 en ONNX, es viable en CPU y en GPU consumer de gama baja.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño reducido, aunque no se documentan requisitos mínimos.
- Opciones de despliegue: onnx-asr (librería indicada en el repositorio) sobre ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| segundo-motor (este) | no disponible | no disponible | en, es, fr, pt | apache-2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | no disponible | no disponible |
| istupakov/cohere-transcribe-2.0-nano-onnx | no disponible | no disponible | no disponible | no disponible | ONNX |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría (por ejemplo, Whisper u otros modelos ASR), ya que no se han publicado benchmarks ni especificaciones detalladas en la información proporcionada.

## Limitaciones y advertencias

- Repositorio no oficial: el propio autor indica que no es un repositorio oficial de Cohere; la procedencia del export ONNX es de un tercero (istupakov).
- Sin documentación técnica propia: no se detallan arquitectura, parámetros, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- Idiomas limitados a en, es, fr y pt; no se garantiza cobertura de otras lenguas.
- Cuantización int8: puede introducir pérdida de precisión en la transcripción respecto al modelo original en punto flotante, aunque no se cuantifica dicha degradación.
- Riesgo de alucinación en ASR: como todo modelo de transcripción, puede generar texto incorrecto en audio con ruido, acentos marcados o solapamiento de voces; no se documentan métricas de WER.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el fichero LICENSE.txt incluido y las condiciones del modelo base.
- Popularidad muy baja (26 descargas, 0 likes) y sin mantenimiento documentado; conviene evaluar el modelo base original antes de adoptar esta copia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kova-labs-systems/segundo-motor
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export ONNX de referencia: https://huggingface.co/istupakov/cohere-transcribe-2.0-nano-onnx
