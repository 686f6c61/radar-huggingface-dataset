# li1563/faster-whisper-small

## Resumen

`li1563/faster-whisper-small` es la conversión al formato CTranslate2 del modelo de reconocimiento automático del habla `openai/whisper-small`, publicada por el usuario `li1563`. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: reproduce los pesos de Whisper small en FP16 para poder ejecutarse con la librería `faster-whisper` y con CTranslate2, lo que reduce el consumo de memoria y la latencia frente a la implementación original en PyTorch.

Whisper small es un transformer encoder-decoder de aproximadamente 244 millones de parámetros, entrenado por OpenAI sobre cientos de miles de horas de audio etiquetado, con capacidad de transcripción multilingüe (más de 90 idiomas) y de traducción de voz a texto en inglés. La versión convertida mantiene esa funcionalidad y añade la ventaja de un runtime optimizado para CPU y GPU, con cuantizaciones int8 y float16.

Su relevancia práctica es alta para equipos que necesitan transcripción local, sin depender de APIs externas, en entornos con recursos limitados: un modelo de este tamaño cabe en GPUs de consumo y funciona razonablemente en CPU. La licencia MIT del repositorio facilita su integración comercial, aunque conviene revisar las condiciones del modelo original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) convertido a CTranslate2 |
| Parametros totales | ~244 millones (Whisper small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (característica de Whisper); no disponible el detalle de tokens del decoder |
| Tipos de cuantizacion | float16 (pesos guardados en FP16); int8 e int8_float16 configurables en carga mediante `compute_type` de CTranslate2 |
| Idiomas soportados | Más de 90 idiomas, entre ellos español, inglés, chino, alemán, francés, japonés, ruso, portugués, árabe, hindi, coreano, italiano, neerlandés, turco, polaco, catalán, sueco, indonesio, finés, vietnamita, hebreo, ucraniano, griego, malayo, checo, rumano, danés, húngaro, tamil, noruego, tailandés, urdu, croata, búlgaro, lituano, latín, maorí, malayo, galés, eslovaco, telugu, persa, letón, bengalí, serbio, azerbaiyano, esloveno, canarés, estonio, macedonio, bretón, euskera, islandés, armenio, nepalés, mongol, bosnio, kazajo, albanés, suajili, gallego, maratí, panyabí, cingalés, jemer, shona, yoruba, somalí, afrikáans, occitano, georgiano, bielorruso, tayiko, sindhi, guyaratí, amhárico, yidis, lao, uzbeko, feroés, criollo haitiano, pastún, turcomano, nynorsk, maltés, sánscrito, luxemburgués, birmano, tibetano, tagalo, malgache, asamés, tártaro, hawaiano, lingala, hausa, bashkir, javanés, sundanés |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin en FP16) + tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small de OpenAI: un transformer encoder-decoder con atención estándar, entrenado de forma supervisada sobre una mezcla masiva de audio y transcripciones multilingües, con tareas de transcripción, detección de idioma y traducción a inglés. No se dispone en la información proporcionada del número exacto de tokens, la composición del dataset ni de si se aplicaron etapas de RLHF o DPO; la model card del repositorio remite a la ficha de `openai/whisper-small` para esos detalles.

La conversión a CTranslate2 se realizó con el comando `ct2-transformers-converter --model openai/whisper-small --output_dir faster-whisper-small --copy_files tokenizer.json --quantization float16`. El resultado son pesos en FP16 que pueden recargarse con otras precisiones (por ejemplo int8) mediante la opción `compute_type` de CTranslate2, lo que permite ajustar el equilibrio entre precisión y velocidad. La innovación práctica no está en el modelo sino en el runtime: CTranslate2 aplica optimizaciones de inferencia (fusión de operadores, gestión de memoria, cuantización) que aceleran la transcripción respecto a la implementación original.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en más de 90 idiomas, con detección automática del idioma.
- Transcripción con marcas temporales por segmento (`segment.start`, `segment.end`), útil para subtitulado.
- Traducción de voz a texto en inglés (capacidad heredada de Whisper).
- Procesamiento de audio en ventanas de 30 segundos, con segmentación automática de audios más largos.
- Ejecución en CPU y GPU mediante CTranslate2 y `faster-whisper`.
- Ajuste de precisión en carga (float16, int8, int8_float16) para adaptar consumo y velocidad.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo; es un modelo exclusivamente de transcripción.

## Casos de uso

- Subtitulado automático de vídeo: el modelo genera segmentos con marcas de inicio y fin, lo que permite construir ficheros SRT o VTT de forma directa en pipelines de postproducción.
- Transcripción de reuniones y llamadas: con ventanas de 30 segundos y segmentación automática, puede procesar grabaciones largas en local sin enviar audio a servicios externos.
- Atención al cliente con análisis de llamadas: transcripción por lotes de grabaciones para extraer texto indexable y alimentar sistemas de búsqueda o análisis de calidad.
- Generación de actas y notas en aplicaciones de productividad: integración en herramientas de escritorio o servidores internos que convierten audio en texto editable.
- Accesibilidad: subtítulos en tiempo casi real para vídeos pregrabados o emisiones con latencia tolerada, ejecutándose en hardware modesto.
- Investigación en lingüística y corpus orales: transcripción masiva de grabaciones en decenas de idiomas para construir corpus anotados.
- Pipelines de datos para entrenamiento de modelos de voz: generación de transcripciones de referencia a gran escala con coste de infraestructura bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP16 para los pesos, más overhead del runtime; en torno a 0,3 GB con cuantización int8. El tamaño del repositorio (0,5 GB) es coherente con estas cifras.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeño para no necesitar GPUs de centro de datos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `faster-whisper` (Python), CTranslate2 directamente, y servidores compatibles con CTranslate2; también puede ejecutarse en CPU con cuantización int8.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware y del `compute_type` elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| faster-whisper-small (este) | ~244 M | 30 s por segmento | >90 | MIT | CTranslate2 |
| openai/whisper-small | ~244 M | 30 s por segmento | >90 | MIT | PyTorch / safetensors |
| faster-whisper-base | ~74 M | 30 s por segmento | >90 | MIT | CTranslate2 |
| faster-whisper-medium | ~769 M | 30 s por segmento | >90 | MIT | CTranslate2 |

La diferencia principal frente a `openai/whisper-small` es el runtime: la versión CTranslate2 es más rápida y ligera en memoria. Frente a `base` gana precisión a costa de más cómputo; frente a `medium` pierde precisión pero reduce requisitos de hardware de forma notable.

## Limitaciones y advertencias

- Riesgo de alucinación en audio con ruido, silencios largos o música: Whisper puede generar texto inexistente en segmentos ambiguos.
- Precisión inferior a modelos de mayor tamaño (medium, large) en acentos marcados, audio con solapamiento de voces y vocabulario técnico.
- La ventana de 30 segundos obliga a segmentar audios largos; la calidad en los cortes depende del pipeline de `faster-whisper`.
- El rendimiento en idiomas con pocos recursos dentro de la lista de 90+ puede ser sensiblemente peor que en inglés o español.
- La licencia MIT del repositorio de conversión no sustituye las condiciones del modelo original de OpenAI; conviene revisar la ficha de `openai/whisper-small` antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión de terceros, no una publicación oficial, por lo que no hay garantía de mantenimiento.
- No incluye detección de hablantes (diarización) ni puntuación avanzada más allá de la que produce el modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/li1563/faster-whisper-small
- Modelo original: https://huggingface.co/openai/whisper-small
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/systran/faster-whisper
- Documentación de cuantización de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
