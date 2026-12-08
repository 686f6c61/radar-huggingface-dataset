# chanyeinthaw/Raj-1.7B-transcribe-cpp-GGUF

## Resumen

Raj 1.7B es un modelo de reconocimiento automático del habla (ASR) especializado en birmano y en conversaciones bilingües birmano-inglés. Se trata de un ajuste fino de Qwen3-ASR 1.7B desarrollado por Aung Zay Thant, y esta ficha concreta es una conversión a formato GGUF realizada por el usuario chanyeinthaw para su uso con el motor de inferencia transcribe.cpp.

El modelo resuelve el problema de la transcripción de audio en birmano, un idioma con escasa representación en los sistemas ASR comerciales y de código abierto. Al estar construido sobre Qwen3-ASR, hereda la arquitectura multimodal audio-texto de la familia Qwen3, con aproximadamente 2.038 millones de parámetros totales según los pesos en safetensors del modelo base.

La relevancia de esta publicación radica en su formato: al distribuirse como GGUF cuantizado en Q8_0, permite ejecutar la transcripción en entornos con recursos limitados mediante transcribe.cpp, sin necesidad de infraestructura GPU dedicada. Es una conversión de formato, no un reentrenamiento: los pesos son idénticos a los del modelo original, solo dequantizados desde MLX y requantizados a Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (Qwen3-ASR) |
| Parametros totales | 2.038.078.608 (aprox. 2,04 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico publicado en este repo) |
| Idiomas soportados | birmano (my), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Raj-1.7B-Q8_0.gguf, 2.185.029.344 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-ASR 1.7B, un modelo de la familia Qwen3 orientado a reconocimiento de voz, que combina un codificador de audio con un decodificador de lenguaje de tipo transformer. Raj 1.7B es un ajuste fino de ese modelo base sobre datos de birmano y birmano-inglés, realizado por Aung Zay Thant. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el ajuste.

La conversión documentada en esta ficha parte de los pesos en formato MLX del modelo original (commit 7dbed379408543ec4b88b6a28f2435422b83c5fe). El proceso consistió en dequantizar los pesos MLX, convertirlos a GGUF mediante el conversor de Qwen3-ASR de transcribe.cpp (commit 762cd9f9) y el script convert-raj.py, y requantizarlos a Q8_0. Los pesos no se modificaron más allá de la conversión de formato. No se documentan innovaciones técnicas adicionales en la model card.

## Capacidades

- Reconocimiento automático del habla en birmano.
- Transcripción de audio bilingüe birmano-inglés, incluyendo casos de mezcla de idiomas en una misma locución.
- Generación de transcripciones de texto a partir de entrada de audio.
- Inferencia mediante transcribe.cpp, lo que permite despliegue en CPU y entornos sin GPU.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documentan modos de razonamiento extendido ni etiquetas think.
- No se documentan capacidades de visión ni de audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en birmano: el modelo convierte grabaciones de audio de reuniones en texto, aprovechando su especialización en birmano para obtener transcripciones más precisas que los modelos ASR genéricos.
- Subtitulado de contenido audiovisual birmano: generación de subtítulos para vídeos, podcasts o material formativo en birmano, con soporte para segmentos en inglés dentro del mismo audio.
- Atención al cliente en centros de contacto: transcripción de llamadas de soporte en birmano para su análisis posterior, registro y control de calidad, ejecutable en servidores sin GPU gracias al formato GGUF Q8_0.
- Documentación clínica o legal dictada: conversión de notas de voz dictadas en birmano a texto para su revisión y archivo, en entornos donde la privacidad exige inferencia local.
- Investigación lingüística y corpus: generación de transcripciones de grabaciones de campo en birmano para construir corpus anotados, con despliegue en portátiles mediante transcribe.cpp.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de conversaciones habladas en birmano para personas con discapacidad auditiva, en dispositivos de recursos moderados.
- Procesamiento por lotes de archivos de audio: integración en pipelines que convierten grandes volúmenes de audio birmano a texto usando la cuantización Q8_0 para reducir requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q8_0 ocupa aproximadamente 2,19 GB, por lo que se necesita ese espacio de memoria o de RAM para cargar los pesos, más el overhead del codificador de audio y del contexto.
- GPU recomendadas: no se especifican en la model card; al tratarse de un modelo de unos 2.000 millones de parámetros en Q8_0, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores, aunque no hay datos oficiales de compatibilidad.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, y también en CPU mediante transcribe.cpp.
- Opciones de despliegue: transcribe.cpp (motor objetivo de esta conversión). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Raj 1.7B (esta ficha, GGUF Q8_0) | ~2,04 mil millones | birmano, ingles | GGUF | Apache 2.0 | Conversion para transcribe.cpp |
| Raj 1.7B (original) | ~2,04 mil millones | birmano, ingles | MLX / safetensors | Apache 2.0 | Modelo base del que deriva esta conversion |
| Qwen3-ASR 1.7B | ~1,7 mil millones (nominal) | multilingue (no detallado) | safetensors | no disponible en la informacion | Modelo base original de Qwen |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: cualquier limitación del modelo base Raj 1.7B se mantiene intacta.
- Solo se distribuye la cuantización Q8_0; no hay variantes Q4, Q5 u otras que reduzcan aún más el uso de memoria.
- El soporte de idiomas se limita a birmano e inglés; no se garantiza un comportamiento correcto en otros idiomas.
- No se documentan datos de evaluación, por lo que no es posible cuantificar la precisión de la transcripción ni el riesgo de alucinación en pasajes de audio ambiguo o con ruido.
- No se documenta la longitud de contexto ni la duración máxima de audio que el modelo puede procesar de una vez.
- El motor de inferencia previsto es transcribe.cpp; el uso con otros runners no está documentado ni garantizado.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los ficheros LICENSE, NOTICE y UPSTREAM-LICENSE.txt incluidos en el repositorio, tal como indica la model card.
- Repositorio con muy poca actividad (0 descargas, 1 like en el momento de la consulta), lo que implica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/chanyeinthaw/Raj-1.7B-transcribe-cpp-GGUF
- Modelo base Raj 1.7B: https://huggingface.co/aungzaythant/Raj-1.7B
- Modelo original Qwen3-ASR 1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Motor transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
