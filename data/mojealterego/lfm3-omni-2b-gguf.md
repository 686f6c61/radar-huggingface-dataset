# mojealterego/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B es un modelo omni-modal desarrollado por Liquid AI que comprende texto, imágenes, vídeo y audio, y es capaz de responder tanto en texto como en voz. Está diseñado específicamente para ejecución en dispositivo (on-device), lo que lo sitúa en la categoría de modelos compactos con capacidades multimodales completas. La versión aquí descrita es una cuantización GGUF publicada por el usuario mojealterego, que permite su inferencia local en CPU y GPU mediante llama.cpp y herramientas compatibles.

El modelo base cuenta con aproximadamente 1.728 millones de parámetros (1,7B), lo que lo hace viable en hardware de consumo. Su pipeline es any-to-any: acepta entradas de distinta naturaleza (texto, imagen, audio, vídeo) y produce salidas en texto o voz. Soporta 23 idiomas, entre ellos el castellano, y emplea la licencia propietaria lfm1.0 de Liquid AI.

Esta ficha se centra en la versión GGUF, orientada a desarrolladores que quieran desplegar un modelo multimodal local sin depender de infraestructura en la nube. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es limitada en la model card de esta cuantización, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo omni-modal de Liquid AI; detalles en la model card original) |
| Parametros totales | 1.728.801.600 (1,7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (multiples niveles, p. ej. Q4_K_M citado en la model card) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl, da, el, fi, he, nl, sv, tr (23 idiomas) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (cuantizado para llama.cpp) |

## Arquitectura y entrenamiento

La model card de esta cuantización no detalla la arquitectura interna del modelo base. LFM3-Omni-2B pertenece a la familia LFM3 de Liquid AI, orientada a modelos eficientes para ejecución en dispositivo, y es un modelo omni-modal que procesa texto, imagen, vídeo y audio con salida en texto y voz. Para los detalles de arquitectura (tipo de transformer, mecanismos de atención, composición del dataset y fases de alineación como RLHF o DPO) es necesario consultar la model card original de LiquidAI/LFM3-Omni-2B, que no forma parte de la información proporcionada.

Un dato relevante que sí aparece es que el modelo es de tipo no razonador (non-reasoning): en llama.cpp debe arrancarse con la opción `--reasoning off`. La model card recomienda decodificación greedy (temperatura 0) para salida de texto, y para salida de voz temperatura de audio 0,4 con penalización de repetición de audio 1,2. La cuantización GGUF incluye los proyectores de visión y audio, que llama.cpp descarga automáticamente al usar `-hf`.

## Capacidades

- Comprensión de texto y generación de texto en 23 idiomas, incluido el castellano.
- Comprensión de imágenes (image understanding) con entrada multimodal.
- Comprensión de vídeo como entrada.
- Comprensión de audio, incluido reconocimiento automático del habla (ASR) mediante el prompt de sistema `Perform ASR in <language>.`
- Generación de voz (speech output) además de salida en texto.
- Conversaciones de voz en tiempo real con soporte de tool calls a través de la API WebSocket `/v1/realtime` de `llama serve`.
- Soporte de tool calling / function calling (citado en el contexto de conversaciones de voz en tiempo real).
- Capacidad any-to-any: combinación de entradas y salidas multimodales.
- Modelo no razonador: no emplea modo de pensamiento extendido; requiere `--reasoning off` en llama.cpp.

## Casos de uso

- Reconocimiento automático del habla (ASR) local: usando el prompt de sistema `Perform ASR in Spanish.` y una entrada de audio, el modelo transcribe voz a texto sin conexión a servicios externos, adecuado para aplicaciones de privacidad o entornos sin red.
- Asistentes de voz en tiempo real: gracias a la API `/v1/realtime` de `llama serve`, se puede construir un asistente conversacional por voz con tool calls, útil para atención al cliente o interfaces manos libres.
- Descripción y análisis de imágenes en dispositivo: el modelo acepta imágenes como entrada, lo que permite tareas de accesibilidad (describir imágenes a personas con discapacidad visual) o moderación de contenido visual en local.
- Procesamiento de vídeo para resúmenes o indexación: al aceptar vídeo como entrada, puede emplearse para generar descripciones o extraer información de clips en pipelines de archivado.
- Traducción y generación multilingüe: con 23 idiomas soportados, sirve para traducción de texto y contenido multimodal entre idiomas, incluyendo castellano.
- Transcripción y respuesta por voz en asistentes embebidos: combinando ASR y salida de voz, se puede integrar en dispositivos de consumo (macOS, Windows, Linux) mediante Llama.app, LM Studio u Ollama.
- Prototipado rápido de aplicaciones multimodales: al estar en GGUF y ser compatible con llama.cpp, permite iterar en local sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,7B parámetros, una cuantización Q4_K_M ocupa del orden de 1-1,5 GB de pesos, aunque los proyectores de visión y audio añaden consumo adicional no cuantificado en la información.
- GPU recomendadas: no disponible en la información; el modelo está pensado para ejecución en dispositivo (CPU y GPU de consumo).
- Compatibilidad con GPU de consumo: sí, al ser un modelo de 1,7B en GGUF y estar soportado por Llama.app, LM Studio y Ollama en macOS, Windows y Linux.
- Opciones de despliegue: llama.cpp (versión b11960 / v0.8.0 o superior), `llama serve`, `llama cli`, Llama.app, LM Studio (motor llama.cpp 2.65.1 o superior) y Ollama (v0.40.12 o superior en macOS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos comparables de la misma categoría omni-modal.

## Limitaciones y advertencias

- Modelo no razonador: no dispone de modo de pensamiento extendido; en llama.cpp debe usarse `--reasoning off`.
- La información sobre arquitectura, contexto y entrenamiento es escasa en esta cuantización; conviene consultar la model card original antes de usarlo en producción.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos generativos de este tamaño.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto no está disponible; el soporte multilingüe cubre 23 idiomas, pero no se detalla la calidad por idioma.
- Licencia lfm1.0 (other): es una licencia propietaria de Liquid AI; es imprescindible revisar los términos del archivo LICENSE antes de cualquier uso comercial.
- Requisitos de versión: el despliegue exige versiones concretas de llama.cpp (b11960 / v0.8.0), LM Studio (2.65.1) u Ollama (v0.40.12); versiones anteriores pueden no soportar las entradas de audio o vídeo.
- La cuantización GGUF puede degradar la calidad respecto a los pesos originales, especialmente en tareas multimodales sensibles.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/mojealterego/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia (archivo LICENSE): https://huggingface.co/mojealterego/LFM3-Omni-2B-GGUF/blob/main/LICENSE
- API de Liquid AI: https://console.liquid.ai/dashboard
- Playground de Liquid AI: https://playground.liquid.ai/
- Documentación de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Blog de LFM3: https://www.liquid.ai/blog/lfm3
- Llama.app: https://llama.app
- LM Studio: https://lmstudio.ai
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b11960 / v0.8.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.8.0
- Release de Ollama v0.40.12: https://github.com/ollama/ollama/releases/tag/v0.40.12
