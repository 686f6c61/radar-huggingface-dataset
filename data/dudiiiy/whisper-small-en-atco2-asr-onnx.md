# dudiiiy/whisper-small.en-atco2-asr-ONNX

## Resumen

`dudiiiy/whisper-small.en-atco2-asr-ONNX` es una exportación a formato ONNX del modelo `jlvdoorn/whisper-small.en-atco2-asr`, un Whisper Small de OpenAI afinado para reconocimiento automático de voz (ASR) en el dominio del control de tráfico aéreo (ATC, *air traffic control*) sobre el corpus ATCO2. El autor de la exportación es el usuario de Hugging Face `dudiiiy`, y el modelo está pensado para ejecutarse en el navegador mediante Transformers.js.

El modelo resuelve la transcripción de comunicaciones radiofónicas entre controladores aéreos y pilotos, un dominio con vocabulario muy específico (indicativos, niveles de vuelo, pistas, rutas) y condiciones acústicas difíciles (ruido de radio, habla solapada, canales de banda estrecha). Al estar exportado a ONNX con variantes cuantizadas de 8 y 4 bits, permite desplegar ASR en cliente sin servidor, algo relevante para aplicaciones que necesitan baja latencia o privacidad de audio.

La arquitectura subyacente es Whisper Small, un transformer encoder-decoder de aproximadamente 244 millones de parámetros, con ventana de audio de 30 segundos por segmento. La licencia es Apache 2.0 y el repositorio ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | ~244 millones (heredados de Whisper Small; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (estandar de Whisper); longitud de contexto textual no disponible |
| Tipos de cuantizacion | FP32 (encoder), 8-bit (`_quantized`, encoder y decoder para WASM), 4-bit (`_q4`, decoder para WebGPU) |
| Idiomas soportados | Ingles (sufijo `.en` del modelo base); no se listan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de `jlvdoorn/whisper-small.en-atco2-asr`, que a su vez es un fine-tuning de Whisper Small de OpenAI sobre el corpus ATCO2 de comunicaciones de control de tráfico aéreo. Whisper Small emplea un encoder de audio y un decoder de texto basados en transformer, con 12 capas en cada uno y una dimensión de modelo de 768. El sufijo `.en` indica que el modelo base está especializado en inglés, por lo que la transcripción se limita a ese idioma.

La model card de esta exportación no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal de esta ficha concreta no está en el entrenamiento, sino en el empaquetado: se ofrecen variantes FP32, 8-bit y 4-bit del encoder y del decoder para cubrir distintos backends de Transformers.js (WASM en CPU y WebGPU en GPU del navegador), lo que facilita la inferencia en cliente.

## Capacidades

- Reconocimiento automático de voz en inglés para audio de control de tráfico aéreo.
- Transcripción de comunicaciones radiofónicas con vocabulario ATC especializado (indicativos, niveles de vuelo, pistas, rutas).
- Ejecución en navegador mediante Transformers.js, con variantes cuantizadas para WASM y WebGPU.
- Inferencia offline en cliente sin necesidad de servidor de inferencia.
- Procesamiento de segmentos de audio de hasta 30 segundos por pasada (característica estándar de Whisper).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de grabaciones ATC para análisis posterior: el modelo convierte audio de comunicaciones entre controladores y pilotos en texto para búsqueda, auditoría o generación de informes de seguridad.
- Asistente de cabina o torre en tiempo casi real: integrado en una aplicación web con Transformers.js, transcribe instrucciones radiofónicas en el navegador sin enviar audio a un servidor.
- Detección de incidencias y conflictos: al transcribir las comunicaciones, se pueden alimentar reglas o modelos posteriores que detecten lecturas erróneas de niveles de vuelo o pistas.
- Análisis de calidad y formación de controladores: transcripción de sesiones de simulador para revisar la claridad y precisión de las instrucciones emitidas.
- Búsqueda y recuperación sobre archivos de audio ATC: indexar transcripciones para localizar eventos concretos (por ejemplo, un indicativo o una pista determinada) en horas de grabación.
- Aplicaciones de privacidad en cliente: al ejecutarse en el navegador con ONNX y cuantización, el audio no sale del dispositivo, lo que encaja en entornos con requisitos de confidencialidad.
- Prototipado rápido de interfaces de voz para aviación: las variantes 8-bit y 4-bit permiten probar el modelo en equipos sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, Whisper Small en FP32 ronda 1 GB de pesos, y las variantes 8-bit y 4-bit reducen sustancialmente ese requisito.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en navegador con WebGPU (cualquier GPU compatible con WebGPU) o en CPU vía WASM.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño de Whisper Small (~244 M de parámetros) y las variantes cuantizadas; no se detallan modelos concretos de GPU.
- Opciones de despliegue: Transformers.js (WASM y WebGPU), y en general cualquier runtime compatible con ONNX (por ejemplo, ONNX Runtime) aunque la model card solo menciona Transformers.js.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dudiiiy/whisper-small.en-atco2-asr-ONNX` | ~244 M (Whisper Small) | Audio de 30 s por segmento | ATC en ingles | Apache 2.0 | Hugging Face (ONNX, Transformers.js) |
| `jlvdoorn/whisper-small.en-atco2-asr` | ~244 M | Audio de 30 s por segmento | ATC en ingles | Apache 2.0 | Hugging Face (modelo base original) |
| Whisper Small (OpenAI) | ~244 M | Audio de 30 s por segmento | Generico multilingue / ingles | MIT / Apache 2.0 segun variante | Hugging Face / OpenAI |
| Whisper Large-v3 | ~1.550 M | Audio de 30 s por segmento | Generico multilingue | MIT / Apache 2.0 segun variante | Hugging Face / OpenAI |

La ventaja diferencial de esta ficha frente al modelo base es el formato ONNX con cuantizaciones listas para navegador; frente a Whisper Small genérico, la especialización en ATC mejora la transcripción en ese dominio concreto a costa de perder generalidad.

## Limitaciones y advertencias

- El modelo está especializado en inglés (`.en`) y en el dominio ATC; su rendimiento fuera de ese dominio o en otros idiomas no está documentado y previsiblemente será inferior.
- No se han publicado métricas de evaluación (WER, benchmarks) en la información disponible, por lo que no hay evidencia cuantitativa del rendimiento.
- Riesgo de alucinación típico de los modelos Whisper en segmentos de audio con silencio, ruido o habla solapada; conviene validar en producción.
- Las cuantizaciones de 8 y 4 bits pueden degradar la precisión de transcripción respecto a FP32; no se documenta la pérdida exacta.
- La ventana de audio es de 30 segundos por segmento (limitación estructural de Whisper); audios más largos requieren segmentación previa.
- Aunque la licencia es Apache 2.0, el uso en producción de un modelo afinado sobre datos ATC debe revisar las condiciones de uso del corpus ATCO2 original.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre datos de un dominio concreto puede presentar peor rendimiento con acentos, ruido o vocabulario fuera de ese dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportación reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dudiiiy/whisper-small.en-atco2-asr-ONNX
- Modelo base: https://huggingface.co/jlvdoorn/whisper-small.en-atco2-asr
- Transformers.js: https://github.com/huggingface/transformers.js
