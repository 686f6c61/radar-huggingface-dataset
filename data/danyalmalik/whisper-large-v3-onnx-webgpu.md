# danyalmalik/Whisper-Large-v3-ONNX-WebGPU

## Resumen

Whisper-Large-v3-ONNX-WebGPU es una conversión del modelo de reconocimiento automático del habla Whisper Large v3 de OpenAI a grafos ONNX, diseñada específicamente para ejecutarse en un navegador web mediante el backend WebGPU de ONNX Runtime Web. El autor de la conversión es danyalmalik, y el artefacto forma parte del ecosistema de Quick Inference, un runtime de inferencia en el navegador. El modelo resuelve el problema de ejecutar un sistema ASR de gran tamaño (aproximadamente 1550 millones de parámetros en su versión original) directamente en el cliente, sin depender de un servidor.

La conversión reorganiza la arquitectura original en dos grafos: un encoder que procesa 30 segundos de audio log-mel a 16 kHz y calcula de antemano las claves y valores de cross-attention de todas las capas del decoder, y un decoder por paso con caché key-value, lo que reduce el coste computacional en la generación token a token. Los pesos se cuantizan sin calibración: capas lineales y embeddings a 4 bits, y las dos convoluciones de entrada del encoder a 8 bits.

Es relevante porque demuestra la viabilidad de desplegar ASR multilingüe de alta calidad en el navegador con WebGPU, con una degradación de precisión medida y acotada (WER de 2.9 % frente al 2.6 % del original en float32 sobre 73 clips de validación de LibriSpeech). El repositorio ocupa 1.0 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a dos grafos ONNX con caché KV |
| Parametros totales | Aproximadamente 1550 M (heredados de openai/whisper-large-v3; no se indica recuento exacto en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (1500 posiciones de encoder); decoder con caché KV de longitud variable |
| Tipos de cuantizacion | 4 bits (lineales y embedding de tokens), 8 bits (dos convoluciones de entrada del encoder); cuantización simétrica por bloques de 32, round-to-nearest, sin calibración |
| Idiomas soportados | 99 idiomas (según la model card, heredados de Whisper Large v3) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`), más tokenizer y configs en JSON |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Large v3, un transformer encoder-decoder entrenado por OpenAI para ASR multitarea (transcripción, traducción al inglés y detección de idioma). La conversión no reentrena el modelo: parte de los módulos de `transformers` y los reescribe en PyTorch para exportarlos como grafos ONNX. La innovación principal es la separación en dos grafos: el encoder calcula las claves y valores de cross-attention de cada capa del decoder una sola vez por cada 30 segundos de audio, y el decoder opera por pasos con un caché key-value explícito (sin las clases de caché de `transformers` dentro del grafo). En float32, las transcripciones coinciden exactamente con las de `transformers`.

La cuantización se aplica sin calibración, con redondeo al más cercano y simetría por bloques de 32 elementos: capas lineales y embedding de tokens a 4 bits, y las dos convoluciones de entrada del encoder a 8 bits. No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO, ya que se trata de una conversión del modelo original. La decodificación es greedy, replicando el comportamiento de `generate` de `transformers`: token de inicio de transcripción, token de idioma, token de transcripción, token de ausencia de timestamps y generación hasta el token de fin, aplicando las listas `suppress_tokens` y `begin_suppress_tokens` de `generation_config.json`.

## Capacidades

- Reconocimiento automático del habla (ASR) a partir de audio de 16 kHz, con ventanas de 30 segundos por segmento.
- Transcripción en 99 idiomas, con detección automática del idioma a partir de los logits del token de inicio de transcripción.
- Estimación de probabilidad de ausencia de habla (no-speech) mediante los logits del token de inicio.
- Traducción de audio a texto en inglés (capacidad multitarea heredada de Whisper Large v3).
- Decodificación greedy con supresión de tokens configurable.
- Inferencia en navegador mediante ONNX Runtime Web con backend WebGPU, y también en CPU con ONNX Runtime.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; no es un modelo de lenguaje de propósito general.

## Casos de uso

- Transcripción en el navegador sin servidor: el modelo procesa audio localmente con WebGPU, lo que permite dictado, subtitulado o notas de voz en aplicaciones web sin enviar el audio a un backend y sin coste de infraestructura.
- Subtitulado de reuniones y videollamadas en tiempo casi real: con ventanas de 30 segundos y caché KV, se puede transcribir por segmentos y mostrar el texto a medida que avanza la conversación.
- Accesibilidad web: integrar transcripción en directo en reproductores de vídeo o herramientas de comunicación para personas con discapacidad auditiva, ejecutándose en el propio cliente.
- Aplicaciones de privacidad estricta: sectores como salud o legal donde el audio no puede salir del dispositivo del usuario; el modelo corre íntegramente en el navegador.
- Herramientas de periodismo y entrevistas: transcripción de grabaciones multilingües en una aplicación web, con detección automática de idioma para contenido en 99 lenguas.
- Prototipado y demos de ASR: al ser un artefacto ONNX de 1.0 GB con licencia Apache 2.0, sirve para validar pipelines de voz en el navegador antes de invertir en infraestructura de servidor.
- Traducción de audio a inglés: para contenidos en otros idiomas que necesiten una versión textual en inglés sin servicio externo.

## Benchmarks y rendimiento

| Metrica | Original (transformers, float32) | Esta conversion (ONNX Runtime, CPU y Chrome WebGPU) |
|---|---|---|
| WER en 73 clips de validacion de LibriSpeech (greedy, normalizador de texto ingles de Whisper) | 2.6 % | 2.9 % |

Los datos provienen de la model card del autor. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es de ASR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1.0 GB, lo que da una idea del orden de magnitud de los pesos cuantizados.
- GPU recomendadas: no se especifican modelos concretos; el requisito funcional es un navegador con soporte de WebGPU (Chrome, entre otros) o CPU con ONNX Runtime.
- Compatibilidad con GPU de consumo: al estar cuantizado a 4 y 8 bits y caber en torno a 1 GB de pesos, es plausible en GPU integradas y de consumo con WebGPU, aunque el autor no publica cifras de VRAM ni de latencia.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU en navegador, y ONNX Runtime en CPU; el runtime de referencia es qi-runtime (Quick Inference).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Whisper-Large-v3-ONNX-WebGPU | ~1550 M (4/8 bits) | 30 s de audio por segmento | ONNX | Apache 2.0 | Si (WebGPU) |
| openai/whisper-large-v3 (original) | ~1550 M | 30 s de audio por segmento | safetensors / PyTorch | Apache 2.0 | No de forma nativa |
| whisper-large-v3-turbo (OpenAI) | ~809 M | 30 s de audio por segmento | safetensors / PyTorch | Apache 2.0 | No de forma nativa |

La comparación con `whisper-large-v3-turbo` se ofrece como referencia de la familia Whisper; no se dispone de datos de rendimiento comparativos en la información proporcionada. No se han identificado otras conversiones ONNX-WebGPU comparables en los datos disponibles.

## Limitaciones y advertencias

- Los archivos son modificados: las salidas son cercanas pero no idénticas a las del modelo original, con un WER medido de 2.9 % frente a 2.6 % en la evaluación del autor.
- La cuantización se aplicó sin calibración, lo que puede degradar la precisión en dominios de audio distintos de los evaluados (LibriSpeech es inglés limpio de lectura).
- Solo se documenta evaluación en inglés; el rendimiento en los otros 98 idiomas no está medido en la model card.
- La decodificación es únicamente greedy; no se documenta beam search ni otras estrategias que podrían mejorar la calidad.
- El modelo está pensado para inferencia en navegador con WebGPU; la disponibilidad y el rendimiento dependen del soporte del navegador y de la GPU del cliente.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios o habla superpuesta; la probabilidad de no-speech ayuda a mitigarlo pero no lo elimina.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de licencia y atribución del modelo original de OpenAI.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad sobre el artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danyalmalik/Whisper-Large-v3-ONNX-WebGPU
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio del runtime: https://github.com/mdanyalmalik/qi-runtime
- Repositorio de Quick Inference: https://github.com/mdanyalmalik/quick-inf
