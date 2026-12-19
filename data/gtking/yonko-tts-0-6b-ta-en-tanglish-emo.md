# GTKING/yonko-tts-0.6b-ta-en-tanglish-emo

## Resumen

Yonko TTS 0.6B es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario GTKING dentro del proyecto Project Yonko, obtenido mediante ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base. Está especializado en la generación de voz en tamil, tanglish (tamil escrito con alfabeto latino y mezclado con inglés) e inglés, e incorpora clonación de voz y control multiemoción.

El modelo se publica como un checkpoint de entrenamiento concreto (step-006500, época 6) con unas pérdidas de entrenamiento y validación documentadas (train loss 2.4761, val loss 2.5410), lo que indica que se trata de un artefacto de investigación en fase de desarrollo más que de un modelo finalizado. Su relevancia radica en cubrir un nicho poco atendido por los modelos TTS comerciales: la síntesis de voz natural en tamil y tanglish con capacidad de clonación y variación emocional, sobre una arquitectura Qwen3-TTS de 0,6B parámetros bajo licencia Apache 2.0.

El repositorio tiene un tamaño de 98,9 GB y registra 914.643.008 parámetros en los metadatos del Hub, lo que sugiere la presencia de múltiples checkpoints o artefactos auxiliares además de los pesos del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3-TTS (text-to-speech, tokenizador de audio a 12 Hz según el nombre del modelo base) |
| Parámetros totales | 914.643.008 (metadatos del Hub); el nombre del modelo indica 0,6B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Tamil (ta), inglés (en), tanglish (tamil romanizado con mezcla de inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-TTS-12Hz-0.6B-Base |
| Pipeline | text-to-speech |
| Checkpoint | step-006500 (época 6, step 6500) |
| Tamaño del repositorio | 98,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-0.6B-Base, un modelo de síntesis de voz de la familia Qwen3-TTS que, por su denominación, opera con una representación de audio a 12 Hz. Sobre esta base se ha realizado un ajuste fino orientado a tres objetivos: cobertura del tamil y del tanglish, clonación de voz y control multiemoción. La model card no detalla la arquitectura interna (tipo de decoder, codebooks, vocoder) ni la composición del dataset de entrenamiento.

Los datos de entrenamiento publicados se limitan a las métricas del checkpoint: train loss de 2,4761, val loss de 2,5410 y mejor val loss registrada de 2,5380. La pérdida se desglosa en una pérdida principal de Codebook-0 de 0,8243 y una pérdida del sub-talker (codebooks 1 a 15) de 4,7194, lo que confirma una arquitectura de codebooks múltiples típica de los modelos TTS neuronales basados en tokens de audio discretos. No se documenta el uso de RLHF, DPO ni datos específicos sobre número de horas de audio o número de hablantes.

## Capacidades

- Síntesis de voz (text-to-speech) en tamil, inglés y tanglish.
- Clonación de voz a partir de muestras de referencia.
- Control multiemoción de la voz generada.
- Generación de audio a partir de texto con representación de codebooks múltiples (Codebook-0 principal y sub-talker con 15 codebooks).
- Soporte de los dos idiomas declarados en los metadatos (ta, en) y del registro mixto tanglish.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni procesamiento de otros idiomas distintos del tamil y el inglés.

## Casos de uso

- Doblaje y locución en tamil para vídeo y podcast: el modelo permite generar narración en tamil con voces clonadas a partir de muestras de referencia, útil para productoras que necesitan contenido localizado sin contratar locutores para cada pieza.
- Contenido en tanglish para redes sociales: la combinación de tamil romanizado e inglés es habitual en creadores del sur de la India; el modelo puede generar voz para guiones escritos en tanglish, un registro que los TTS multilingües genéricos suelen pronunciar de forma incorrecta.
- Audiolibros y lectura de textos largos: la clonación de voz permite mantener una voz consistente a lo largo de capítulos, y el control emocional ayuda a variar la entonación según el pasaje.
- Atención al cliente en tamil: integrado en un pipeline de IVR o chatbot, el modelo puede sintetizar respuestas en tamil con una voz de marca clonada; requiere validar la latencia y la estabilidad en producción, ya que no se publican datos de throughput.
- Accesibilidad y lectura de pantalla: generación de voz para aplicaciones que leen contenido en tamil o tanglish a usuarios con discapacidad visual, aprovechando la cobertura de un idioma con escaso soporte en TTS open source.
- Prototipado de asistentes de voz multilingües: equipos que desarrollan asistentes para usuarios tamil-hablantes pueden usar el modelo como componente TTS en pruebas de concepto antes de decidir entre una solución open source y una comercial.
- Generación de voces para videojuegos y animación: el control multiemoción permite producir variantes de una misma voz clonada para distintos estados de ánimo de un personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de pérdida del entrenamiento:

| Métrica | Valor |
|---|---|
| Train loss | 2,4761 |
| Val loss | 2,5410 |
| Mejor val loss | 2,5380 |
| Main Codebook-0 loss | 0,8243 |
| Sub-talker (1..15) loss | 4,7194 |

No hay datos de MOS (Mean Opinion Score), WER, similitud de hablante ni comparativas con otros modelos TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 0,6B parámetros declarados en el nombre del modelo, la inferencia en precisión nativa (probablemente fp16/bf16) debería situarse en el rango de 2-4 GB, pero el repositorio ocupa 98,9 GB, lo que apunta a múltiples checkpoints o artefactos adicionales que no deben cargarse completos en memoria.
- GPU recomendadas: no disponible. Por tamaño del modelo base, una GPU consumer con 8 GB o más de VRAM debería ser suficiente para cargar un único checkpoint, pero no hay confirmación del autor.
- Cabe en GPU consumer: probablemente sí, en tarjetas con al menos 8 GB de VRAM, aunque no está verificado.
- Opciones de despliegue: no disponible. El formato de pesos es safetensors y el pipeline declarado es text-to-speech; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no son herramientas orientadas a TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Clonación de voz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yonko TTS 0.6B (este modelo) | ~0,6B (914M en metadatos) | ta, en, tanglish | Sí | Apache 2.0 | Hugging Face (85 descargas) |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B | No disponible | No disponible | No disponible | Hugging Face |
| Otros modelos TTS open source para tamil | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible es con el modelo base Qwen3-TTS-12Hz-0.6B-Base, del que este modelo es un fine-tuning. No se dispone de datos de rendimiento del modelo base ni de alternativas específicas para tamil en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de entrenamiento (step-006500, época 6) con pérdidas de validación que aún no han convergido de forma estable (val loss 2,5410 frente a mejor val loss 2,5380), por lo que la calidad puede ser irregular.
- No se han publicado evaluaciones subjetivas (MOS) ni objetivas (similitud de hablante, inteligibilidad) que permitan estimar la calidad real del audio generado.
- La clonación de voz plantea riesgos de uso indebido (suplantación de identidad, deepfakes de audio); la licencia Apache 2.0 no impone restricciones de uso ético, por lo que la responsabilidad recae en el desplegador.
- Cobertura lingüística limitada a tamil, inglés y tanglish; no hay evidencia de soporte para otros idiomas.
- El tamaño del repositorio (98,9 GB) es desproporcionado respecto a los parámetros del modelo, lo que puede complicar la descarga y el despliegue; conviene inspeccionar qué artefactos contiene antes de usarlo.
- No se documentan requisitos de hardware, latencia ni opciones de despliegue, lo que dificulta planificar un uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-TTS debe verificarse por si impusiera condiciones adicionales.
- El modelo tiene un historial de uso muy reducido (85 descargas, 1 like), por lo que no hay comunidad que haya validado su comportamiento en escenarios reales.

## Enlaces

- Hugging Face: https://huggingface.co/GTKING/yonko-tts-0.6b-ta-en-tanglish-emo
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Muestras de evaluación: carpeta `eval_samples/step-006500/` dentro del repositorio de Hugging Face
