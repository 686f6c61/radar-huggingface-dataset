# HydroLabs/ZONOS3-Mini-swift-q8

## Resumen

ZONOS3-Mini-swift-q8 es una conversion cuantizada a 8 bits del modelo de sintesis de voz ZONOS3-Mini de Zyphra, empaquetada en formato MLX affine (group size 32) para su uso en dispositivos Apple mediante la libreria Swift mlx-zonos3-tts-swift. El modelo resuelve la generacion de audio a partir de texto (text-to-speech) a 44,1 kHz, lo que permite obtener voz sintetizada de alta calidad directamente en iPhone, iPad y Mac sin depender de servidores externos.

La relevancia de esta ficha radica en que se trata de un build especifico para inferencia on-device en el ecosistema Apple: el backbone se exporta desde el checkpoint original de Zyphra con cuantizacion Q8_0 (round-to-nearest para matrices grandes, F16/F32 para el resto) y se reempaqueta bit a bit en formato MLX. No existe version de 4 bits, lo que indica una apuesta por preservar la fidelidad acustica frente a la reduccion agresiva de tamano.

El modelo conserva los componentes originales de Zyphra: un decoder keep2_plain y un encoder de hablante MECT-B2, ademas del tokenizador SuperBPE y 27 voces por defecto con embeddings de hablante de 192 dimensiones. La licencia es Apache-2.0 y la conversion no anade terminos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de ZONOS3-Mini (checkpoint lm/zonos3_mini) con decoder keep2_plain y encoder de hablante MECT-B2; empaquetado MLX affine |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits, round-to-nearest) para matrices grandes; F16/F32 para el resto; group size 32 en MLX affine |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX affine 8-bit), config.json, tokenizer.json, voices.json |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint de Zyphra ZONOS3-Mini, un sistema text-to-speech de 44,1 kHz. El backbone se exporta con la herramienta propia de Zyphra (`tools/convert_gguf.py lm --outtype q8_0`), que aplica cuantizacion Q8_0 round-to-nearest a las matrices grandes y mantiene F16/F32 en el resto de tensores. Posteriormente, la herramienta del port Swift (`Tools/convert_gguf.py`) reempaqueta esos pesos bit a bit en forma MLX affine con group size 32. El decoder (`zac-keep2.gguf`) y el encoder de hablante (`spk-encoder.gguf`) son los ficheros publicados por Zyphra sin modificaciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable de esta ficha es el pipeline de conversion: preserva la fidelidad numerica del checkpoint original mediante reempaquetado bit a bit, y opta por no ofrecer una variante de 4 bits, lo que sugiere que la cuantizacion a 8 bits es el minimo viable para mantener la calidad acustica en inferencia on-device.

## Capacidades

- Sintesis de voz (text-to-speech) a 44,1 kHz a partir de texto de entrada.
- Clonacion o seleccion de hablante mediante embeddings de 192 dimensiones; incluye 27 voces por defecto en `voices.json`.
- Tokenizacion SuperBPE para el texto de entrada.
- Inferencia on-device en iPhone, iPad y Mac mediante MLX y Swift.
- Integracion con la API Swift `Zonos3TTS(directory:)` y el metodo `synthesize(text:speakerEmbedding:)`.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo thinking.

## Casos de uso

- Lectura de articulos y documentos en apps iOS: el modelo sintetiza texto a 44,1 kHz en el propio dispositivo, sin enviar contenido a servidores externos, lo que resulta adecuado para apps de lectura con requisitos de privacidad.
- Accesibilidad para personas con discapacidad visual: integracion en apps de VoiceOver o lectores de pantalla personalizados que necesiten voces de mayor calidad que las del sistema, con 27 voces seleccionables.
- Asistentes de voz offline en macOS: un asistente de escritorio puede generar respuestas habladas localmente gracias a la inferencia MLX en Mac, eliminando la latencia de red.
- Audiolibros y contenido narrado generado localmente: el modelo permite narrar textos largos con una voz consistente mediante el embedding de hablante fijo, sin cuotas de API.
- Prototipado de interfaces conversacionales en Swift: la API `Zonos3TTS` facilita integrar sintesis en apps de mensajeria o chatbots de voz durante el desarrollo.
- Aprendizaje de idiomas: generacion de pronunciaciones de referencia con distintas voces para apps de practica, siempre que el modelo base soporte el idioma objetivo (no confirmado en la informacion disponible).
- Demos y pruebas de concepto de TTS en el ecosistema Apple: al ser un build MLX con licencia Apache-2.0, sirve para evaluar la calidad de ZONOS3-Mini antes de adoptar el checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un build MLX para Apple Silicon, el consumo se mide en memoria unificada, no en VRAM dedicada.
- GPU recomendadas: chips Apple Silicon (serie M) en Mac; el modelo esta pensado para iPhone, iPad y Mac con soporte MLX.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en esta conversion.
- Opciones de despliegue: libreria Swift mlx-zonos3-tts-swift sobre MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| HydroLabs/ZONOS3-Mini-swift-q8 | no disponible | no disponible | Apache-2.0 | safetensors MLX, Apple Silicon | Build 8-bit on-device |
| Zyphra/ZONOS3-Mini (base) | no disponible | no disponible | Apache-2.0 | checkpoint original | Modelo de referencia sin cuantizar |
| Otros TTS open source (p. ej. Kokoro, XTTS) | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Solo se distribuye cuantizacion de 8 bits; no hay version de 4 bits, lo que limita la reduccion de memoria en dispositivos con recursos escasos.
- El modelo esta atado al ecosistema Apple (MLX y Swift); no es directamente utilizable en Linux con GPU NVIDIA sin reconversion.
- No se especifican los idiomas soportados; no se puede asumir cobertura multilingue.
- No se documentan sesgos del modelo base ni tasas de alucinacion en la sintesis; la evaluacion cualitativa del audio queda pendiente.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el modelo base de Zyphra.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por la comunidad.
- No se dispone de informacion sobre latencia, throughput ni calidad perceptual (MOS) en la documentacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/HydroLabs/ZONOS3-Mini-swift-q8
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Repositorio Swift: https://github.com/xocialize/mlx-zonos3-tts-swift
