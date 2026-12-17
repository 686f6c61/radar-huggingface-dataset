# acuens/Whisper-large-v3-turbo-GGUF

## Resumen

Whisper large-v3-turbo (GGUF for acuens/infer) es una conversión a formato GGUF del modelo de reconocimiento automático del habla `openai/whisper-large-v3-turbo`, publicada por el usuario `acuens` para su uso con el motor de inferencia `acuens/infer`. El modelo resuelve la tarea de transcripción de voz a texto (speech-to-text) y detección automática de idioma, y su relevancia radica en que permite ejecutar un modelo Whisper de gran tamaño en entornos sin dependencias externas, con un motor escrito en C99 puro que corre en CPU (AVX2/NEON) y en GPU mediante Vulkan 1.1 compute.

La conversión conserva los pesos del modelo original sin modificación más allá del empaquetado GGUF y la alineación de metadatos, e incluye metadatos calibrados de ventana Mel estricta de 30 segundos. El archivo principal ocupa 1560,82 MiB en precisión F16. La ficha se centra en esta distribución GGUF concreta, no en el modelo upstream de OpenAI, aunque se referencia este último como base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR), no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | no disponible (el archivo F16 ocupa 1560,82 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos (metadatos Mel estrictos de 30 s) |
| Tipos de cuantizacion | F16 (unico archivo publicado) |
| Idiomas soportados | no disponible en la model card; se menciona evaluacion FLEURS en 14 idiomas y deteccion automatica de idioma (LID) |
| Licencia | MIT (heredada del modelo upstream) |
| Formato de pesos | GGUF (`whisper-large-v3-turbo-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo subyacente es `openai/whisper-large-v3-turbo`, un modelo Whisper de la familia large-v3 en su variante turbo, que reduce el numero de capas del decoder respecto a large-v3 para acelerar la inferencia manteniendo la calidad de transcripcion. Esta distribución es una conversion verificada a GGUF en precision F16, realizada directamente desde los pesos de OpenAI sin modificaciones más allá del empaquetado y la alineacion de metadatos. Se incluyen metadatos calibrados de ventana Mel estricta de 30 segundos para transcripcion offline sin dependencias.

La model card no proporciona datos sobre el entrenamiento del modelo upstream (numero de tokens, composicion del dataset, uso de RLHF/DPO). La innovacion destacable de esta distribucion es su integracion con el motor `acuens/infer`: un motor en C99 puro de hasta 240 KB, sin dependencias de terceros, con soporte de CPU AVX2/NEON y Vulkan 1.1 compute, y cero asignaciones de heap en el hot path.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en ventanas de audio de 30 segundos.
- Deteccion automatica de idioma (LID): se reporta una precision de 28/28 en FLEURS sobre 14 idiomas.
- Transcripcion multilingue con seleccion de idioma automatica (`--lang auto`).
- Integracion con VAD (deteccion de actividad de voz) mediante el archivo `firered-vad-f32.gguf` para audio de mayor duracion.
- Salida en formato JSON mediante la CLI (`--json`).
- Ejecucion offline sin dependencias en CPU y GPU (Vulkan 1.1).
- No se mencionan capacidades de traduccion, vision, audio generativo ni tool calling.

## Casos de uso

- Transcripcion offline en dispositivos sin acceso a red: el modelo se ejecuta con el motor `acuens/infer` en C99 puro y cero dependencias, lo que permite transcribir audio localmente en entornos aislados o con requisitos de privacidad estrictos.
- Subtitulado y actas de reuniones: con soporte de VAD y ventanas de 30 segundos, puede procesar grabaciones largas segmentando el audio y transcribiendo cada bloque, con salida JSON para postprocesado.
- Atencion al cliente y analitica de llamadas: la deteccion automatica de idioma y la transcripcion multilingue permiten procesar conversaciones telefonicas de distintos idiomas sin configuracion manual.
- Pipelines de accesibilidad: generacion de transcripciones para contenido audiovisual en servidores con CPU moderada, aprovechando el rendimiento reportado en CPU (RTFx 4,2x en un i5-12600KF de 6 nucleos con AVX2).
- Procesamiento en GPU de bajo coste: con Vulkan 1.1 compute se obtiene RTFx 50,5x en una RTX 3090 Ti para clips de 30 segundos, adecuado para servicios de transcripcion de alta concurrencia.
- Extraccion de texto para indexacion y busqueda: la salida JSON y la transcripcion multilingue facilitan alimentar motores de busqueda o bases vectoriales con el contenido de grabaciones y podcasts.
- Investigacion en ASR: al ser una conversion fiel del modelo upstream con checksums SHA-256 publicados, sirve como referencia reproducible para comparar motores de inferencia.

## Benchmarks y rendimiento

| Metrica | Resultado | Entorno |
|---|---|---|
| Precision LID FLEURS (14 idiomas) | 28/28 | no especificado |
| Bucles de repeticion | 0 en 35 clips de audio variados y hostiles | no especificado |
| Clip de 30 s (encode + decode) | 431 ms + 163 ms, RTFx 50,5x | Vulkan 1.1, RTX 3090 Ti |
| Audio multilingue + VAD de 316 s | RTFx 43,4x | Vulkan 1.1, RTX 3090 Ti |
| Clip de 30 s en CPU | 7,08 s, RTFx 4,2x, hot_allocs = 0 | i5-12600KF, 6 nucleos AVX2 |

No se han publicado resultados de benchmarks comparativos tipo MMLU o WER en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo F16 ocupa 1560,82 MiB, por lo que se requiere al menos ~1,6 GB de memoria para los pesos, mas el overhead del motor y de las activaciones (no cuantificado en la model card).
- GPU recomendadas: se reporta rendimiento verificado en RTX 3090 Ti mediante Vulkan 1.1 compute. No se especifican otras GPU.
- Cabe en GPU consumer: si, el tamano de 1,56 GiB en F16 es compatible con GPU consumer con al menos 2 GB de VRAM, aunque solo se ha verificado en una RTX 3090 Ti.
- Opciones de despliegue: motor `acuens/infer` (C99 puro, CPU AVX2/NEON y Vulkan 1.1 compute). No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: RTFx 50,5x en GPU (RTX 3090 Ti) para clips de 30 s; RTFx 4,2x en CPU (i5-12600KF) con cero asignaciones de heap en el hot path.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v3-turbo GGUF (acuens) | no disponible (1560,82 MiB F16) | ventana de 30 s | RTFx 50,5x GPU, 4,2x CPU; LID 28/28 FLEURS | MIT | Hugging Face, motor acuens/infer |
| openai/whisper-large-v3-turbo | no disponible en la informacion | ventana de 30 s | no disponible en la informacion | MIT | Hugging Face, transformers |
| openai/whisper-large-v3 | no disponible en la informacion | ventana de 30 s | no disponible en la informacion | MIT | Hugging Face, transformers |

La comparativa se limita al modelo upstream y a la variante large-v3 de la misma familia; no se dispone de datos de benchmarks ni de parametros de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo upstream; al tratarse de un modelo ASR, es esperable el sesgo hacia acentos, idiomas y condiciones acusticas sobrerrepresentados en el entrenamiento original, pero no se cuantifica.
- Riesgo de alucinacion en transcripcion: la model card reporta 0 bucles de repeticion en 35 clips de prueba, pero no se ofrecen tasas de error (WER) ni garantias en audio ruidoso o con habla superpuesta.
- Limitacion de contexto: la ventana de audio es de 30 segundos; audios mas largos requieren segmentacion y, segun la model card, el uso de VAD para obtener el rendimiento reportado en audio de 316 segundos.
- Idiomas: no se lista explicitamente el conjunto completo de idiomas soportados; solo se menciona la evaluacion en 14 idiomas de FLEURS.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar la atribucion al modelo upstream de OpenAI.
- Dependencia del motor: esta distribucion esta pensada para `acuens/infer`; no se confirma compatibilidad con otros runtimes GGUF, lo que puede limitar su portabilidad.
- Unico archivo publicado en F16: no hay versiones cuantizadas (Q4, Q8, etc.) que reduzcan el consumo de memoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/acuens/Whisper-large-v3-turbo-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio del motor: https://github.com/acuens/infer
- Sitio web: https://acuens.dev/
