# coffeecatai/cohere-transcribe-2.0-nano-gguf

## Resumen

Cohere Transcribe 2.0 nano es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Cohere Labs y distribuido en este repositorio por el usuario coffeecatai en formato GGUF cuantizado a Q4_K_M. El modelo resuelve el problema de transcripción de audio a texto en 14 idiomas, con una arquitectura encoder-decoder específica (`cohere_v2`) que combina un encoder de 24 capas con dimensión 768 y un decoder de 4 capas con dimensión 1024, procesando entradas de audio a 16 kHz con 128 bins mel.

La relevancia de esta publicación concreta reside en su empaquetado: el autor original distribuye los pesos en un formato propietario, mientras que esta conversión a GGUF permite ejecutar el modelo con herramientas del ecosistema llama.cpp y derivados (Ollama, entre otros), sin necesidad de infraestructura de GPU dedicada. El tamaño del artefacto cuantizado (aproximadamente 335 MB descomprimido) lo sitúa en el rango de modelos ligeros aptos para despliegue en CPU y dispositivos con recursos limitados.

Se trata de una conversión sin reentrenamiento: el autor declara explícitamente que solo se ha convertido a GGUF y cuantizado a Q4_K_M, manteniendo la licencia Apache 2.0 del modelo original. El repositorio no incluye información sobre el número total de parámetros ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_v2` (encoder-decoder): encoder de 24 capas (d=768), decoder de 4 capas (d=1024), 128 bins mel, entrada a 16 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico disponible en este repo) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, zh, ja, ko, vi, ar (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M), empaquetado en `.gguf.zst` con compresion zstd |

## Arquitectura y entrenamiento

La arquitectura declarada es `cohere_v2`, un esquema encoder-decoder orientado a ASR. El encoder consta de 24 capas con dimensión oculta de 768 y procesa representaciones mel de 128 bins a partir de audio muestreado a 16 kHz. El decoder tiene 4 capas con dimensión 1024, lo que sugiere un decoder relativamente ligero en comparación con el encoder, un patrón habitual en modelos ASR donde la mayor parte de la capacidad se concentra en la extracción de características acústicas.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. El autor de esta conversión indica explícitamente que no ha habido reentrenamiento: el proceso se limita a la conversión de formato y a la cuantización Q4_K_M. Cualquier innovación técnica del modelo base (por ejemplo, decodificación especulativa o atención lineal) no está documentada en la información disponible.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, griego, neerlandés, polaco, chino, japonés, coreano, vietnamita y árabe.
- Procesamiento de audio a 16 kHz con extracción de 128 bins mel.
- Decodificación greedy con idioma especificado (según la evaluación reportada en FLEURS).
- Soporte multilingüe amplio, incluyendo idiomas con alfabetos no latinos (chino, japonés, coreano, árabe, griego).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No se documenta modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo puede convertir audio grabado a 16 kHz en texto en cualquiera de los 14 idiomas soportados, adecuado para actas automáticas y resúmenes posteriores con otro modelo de lenguaje.
- Subtitulado automático de vídeo: integración en pipelines de postproducción para generar pistas de subtítulos en múltiples idiomas, con la ventaja de un artefacto de ~335 MB que puede ejecutarse en CPU.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones de call center para extracción de intenciones, control de calidad y análisis de sentimiento, aprovechando el soporte de español, inglés, francés, alemán, italiano y portugués.
- Aplicaciones de accesibilidad: dictado por voz y transcripción en tiempo real en dispositivos de gama baja o sin GPU, gracias al tamaño reducido del modelo cuantizado.
- Procesamiento de audio en el borde (edge computing): despliegue en dispositivos con recursos limitados mediante llama.cpp u Ollama, sin dependencia de servicios en la nube.
- Investigación lingüística y creación de corpus: transcripción masiva de grabaciones multilingües para construir datasets anotados en idiomas menos representados como griego, neerlandés, polaco, vietnamita o árabe.
- Integración en asistentes de voz locales: transcripción previa a un modelo de lenguaje para pipelines de voz a texto a respuesta, manteniendo la privacidad del audio en el dispositivo.

## Benchmarks y rendimiento

El autor reporta resultados de precisión en el conjunto de test FLEURS (150 clips por idioma, decodificación greedy, idioma especificado):

| Benchmark | Idioma | WER |
|---|---|---|
| FLEURS test | en_us | 5,10 % |
| FLEURS test | de_de | 4,46 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje generativo general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M, dado que el archivo descomprimido ocupa aproximadamente 335 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; no se requiere hardware de gama alta. Funciona en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en dispositivos integrados.
- Opciones de despliegue: llama.cpp y derivados (Ollama, entre otros) al estar en formato GGUF. No se documenta soporte para vLLM o TGI en esta conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 nano (esta conversion) | no disponible | no disponible | 14 | Apache 2.0 | GGUF Q4_K_M |
| Whisper (variantes small/medium) | no disponible en esta ficha | no disponible | ~99 | MIT | multiples, incl. GGUF via conversiones |
| Modelos ASR de Cohere Labs (original) | no disponible | no disponible | 14 | Apache 2.0 | formato original |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de WER entre alternativas.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (10 de diciembre de 2026): es una conversión reciente y sin validación comunitaria.
- Solo se ofrece una cuantización (Q4_K_M); no hay variantes Q5, Q8 o F16 en este repositorio, lo que limita el ajuste de precisión frente a tamaño.
- Los resultados de WER reportados solo cubren inglés (en_us) y alemán (de_de); no hay evaluación publicada para el resto de idiomas en esta conversión.
- El modelo base no documenta sesgos conocidos, pero al ser un sistema ASR multilingüe puede presentar disparidades de precisión entre idiomas y variedades dialectales.
- Riesgo de alucinación en transcripción: los modelos ASR pueden generar texto plausible en segmentos de audio con ruido, silencio o habla solapada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor de la conversión distribuye el artefacto "AS IS", sin garantías de ningún tipo.
- La licencia y autoría original corresponden a Cohere Labs; esta conversión no está avalada oficialmente por Cohere.
- No se documenta el límite de duración de audio por inferencia ni el comportamiento con audio de más de 16 kHz sin remuestreo previo.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/coffeecatai/cohere-transcribe-2.0-nano-gguf
- Modelo original de Cohere Labs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
