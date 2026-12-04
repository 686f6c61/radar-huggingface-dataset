# BaseLayer/lfm3-audio-uz-ckpt

## Resumen

LFM3-Audio-2B uchun o'zbekcha LoRA adapterlari (experimento) es un conjunto de adaptadores LoRA publicados por el usuario BaseLayer sobre el modelo multimodal de audio LiquidAI/LFM3-Audio-2B. El repositorio no contiene un modelo completo, sino los pesos delta de varias etapas de ajuste fino orientadas al uzbeko, un idioma con muy poca cobertura en los modelos de voz y texto de gran escala. El objetivo declarado es dotar al modelo base de capacidades de reconocimiento de voz (ASR), síntesis de voz (TTS) y conversación textual en uzbeko.

El paquete incluye tres carpetas: `cpt_v2/`, un adaptador de preentrenamiento continuado sobre texto uzbeko (primera etapa), y `stage5_latest/` y `stage6_latest/`, adaptadores entrenados de forma mixta con datos de ASR, TTS y diálogo textual. El autor advierte explícitamente de que no se trata de un lanzamiento oficial de Liquid AI y de que el modelo escribe con fluidez en uzbeko pero inventa hechos, por lo que no debe usarse como fuente fiable de información.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de adaptación lingüística de bajo recurso sobre un modelo de audio de 2B parámetros; por otro, sirve de ejemplo de repositorio con información técnica muy escasa, donde la mayor parte de las especificaciones (contexto, cuantizaciones, benchmarks) no están publicadas y deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre el modelo base LiquidAI/LFM3-Audio-2B (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | no disponible (el repo pesa 6,3 GB e incluye varios adaptadores; el base es de 2B) |
| Parametros activos | no aplica (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | uzbeko (uz); el base soporta otros idiomas no detallados aqui |
| Licencia | lfm1.0 (heredada del modelo base; licencia "other" en los metadatos) |
| Formato de pesos | safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base, solo que se trata de LiquidAI/LFM3-Audio-2B, un modelo de audio de 2B parámetros. Sobre él se aplican adaptadores LoRA de bajo rango, lo que permite ajustar el comportamiento sin reentrenar todos los pesos. El entrenamiento se organiza en etapas: `cpt_v2/` corresponde a un preentrenamiento continuado sobre texto uzbeko, y `stage5_latest/` y `stage6_latest/` son etapas posteriores con mezcla de datos de ASR, TTS y conversación textual.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El autor indica que los datos de entrenamiento no están incluidos en el repositorio y que la parte de TTS se entrenó con la voz de una única hablante femenina, lo que limita la diversidad de voces generadas.

## Capacidades

- Reconocimiento de voz (ASR) en uzbeko, según la descripción de las etapas `stage5_latest/` y `stage6_latest/`.
- Síntesis de voz (TTS) en uzbeko, con una única voz femenina de referencia.
- Conversación textual en uzbeko, con fluidez declarada por el autor.
- Generación de texto combinada con entrada y salida de audio, heredada del modelo base.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al uzbeko en estos adaptadores; el resto de idiomas del base no se detalla.

## Casos de uso

- Transcripción de audio en uzbeko: usar los adaptadores de ASR para convertir reuniones, entrevistas o notas de voz en texto, aprovechando que el ajuste se ha hecho específicamente sobre este idioma.
- Subtitulado automático de contenido audiovisual uzbeko: integrar el modelo en un pipeline que reciba audio y genere transcripciones temporizadas para plataformas de vídeo.
- Generación de voz para accesibilidad: emplear la parte TTS para leer en voz alta textos en uzbeko dirigidos a personas con discapacidad visual, asumiendo la limitación de una sola voz.
- Asistentes conversacionales en uzbeko: construir un chatbot de dominio acotado con el adaptador de diálogo textual, siempre con verificación externa de datos por el riesgo de alucinación.
- Prototipado de interfaces de voz: combinar ASR y TTS en un bucle de conversación por voz para demos y pruebas de concepto en uzbeko.
- Investigación en adaptación de bajo recurso: utilizar los adaptadores como punto de partida para experimentos de ajuste lingüístico sobre modelos de audio, comparando las distintas etapas (`cpt_v2`, `stage5`, `stage6`).
- Localización de contenidos: traducir y locutar material formativo al uzbeko con revisión humana obligatoria, dado que el modelo no es una fuente fiable de hechos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 2B parámetros, por lo que en precisión de 16 bits requeriría del orden de 4-6 GB solo para pesos, más el coste de los adaptadores y del procesamiento de audio.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer de gama media-alta (por ejemplo, RTX 3060 de 12 GB o superior) podría ser suficiente para el base en 16 bits, aunque no hay confirmación.
- Cabe en GPU consumer: probablemente sí para el modelo base, pero no confirmado en la información disponible.
- Opciones de despliegue: no indicadas; al tratarse de adaptadores LoRA en safetensors, requerirían cargarse junto al modelo base con las librerías habituales de Hugging Face (transformers/PEFT), sin que el autor documente vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BaseLayer/lfm3-audio-uz-ckpt | no disponible (base 2B) | no disponible | uz | lfm1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-Audio-2B | 2B | no disponible | no disponible | lfm1.0 | Hugging Face (modelo base) |
| Otros adaptadores de audio en uzbeko | no disponible | no disponible | uz | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo inventa hechos y no es una fuente fiable de información; requiere verificación humana en cualquier uso factual.
- No es un lanzamiento oficial de Liquid AI; la calidad y el soporte no están garantizados por el fabricante del modelo base.
- La licencia lfm1.0 del modelo base se aplica también a los adaptadores; es necesario revisar sus condiciones antes de cualquier uso comercial.
- El TTS está entrenado con una única voz femenina, lo que limita la variedad y puede introducir sesgos de género y de estilo.
- Los datos de entrenamiento no están publicados, por lo que no se puede auditar la composición del dataset ni los sesgos asociados.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- No se documentan la longitud de contexto, las cuantizaciones soportadas ni los benchmarks, lo que dificulta evaluar su idoneidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BaseLayer/lfm3-audio-uz-ckpt
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
