# BatuhanECB/ukus

## Resumen

Ukuş es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por BatuhanECB y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) de `openai/whisper-large-v3-turbo`, la variante destilada de la familia Whisper de OpenAI, que conserva la arquitectura encoder-decoder de tipo transformer con 32 capas en el encoder y 4 en el decoder, sumando 808.878.080 parámetros (aproximadamente 809 millones).

El modelo resuelve el problema de la transcripción de audio en turco con una precisión competitiva: según las mediciones del propio autor, alcanza el primer puesto entre 17 modelos en el conjunto turkishvoice (WER 8,45 %) y el primer puesto entre 21 modelos en la combinación CV + ISSAI + MediaSpeech (WER 9,55 %). Su tamaño "turbo" lo hace desplegable en GPU de consumo, y se distribuye tanto en formato Transformers (safetensors FP32) como en CTranslate2 (FP16), lo que permite usarlo con faster-whisper.

Es relevante ahora porque cubre un hueco práctico: un ASR turco de alta calidad, con licencia MIT, que funciona en hardware modesto (8 GB de VRAM en FP16) y que mantiene un rendimiento estable incluso en audio degradado por canal telefónico de 8 kHz, codecs Opus de baja tasa o ruido de fondo moderado. El repositorio ocupa 4,9 GB e incluye los pesos en ambos formatos junto con los resultados en bruto de los benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 (aprox. 809 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventana de audio de 30 s por segmento (estandar Whisper) |
| Tipos de cuantizacion | FP32 (safetensors), FP16 (CTranslate2), INT8 (soportado en CPU via faster-whisper) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32, 3,1 GB) y CTranslate2 (FP16, 1,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 32 capas de encoder y 4 de decoder, disenado originalmente para ASR multilingue y traduccion de voz. El ajuste fino se ha orientado exclusivamente al turco, con entrada de audio mono a 16 kHz (las tasas de muestreo inferiores se reescalan automaticamente). La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible.

Como innovacion practica, el autor publica los pesos en dos formatos: el checkpoint nativo de Transformers en FP32 y una conversion a CTranslate2 en FP16 pensada para faster-whisper, que es la via recomendada por el propio autor. Tambien documenta recetas de inferencia concretas (fijar el idioma con `language="tr"`, desactivar `condition_on_previous_text` en grabaciones largas para evitar bucles de repeticion, y usar `vad_filter=True` en audio con silencios superiores a 30 s). No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Transcripcion de voz a texto en turco con puntuacion y mayusculas incluidas en la salida.
- Reconocimiento robusto en canal telefonico: el autor reporta una degradacion de solo +0,35 WER al pasar audio limpio de FLEURS a 8 kHz μ-law (8,30 a 8,65 WER).
- Tolerancia a codecs de baja tasa: con Opus a 32 kbps el WER en FLEURS baja a 7,32, y a 16 kbps se mantiene en 8,42.
- Funcionamiento en audio con ruido moderado: a 20 dB el WER sube a 9,28; a 10 dB, a 11,64.
- Procesamiento por lotes y ventanas de 30 s con `chunk_length_s` y `batch_size` en el pipeline de Transformers.
- Compatibilidad con faster-whisper y CTranslate2, incluyendo ejecucion en CPU con cuantizacion INT8.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion; es un modelo ASR puro.

## Casos de uso

- Subtitulado y transcripcion de contenido audiovisual en turco: el modelo genera texto con puntuacion y mayusculas directamente, lo que reduce el postprocesado necesario para subtitulos.
- Atencion al cliente telefonica: su robustez en canal de 8 kHz μ-law (WER 8,65 en FLEURS telefonico) lo hace adecuado para transcribir llamadas de centros de contacto y alimentar analitica de conversaciones.
- Actas y notas de reuniones: con ventanas de 30 s y `vad_filter=True` puede procesar grabaciones largas con silencios, aunque requiere gestionar el riesgo de bucles de repeticion con `condition_on_previous_text=False`.
- Transcripcion de podcasts y entrevistas: el rendimiento en FLEURS limpio (WER 8,30) y en Common Voice 17 (WER 11,41 en el subconjunto de 2000 muestras) lo situa como opcion solida para audio de estudio.
- Procesamiento de archivos comprimidos en pipelines de mensajeria: con Opus a 16-32 kbps mantiene WER entre 7,32 y 8,42 en FLEURS, util para transcribir notas de voz de aplicaciones de mensajeria.
- Despliegue en dispositivos con GPU de consumo: al ocupar 1,6 GB en FP16 (CTranslate2), cabe en tarjetas de 8 GB y permite transcripcion local sin depender de servicios en la nube.
- Investigacion en ASR turco: el repositorio incluye los resultados en bruto en `benchmark/` y recetas de evaluacion por pano, lo que facilita la reproducibilidad y la comparacion con otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER / CER en %, menor es mejor). El autor indica que las mediciones siguen la receta de cada pano publico y no son un registro oficial en dichos panos.

| Pano | Test | Muestras | WER / CER | Posicion |
|---|---|---|---|---|
| ysdede | turkishvoice | 9.999 | 8,45 / 2,34 | 1/17 |
| ysdede | MediaSpeech | 2.513 | 14,66 / 4,47 | 6/17 |
| ysdede | Common Voice 17 (fixed) | 9.650 | 12,18 / 3,76 | 6/12 |
| RsGoksel | MediaSpeech-TR | 2.513 | 14,88 / 4,58 | 5/19 |
| RsGoksel | Common Voice 17 TR (2000) | 2.000 | 11,41 / 3,44 | 4/19 |
| RsGoksel | FLEURS limpio | 743 | 8,30 / 4,04 | 7/19 |
| RsGoksel | FLEURS + codec (media Opus 8/12/16/32) | 743 x 4 | 9,16 / 4,33 | 7/19 |
| RsGoksel | FLEURS + ruido (media 20/10/0 dB) | 743 x 3 | 14,52 / 7,95 | 8/19 |
| RsGoksel | FLEURS + ruido + codec (12 condiciones) | 743 x 12 | 19,35 / 10,74 | 8/19 |
| turkmedstt | CV + ISSAI + MediaSpeech | 1.016 | 9,55 / 2,59 | 1/21 |
| Emre-Akgul | FLEURS test (NeMo TN) | 743 | 8,02 / 3,93 | 16/28 |
| YTU COSMOS | telefono real | 20 | 23,20 / 7,36 | 8/17 |
| YTU COSMOS | sintetico | 20 | 6,93 / 0,77 | 16/17 |

Pruebas de degradacion en FLEURS (WER / CER):

| Condicion | WER / CER |
|---|---|
| Limpio | 8,30 / 4,04 |
| Opus 8 / 12 / 16 / 32 kbps | 11,72 / 5,69 · 9,17 / 4,55 · 8,42 / 3,77 · 7,32 / 3,31 |
| Ruido 20 / 10 / 0 dB | 9,28 / 4,58 · 11,64 / 6,15 · 22,65 / 13,12 |
| Ruido 20 dB + Opus 8 / 12 / 16 / 32 | 13,67 / 6,46 · 11,45 / 6,12 · 10,89 / 5,62 · 9,04 / 4,45 |
| Ruido 10 dB + Opus 8 / 12 / 16 / 32 | 20,45 / 10,61 · 14,89 / 7,88 · 13,40 / 7,38 · 12,03 / 6,41 |
| Ruido 0 dB + Opus 8 / 12 / 16 / 32 | 45,08 / 27,61 · 29,42 / 17,01 · 27,08 / 15,24 · 24,78 / 14,10 |

Comparativa limpio frente a canal telefonico 8 kHz μ-law:

| Test | Limpio WER / CER | Telefono WER / CER |
|---|---|---|
| FLEURS | 8,30 / 4,04 | 8,65 / 3,57 |
| Common Voice 17 (2000) | 11,41 / 3,44 | 12,75 / 4,49 |
| MediaSpeech | 14,88 / 4,58 | 14,79 / 4,56 |

## Requisitos de hardware

- VRAM estimada: unos 1,6 GB en FP16 con CTranslate2; unos 3,1 GB en FP32 con safetensors (mas memoria de activaciones durante la inferencia).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; el autor indica que funciona en GPU de consumo de 8 GB en FP16.
- Cabe en GPU de consumo: si, incluidas tarjetas de 8 GB como la RTX 3060, 3070 o 4060.
- Opciones de despliegue: faster-whisper con CTranslate2 (recomendado por el autor), pipeline de Transformers, y ejecucion en CPU con `device="cpu"` y `compute_type="int8"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Ukuş (este modelo) | 809 M | 30 s por ventana | Turco | MIT | Ajuste fino de whisper-large-v3-turbo; WER 8,45 en turkishvoice |
| openai/whisper-large-v3-turbo | 809 M | 30 s por ventana | Multilingue | MIT | Modelo base sin ajuste especifico al turco |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | Multilingue | MIT | Mayor tamano, mas coste de inferencia |

No se dispone de resultados de benchmarks de los modelos alternativos en los mismos panos dentro de la informacion proporcionada, por lo que no es posible una comparacion numerica directa.

## Limitaciones y advertencias

- Hereda los problemas conocidos de la familia Whisper: texto inventado en clips silenciosos o muy cortos y bucles de repeticion en grabaciones largas.
- Nombres propios extranjeros y terminos poco frecuentes pueden transcribirse de forma incorrecta.
- En entornos muy ruidosos (0 dB y por debajo) el error aumenta de forma notable: el WER en FLEURS con ruido a 0 dB llega a 22,65, y combinado con Opus a 8 kbps asciende a 45,08.
- La salida incluye puntuacion y mayusculas; las evaluaciones se han realizado sobre texto normalizado, por lo que los numeros de WER no reflejan directamente el texto tal cual se genera.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index); las mediciones siguen recetas propias de cada pano y los conjuntos ocultos pueden arrojar resultados distintos.
- El modelo solo cubre turco; no es adecuado para otros idiomas sin un ajuste adicional.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-large-v3-turbo` (tambien MIT) antes de desplegarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BatuhanECB/ukus
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset turkishvoicedataset: https://huggingface.co/datasets/erenfazlioglu/turkishvoicedataset
- Dataset MediaSpeech: https://huggingface.co/datasets/ymoslem/MediaSpeech
- Dataset Common Voice 17 TR (fixed): https://huggingface.co/datasets/ysdede/commonvoice_17_tr_fixed
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
