# himibraa/darija-stt-whisper-turbo

## Resumen

`himibraa/darija-stt-whisper-turbo` es un modelo de reconocimiento automático del habla (ASR) especializado en darija, el árabe dialectal argelino, con soporte explícito para code-switching entre árabe, darija y francés. Se trata de un fine-tuning de `openai/whisper-large-v3-turbo` publicado por el usuario himibraa y distribuido en formato CTranslate2, listo para su uso con la librería `faster-whisper`.

El modelo aborda un problema concreto: los sistemas ASR multilingües genéricos tienen un rendimiento pobre sobre dialectos árabes magrebíes y sobre habla mezclada con francés, un fenómeno muy habitual en Argelia. Al partir de la arquitectura Whisper large-v3-turbo, el modelo hereda la robustez del original y añade adaptación al dominio dialectal.

Su relevancia práctica radica en que permite desplegar transcripción en entornos de bajos recursos (el repo ocupa 0,8 GB en CTranslate2, frente a los varios GB de los pesos originales en safetensors) y con latencia reducida gracias a la variante turbo. El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en formato CTranslate2 |
| Parametros totales | no disponible (el modelo base es whisper-large-v3-turbo; el repo ocupa 0,8 GB en CTranslate2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (formato CTranslate2; no se detallan variantes int8/float16) |
| Idiomas soportados | ar (árabe), arq (árabe argelino/darija), fr (francés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (compatible con faster-whisper) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `openai/whisper-large-v3-turbo`, la variante optimizada de Whisper large-v3 que reduce el número de capas del decoder para disminuir la latencia de inferencia manteniendo la calidad del encoder. La arquitectura subyacente es un transformer encoder-decoder con encoder de audio y decoder autoregresivo, entrenado originalmente por OpenAI sobre datos de audio etiquetados a gran escala.

El fine-tuning se ha orientado a darija y a code-switching árabe-francés, según indican los tags del repositorio (`darija`, `algerian-arabic`, `code-switching`). No se dispone de información sobre el número de tokens de audio, la composición del dataset de ajuste, ni si se aplicaron técnicas de RLHF o DPO. El modelo se exporta a CTranslate2, lo que implica una conversión de pesos orientada a inferencia eficiente con `faster-whisper`. La información del repositorio hace referencia al paper arXiv:2411.13424, pero no se detalla en la ficha proporcionada qué innovación concreta introduce.

## Capacidades

- Transcripción automática de voz (ASR) en darija argelino, árabe estándar y francés.
- Manejo de code-switching árabe-francés dentro de una misma intervención.
- Detección y transcripción multilingüe (tags `ar`, `arq`, `fr`).
- Compatible con la API de `faster-whisper`, que incluye segmentación con marcas de tiempo y procesamiento por lotes.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni generación de texto más allá de la transcripción.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de llamadas de atención al cliente en Argelia: el modelo puede procesar conversaciones donde el cliente alterna darija y francés, algo habitual en soporte telefónico, y generar transcripciones utilizables para análisis de calidad o cumplimiento.
- Subtitulado de contenido audiovisual magrebí: series, vídeos de YouTube o podcasts en darija pueden transcribirse con `faster-whisper`, que ofrece marcas de tiempo por segmento para generar subtítulos SRT.
- Documentación clínica o legal dictada: en entornos donde profesionales dictan notas mezclando francés técnico y darija, el modelo permite obtener borradores de transcripción revisables por un humano.
- Análisis de encuestas y entrevistas de campo: investigadores que recogen testimonios orales en dialecto argelino pueden transcribir grandes volúmenes de audio en local con un modelo de 0,8 GB.
- Sistemas de voz a texto para aplicaciones móviles o de mensajería: el formato CTranslate2 y el tamaño reducido permiten integrar el modelo en servicios con recursos limitados, con latencia baja gracias a la variante turbo.
- Indexación y búsqueda de archivos de audio: transcripciones generadas por lotes con `faster-whisper` pueden alimentar índices de búsqueda textual sobre archivos de radio, reuniones o archivos históricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo CTranslate2 ocupa 0,8 GB, por lo que la inferencia en float16 o int8 debería caber en GPUs consumer de 4-8 GB, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; por tamaño, sería viable en RTX 3060/4060 o superiores, y en A100/H100 para despliegues de alto throughput, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repo en CTranslate2, aunque no se documenta.
- Opciones de despliegue: `faster-whisper` (CTranslate2) es la opción nativa; también podría convertirse a otros formatos, pero no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| himibraa/darija-stt-whisper-turbo | no disponible (base large-v3-turbo) | 30 s de audio (Whisper) | ar, arq, fr | CC-BY-4.0 | Gated en HF |
| openai/whisper-large-v3-turbo | ~809 M (según ficha oficial de OpenAI) | 30 s de audio | multilingüe | MIT (según OpenAI) | Abierto en HF |
| openai/whisper-large-v3 | ~1.550 M | 30 s de audio | multilingüe | MIT (según OpenAI) | Abierto en HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La ventaja diferencial de este fine-tuning es la especialización en darija y code-switching, no recogida en los modelos base.

## Limitaciones y advertencias

- El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- No se han publicado métricas de evaluación (WER, CER) en la información disponible, por lo que no es posible verificar la mejora frente al modelo base.
- Al ser un fine-tuning sobre un modelo multilingüe, puede degradar el rendimiento en idiomas distintos de ar, arq y fr.
- Riesgo de alucinación en segmentos de audio con ruido, silencios largos o habla solapada, comportamiento conocido de la familia Whisper.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base (Whisper) y del acceso gated.
- El modelo está orientado únicamente a ASR; no soporta traducción, diarización ni otras tareas.
- No se documenta la composición del dataset de fine-tuning, lo que dificulta evaluar sesgos o cobertura dialectal dentro de la propia darija.

## Enlaces

- Hugging Face: https://huggingface.co/himibraa/darija-stt-whisper-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper referenciado en tags: https://arxiv.org/abs/2411.13424
- Librería faster-whisper: https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
