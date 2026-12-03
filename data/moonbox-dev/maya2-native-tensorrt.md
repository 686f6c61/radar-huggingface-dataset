# moonbox-dev/maya2-native-TensorRT

## Resumen

Maya 2 Native TensorRT es una compilación de motores TensorRT del modelo de síntesis de voz Maya 2 Native, desarrollado originalmente por maya-research y empaquetado por moonbox-dev para GPUs NVIDIA RTX. Se trata de un modelo text-to-speech con capacidad de clonación de voz, orientado a la generación de audio a 24 kHz en inglés y varias lenguas índicas (hindi, tamil, telugu, bengalí, entre otras). El paquete incluye los motores TensorRT ya compilados junto con un runner en numpy y Polygraphy que no requiere PyTorch en tiempo de inferencia.

La relevancia de esta distribución radica en su enfoque de despliegue: los motores están compilados con compatibilidad de hardware (Ampere y posteriores, es decir, RTX 30, 40 y 50) y de versión (cualquier TensorRT 10.x desde 10.13), lo que evita recompilaciones específicas por GPU a costa de una ligera pérdida de velocidad. El repositorio ocupa 6,5 GB e incluye los pesos del backbone divididos en cinco motores, además de componentes auxiliares como el codificador de voz ECAPA, el módulo de profundidad y el modelo de decodificación Mimi.

La arquitectura subyacente combina un backbone basado en Qwen3 con el codec neuronal Mimi para la generación de audio, siguiendo el pipeline de Maya 2 Native. La licencia es doble (Apache 2.0 y CC-BY 4.0) y el modelo está pensado para inferencia en producción sobre GPUs de consumo y profesionales de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone basado en Qwen3 con codec Mimi para audio; pipeline TTS con codificador de voz ECAPA y módulo de profundidad |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16 (única precisión publicada en este repositorio) |
| Idiomas soportados | Inglés, hindi, tamil, telugu, bengalí (según etiquetas); resto no disponible |
| Licencia | Apache 2.0 y CC-BY 4.0 (licencia compuesta, ver NOTICE) |
| Formato de pesos | Motores TensorRT (.engine), arrays numpy (.npy), JSON de configuración y scripts Python |

## Arquitectura y entrenamiento

El modelo base Maya 2 Native emplea un backbone derivado de Qwen3 que actúa como generador de representaciones lingüísticas y prosódicas, acoplado a un codec neuronal Mimi para la síntesis de audio a 24 kHz. El pipeline incluye además un codificador de hablante ECAPA para la clonación de voz, un módulo de profundidad y componentes de normalización de texto (lexicón, reglas y conversión de números para varias lenguas índicas). La distribución TensorRT divide el backbone en cinco motores (`backbone_0` a `backbone_4`) y añade un motor de profundidad de 1,45 GB y un motor ECAPA de 141,5 MB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta distribución es la compilación con compatibilidad de hardware y versión, que permite ejecutar los mismos motores en cualquier GPU Ampere o posterior con TensorRT 10.13 o superior, sin recompilación. El runner (`trt_runner.py`) usa únicamente TensorRT, Polygraphy y numpy, eliminando la dependencia de PyTorch en inferencia.

## Capacidades

- Síntesis de voz (text-to-speech) a 24 kHz con salida de audio de alta calidad.
- Clonación de voz mediante codificador de hablante ECAPA, con clips de referencia de hasta 12 segundos.
- Soporte multilingüe para inglés y varias lenguas índicas: hindi, tamil, telugu y bengalí (según etiquetas del repositorio).
- Normalización de texto específica para lenguas índicas (números en assamese, reglas de identificadores, lexicón).
- Procesamiento por ventanas de 192 frames en el decodificador Mimi para secuencias superiores a 15,4 segundos.
- Inferencia sin PyTorch mediante runner numpy + TensorRT + Polygraphy.
- No se menciona soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al tratarse de un modelo TTS.

## Casos de uso

- Generación de audiolibros y contenido narrado: el modelo sintetiza voz a 24 kHz con clonación de hablante, adecuado para producir narraciones con una voz de referencia consistente a lo largo de capítulos largos gracias al procesamiento por ventanas del decodificador Mimi.
- Doblaje y localización a lenguas índicas: permite generar pistas de voz en hindi, tamil, telugu y bengalí a partir de texto, útil para adaptar contenido audiovisual a mercados regionales de la India.
- Asistentes de voz para atención al cliente: la clonación de voz permite mantener una identidad de marca consistente, y el pipeline sin PyTorch facilita el despliegue en servidores con GPUs RTX sin stack de deep learning completo.
- Accesibilidad y lectura de textos: conversión de documentos y contenido web a audio en inglés y lenguas índicas para usuarios con discapacidad visual o preferencia por consumo auditivo.
- Prototipado rápido de productos de voz: los motores precompilados con compatibilidad Ampere+ y TensorRT 10.13+ permiten ejecutar el modelo en estaciones de trabajo RTX 30/40/50 sin recompilar, acelerando la validación de ideas.
- Generación de voces sintéticas para videojuegos y medios interactivos: la clonación de voz y la salida a 24 kHz permiten crear diálogos de personajes con timbres diferenciados a partir de clips de referencia cortos.
- Investigación en TTS multilingüe: el paquete incluye componentes de normalización de texto y motores separados que facilitan el análisis y la experimentación con el pipeline.

## Benchmarks y rendimiento

Los datos disponibles corresponden únicamente a la compilación fp16 en inglés, comparada con la build ONNX fp16 del mismo modelo:

| Métrica | TensorRT fp16 | ONNX fp16 |
|---|---|---|
| WER (seeds 0-7, inglés) | 1,51 % | 0,45 % |
| Similitud de voz | 0,959 | 0,953 |
| DNSMOS | 3,17 | 3,18 |
| RTF (real-time factor) | 0,51 | 1,21 |

El RTF de 0,51 indica que la compilación TensorRT genera audio aproximadamente al doble de velocidad que tiempo real, frente al 1,21 de la build ONNX (más lenta que tiempo real). El coste es un aumento del WER (1,51 % frente a 0,45 %), mientras que la similitud de voz y la calidad perceptual (DNSMOS) se mantienen prácticamente iguales. No se han publicado resultados de benchmarks para otras lenguas ni para otras precisiones en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 6,5 GB en disco; en VRAM, los motores del backbone suman aproximadamente 3,1 GB en fp16, más 1,45 GB del motor de profundidad, 141,5 MB de ECAPA y los arrays auxiliares (audio_in_table de 268,4 MB, embed_text de 796,9 MB), lo que sitúa el consumo en torno a 5-6 GB en fp16.
- GPU recomendadas: NVIDIA Ampere o posterior, es decir, RTX 30, 40 y 50 series, así como A100 y H100 (compatibilidad de hardware declarada por el autor).
- Cabe en GPU de consumo: sí, en RTX 3060 y superiores con al menos 6-8 GB de VRAM.
- Opciones de despliegue: TensorRT 10.13 o superior con el runtime lean (`tensorrt-cu12`, `tensorrt-lean-cu12`), Polygraphy y numpy. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: RTF de 0,51 en inglés con fp16, es decir, aproximadamente el doble de velocidad que tiempo real en el hardware de referencia del autor (no especificado).

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maya 2 Native TensorRT (este) | TTS con clonación de voz | Inglés y lenguas índicas | TensorRT engines | Apache 2.0 + CC-BY 4.0 | Hugging Face (moonbox-dev) |
| Maya 2 Native (ONNX) | TTS con clonación de voz | Inglés y lenguas índicas | ONNX | Apache 2.0 + CC-BY 4.0 | Hugging Face (moonbox-dev) |
| Maya 2 Native (original) | TTS con clonación de voz | Inglés y lenguas índicas | no disponible | no disponible | Hugging Face (maya-research) |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de otros sistemas TTS comparables (por ejemplo, modelos de la familia XTTS, Bark o VITS). No se dispone de parámetros totales ni de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El WER en inglés de la compilación TensorRT (1,51 %) es más de tres veces superior al de la build ONNX (0,45 %), lo que puede afectar a aplicaciones donde la fidelidad de la transcripción sea crítica.
- La única precisión publicada es fp16; no hay versiones int8 ni fp32 en este repositorio, lo que limita el ajuste fino de rendimiento y precisión.
- La clonación de voz conlleva riesgos de suplantación de identidad y uso indebido; es responsabilidad del desplegador aplicar controles de consentimiento y marcas de agua.
- La compatibilidad de hardware y versión tiene un coste de velocidad frente a motores compilados para una GPU concreta, según advierte el propio autor.
- Los clips de voz de referencia están limitados a 12 segundos, y el decodificador Mimi procesa en ventanas de 192 frames a partir de 15,4 segundos, lo que puede introducir artefactos en secuencias muy largas.
- La licencia es compuesta (Apache 2.0 y CC-BY 4.0) con un NOTICE específico; debe revisarse antes de uso comercial.
- No se dispone de información sobre sesgos por idioma o dialecto, ni sobre el rendimiento en lenguas distintas del inglés.
- El modelo está diseñado exclusivamente para síntesis de voz; no soporta razonamiento, código ni tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/maya2-native-TensorRT
- Modelo base: https://huggingface.co/maya-research/maya2-native
- Build ONNX del mismo autor: https://huggingface.co/moonbox-dev/maya2-native-ONNX
- Aviso de licencia (NOTICE): https://huggingface.co/moonbox-dev/maya2-native-ONNX/blob/main/NOTICE
