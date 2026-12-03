# loscrossos/drama-3

## Resumen

Drama 3 es un modelo de síntesis de voz (text-to-speech) desarrollado por Fish Audio, diseñado específicamente para escenas con múltiples personajes y contenido de formato largo. Se distribuye en Hugging Face bajo el identificador `loscrossos/drama-3` y combina un backbone de texto de tipo mezcla de expertos (MoE) de 35.900 millones de parámetros totales con 3.000 millones activos por token, junto con un decodificador de audio basado en códecs.

El modelo resuelve el problema de generar diálogos con varias voces de forma coherente en una sola pasada: admite hasta 16 hablantes distintos mediante etiquetas de hablante, clonación de voz a partir de una referencia y control en lenguaje natural sobre el estilo y las emociones. Incorpora además edición de audio por continuación, lo que permite corregir fragmentos de una toma anterior sin regenerar todo el audio.

Su relevancia actual radica en que se integra desde el primer día en motores de servicio de alto rendimiento como SGLang-Omni y vLLM-Omni, con latencias de primer audio por debajo de los 100 ms en una sola GPU H200 y un rendimiento que escala hasta más de 1.600 fotogramas acústicos por segundo con concurrencia 64. La licencia es de investigación (Fish Audio Research License), lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de texto MoE con atención híbrida (completa + lineal); decodificador de audio Codebook-MTP con 10 códecs decodificados de forma causal |
| Parámetros totales | 35.899.643.008 (≈35,9 mil millones) |
| Parámetros activos | 3 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 para los expertos MoE; resto de pesos en bf16 |
| Idiomas soportados | 82 idiomas, entre ellos zh, en, ja, ko, es, pt, ar, ru, fr, de, it, ca, gl, eu, hi, entre otros |
| Licencia | fish-audio-research-license (licencia de investigación) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Drama 3 emplea un backbone de texto con arquitectura transformer de mezcla de expertos (MoE) que activa 3.000 millones de parámetros por token sobre un total de 35.900 millones. La atención es híbrida, combinando capas de atención completa con capas de atención lineal, lo que reduce el coste computacional en secuencias largas. Los expertos MoE se almacenan en FP8 mientras que el resto de pesos permanece en bf16, una decisión que equilibra precisión y eficiencia de memoria.

El decodificador de audio utiliza un esquema de Codebook-MTP (multi-token prediction) con 10 códecs que se decodifican de forma causal a lo largo de toda la secuencia, lo que permite generar audio de forma autorregresiva y coherente con el texto de entrada. El modelo admite etiquetas de hablante (de `<|speaker:0|>` a `<|speaker:15|>`) para escenas de hasta 16 personajes, troceado automático de textos largos con streaming por fragmentos, y edición de audio tratada como continuación: se envían las tomas anteriores como contexto y el modelo genera la versión corregida. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de voz multihablante: hasta 16 personajes distintos en un mismo texto mediante etiquetas de hablante.
- Clonación de voz a partir de un clip de referencia con su transcripción.
- Control en lenguaje natural del estilo, la emoción y los eventos paralingüísticos (suspiros, risas) insertados como etiquetas en el texto.
- Edición de audio por continuación: corrección de palabras o fragmentos manteniendo las tomas anteriores como contexto, con encadenamiento de ediciones sucesivas.
- Generación de contenido de formato largo con troceado automático y streaming por fragmentos.
- Soporte multilingüe en 82 idiomas, incluidos castellano, catalán, gallego y euskera.
- Salida de audio con decodificación de 10 códecs en paralelo causal.

## Casos de uso

- Audiolibros y ficción con diálogos: el modelo permite asignar hasta 16 voces distintas en un mismo capítulo mediante etiquetas de hablante, manteniendo la coherencia de cada personaje a lo largo del texto y gestionando el troceado automático de obras largas con streaming.
- Doblaje y localización de vídeo: la clonación de voz a partir de una referencia permite reproducir el timbre del actor original en los 82 idiomas soportados, y la edición por continuación facilita corregir frases concretas sin regenerar toda la pista.
- Producción de pódcasts y contenido conversacional: la generación multihablante con control de emociones y eventos paralingüísticos permite crear episodios completos con varios locutores y matices expresivos sin grabar a personas reales.
- Asistentes de voz y atención al cliente: la latencia de primer audio inferior a 100 ms en una sola H200 y el rendimiento de más de 1.200 fotogramas por segundo con concurrencia 32 lo hacen apto para respuestas en tiempo real en sistemas de atención telefónica automatizada.
- Accesibilidad y lectura de pantalla: la síntesis multilingüe con control de estilo permite convertir documentos largos en audio natural, ajustando el registro y la emoción según el tipo de contenido.
- Videojuegos y narrativa interactiva: la capacidad de generar voces de múltiples personajes en una sola pasada y de editar tomas concretas encaja en pipelines de producción de diálogos ramificados donde los guiones cambian con frecuencia.
- Publicidad y demos de producto: la clonación de voz y el control en lenguaje natural permiten generar versiones de un mismo anuncio con distintos tonos y locutores para pruebas A/B sin regrabar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (como MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS) en la información disponible. Sí se incluyen métricas de servicio en streaming medidas en GPU NVIDIA H200 con peticiones sobre prompts en inglés de Seed-TTS, temperatura 1.0, top_p 0.9, top_k 30 y max_new_tokens 500:

| Concurrencia | Rendimiento (fotogramas/s) | TTFA p50 | TTFA p95 | RTF medio |
|---:|---:|---:|---:|---:|
| 1 | 166,7 | 88,9 ms | 90,8 ms | 0,131 |
| 2 | 287,0 | 96,2 ms | 130,1 ms | 0,152 |
| 4 | 467,6 | 108,2 ms | 156,4 ms | 0,186 |
| 8 | 678,1 | 153,2 ms | 210,9 ms | 0,256 |
| 16 | 927,6 | 210,1 ms | 287,2 ms | 0,373 |
| 32 | 1.244,7 | 304,6 ms | 396,1 ms | 0,551 |
| 64 | 1.687,3 | 450,9 ms | 1.020,1 ms | 0,801 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 41,5 GB en safetensors, con expertos MoE en FP8 y resto en bf16; se requiere al menos una GPU con 48 GB de memoria para cargar los pesos completos.
- GPU recomendadas: NVIDIA H200 (configuración de referencia de las métricas publicadas); previsiblemente también A100 de 80 GB y H100.
- GPU de consumo: no cabe en tarjetas consumer convencionales (RTX 4090 con 24 GB) sin cuantización adicional no documentada; no se dispone de información sobre variantes GGUF.
- Opciones de despliegue: SGLang-Omni (`sgl-omni serve --model-path fishaudio/drama-3 --port 8000`) y vLLM-Omni (`vllm serve fishaudio/drama-3 --omni --port 8091`).
- Latencia y rendimiento: TTFA p50 de 88,9 ms con concurrencia 1 y RTF medio de 0,131; con concurrencia 64 el rendimiento alcanza 1.687,3 fotogramas por segundo con TTFA p50 de 450,9 ms.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los datos de parámetros, contexto, rendimiento, licencia y disponibilidad de alternativas de la misma categoría (TTS multihablante de gran escala) no están incluidos en el material de referencia, por lo que no es posible establecer una comparación rigurosa sin inventar cifras.

## Limitaciones y advertencias

- La licencia fish-audio-research-license restringe el uso comercial; es necesario revisar el archivo LICENSE.md antes de cualquier despliegue en producción.
- No se han publicado datos sobre sesgos del modelo, como sesgos de género, acento o etnia en las voces clonadas.
- Riesgo de alucinación audible: el modelo puede generar eventos paralingüísticos o prosodia no solicitada, especialmente con etiquetas de emoción ambiguas.
- La clonación de voz plantea riesgos de suplantación de identidad y requiere consentimiento explícito de la persona cuya voz se utiliza.
- No se dispone de información sobre la longitud máxima de contexto ni sobre el comportamiento con textos que excedan el troceado automático.
- El rendimiento medido se limita a prompts en inglés de Seed-TTS; no hay datos publicados de latencia o calidad para el resto de los 82 idiomas.
- El modelo no cabe en GPU de consumo sin cuantización adicional no documentada, lo que limita su uso en entornos de desarrollo con hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/loscrossos/drama-3
- Repositorio SGLang-Omni: https://github.com/sgl-project/sglang-omni
- Documentación SGLang-Omni: https://sgl-project.github.io/sglang-omni/
- Cookbook de Drama 3 en SGLang-Omni: https://sgl-project.github.io/sglang-omni/cookbook/fishaudio_drama3.html
- Repositorio vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Receta de Drama 3 en vLLM-Omni: https://recipes.vllm.ai/fishaudio/drama-3
- Paper de referencia: arXiv 2610.18010
- Clip de referencia en0: https://huggingface.co/datasets/zhaochenyang20/seed-tts-eval-mini/resolve/main/en/prompt-wavs/common_voice_en_10119832.wav
