# merodoa/whisper-medium-q8

## Resumen

merodoa/whisper-medium-q8 es una versión cuantizada a 8 bits del modelo Whisper Medium de OpenAI, publicada por el usuario merodoa en Hugging Face. Whisper es un modelo de reconocimiento automático del habla (ASR) entrenado con 680.000 horas de audio supervisado multilingüe, y la variante Medium cuenta con 769 millones de parámetros en una arquitectura transformer encoder-decoder. Esta publicación concreta empaqueta esos pesos en una cuantización de 8 bits, presumiblemente para reducir el uso de memoria y acelerar la inferencia en hardware limitado.

La relevancia de esta ficha es limitada: se trata de un artefacto derivado, no de un modelo original. La model card publicada es prácticamente vacía (solo contiene la declaración de licencia MIT), no se especifica el formato exacto de los pesos, ni el método de cuantización, ni los idiomas soportados, ni datos de evaluación. Además, el repositorio no registra descargas ni interacciones, lo que impide validar su calidad o reproducibilidad.

Por tanto, esta ficha debe leerse como una descripción del modelo base Whisper Medium con las salvedades propias de una cuantización no documentada. Cualquier uso en producción requeriría verificar el contenido real del repositorio y comparar su salida con la del modelo original antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium, modelo base) |
| Parametros totales | 769 millones (modelo base Whisper Medium); no disponible tras cuantizacion |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (modelo base) |
| Tipos de cuantizacion | q8 (8 bits), segun el nombre del repositorio; metodo exacto no disponible |
| Idiomas soportados | no disponible en la model card; el modelo base Whisper soporta multilingue (99 idiomas) |
| Licencia | MIT |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF, ONNX ni otro) |

## Arquitectura y entrenamiento

El modelo base Whisper Medium emplea una arquitectura transformer encoder-decoder orientada a la transcripción de audio. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera texto de forma autorregresiva, con tokens especiales para detección de idioma, marcas de tiempo y transcripción. Whisper se entrenó con 680.000 horas de audio débilmente supervisado procedente de internet, complementadas con 117.000 horas de datos supervisados de alta calidad, e incorpora una etapa de ajuste fino supervisado. No se documenta en la información disponible si este repositorio aplica alguna técnica adicional de destilación, poda o calibración más allá de la cuantización a 8 bits.

La model card de merodoa/whisper-medium-q8 no aporta detalles sobre el proceso de cuantización: no se indica si se usó cuantización post-entrenamiento (PTQ) con calibración, cuantización dinámica o estática, ni qué herramienta (por ejemplo, bitsandbytes, GPTQ, ONNX Runtime o llama.cpp) generó los pesos. Tampoco se especifica qué componentes se cuantizaron (pesos de atención, capas feed-forward, embeddings) ni si la cuantización afecta al encoder, al decoder o a ambos. Esta ausencia de documentación es el principal caveat técnico del artefacto.

## Capacidades

- Transcripción de voz a texto en el modelo base Whisper Medium, con soporte multilingüe y traducción al inglés.
- Detección automática de idioma y generación de marcas de tiempo a nivel de segmento.
- Procesamiento de audio de hasta 30 segundos por ventana, con concatenación de ventanas para audios más largos.
- No se documentan capacidades adicionales (tool calling, agentes, visión, audio generation) en la información disponible.
- No se especifica si la cuantización preserva las capacidades del modelo base; se asume que sí, pero sin evidencia publicada.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo base Whisper Medium es adecuado para convertir audio de hasta 30 segundos por segmento en texto con marcas de tiempo, y la versión q8 reduce la huella de memoria para despliegues en servidores modestos.
- Subtitulado automático de vídeo: la generación de timestamps del decoder permite alinear subtítulos con el audio, aunque la cuantización no documentada obliga a validar la precisión temporal antes de usarlo en producción.
- Dictado por voz en aplicaciones de escritorio: al ser una cuantización de 8 bits, podría ejecutarse en equipos con GPU de consumo, siempre que se confirme el formato de pesos y el runtime compatible.
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones cortas para extraer texto indexable, con la salvedad de que no hay datos publicados sobre latencia o throughput de esta variante.
- Prototipado de pipelines ASR en investigación: útil para experimentar con modelos Whisper de menor huella de memoria antes de escalar a variantes mayores o a servicios gestionados.
- Traducción de audio a inglés: el modelo base soporta la tarea de traducción de voz, aunque la model card no confirma que esta cuantización conserve esa capacidad con calidad aceptable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de merodoa/whisper-medium-q8 no incluye métricas de WER (word error rate), latencia, throughput ni comparaciones con el modelo original en precisión fp16 o fp32.

## Requisitos de hardware

- VRAM estimada: el modelo base Whisper Medium en fp16 ocupa aproximadamente 1,5 GB; una cuantización a 8 bits debería reducir esta cifra a alrededor de 0,8-1 GB, aunque no se confirma en la información disponible.
- GPU recomendadas: no disponible. Para el modelo base se suelen emplear GPU con al menos 4-8 GB de VRAM; la variante q8 podría caber en GPU de consumo como RTX 3060 o superiores, pero no está verificado.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo base y la cuantización, pero sin confirmación documentada.
- Opciones de despliegue: no disponible. No se especifica si los pesos son compatibles con transformers, llama.cpp, ONNX Runtime, faster-whisper o vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| merodoa/whisper-medium-q8 | 769 M (base) | 30 s por segmento | MIT | Hugging Face, sin descargas registradas |
| openai/whisper-medium | 769 M | 30 s por segmento | MIT | Hugging Face, ampliamente usado |
| openai/whisper-small | 244 M | 30 s por segmento | MIT | Hugging Face, menor precisión pero más ligero |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | MIT | Hugging Face, mayor precisión y multilingüe |

La comparación se limita al modelo base porque no hay datos de rendimiento de la variante q8. Frente a whisper-medium original, esta versión promete menor uso de memoria a costa de una posible pérdida de precisión no cuantificada. Frente a whisper-small, ofrece más parámetros y presumiblemente mejor WER, pero con mayor coste computacional. Frente a whisper-large-v3, queda por debajo en tamaño y, en el modelo base, en precisión reportada por OpenAI.

## Limitaciones y advertencias

- La model card es prácticamente vacía: no documenta el método de cuantización, el formato de pesos ni los idiomas soportados, lo que impide evaluar su reproducibilidad.
- No hay métricas de calidad (WER) publicadas para esta variante; la cuantización a 8 bits puede degradar la transcripción, especialmente en audio con ruido o acentos.
- El modelo base Whisper tiene sesgos conocidos hacia variedades del inglés y puede tener un rendimiento desigual en idiomas de bajos recursos; no se sabe si la cuantización agrava este problema.
- Riesgo de alucinación en segmentos de silencio o audio ininteligible, comportamiento documentado en el modelo base Whisper.
- Licencia MIT declarada, lo que permitiría uso comercial, pero al ser un artefacto de terceros conviene verificar la procedencia de los pesos y el cumplimiento de la licencia del modelo original.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de que los pesos estén completos o sean funcionales.
- No se especifica compatibilidad con runtimes habituales (transformers, faster-whisper, llama.cpp), lo que añade incertidumbre al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/merodoa/whisper-medium-q8
- Modelo base Whisper Medium (OpenAI): https://huggingface.co/openai/whisper-medium
- Repositorio oficial de Whisper: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
