# ememisya/parler-tts-gguf

## Resumen

Parler-TTS GGUF es un repositorio de conversión a formato GGUF de los modelos Parler-TTS, una familia de sistemas text-to-speech desarrollada originalmente por el equipo de Parler-TTS (Hugging Face y colaboradores). Este repositorio, mantenido por el usuario ememisya, empaqueta los pesos del modelo Parler-TTS Large v1 (y variantes como la mini v1.1) junto con los codificadores T5 necesarios para su funcionamiento, con el objetivo de facilitar su despliegue en entornos que consumen GGUF, como llama.cpp u otras herramientas de inferencia local.

El modelo Parler-TTS es un sistema de síntesis de voz basado en un transformer autoregresivo que genera tokens de audio a partir de una descripción textual de la voz (estilo, tono, velocidad, ruido de fondo, etc.) y del texto a sintetizar. La variante large cuenta con aproximadamente 1.090 millones de parámetros según los pesos en safetensors, y emplea un codificador T5 para procesar tanto la descripción de la voz como el texto de entrada.

La relevancia de este repositorio radica en que permite ejecutar Parler-TTS en formato GGUF, un formato optimizado para inferencia eficiente y portable, algo que no está disponible de forma oficial en la organización original. Esto amplía las opciones de despliegue en hardware de consumo y en pipelines que ya trabajan con GGUF, aunque la información publicada sobre el repositorio es limitada y no incluye benchmarks ni detalles de cuantización más allá de la representación en coma flotante de 32 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo text-to-speech con codificador T5 |
| Parametros totales | 1.090.264.417 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en coma flotante de 32 bits (32-bit float); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (el modelo base Parler-TTS está orientado principalmente al inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Parler-TTS es un modelo de síntesis de voz que combina un codificador de texto T5 con un decoder transformer autoregresivo que genera tokens de audio. La particularidad del sistema es que la voz se controla mediante una descripción textual en lenguaje natural (por ejemplo, características de tono, estilo, velocidad y ruido ambiental), lo que permite condicionar la salida sin necesidad de muestras de referencia. El repositorio GGUF incluye los pesos del decoder en formato de coma flotante de 32 bits y los codificadores T5 compatibles (t5-encoder-jenny-xl.gguf y t5-encoder-expresso.gguf).

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El repositorio es una conversión de formato, no un entrenamiento nuevo, por lo que las características de entrenamiento corresponden al modelo base Parler-TTS Large v1 y a la variante mini v1.1, cuyos detalles no se incluyen en esta ficha.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto y de una descripción textual de la voz.
- Control de características de la voz mediante prompts en lenguaje natural (estilo, tono, velocidad, ruido de fondo).
- Generación de audio condicionada por el codificador T5, con soporte para distintos codificadores compatibles (jenny-xl y expresso).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio de entrada ni modo de razonamiento explícito.

## Casos de uso

- Generación de locuciones para audiolibros y narración: el modelo permite describir el estilo de voz deseado (por ejemplo, tono cálido y ritmo pausado) y sintetizar el texto, lo que resulta adecuado para producir narraciones con consistencia de estilo.
- Doblaje y voice-over para vídeos: se puede condicionar la voz mediante descripciones textuales para adaptar el tono a distintos tipos de contenido, integrándose en pipelines de postproducción.
- Asistentes de voz para aplicaciones: el modelo puede generar respuestas habladas en entornos donde se requiera una voz personalizable, ejecutándose en formato GGUF para despliegues locales.
- Accesibilidad: conversión de texto a voz para lectores de pantalla y aplicaciones de asistencia a personas con discapacidad visual, con control del estilo de locución.
- Prototipado rápido de voces sintéticas: investigadores pueden experimentar con descripciones de voz y comparar codificadores T5 compatibles sin depender de infraestructura en la nube.
- Generación de contenido educativo: creación de materiales audio con voces controladas por prompt para cursos y tutoriales, aprovechando la portabilidad del formato GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,7 GB y los pesos están en coma flotante de 32 bits, por lo que se requiere un mínimo de aproximadamente 10-12 GB de VRAM para cargar el modelo completo en GPU, dependiendo del codificador T5 adicional.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño, serían adecuadas GPU con 16 GB o más de VRAM (por ejemplo, RTX 4090, A100, H100).
- ¿Cabe en GPU de consumo? Sí, en GPUs con al menos 12-16 GB de VRAM; en GPUs con menos memoria sería necesario recurrir a cuantizaciones adicionales no documentadas.
- Opciones de despliegue: al estar en formato GGUF, es compatible con herramientas de inferencia que soporten este formato (llama.cpp y derivados); no se documentan integraciones específicas con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Parler-TTS GGUF (este repo) | 1.090 M | no disponible | MIT | GGUF | Hugging Face (ememisya) |
| Parler-TTS Large v1 (original) | ~1.090 M (según safetensors) | no disponible | MIT | safetensors | Hugging Face (parler-tts) |
| Parler-TTS Mini v1.1 (original) | no disponible | no disponible | MIT | safetensors | Hugging Face (parler-tts) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una conversión de formato realizada por un tercero (ememisya), no una versión oficial; puede haber diferencias de comportamiento respecto al modelo original.
- La información sobre cuantizaciones es limitada: solo se documenta la representación en coma flotante de 32 bits, lo que implica un tamaño elevado y mayores requisitos de memoria.
- No se documentan los idiomas soportados; el modelo base Parler-TTS está orientado principalmente al inglés, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación y artefactos en el audio generado, especialmente con descripciones de voz ambiguas o textos largos.
- Sesgos conocidos: no documentados en la información disponible; los modelos TTS pueden reflejar sesgos de los datos de entrenamiento en cuanto a acentos y estilos de voz.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- Para producción, es necesario validar la calidad del audio y la estabilidad del formato GGUF en la herramienta de inferencia elegida, ya que no se documentan pruebas de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ememisya/parler-tts-gguf
- Modelo base Parler-TTS Large v1: https://huggingface.co/parler-tts/parler-tts-large-v1
- Modelo base Parler-TTS Mini v1.1: https://huggingface.co/parler-tts/parler-tts-mini-v1.1
- Organización Parler-TTS: https://huggingface.co/parler-tts
- Archivo GGUF principal: https://huggingface.co/ememisya/parler-tts-gguf/blob/main/parler-large-v1-jenny.gguf
- Codificador T5 compatible (jenny-xl): https://huggingface.co/ememisya/parler-tts-gguf/blob/main/t5-encoder-jenny-xl.gguf
- Codificador T5 compatible (expresso): https://huggingface.co/ememisya/parler-tts-gguf/blob/main/t5-encoder-expresso.gguf
- Repositorio GGUF alternativo (Parler_TTS_mini_espresso): https://huggingface.co/mmwillet2/Parler_TTS_GGUF/blob/main/Parler_TTS_mini_espresso.gguf
