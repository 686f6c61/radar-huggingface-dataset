# Amadou667/whisper-small-wolof-web

## Resumen

`Amadou667/whisper-small-wolof-web` es una versión cuantizada en ONNX (int8) del modelo `M9and2M/whisper-small-wolof`, un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Whisper small de OpenAI, adaptado al idioma wolof (`wo`). Lo publica el usuario Amadou667 con el objetivo explícito de ejecutar la transcripción de wolof directamente en el navegador mediante Transformers.js, y se indica que lo usa la aplicación Emploi SN.

El modelo no es un entrenamiento desde cero, sino una conversión y cuantización del checkpoint base para su despliegue en cliente web. El repositorio ocupa 0,4 GB y se distribuye bajo licencia MIT, lo que permite uso comercial y modificación sin restricciones relevantes. Su relevancia actual radica en que el wolof es un idioma de bajos recursos con muy pocos modelos ASR públicos, y esta versión facilita su integración en aplicaciones web sin necesidad de infraestructura de servidor GPU.

Al tratarse de un derivado cuantizado de un modelo pequeño (Whisper small), su rendimiento será inferior al de modelos ASR de mayor tamaño, pero su huella reducida (0,4 GB) y su formato ONNX lo hacen adecuado para inferencia en navegador o en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | no disponible (el modelo base es Whisper small, ~244 M, pero no se confirma en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper small usa ventanas de audio de 30 segundos, pero no se especifica en la informacion) |
| Tipos de cuantizacion | int8 (ONNX cuantizado) |
| Idiomas soportados | wolof (`wo`) |
| Licencia | MIT |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El modelo base `M9and2M/whisper-small-wolof` sigue la arquitectura Whisper de OpenAI, un transformer encoder-decoder diseñado para ASR, con un encoder que procesa espectrogramas de audio de 30 segundos y un decoder autorregresivo que genera tokens de texto. La versión publicada aquí es una conversión a ONNX con cuantización int8, orientada a la ejecución en navegador mediante Transformers.js.

No se dispone de información sobre el proceso de entrenamiento del modelo base: no se indica el número de horas de audio, la composición del dataset, ni si hubo fine-tuning supervisado, destilación o técnicas de aumento de datos. Tampoco se documentan innovaciones técnicas específicas más allá de la cuantización int8 para despliegue web.

## Capacidades

- Reconocimiento automático del habla (ASR) en wolof.
- Transcripción de audio a texto en el idioma `wo`.
- Ejecución en navegador mediante Transformers.js y ONNX Runtime Web.
- Inferencia en cliente sin necesidad de servidor GPU.
- No se documentan capacidades de traducción, diarización de hablantes, puntuación avanzada, tool calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingüe más allá del wolof.

## Casos de uso

- Transcripción de audio en wolof directamente en el navegador: el modelo se integra con Transformers.js para procesar grabaciones del usuario sin enviar el audio a un servidor, lo que reduce latencia y mejora la privacidad.
- Aplicaciones de empleo y servicios públicos en Senegal: según la model card, se usa en Emploi SN, por lo que encaja en formularios o entrevistas por voz donde el usuario habla en wolof y se obtiene texto para búsqueda o registro.
- Accesibilidad web para hablantes de wolof: permite dictado por voz en formularios, chats o buscadores en sitios orientados a esta comunidad lingüística.
- Archivo y documentación de audio en wolof: transcripción de grabaciones de entrevistas, reuniones o contenidos radiofónicos para su posterior indexación.
- Aplicaciones educativas offline: al ejecutarse en el navegador con un modelo de 0,4 GB, puede usarse en entornos con conectividad limitada una vez descargado el modelo.
- Prototipado rápido de ASR en wolof: investigadores y desarrolladores pueden evaluar la transcripción de wolof sin montar infraestructura de servidor, gracias al formato ONNX y a la licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB en disco, por lo que la huella en memoria es reducida (del orden de cientos de MB) al estar cuantizado en int8.
- GPU recomendadas: no se especifican; al ser un modelo pequeño cuantizado, puede ejecutarse en CPU y en navegador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna e incluso en CPU, dado el tamaño reducido del artefacto.
- Opciones de despliegue: Transformers.js (navegador), ONNX Runtime Web; también podría ejecutarse con ONNX Runtime en servidor, aunque no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amadou667/whisper-small-wolof-web | no disponible (base Whisper small) | no disponible | no disponible | MIT | Hugging Face (ONNX, transformers.js) |
| M9and2M/whisper-small-wolof | no disponible (base Whisper small) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Whisper small (OpenAI) | ~244 M | ventanas de 30 s | benchmarks públicos en inglés y multilingüe | MIT | Hugging Face / OpenAI |

No se dispone de datos de benchmarks del modelo en wolof ni de comparativas publicadas con otros modelos ASR para ese idioma en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int8 puede degradar la precisión de la transcripción respecto al modelo base en fp32/fp16; no se documenta la magnitud de esa pérdida.
- El modelo está especializado únicamente en wolof (`wo`); no se garantiza un buen rendimiento en otros idiomas.
- Riesgo de alucinación en segmentos de audio con ruido, silencios o habla no inteligible, comportamiento habitual en modelos Whisper.
- No se documentan sesgos específicos, pero al ser un modelo de bajos recursos, la cobertura de acentos, dialectos y vocabulario técnico del wolof puede ser limitada.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- El autor no publica métricas de calidad (WER, CER) ni detalles del entrenamiento, lo que dificulta evaluar su idoneidad en producción.
- El modelo está pensado para ejecución en navegador con Transformers.js; su uso fuera de ese ecosistema requeriría conversión o carga adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Amadou667/whisper-small-wolof-web
- Modelo base: https://huggingface.co/M9and2M/whisper-small-wolof
