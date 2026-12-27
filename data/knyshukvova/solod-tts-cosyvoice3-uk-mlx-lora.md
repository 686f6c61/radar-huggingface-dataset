# knyshukvova/Solod-TTS-CosyVoice3-UK-mlx-lora

## Resumen

Solod-TTS-CosyVoice3-UK-mlx-lora es un adaptador LoRA publicado en formato MLX para el modelo de sintesis de voz Fun-CosyVoice3-0.5B-2512 (conversion fp16 de mlx-community), especializado en texto a voz en ucraniano con control de emociones. Lo desarrolla Volodymyr Knyshuk bajo el nombre de proyecto Solod-TTS, en lo que el autor describe como la primera beta (Beta 1) de su linea de sintesis de voz local para Apple Silicon.

El adaptador se aplica sobre el modulo de lenguaje de habla (speech LM, basado en Qwen2) del modelo base, con rango 16 y alpha 32, y ataca las proyecciones `q/k/v/o/gate/up/down`. Incluye ademas la cabeza de sintesis `llm_decoder.weight` entrenada; los modulos de flow y vocoder permanecen congelados. El modelo base tiene 0,5 millones de parametros nominales segun su nombre comercial (0.5B, es decir, 500 millones), y el repositorio del adaptador ocupa 0,1 GB.

Su relevancia actual reside en que permite sintesis de voz ucraniana con once estilos emocionales de forma completamente local en hardware Apple Silicon, sin APIs en la nube ni envio de datos fuera del dispositivo, con licencia Apache-2.0. Requiere una grabacion de referencia corta del hablante para clonar la voz, y esta pensado para voces propias o con permiso explicito del hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el speech LM basado en Qwen2 de Fun-CosyVoice3-0.5B-2512 (rango 16, alpha 32, proyecciones q/k/v/o/gate/up/down) |
| Parametros totales | Adaptador LoRA de rango 16 sobre modelo base de 0,5B (0.5B nominales); numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base de referencia esta en fp16; no se documentan otras cuantizaciones para el adaptador) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`), libreria MLX para Apple Silicon |

## Arquitectura y entrenamiento

El adaptador modifica unicamente el speech LM de CosyVoice3, que esta construido sobre Qwen2, aplicando Low-Rank Adaptation con rango 16 y alpha 32 en las matrices `q/k/v/o/gate/up/down`. Ademas del LoRA, el fichero `adapter.safetensors` contiene la cabeza de sintesis `llm_decoder.weight` entrenada durante el ajuste fino; los modulos de flow matching y el vocoder del modelo base no se entrenan. El resultado se carga sobre `mlx-community/Fun-CosyVoice3-0.5B-2512-fp16` y se ejecuta con la libreria MLX de Apple.

Los datos de entrenamiento provienen de tres fuentes ucranianas: el dataset `knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions` (4 voces, 8.000 clips emocionales, 8,06 horas), `knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions` (24 voces sinteticas, 14.880 clips, 26,75 horas, de las que el autor indica que se usaron 12.158 clips y 23,10 horas) y lecturas de estudio de las voces Lada, Mykyta, Oleksa y Tetiana procedentes de `Yehor/opentts-uk` (17.870 clips unicos, 18,38 horas). La mezcla final contempla 28 voces y una lista de entrenamiento de 39.868 clips y 51,43 horas, repartidas en 19.934 clips emocionales (30,78 horas) y 19.934 clips de estudio (20,65 horas). No se documenta en la informacion disponible si hubo RLHF, DPO ni otras fases de alineacion. El formato de instruccion es textual: `You are a helpful assistant. Speak Ukrainian, style happy.<|endofprompt|>`, lo que permite controlar el estilo de la sintesis mediante la etiqueta de estilo.

## Capacidades

- Sintesis de voz en ucraniano a partir de texto, condicionada a un clip de referencia corto del hablante.
- Control de once estilos emocionales mediante etiqueta en la instruccion: `neutral`, `happy`, `sad`, `angry`, `fearful`, `surprised`, `calm`, `excited`, `sarcastic`, `whispering` y `shouting`.
- Clonacion de voz a partir de una grabacion corta de referencia (el autor recomienda usar solo voces propias o con permiso del hablante).
- Ejecucion 100 % local sobre Apple Silicon mediante MLX, sin llamadas a APIs en la nube.
- Respeto y conservacion de las marcas de acento ucranianas (U+0301) en el texto de entrada.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio de entrada multilingue ni razonamiento multi-paso; el modelo es unicamente de texto a voz.

## Casos de uso

- Accesibilidad y lectura de contenidos: synthesizar articulos, noticias o documentacion en ucraniano con una voz propia para dispositivos Apple, con ejecucion local y sin conexion.
- Audiolibros y narracion: usar el control de estilos (`neutral`, `calm`, `excited`, `whispering`) para alternar tono narrativo segun la escena, con un clip de referencia de la voz del narrador.
- Asistentes de voz integrados en apps de macOS o iOS: el adaptador MLX se integra en aplicaciones nativas de Apple Silicon y permite respuestas habladas con baja dependencia de red, manteniendo los textos dentro del dispositivo.
- Generacion de locuciones para marketing o redes sociales en ucraniano: producir varias versiones de un mismo texto en estilos distintos (`happy`, `excited`, `sarcastic`) para A/B testing, con una voz autorizada.
- Prototipado de interfaz conversacional con emociones: insertar un `style` en la etiqueta de la instruccion para simular respuestas de un asistente en distintos estados de animo durante el desarrollo de un bot.
- Sitios web o aplicaciones educativas de aprendizaje de ucraniano: ofrecer reproduccion de vocabulario y frases respetando las marcas de acento (U+0301) para pronunciacion correcta.
- Accesibilidad para personas con discapacidad visual: leer pantalla o documentos en macOS usando el modelo localmente, aprovechando la licencia Apache-2.0 para redistribucion en aplicaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el modelo base CosyVoice3-0.5B requiere previsiblemente entre 1 y 2 GB en fp16 para 500 millones de parametros, aunque el autor no publica cifras exactas; el repositorio del adaptador ocupa 0,1 GB.
- GPU recomendadas: el modelo esta disenado para Apple Silicon (MLX). No se documentan requisitos para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en consumer GPU: si, en equipos Apple con chip M-series (memoria unificada), segun el enfoque del repositorio; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: biblioteca MLX (unica via documentada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Debe aplicarse como LoRA con rango 16 y alpha 32 sobre el modelo base `mlx-community/Fun-CosyVoice3-0.5B-2512-fp16`, seguido de la carga de `adapter.safetensors` en el LLM; flow y vocoder permanecen congelados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| Solod-TTS-CosyVoice3-UK-mlx-lora | LoRA sobre TTS | Adaptador sobre base 0,5B | No disponible | Apache-2.0 | Ucraniano | Hugging Face, MLX |
| mlx-community/Fun-CosyVoice3-0.5B-2512-fp16 | Modelo base TTS | 0,5B (500M) | No disponible | Apache-2.0 | No disponible | Hugging Face, MLX |
| FunAudioLLM/Fun-CosyVoice3-0.5B-2512 | Modelo base TTS | 0,5B (500M) | No disponible | Apache-2.0 | No disponible | Hugging Face |
| Yehor/opentts-uk | Dataset de referencia (fuente de datos) | No aplica | No aplica | Apache-2.0 | Ucraniano | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos explicitos en la informacion disponible, pero las voces de entrenamiento son 28 y de fuentes sinteticas o de estudio, lo que puede limitar la cobertura de acentos y variantes dialectales del ucraniano.
- Riesgo de alucinacion: no aplica de forma directa a un modelo de TTS, pero si puede producir pronunciaciones erroneas en nombres raros o marcas de acento ausentes; el autor recomienda conservar las marcas U+0301.
- Un clip de referencia corto o con ruido puede debilitar la identidad del hablante clonado.
- Restricciones de licencia: Apache-2.0 permite uso comercial y redistribucion, pero el autor prohibe clonar voces ajenas sin consentimiento, suplantar a personas reales, generar discurso enganoso sobre la identidad del hablante y usar el modelo para fraude o acoso.
- El desarrollo del proyecto es individual (autor unico), esta etiquetado como Beta 1 y no cuenta con benchmarks publicos que permitan comparar objetivamente su calidad frente a otros sistemas TTS.
- Limitacion de idioma: solo ucraniano; no se documenta soporte multilingue.
- Al ser un adaptador MLX, la portabilidad fuera de Apple Silicon no esta verificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx-lora
- Modelo base (MLX): https://huggingface.co/mlx-community/Fun-CosyVoice3-0.5B-2512-fp16
- Modelo base original: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Dataset: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-OpenTTS-Voices-Emotions
- Dataset: https://huggingface.co/datasets/knyshukvova/Solod-TTS-UK-Synthetic-Voices-Emotions
- Dataset: https://huggingface.co/datasets/Yehor/opentts-uk
- Carpeta con ejemplos fusionados: https://huggingface.co/knyshukvova/Solod-TTS-CosyVoice3-UK-mlx
