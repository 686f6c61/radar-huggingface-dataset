# alarwyy/alwahy-quran-whisper-base

## Resumen

Alwahy Quran Whisper Base es un modelo de reconocimiento automático del habla (ASR) publicado en Hugging Face por el usuario alarwyy bajo licencia MIT. Se trata de un ajuste fino del modelo Whisper Base de OpenAI, orientado presumiblemente a la transcripción de recitación coránica en árabe, aunque la model card no documenta explícitamente ni el dataset de entrenamiento ni las tareas evaluadas. El repositorio ocupa 1,5 GB, un tamaño coherente con los pesos de Whisper Base en precisión FP32 (unos 290 millones de parámetros) junto con posibles checkpoints intermedios o artefactos del trainer.

El modelo no cuenta con descargas ni interacciones registradas en el momento de la consulta, lo que indica que se trata de una publicación reciente o de muy baja difusión. La información disponible es mínima: no hay pipeline declarado, no se listan idiomas soportados y la model card se limita a la línea de licencia. Cualquier evaluación de sus capacidades debe, por tanto, realizarse empíricamente por parte del usuario.

Su relevancia potencial reside en la escasez de modelos ASR especializados en recitación coránica con licencia permisiva, un nicho donde los ajustes finos sobre Whisper son habituales para mejorar la precisión en vocabulario religioso, reglas de tajwid y variantes de pronunciación. No obstante, al no existir documentación técnica ni métricas publicadas, debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, presumiblemente Whisper Base) |
| Parametros totales | no disponible (Whisper Base: ~290 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper Base: ventana de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (presumiblemente arabe) |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura ni el proceso de entrenamiento. Por el identificador del repositorio (`whisper-base`) y el tamaño del mismo, es razonable inferir que se trata de un ajuste fino del checkpoint Whisper Base de OpenAI, un transformer encoder-decoder con aproximadamente 290 millones de parámetros que procesa audio en ventanas de 30 segundos y genera transcripciones autoregresivamente. Whisper Base emplea 6 capas de encoder y 6 de decoder, con 512 dimensiones de modelo y 8 cabezas de atención.

No se documentan el número de tokens de audio procesados, la composición del dataset, la existencia de etapas de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa. Tampoco se especifica si el ajuste se realizó con congelación parcial de capas, LoRA u otra técnica de adaptación eficiente. Toda esta información debe considerarse no disponible.

## Capacidades

- Reconocimiento automático del habla: transcripción de audio a texto, presumiblemente optimizada para recitación coránica en árabe.
- No se documenta soporte de traducción de voz a texto más allá de lo que ofrece Whisper de forma nativa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; la model card no lista idiomas.
- Capacidades especiales (modo thinking, visión, audio adicional): no disponibles.
- Al estar basado en Whisper, cabe esperar detección de actividad de voz y marcas temporales a nivel de segmento, aunque no se confirma en la documentación.

## Casos de uso

- Transcripción de recitación coránica: el modelo podría emplearse para convertir audio de recitadores en texto árabe, facilitando la indexación y búsqueda de versículos. Su utilidad real depende de la calidad del ajuste fino, que no está documentada.
- Generación de subtítulos para vídeos religiosos: integrado en un pipeline de procesamiento por lotes, podría producir subtítulos sincronizados para contenido de recitación, siempre que se valide la precisión en vocabulario coránico.
- Aplicaciones educativas de memorización: un sistema que compare la recitación del estudiante con el texto canónico podría usar las transcripciones del modelo como entrada, aunque requeriría un post-procesado robusto frente a errores de ASR.
- Archivado y catalogación de audio: bibliotecas de recitaciones podrían transcribir automáticamente su colección para generar metadatos y facilitar la búsqueda por texto.
- Investigación lingüística: análisis de variantes de pronunciación y patrones de recitación mediante transcripciones a gran escala, con la cautela de que los errores del modelo deben cuantificarse previamente.
- Prototipado de asistentes de voz religiosos: como componente ASR en un sistema de preguntas y respuestas sobre el Corán, combinado con un LLM para la generación de respuestas.
- Evaluación comparativa de ASR en árabe: servir como punto de partida para experimentos de ajuste fino adicional sobre Whisper en dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse presumiblemente de Whisper Base (~290 M de parámetros), la inferencia en FP32 requiere aproximadamente 1,2 GB de VRAM; en FP16, alrededor de 0,6 GB; en cuantización INT8, unos 0,3 GB. Estas cifras son estimaciones basadas en el tamaño típico de Whisper Base, no en datos del repositorio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia en tiempo real. Para procesamiento por lotes a gran escala, una A100 o H100 ofrece mayor throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: al no documentarse el formato de pesos, no se puede confirmar compatibilidad con llama.cpp u Ollama. Si los pesos están en safetensors, son compatibles con la librería `transformers`, vLLM (para Whisper) y Faster-Whisper tras conversión a CTranslate2. TGI no soporta arquitecturas Whisper de forma nativa.
- Latencia y throughput estimados: no disponibles. Para Whisper Base en una GPU moderna, cabría esperar un factor de tiempo real inferior a 0,1 en FP16, pero no hay mediciones publicadas para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alarwyy/alwahy-quran-whisper-base | ~290 M (presumible) | 30 s (presumible) | no disponible | MIT | Hugging Face |
| openai/whisper-base | ~290 M | 30 s | 99 idiomas | MIT | Hugging Face, OpenAI |
| openai/whisper-small | ~244 M | 30 s | 99 idiomas | MIT | Hugging Face, OpenAI |
| Modelos ASR árabes especializados (p. ej. ajustes de Whisper para árabe) | variable | 30 s | árabe | variable | Hugging Face |

La comparación directa con Whisper Base original es la más pertinente: este último cuenta con documentación exhaustiva, evaluación en múltiples benchmarks y amplia adopción comunitaria, mientras que el modelo de alarwyy carece de métricas publicadas. Sin datos de evaluación, no es posible determinar si el ajuste fino mejora o degrada el rendimiento respecto al checkpoint base en tareas de ASR general o específicas de árabe.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se especifican datos de entrenamiento, evaluación ni limitaciones conocidas, lo que impide valorar su calidad de forma objetiva.
- Riesgo de alucinación: como todo modelo generativo de ASR, puede producir transcripciones plausibles pero incorrectas, especialmente en pasajes con ruido o recitación poco clara.
- Sesgos desconocidos: al no documentarse la composición del dataset, no puede evaluarse el sesgo hacia determinados recitadores, escuelas de recitación o variantes dialectales.
- Limitaciones de idioma: no se confirma qué idiomas soporta; si el ajuste fino se realizó solo en árabe, es probable que haya degradado el rendimiento multilingüe de Whisper Base.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificación y redistribución con atribución, pero el autor no ofrece garantías de ningún tipo.
- Caveat para producción: sin benchmarks ni validación externa, no se recomienda su uso en sistemas críticos sin una evaluación empírica previa sobre el dominio objetivo.
- Ventana de audio limitada: si efectivamente es Whisper Base, procesa segmentos de 30 segundos, lo que requiere segmentación previa para audios largos.
- Repositorio sin mantenimiento aparente: cero descargas y ausencia de documentación sugieren un proyecto personal sin soporte.

## Enlaces

- Hugging Face: https://huggingface.co/alarwyy/alwahy-quran-whisper-base
- Whisper Base (modelo base presumible): https://huggingface.co/openai/whisper-base
- Repositorio oficial de Whisper en GitHub: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
