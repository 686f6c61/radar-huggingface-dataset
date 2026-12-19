# moravianai/CzechSpeech-v2-large

## Resumen

CzechSpeech-v2-large es un modelo de reconocimiento automático del habla (ASR) desarrollado por moravianai, obtenido mediante ajuste fino (fine-tuning) de openai/whisper-large-v3. Está especializado en checo (cs) y eslovaco (sk), con soporte adicional para inglés (en), y se distribuye en formato compatible con transformers, faster-whisper, CTranslate2, whisper.cpp y vLLM.

El modelo cuenta con aproximadamente 1.543 millones de parámetros (1,54 B) y un tamaño de repositorio de 10,9 GB, lo que corresponde a pesos en precisión completa (fp32) del encoder-decoder de Whisper large-v3. Su relevancia radica en ofrecer una alternativa ajustada específicamente para las lenguas checa y eslovaca, idiomas con menor cobertura en modelos ASR multilingües genéricos, y en hacerlo con acceso restringido bajo licencia comercial propia de moravianai.

La ficha se basa exclusivamente en los metadatos disponibles en Hugging Face; no se ha publicado información detallada sobre el proceso de entrenamiento, hiperparámetros ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) basado en openai/whisper-large-v3 |
| Parametros totales | 1.543.490.560 (aprox. 1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v3 usa ventanas de audio de 30 s por segmento) |
| Tipos de cuantizacion | no disponible explícitamente; compatible con CTranslate2 y whisper.cpp, que permiten cuantización int8/fp16 |
| Idiomas soportados | checo (cs), eslovaco (sk), inglés (en) |
| Licencia | moravian-ai-commercial (etiqueta `license:other`) |
| Formato de pesos | safetensors (transformers); compatible con CTranslate2, faster-whisper y whisper.cpp |
| Tamano del repositorio | 10,9 GB |
| Modelo base | openai/whisper-large-v3 |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3: un transformer encoder-decoder entrenado para transcripción de audio a texto, con un encoder que procesa espectrogramas log-Mel de ventanas de 30 segundos y un decoder autorregresivo que genera tokens de texto. El ajuste fino se realizó sobre openai/whisper-large-v3, según el campo `base_model` con `finetune`.

Los conjuntos de datos referenciados en los metadatos incluyen ufal/parczech4speech-unsegmented (checo), NaiveNeuron/SloPalSpeech (eslovaco), espnet/yodas2, espnet/yodas, google/fleurs, facebook/voxpopuli y openslr/librispeech_asr. No se dispone de información sobre el número total de horas de audio, la composición exacta del dataset, el uso de técnicas de aumento de datos ni si se aplicó algún tipo de ajuste por refuerzo. Tampoco se detallan innovaciones técnicas adicionales más allá del ajuste fino del modelo base.

## Capacidades

- Reconocimiento automático del habla (transcripción audio a texto) en checo, eslovaco e inglés.
- Compatibilidad con múltiples runtimes de inferencia: transformers, faster-whisper, CTranslate2, whisper.cpp y vLLM.
- Soporte para despliegue como servidor (tag `server`) y endpoints compatibles.
- No se documentan capacidades de traducción, diarización de hablantes, marcas de tiempo detalladas ni tool calling en la información disponible.
- No se indica modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y actas en checo y eslovaco: el modelo puede convertir grabaciones de audio en texto para generar actas automáticas en entornos corporativos o administrativos de la República Checa y Eslovaquia, aprovechando su ajuste específico a esos idiomas.
- Subtitulado de vídeo y contenido audiovisual: integrado en pipelines de postproducción para generar subtítulos en checo o eslovaco, con la ventaja de estar entrenado sobre corpus locales como ParCzech4Speech.
- Atención al cliente por voz: transcripción de llamadas o mensajes de voz en centros de contacto checos o eslovacos para alimentar sistemas de análisis de sentimiento o búsqueda en transcripciones.
- Accesibilidad y dictado: aplicaciones de dictado por voz o generación de transcripciones para personas con discapacidad auditiva en contextos donde el checo o el eslovaco son la lengua principal.
- Archivado y digitalización de audio histórico o institucional: procesamiento de grabaciones de radio, parlamento o archivos públicos en checo y eslovaco, con despliegue en servidor mediante vLLM o faster-whisper.
- Investigación lingüística y corpus: generación de transcripciones para estudios de fonética, sociolingüística o entrenamiento de otros modelos de lenguaje en lenguas eslavas occidentales.
- Integración en aplicaciones móviles o de escritorio: mediante whisper.cpp o CTranslate2, el modelo puede ejecutarse en dispositivos con recursos limitados para transcripción offline en checo y eslovaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia para un modelo de 1,54 B parámetros en formato Whisper large-v3, se estima aproximadamente 3-6 GB en fp16 y 1,5-3 GB en cuantización int8, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cabría esperar compatibilidad con GPU consumer de gama alta (RTX 3090, RTX 4090) y GPU de datacenter (A100, H100), pero no se especifica.
- Cabe en GPU consumer: previsiblemente sí en GPU con 8 GB o más en cuantización, aunque no está confirmado.
- Opciones de despliegue: transformers, faster-whisper, CTranslate2, whisper.cpp, vLLM (según los tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moravianai/CzechSpeech-v2-large | 1,54 B | no disponible | cs, sk, en | moravian-ai-commercial | gated en Hugging Face |
| openai/whisper-large-v3 | 1,55 B | ventanas de 30 s | multilingüe (99 idiomas) | MIT (según el modelo base) | abierto en Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | ventanas de 30 s | multilingüe | MIT | abierto en Hugging Face |

La comparativa se limita al modelo base y a la variante turbo de Whisper, ya que no se dispone de información sobre otros modelos ASR ajustados específicamente para checo y eslovaco en la información proporcionada. CzechSpeech-v2-large se diferencia por su ajuste fino a checo y eslovaco y por su licencia comercial propia, mientras que Whisper large-v3 ofrece cobertura multilingüe más amplia bajo licencia MIT.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face antes de su descarga.
- Licencia comercial propia (moravian-ai-commercial): es necesario revisar los términos exactos antes de usar el modelo en producción o con fines comerciales; la etiqueta `license:other` indica condiciones no estándar.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; como todo modelo ASR basado en Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- Limitaciones de contexto o idioma: el modelo está orientado a checo, eslovaco e inglés; su rendimiento en otros idiomas no está documentado y probablemente sea inferior.
- Caveats para producción: no se han publicado benchmarks ni métricas de error (WER/CER) en la información disponible, por lo que se recomienda evaluar el modelo con datos propios antes de desplegarlo.
- El tamaño del repositorio (10,9 GB) implica requisitos de almacenamiento y ancho de banda considerables para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/moravianai/CzechSpeech-v2-large
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset ufal/parczech4speech-unsegmented: https://huggingface.co/datasets/ufal/parczech4speech-unsegmented
- Dataset NaiveNeuron/SloPalSpeech: https://huggingface.co/datasets/NaiveNeuron/SloPalSpeech
- Dataset espnet/yodas2: https://huggingface.co/datasets/espnet/yodas2
- Dataset espnet/yodas: https://huggingface.co/datasets/espnet/yodas
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset facebook/voxpopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset openslr/librispeech_asr: https://huggingface.co/datasets/openslr/librispeech_asr
