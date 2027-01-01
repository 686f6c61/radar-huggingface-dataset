# ggufvault/Qwen3-TTS-12Hz-1.7B-Base-i1-GGUF

## Resumen

`ggufvault/Qwen3-TTS-12Hz-1.7B-Base-i1-GGUF` es una cuantización GGUF en formato i1 (iMatrix) del modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base`, un modelo de síntesis de voz (text-to-speech) de la familia Qwen3-TTS con una frecuencia de generación de 12 Hz. Lo publica el usuario ggufvault, no el equipo de Qwen, y su propósito es ofrecer versiones compactas (IQ4_NL, IQ4_XS e IQ3_M) ejecutables con llama.cpp, Ollama, LM Studio, Jan y Open WebUI en equipos locales.

Aunque el pipeline declarado en el Hub es `text-generation` y la librería es `transformers`, la arquitectura real declarada en la model card es `Qwen3TTSForConditionalGeneration` (`qwen3_tts`), orientada a síntesis de voz y no a generación de texto convencional. El modelo base tiene 1.733.157.888 parámetros según los metadatos del Hub (la model card indica 1,93B), y el repositorio de cuantizaciones ocupa 3,3 GB.

Su relevancia actual radica en que permite desplegar un modelo TTS de 1,7B en hardware de consumo mediante cuantizaciones no lineales con protección de tensores de salida y embeddings en Q8_0, manteniendo la licencia Apache 2.0 del modelo original. El repositorio se creó el 29 de diciembre de 2026 y acumula 832 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3TTSForConditionalGeneration (`qwen3_tts`), arquitectura TTS con generación a 12 Hz |
| Parametros totales | 1.733.157.888 (metadatos del Hub); 1,93B según la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1 con protección de tensores, `sota_protect`, corpus `bartowski_v6`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

Nota: las cuantizaciones estáticas K-Quants (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen por separado en `ggufvault/Qwen3-TTS-12Hz-1.7B-Base-GGUF`.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3TTSForConditionalGeneration` (`qwen3_tts`), una arquitectura específica de síntesis de voz con generación a 12 Hz, según la model card. No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención, tokens de entrenamiento ni proceso de alineación (RLHF/DPO) en la información proporcionada.

Esta publicación concreta no reentrena el modelo: aplica cuantización no lineal IQ* con llama.cpp sobre el modelo base, protegiendo los tensores de salida y embeddings en Q8_0. La calibración se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, código y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los valores por defecto de muestreo del modelo base son `temperature=0.9`, `top_p=1.0`, `top_k=50` y `repetition_penalty=1.05`.

## Capacidades

- Síntesis de voz (text-to-speech) a 12 Hz, función principal del modelo base Qwen3-TTS.
- Generación condicional de audio a partir de texto, según la arquitectura `Qwen3TTSForConditionalGeneration`.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y con la librería `transformers`.
- Soporte de cuantización con cuantizaciones IQ4_NL, IQ4_XS e IQ3_M para reducir huella de memoria.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento para esta publicación.

## Casos de uso

- Lectura de textos en local: convertir artículos, documentos o contenido de blog en audio mediante llama.cpp u Ollama con una cuantización IQ4_XS, reduciendo el peso del modelo a un rango manejable en GPU de consumo.
- Asistentes de voz en aplicaciones de escritorio: integrar el GGUF en LM Studio, Jan o Open WebUI para generar respuestas habladas sin depender de servicios en la nube.
- Accesibilidad: leer en voz alta notificaciones, correos o mensajes en aplicaciones de escritorio y móviles con soporte de llama.cpp.
- Generación de audiolibros y pódcast: sintetizar textos largos en lotes en un servidor con GPU de gama media, aprovechando la cuantización IQ4_NL para equilibrar calidad y velocidad.
- Pruebas de concepto de TTS en entornos con VRAM limitada: usar IQ3_M cuando la memoria sea escasa y IQ4_XS cuando se busque mejor fidelidad.
- Automatización de avisos por voz en sistemas de monitorización: generar mensajes de alerta hablados desde scripts que invocan el modelo vía Ollama o llama.cpp.
- Evaluación comparativa de cuantizaciones: medir calidad de audio y latencia entre IQ4_NL, IQ4_XS e IQ3_M frente a las K-Quants del repositorio hermano.

## Benchmarks y rendimiento

La model card incluye resultados de consistencia de contenido del modelo base Qwen3-TTS en el conjunto SEED (test-zh y test-en). Los valores disponibles son los siguientes (no se indica si son errores o puntuaciones donde menor es mejor):

| Modelo | SEED test-zh | SEED test-en |
|---|---|---|
| Seed-TTS | 1,12 | 2,25 |
| MaskGCT | 2,27 | 2,62 |
| E2 TTS | 1,97 | 2,19 |
| F5-TTS | 1,56 | 1,83 |
| Spark TTS | 1,20 | 1,98 |
| Llasa-8B | 1,59 | 2,97 |
| KALL-E | 0,96 | 1,94 |
| FireRedTTS 2 | 1,14 | 1,95 |
| CosyVoice 3 | 0,71 | 1,45 |
| MiniMax-Speech | 0,83 | 1,65 |
| Qwen3-TTS-25Hz-0.6B-Base | 1,18 | 1,64 |
| Qwen3-TTS-25Hz-1.7B-Base | 1,10 | 1,49 |

La información proporcionada no incluye las filas correspondientes a Qwen3-TTS-12Hz-1.7B-Base ni a las versiones 12Hz de 0.6B, por lo que no se dispone de resultados propios de esta variante a 12 Hz. Tampoco hay benchmarks de la versión cuantizada IQ4_NL, IQ4_XS o IQ3_M frente al modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; como referencia, el repositorio de cuantizaciones ocupa 3,3 GB en su conjunto, por lo que cada archivo IQ4 o IQ3 debería situarse en un rango de aproximadamente 1 a 2 GB, aunque ese dato concreto no figura en la información.
- GPU recomendadas: GPU de consumo con 6-8 GB de VRAM son suficientes para cuantizaciones IQ4/IQ3; GPU profesionales como A100 o H100 para servir múltiples sesiones o cargas por lotes.
- Compatibilidad con GPU de consumo: sí, probablemente en GPU con 8 GB de VRAM o más usando IQ4_XS o IQ3_M (estimación no confirmada en la información).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Datos del modelo base Qwen3-TTS en SEED (consistencia de contenido):

| Modelo | Parametros | Frecuencia | SEED test-zh | SEED test-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base (base de esta ficha) | 1,7B-1,93B | 12 Hz | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-TTS-25Hz-1.7B-Base | 1,7B | 25 Hz | 1,10 | 1,49 | Apache 2.0 (según base) | Hugging Face |
| Qwen3-TTS-25Hz-0.6B-Base | 0,6B | 25 Hz | 1,18 | 1,64 | Apache 2.0 (según base) | Hugging Face |
| CosyVoice 3 | no disponible | no disponible | 0,71 | 1,45 | no disponible | no disponible |
| FireRedTTS 2 | no disponible | no disponible | 1,14 | 1,95 | no disponible | no disponible |

No se dispone de datos de las variantes 12Hz de 0.6B ni de benchmarks de la versión cuantizada frente a otras cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación y artefactos de audio: las cuantizaciones IQ3_M e IQ4_XS degradan los pesos de forma más agresiva que las K-Quants; se recomienda evaluar la calidad auditiva antes de producción.
- Etiqueta de pipeline errónea: el Hub declara `text-generation` y la librería `transformers`, pero la arquitectura es de síntesis de voz (`qwen3_tts`). No asumir que el modelo funcione como un LLM de texto convencional.
- Idiomas soportados: no disponible en la información; no asumir multilingüismo sin verificar la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base `Qwen/Qwen3-TTS-12Hz-1.7B-Base` por si añade condiciones adicionales.
- Es una cuantización no oficial publicada por un tercero (ggufvault), no por el equipo de Qwen; la reproducibilidad y exactitud de la cuantización no están garantizadas por el autor original del modelo.
- No se indican parámetros de contexto, tamaño de vocabulario ni requisitos de hardware específicos para esta cuantización.
- En caso de usarse en producción, fijar los parámetros de muestreo documentados (`temperature=0.9`, `top_p=1.0`, `top_k=50`, `repetition_penalty=1.05`) en lugar de valores arbitrarios.

## Enlaces

- Modelo cuantizado: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Cuantizaciones K-Quants alternativas: https://huggingface.co/ggufvault/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de arquitectura de Qwen3-TTS (referenciada en la model card): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3-TTS-Repo/overview.png
