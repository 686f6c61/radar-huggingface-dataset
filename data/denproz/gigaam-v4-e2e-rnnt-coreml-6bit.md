# denproz/gigaam-v4-e2e-rnnt-coreml-6bit

## Resumen

GigaAM-v4 e2e RNN-T es un modelo de reconocimiento automático del habla (ASR) para ruso desarrollado originalmente por SaluteDevices (ai-sage/GigaAM-v4), exportado a Core ML por Sergey Makarov y posteriormente cuantizado a 6 bits por el usuario denproz. Esta variante concreta paletiza los pesos del codificador a 6 bits y compila los paquetes a formato `.mlmodelc`, reduciendo el tamaño total de 488 MB a 193 MB sin pérdida medible de precisión.

El modelo transcribe audio en ruso con puntuación y mayúsculas incluidas, y está orientado a su despliegue en dispositivos Apple con iOS 18 o macOS 15 y posteriores. Su relevancia radica en que demuestra que una cuantización agresiva a 6 bits mediante paletización k-means mantiene la tasa de error de palabra (WER) prácticamente idéntica a la del modelo en 16 bits, lo que facilita la inferencia local en hardware de consumo.

La arquitectura es un sistema end-to-end RNN-T (Recurrent Neural Network Transducer) con codificador, red de predicción y red conjunta, según se desprende de las etiquetas y la descripción de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T end-to-end (codificador, red de prediccion y red conjunta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en el codificador (paletizacion k-means, per_grouped_channel, group size 16, weight threshold 2048); prediccion y joint sin cuantizar |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT |
| Formato de pesos | Core ML compilado (.mlmodelc); inferencia con mel front end integrado |

## Arquitectura y entrenamiento

El modelo es un sistema ASR end-to-end basado en RNN-T, formado por un codificador acústico, una red de predicción que modela el historial de tokens y una red conjunta que combina ambas representaciones. En esta variante, el codificador se ha cuantizado a 6 bits mediante paletización con k-means (`per_grouped_channel`, tamaño de grupo 16, umbral de peso 2048) usando coremltools, mientras que las redes de predicción y conjunta permanecen sin cambios respecto al modelo original. Los paquetes resultantes se compilan a `.mlmodelc`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. El modelo base es `smkrv/gigaam-v4-e2e-rnnt-coreml`, que a su vez deriva de `ai-sage/GigaAM-v4` de SaluteDevices. La model card no detalla innovaciones técnicas adicionales más allá de la propia cuantización por paletización.

## Capacidades

- Reconocimiento automático del habla en ruso.
- Transcripción con puntuación y mayúsculas incluidas de forma nativa.
- Decodificación greedy (según la evaluación reportada).
- Inferencia local en dispositivos Apple (iOS 18 y macOS 15 o posteriores) mediante Core ML.
- Entrada de audio procesada con el mismo mel front end que el modelo fuente.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de voz a texto en apps iOS nativas: el modelo se distribuye como `.mlmodelc` y funciona con Core ML, por lo que puede integrarse directamente en aplicaciones para iOS 18 o superior para dictado o notas de voz sin conexión.
- Aplicaciones de escritorio en macOS: integración en herramientas de productividad que necesiten transcripción local en ruso, aprovechando el tamaño reducido de 193 MB.
- Subtitulado y generación de actas en local: al incluir puntuación y mayúsculas, el modelo produce texto listo para revisión sin postprocesado pesado.
- Procesamiento de audio en dispositivos con recursos limitados: la cuantización a 6 bits reduce el peso del modelo a menos de la mitad respecto al original en 16 bits, lo que facilita su despliegue en hardware de consumo Apple.
- Pipelines de búsqueda y análisis de contenido en ruso: transcripción offline de grabaciones para indexación posterior.
- Evaluación de ASR en entornos de investigación: sirve como referencia cuantizada para comparar el efecto de la paletización a 6 bits frente al modelo de 16 bits.

## Benchmarks y rendimiento

La model card reporta una evaluación sobre diez minutos del split de desarrollo de FLEURS en ruso (1150 palabras), con decodificación greedy y comparación de palabras sin distinguir mayúsculas ni puntuación:

| Codificador | Tamano total de ficheros | WER |
|---|---|---|
| 16 bits (fuente) | 488 MB | 4,0 % |
| 6 bits (este modelo) | 193 MB | 3,9 % |

El autor indica que la diferencia está dentro del ruido y que no se compararon otros conjuntos de prueba. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño total de ficheros del modelo es de 193 MB, lo que sugiere un consumo de memoria muy reducido en dispositivos Apple.
- GPU recomendadas: orientado a Neural Engine y GPU de dispositivos Apple con iOS 18 o macOS 15 y posteriores; no se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en dispositivos Apple compatibles con Core ML; no aplica a GPU de consumo convencionales por el formato `.mlmodelc`.
- Opciones de despliegue: Core ML en iOS y macOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| denproz/gigaam-v4-e2e-rnnt-coreml-6bit | no disponible | no disponible | WER 3,9 % en FLEURS dev (ru) | MIT | Hugging Face |
| smkrv/gigaam-v4-e2e-rnnt-coreml (16 bits) | no disponible | no disponible | WER 4,0 % en FLEURS dev (ru) | MIT | Hugging Face |
| ai-sage/GigaAM-v4 | no disponible | no disponible | no disponible en esta ficha | MIT (segun exportaciones) | Hugging Face |

No se dispone de datos sobre otros modelos ASR rusos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación en ASR: no cuantificado en la model card, pero típico en modelos de transcripción.
- La evaluación se limita a diez minutos de FLEURS en ruso; no está validada en otros dominios (audio con ruido, acentos, jerga técnica, conversaciones solapadas).
- La cifra de WER (3,9 % frente a 4,0 %) se considera dentro del ruido por el autor.
- Requiere iOS 18 o macOS 15 o posterior; no funciona en versiones anteriores.
- El formato `.mlmodelc` no es portable a entornos no Apple (Linux, Windows con GPU NVIDIA).
- Aunque la licencia es MIT, se recomienda revisar las restricciones de la licencia del modelo original `ai-sage/GigaAM-v4`.

## Enlaces

- Hugging Face: https://huggingface.co/denproz/gigaam-v4-e2e-rnnt-coreml-6bit
- Modelo base (export Core ML): https://huggingface.co/smkrv/gigaam-v4-e2e-rnnt-coreml
- Modelo original: https://huggingface.co/ai-sage/GigaAM-v4
- Repositorio de licencia: incluido en el repositorio del modelo (`LICENSE`)
