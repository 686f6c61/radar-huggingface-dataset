# liangwenrui/S2ST-VoiceEval

## Resumen

S2ST-VoiceEval es un modelo de clasificación de audio basado en WavLM-Large, desarrollado por el usuario liangwenrui y vinculado al repositorio FunResearch de QwenAudio. Su función no es generar voz ni traducir, sino evaluar de forma automática cuánto se preserva la identidad del hablante original en una traducción de voz a voz (speech-to-speech translation, S2ST) cuando no se dispone de una referencia en el idioma destino. Resuelve un problema concreto de evaluación: medir la similitud de hablante entre el audio origen y el audio traducido sin necesidad de un clip de referencia en el idioma de salida.

El modelo implementa la metodología BIA+ALA+Rank descrita en el artículo "Cross-Lingual Voice-Preservation Evaluation in Speech-to-Speech Translation". Con aproximadamente 324 millones de parámetros, se apoya en el modelo de verificación de hablante de WavLM de Microsoft y devuelve una puntuación de similitud (coseno) donde valores más altos indican mayor preservación de la voz.

Es relevante ahora porque los sistemas S2ST (traducción simultánea de voz que conserva el timbre del hablante) proliferan y carecen de métricas objetivas estándar para evaluar la fidelidad de la voz en contextos multilingües. Esta herramienta cubre ese hueco como componente de evaluación, no como modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-Large (encoder transformer sobre representaciones de audio) con cabecera de decisión para similitud de hablante |
| Parametros totales | 323.879.961 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no documentadas) |
| Idiomas soportados | zh, en |
| Licencia | cc-by-sa-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre WavLM-Large, un encoder transformer que procesa audio en bruto y produce representaciones enmascaradas útiles para tareas de habla. Sobre esa base se añade una cabecera de decisión orientada a la verificación y comparación de hablantes, siguiendo el modelo de verificación de hablante de Microsoft (UniSpeech). La innovación metodológica es el esquema BIA+ALA+Rank, que permite puntuar la preservación de voz entre idiomas sin referencia en el idioma destino.

No se detallan en la información disponible el número de horas de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino con RLHF o DPO (no procede en un modelo de clasificación). Tampoco se especifican detalles sobre el proceso de entrenamiento del Rank o de las etapas BIA y ALA más allá de su mención en el artículo asociado.

## Capacidades

- Evaluación de similitud de hablante entre un audio de referencia y un audio candidato mediante puntuación de coseno.
- Evaluación cross-lingual de preservación de voz en sistemas de traducción de voz a voz, sin referencia en el idioma destino.
- Clasificación de audio orientada a identidad de hablante.
- Procesamiento de audio en chino y en inglés según los idiomas declarados.
- Integración como herramienta de línea de comandos mediante el paquete companion S2ST-VoiceEval (`s2st-voiceeval score`).
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un modelo discriminativo de audio.

## Casos de uso

- Evaluación de sistemas S2ST en investigación: puntuar automáticamente cuánto conserva la voz traducida el timbre del hablante original, sustituyendo evaluaciones humanas costosas en experimentos comparativos.
- Control de calidad en pipelines de doblaje automático: integrar la puntuación de similitud como filtro para detectar segmentos donde la voz generada se desvía del hablante fuente.
- Benchmarking de modelos de traducción de voz: usar la métrica como indicador objetivo adicional junto a BLEU o MOS en publicaciones y comparativas internas.
- Selección de variantes de modelo TTS/S2ST: comparar distintas configuraciones de un sistema y elegir la que maximiza la preservación de identidad del hablante.
- Monitorización en producción de servicios de traducción simultánea: ejecutar la evaluación sobre muestras periódicas para detectar degradación en la fidelidad de voz.
- Investigación en verificación de hablante cross-lingual: emplear el modelo como baseline o componente en estudios sobre identidad vocal entre idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3 GB solo para pesos (coherente con el tamaño del repo de 1,3 GB); con activaciones y buffers de audio, prever al menos 2-3 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: el paquete companion S2ST-VoiceEval con el comando `s2st-voiceeval score`; al estar en safetensors puede cargarse con Transformers o PyTorch. Soporte en vLLM, llama.cpp u Ollama no aplica (no es un modelo generativo de texto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S2ST-VoiceEval | 323,9 M | no disponible | Evaluación de similitud de hablante cross-lingual | cc-by-sa-3.0 | Hugging Face |
| WavLM-Large (verificación de hablante, Microsoft) | ~317 M | no disponible | Verificación de hablante | licencia upstream de Microsoft | GitHub UniSpeech |
| WavLM-Base | ~94 M | no disponible | Representaciones de habla | licencia upstream de Microsoft | GitHub UniSpeech |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se declaran los idiomas chino e inglés; el comportamiento en otros idiomas no está garantizado.
- Es una herramienta de evaluación, no un modelo generativo: no traduce ni sintetiza voz.
- La puntuación de coseno es una aproximación a la similitud de hablante; puede no correlacionar perfectamente con la percepción humana en todos los casos.
- Licencia CC BY-SA 3.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- Hereda las condiciones de la licencia upstream de WavLM de Microsoft; deben revisarse NOTICE.md y UPSTREAM_LICENSE antes de su uso.
- Riesgo de sesgo hacia las características de los hablantes presentes en los datos de entrenamiento de WavLM; no se documentan análisis de sesgo específicos.
- No se documentan límites de duración de audio ni de contexto en la información disponible.
- Popularidad muy baja (10 descargas, 1 like): menor validación comunitaria y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/liangwenrui/S2ST-VoiceEval
- Artículo: https://huggingface.co/papers/2612.14337
- GitHub (FunResearch / S2ST-VoiceEval): https://github.com/QwenAudio/FunResearch/tree/main/S2ST-VoiceEval
- WavLM speaker model (Microsoft UniSpeech): https://github.com/microsoft/UniSpeech/tree/main/downstreams/speaker_verification
- NOTICE.md: https://huggingface.co/liangwenrui/S2ST-VoiceEval/blob/main/NOTICE.md
- UPSTREAM_LICENSE: https://huggingface.co/liangwenrui/S2ST-VoiceEval/blob/main/UPSTREAM_LICENSE
