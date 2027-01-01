# Bhatnagarbrand/whisper-small-fleurs-hi-lora

## Resumen
`Bhatnagarbrand/whisper-small-fleurs-hi-lora` es un checkpoint de reconocimiento automático de voz (ASR) publicado en Hugging Face por el usuario Bhatnagarbrand, derivado de la familia Whisper de OpenAI (arquitectura encoder-decoder transformer para transcripción). Los metadatos del Hub indican que se trata de un fine-tuning sobre Whisper small, aparentemente adaptado con LoRA sobre el dataset FLEURS para hindi, a tenor del identificador del repositorio.

El modelo declara 241.734.912 parámetros y un tamaño de repositorio de 0,5 GB, coherente con los pesos de Whisper small (~244M parámetros). Su pipeline es `automatic-speech-recognition` y es compatible con los endpoints de inferencia de Hugging Face.

La model card está generada automáticamente y no contiene información sustantiva: el autor no ha documentado datos de entrenamiento, licencia, idiomas ni resultados. Cualquier uso en producción requiere validación propia. A pesar de la ausencia de documentación, el checkpoint es relevante como ejemplo de adaptación ligera de Whisper a un idioma de bajos recursos mediante LoRA.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper small: 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el identificador sugiere hindi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Whisper es un modelo encoder-decoder basado en transformer que procesa audio en tramos de 30 segundos convertidos a espectrogramas log-Mel, y genera tokens de texto (con tokens especiales para idioma, tarea y timestamps). La variante *small* cuenta con 12 capas de encoder, 12 de decoder y un ancho de 768, con 241,7 millones de parámetros.

En este checkpoint, el autor no documenta el procedimiento de entrenamiento. El sufijo `lora` del identificador sugiere que se ha aplicado una adaptación LoRA (Low-Rank Adaptation) sobre el modelo base, probablemente entrenada con el corpus FLEURS en hindi (`fleurs-hi`). No hay información sobre hiperparámetros, número de tokens de audio, datos de entrenamiento adicionales ni el checkpoint base exacto de Whisper small del que parte.

## Capacidades
- Transcripción de audio a texto (ASR) en tramos de hasta 30 segundos.
- Detección y transcripción multilingüe (heredada de Whisper; no documentada en la model card).
- Traducción de audio a inglés (capacidad nativa de Whisper, no documentada en la ficha).
- Probable especialización en hindi, según el nombre del repositorio (no confirmado).
- No se documenta tool calling, agentes, visión ni otras capacidades extendidas.

## Casos de uso
- Transcripción de reuniones o entrevistas en hindi: el modelo procesa audio de hasta 30 segundos por bloque, apto para uso en aplicaciones de transcripción con segmentación.
- Subtitulado automático de vídeo: puede generar texto a partir de pistas de audio cortas, como paso inicial de un pipeline de subtítulos.
- Procesamiento de notas de voz en aplicaciones móviles: dado su tamaño reducido (~0,5 GB), puede desplegarse en servidores modestos o dispositivos con GPU pequeña.
- Investigación en ASR de bajos recursos: sirve como punto de partida para comparar estrategias de fine-tuning LoRA sobre Whisper en idiomas con pocos datos.
- Validación de técnicas de adaptación eficiente: útil como referencia en estudios reproducibles sobre parámetros congelados frente a LoRA.
- Prototipado de sistemas de voz para atención al cliente en hindi: puede integrarse en un front-end de reconocimiento de voz para pruebas piloto, con la debida validación previa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM en fp32: aproximadamente 1,0 GB para los pesos, más activaciones y buffers (estimación típica de Whisper small).
- VRAM en fp16/bf16: ~0,5 GB para los pesos, más overhead de inferencia.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM (T4, RTX 3060, A10, L4, A100, H100) es suficiente para inferencia batch pequeño.
- Cabe en GPUs de consumo como RTX 2060, GTX 1660 o incluso en CPU con cuantización (aunque este checkpoint no publica archivos cuantizados).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (marcado `endpoints_compatible`); también podría convertirse a otros formatos, aunque no se ofrecen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto (audio) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bhatnagarbrand/whisper-small-fleurs-hi-lora | 241,7 M | 30 s | no disponible | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s | MIT (según model card original) | Hugging Face |
| openai/whisper-medium | 769 M | 30 s | MIT | Hugging Face |
| ai4bharat/indicwhisper (pequeño) | ~244 M | 30 s | no disponible | Hugging Face |

La comparación de rendimiento no está disponible porque el autor no publica métricas.

## Limitaciones y advertencias
- Model card vacía: sin documentación de entrenamiento, licencia ni idiomas; riesgo legal y técnico en producción.
- Licencia no disponible: no se puede asumir uso comercial sin contactar al autor.
- El idioma real y el dominio cubiertos no están confirmados (el nombre del repositorio sugiere hindi).
- Riesgo de alucinación habitual en modelos Whisper en segmentos largos o con ruido.
- El modelo base de Whisper small tiene sesgos conocidos hacia variedades del idioma, acentos y condiciones acústicas presentes en su corpus de entrenamiento.
- Sin benchmarks ni evaluación reportada: cualquier evaluación debe realizarse con datos propios.
- Ventana de audio de 30 segundos por bloque; requiere segmentación en el pipeline.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Bhatnagarbrand/whisper-small-fleurs-hi-lora
- Paper de Whisper (referenciado en los tags): https://arxiv.org/abs/1910.09700
