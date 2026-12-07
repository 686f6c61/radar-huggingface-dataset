# Micklavin/qwen3-tts-1.7b-anglophile-voicedesign-v2-mlx-8bit

## Resumen

Anglophile VoiceDesign v2 (MLX 8-bit) es una conversión al formato MLX del modelo Qwen3-TTS-12Hz-1.7B-VoiceDesign, un sistema de síntesis de voz (text-to-speech) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta la publica Mick Lavin (Micklavin) e incorpora un adaptador LoRA propio, denominado Anglophile VoiceDesign v2, fusionado con el modelo base y cuantizado a 8 bits para su ejecución eficiente en hardware Apple Silicon mediante el framework MLX.

El modelo resuelve la generación de audio de habla a partir de texto con control de diseño de voz (voice design), es decir, la capacidad de describir o condicionar el timbre y las características de la voz generada. El adaptador Anglophile está orientado a un acento o estilo de inglés concreto, según se deduce de su nombre y de los corpus de entrenamiento citados (CSTR VCTK 0.92, OpenSLR 83 y Mozilla Common Voice).

Con 1.916.676.352 parámetros (aproximadamente 1,7B) y un tamaño de repositorio de 3,1 GB, es un modelo de tamaño medio que puede ejecutarse en equipos de consumo con suficiente memoria unificada. Su relevancia radica en ofrecer una alternativa local, cuantizada y ejecutable en Mac para síntesis de voz con control de estilo, si bien su licencia CC BY-SA 4.0 impone obligaciones de compartir igual que conviene evaluar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (modelo de síntesis de voz basado en transformer; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 1.916.676.352 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits, cuantización afín (affine), tamaño de grupo 64 |
| Idiomas soportados | no disponibles (el adaptador está orientado al inglés británico según su denominación y corpus de entrenamiento) |
| Licencia | CC BY-SA 4.0 (modelo base Apache-2.0) |
| Formato de pesos | safetensors (MLX 8-bit) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-TTS-12Hz-1.7B-VoiceDesign, un sistema de text-to-speech de Qwen con una frecuencia de muestreo o tokenización de audio de 12 Hz según indica su nombre. La información proporcionada no detalla la arquitectura interna del modelo base (tipo de decoder, tokenizador de audio o mecanismo de condicionamiento de voz), por lo que no es posible describirla con precisión. Esta versión concreta es el resultado de fusionar el adaptador LoRA `Micklavin/qwen3-tts-1.7b-anglophile-voicedesign-v2` con el modelo base fijado en el commit `5ecdb67327fd37bb2e042aab12ff7391903235d3`, y posteriormente convertir el resultado a MLX con cuantización afín de 8 bits y grupo de 64.

El adaptador se entrenó, según los créditos de atribución, con datos de CSTR VCTK 0.92, OpenSLR 83 y Mozilla Common Voice, corpus habituales de habla en inglés con distintos acentos. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye un archivo `respellings.json` con una lista de respelling (reescritura fonética aproximada) que debe aplicarse al texto de entrada antes de la síntesis, lo que sugiere un mecanismo de normalización textual orientado a mejorar la pronunciación.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés, con salida de audio.
- Diseño de voz (voice design): el modelo base permite condicionar las características de la voz generada.
- Adaptación de acento o estilo mediante el adaptador Anglophile, orientado a una variante del inglés.
- Aplicación de respelling fonético previo a la síntesis mediante `respellings.json`.
- Ejecución local en hardware Apple Silicon gracias al formato MLX.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Generación de locuciones para vídeos y pódcasts en local: el modelo puede sintetizar narraciones en inglés con una voz de estilo definido, ejecutándose en un Mac sin depender de servicios en la nube, lo que resulta útil para creadores que necesitan privacidad y bajo coste.
- Prototipado de asistentes de voz: los desarrolladores pueden integrar el modelo en un pipeline de TTS para probar respuestas habladas en un asistente conversacional, aprovechando el control de voz del modelo base.
- Doblaje y localización de contenido: el adaptador orientado al inglés británico permite generar versiones con acento concreto de guiones ya escritos, aplicando previamente el respelling para corregir pronunciaciones.
- Accesibilidad: conversión de texto a voz para lectura de documentos o interfaces en aplicaciones de accesibilidad, ejecutándose de forma local en el dispositivo del usuario.
- Investigación en síntesis de voz: el modelo sirve como base para experimentar con adaptadores LoRA y cuantización MLX, comparando calidad y latencia frente al modelo original en precisión completa.
- Generación de voces para videojuegos o prototipos: creación rápida de líneas de diálogo con un estilo de voz consistente, siempre que se cuente con el consentimiento de las voces clonadas.
- Evaluación de despliegue en Apple Silicon: útil para equipos que quieran medir el rendimiento de un TTS de 1,7B cuantizado a 8 bits en Mac antes de decidir una arquitectura de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 3,1 GB en 8 bits; se recomienda al menos 4-6 GB de memoria unificada libre para cargar el modelo y ejecutar la inferencia con margen.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente, dado que el formato es MLX.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de esta conversión; para CUDA sería más adecuado usar el modelo base en formato original.
- Opciones de despliegue: framework MLX en macOS; no se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Anglophile VoiceDesign v2 (MLX 8-bit) | 1,92B | no disponible | safetensors MLX 8-bit | CC BY-SA 4.0 | Adaptador LoRA fusionado, orientado a Apple Silicon |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | ~1,7B | no disponible | safetensors | Apache-2.0 | Modelo original sin adaptador ni cuantización MLX |
| Otros TTS open source de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0: cualquier redistribución de los pesos o de obras derivadas debe mantener la misma licencia y conservar `LICENSE` y `ATTRIBUTION.md`. El uso comercial es posible, pero con obligación de compartir igual.
- El audio generado no queda cubierto por la licencia, pero la clonación de voces requiere el consentimiento expreso del hablante; solo debe clonarse la propia voz o voces con permiso.
- Modelo derivado de un adaptador LoRA entrenado con corpus de habla concretos (VCTK, OpenSLR 83, Common Voice), lo que puede introducir sesgos de acento, género o estilo presentes en esos datos.
- Riesgo de alucinación o artefactos en el audio: como todo TTS generativo, puede producir pronunciaciones incorrectas, ruido o inestabilidad en textos largos o atípicos.
- Idiomas soportados no documentados; el adaptador está orientado al inglés, por lo que el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no disponible; no se conocen los límites máximos de texto de entrada.
- Requiere aplicar `respellings.json` al texto antes de la síntesis; omitirlo puede degradar la pronunciación.
- Formato MLX exclusivo para Apple Silicon; no es directamente portable a CUDA sin reconversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micklavin/qwen3-tts-1.7b-anglophile-voicedesign-v2-mlx-8bit
- Adaptador LoRA: https://huggingface.co/Micklavin/qwen3-tts-1.7b-anglophile-voicedesign-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Framework MLX: https://github.com/ml-explore/mlx
