# Ming224/whisper-small-cantonese-ct2

## Resumen

Whisper-small-cantonese-ct2 es un modelo de reconocimiento automático del habla (ASR) especializado en cantonés de Hong Kong, desarrollado por Ming224 como proyecto de curso para la asignatura IERG4320 / IEMS5726A de la CUHK. Se trata de un ajuste fino (fine-tuning) completo de openai/whisper-small (242 millones de parámetros) sobre 22,6 horas de audio en cantonés de Mozilla Common Voice 27.0, convertido posteriormente a formato CTranslate2 con cuantización int8 para su uso con faster-whisper.

El problema que resuelve es concreto: Whisper-small original tiende a transcribir el cantonés hablado convirtiéndolo a mandarín escrito, sustituyendo caracteres coloquiales cantoneses (喺、唔、嘅、佢、哋) por sus equivalentes mandarines (在、不、的、他、們). Este ajuste fino corrige ese comportamiento y produce texto en caracteres tradicionales de Hong Kong con las formas coloquiales correctas en aproximadamente el 93% de los casos.

El modelo es relevante por su eficiencia: el repositorio ocupa 0,2 GB, funciona a aproximadamente 0,4 veces el tiempo real en la CPU de un portátil y reduce el CER del 37,0% (whisper-small zero-shot) al 10,2% en el conjunto de test oficial de Common Voice. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), convertido a CTranslate2 |
| Parametros totales | 242 millones (todos ajustados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (nativa de Whisper) |
| Tipos de cuantizacion | int8 (unica version publicada en este repositorio) |
| Idiomas soportados | Cantonés (yue) y chino (zh); se usa con `language="zh"` porque Whisper-small no tiene token de idioma dedicado para cantonés |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (modelo convertido para faster-whisper) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer encoder-decoder de Whisper-small, con 242 millones de parámetros, ajustado en su totalidad (no se congeló ninguna capa). El ajuste se realizó durante 4.000 pasos (aproximadamente 3,2 épocas) con un tamaño de lote efectivo de 16 (8 × 2 de acumulación de gradientes), tasa de aprendizaje de 1e-5 con 500 pasos de calentamiento y decaimiento lineal, en precisión fp16 sobre una única NVIDIA T4 en Google Colab durante unas 2 horas y 50 minutos. El mejor checkpoint se alcanzó en el paso 3.500.

Los datos de entrenamiento provienen de Mozilla Common Voice 27.0, locale zh-HK (licencia CC0-1.0): 19.942 clips validados, 22,6 horas, 303 hablantes. Se aplicó un filtrado cuidadoso para evitar contaminación: se excluyeron los hablantes y las frases presentes en las particiones oficiales dev y test, se limitó a un máximo de 5 grabaciones por frase y 20 minutos por hablante. El texto objetivo se normalizó sin puntuación y en caracteres tradicionales de Hong Kong. No se menciona uso de RLHF ni DPO; es un ajuste fino supervisado estándar sobre transcripciones.

## Capacidades

- Transcripción de voz a texto en cantonés de Hong Kong, con salida en caracteres tradicionales y formas coloquiales correctas (喺、唔、嘅、佢、哋).
- Reconocimiento de habla leída en cantonés con alta precisión (10,2% CER en test oficial de Common Voice).
- Manejo de code-switching y habla espontánea con degradación controlada (21,8% CER en WSYue-ASR-eval, frente al 42,2% del modelo base).
- Capacidad multilingüe limitada: el modelo base Whisper soporta múltiples idiomas, pero este ajuste está especializado en cantonés; el token de idioma debe fijarse en `zh`.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso (es un modelo ASR, no un LLM generativo).
- No dispone de modo thinking, visión ni audio más allá de la transcripción.
- Inferencia eficiente en CPU mediante faster-whisper con cuantización int8.

## Casos de uso

- Subtitulado automático de vídeos en cantonés: el modelo transcribe audio de vlogs o contenido de YouTube en cantonés a texto tradicional de Hong Kong, adecuado para generar subtítulos con bajo coste computacional en CPU.
- Transcripción de reuniones y entrevistas en Hong Kong: para audio de habla leída o semipreparada, el modelo ofrece un CER del 10,2%, suficiente para actas y resúmenes posteriores, aunque requiere dividir grabaciones largas con VAD.
- Archivado y búsqueda de contenido audiovisual: convertir archivos de audio en cantonés a texto indexable permite búsqueda por palabras clave en bibliotecas de medios, con la ventaja de que el modelo cabe en 237 MB y corre en portátiles.
- Aplicaciones de accesibilidad: generación de subtítulos en tiempo casi real (0,4× tiempo real en CPU) para personas con discapacidad auditiva en contextos de habla cantonesa.
- Procesamiento por lotes en servidores sin GPU: al ser un modelo CTranslate2 int8 de 237 MB, se puede desplegar en contenedores ligeros o entornos edge para transcribir grandes volúmenes de audio sin infraestructura GPU.
- Investigación lingüística del cantonés: el modelo preserva caracteres coloquiales que otros sistemas normalizan a mandarín, lo que facilita análisis de corpus orales en su forma escrita auténtica.
- Preprocesamiento para pipelines de NLP en cantonés: las transcripciones generadas pueden alimentar sistemas de análisis de sentimiento, resumen o traducción específicos para yue.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes.

Conjunto de validación (500 enunciados de la partición oficial dev):

| Metrica | Valor |
|---|---|
| CER (mejor checkpoint, paso 3500) | 10,71% |

Conjunto de test oficial completo (5.604 enunciados, 1.241 hablantes; faster-whisper, int8, beam size 5):

| Modelo | CER |
|---|---|
| whisper-tiny (zero-shot) | 58,8% |
| whisper-base (zero-shot) | 47,3% |
| whisper-small (zero-shot) | 37,0% |
| whisper-small-cantonese-ct2 (este modelo) | 10,2% |

Conjunto fuera de dominio WSYue-ASR-eval (habla real: vlogs, noticias, conversación con muletillas y code-switching; 500 enunciados aleatorios fijos):

| Modelo | CER |
|---|---|
| whisper-small (zero-shot) | 42,2% |
| whisper-small-cantonese-ct2 (este modelo) | 21,8% |

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo en int8 ocupa 237 MB y funciona en CPU.
- GPU recomendadas: no es necesario, pero puede ejecutarse en cualquier GPU con al menos 1 GB de VRAM (T4, RTX 3060, RTX 4090, A100, H100) usando faster-whisper con compute_type int8 o float16.
- Cabe en cualquier GPU de consumo e incluso en Raspberry Pi o portátiles modestos.
- Opciones de despliegue: faster-whisper (recomendado, es el formato nativo), CTranslate2 directamente; no se distribuye en formato GGUF ni está pensado para llama.cpp u Ollama (es un modelo ASR, no un LLM).
- Latencia y throughput: aproximadamente 0,4× tiempo real en la CPU de un portátil según la model card; en GPU la latencia sería considerablemente menor, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | CER test CV zh-HK | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-cantonese-ct2 | 242 M | 30 s por segmento | 10,2% | Apache 2.0 | Hugging Face (CTranslate2) |
| whisper-small (zero-shot) | 242 M | 30 s por segmento | 37,0% | MIT | Hugging Face |
| whisper-base (zero-shot) | 74 M | 30 s por segmento | 47,3% | MIT | Hugging Face |
| whisper-tiny (zero-shot) | 39 M | 30 s por segmento | 58,8% | MIT | Hugging Face |

No se dispone de datos comparativos con otros ajustes finos de cantonés en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con habla leída y clips cortos (mediana de 3,7 s); el habla espontánea, el ruido de fondo y las grabaciones largas no están cubiertos. Se recomienda dividir el audio largo con VAD antes de transcribir.
- Los errores restantes son mayoritariamente homófonos, especialmente en nombres propios y topónimos.
- La salida no incluye puntuación, porque los objetivos de entrenamiento se normalizaron sin puntuación.
- Los hablantes de Common Voice no están equilibrados por género ni edad; el rendimiento en grupos subrepresentados puede ser inferior.
- El modelo base Whisper tiene sesgos conocidos derivados de sus datos de entrenamiento originales, que este ajuste fino no elimina.
- Riesgo de alucinación en segmentos de audio ambiguos o silenciosos, comportamiento heredado de Whisper.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base whisper-small tiene licencia MIT; conviene verificar la compatibilidad en despliegues comerciales.
- El token de idioma debe fijarse en `zh`; usar otro token degradará el rendimiento.
- No es un modelo de propósito general: no soporta generación de texto libre, código ni razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ming224/whisper-small-cantonese-ct2
- Modelo original sin convertir: https://huggingface.co/Ming224/whisper-small-cantonese
- Modelo base: https://huggingface.co/openai/whisper-small
- faster-whisper (repositorio): https://github.com/SYSTRAN/faster-whisper
- Dataset de evaluación WSYue-ASR-eval: https://huggingface.co/datasets/ASLP-lab/WSYue-ASR-eval
- Mozilla Common Voice: https://commonvoice.mozilla.org/
