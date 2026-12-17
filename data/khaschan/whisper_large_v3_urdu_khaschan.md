# khaschan/whisper_large_v3_urdu_khaschan

## Resumen

`khaschan/whisper_large_v3_urdu_khaschan` es un adaptador LoRA (PEFT) sobre `openai/whisper-large-v3` especializado en la transcripción de partes meteorológicos hablados en urdu, con el estilo de los boletines de la Pakistan Meteorological Department (PMD). Lo desarrolla Ali Abbas (cuenta de Hugging Face `khaschan`) y resuelve un problema muy concreto: el reconocimiento de voz en urdu de dominio meteorológico, donde el modelo base comete errores frecuentes en nombres de ciudades, cifras y temperaturas.

El adaptador se entrenó sobre el dataset `khaschan/pmd_news_voice_text`, compuesto por 351 clips (234 de entrenamiento y 117 de test) extraídos de grabaciones de boletines de PMD weatherTV, segmentados a 25 segundos máximo, convertidos a WAV mono de 16 kHz y con transcripciones corregidas manualmente. La mejora reportada es notable en ese dominio: el WER baja del 25,8 % del Whisper Large-v3 sin ajustar al 15,7 %, y el CER del 12,0 % al 9,3 %.

Es relevante porque demuestra un patrón de bajo coste (LoRA r=32 entrenado en una única NVIDIA T4 de Google Colab) para adaptar un modelo ASR grande a una lengua de bajos recursos y a un dominio técnico específico, con un repositorio de solo 0,1 GB que se carga sobre los pesos originales de Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large-v3 (transformer encoder-decoder) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (el adaptador LoRA es de rango 32; el modelo base Whisper Large-v3 tiene 1.550 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por chunk (procesamiento en chunks para audio más largo) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite fp16/bf16 e int8 según el runtime) |
| Idiomas soportados | Urdu (`ur`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar sobre `openai/whisper-large-v3` |

## Arquitectura y entrenamiento

El modelo base es Whisper Large-v3, un transformer encoder-decoder para reconocimiento automático de voz con 1.550 millones de parámetros, entrenado por OpenAI sobre 5 millones de horas de audio etiquetado. Sobre él se aplica un adaptador LoRA con rango 32, alpha 64 y dropout 0,05, dirigido únicamente a las proyecciones `q_proj` y `v_proj` de la atención. El entrenamiento usó learning rate 5e-4, batch efectivo de 16 (2 por paso con 8 pasos de acumulación), precisión fp16 con gradient checkpointing y una sola GPU NVIDIA T4 en Google Colab.

Los datos proceden de grabaciones de boletines de la PMD (Daily National Weather Forecast, Farmer's Weather Forecast y Weather Update for Tourists) publicadas en el canal de YouTube PMD weatherTV, playlist "PMD Shorts", fechadas en noviembre de 2026. Los audios largos se segmentaron por silencios en clips de hasta 25 segundos, se convirtieron a WAV mono de 16 kHz y las transcripciones se generaron primero con `openai/whisper-large-v3` y después se corrigieron a mano. No se aplicó normalización automática de texto, por lo que la ortografía de un mismo nombre puede variar ligeramente entre clips. El adaptador se entrenó solo para la tarea `transcribe`, no para `translate`.

## Capacidades

- Transcripción de voz a texto en urdu, restringida a discurso de tipo boletín meteorológico (ciudades, términos meteorológicos, temperaturas).
- Procesamiento de audio de más de 30 segundos mediante fragmentación en chunks (`chunk_length_s=30` en el pipeline de Transformers).
- Integración con la librería `peft` y `transformers` mediante `PeftModel.from_pretrained(...).merge_and_unload()`.
- No soporta traducción a inglés de forma fiable (entrenado solo para `transcribe`).
- No dispone de tool calling, function calling, modo agente ni capacidades multimodales más allá del audio de entrada.
- Capacidad multilingüe limitada al urdu; el resto de idiomas del base no se han evaluado tras el ajuste.

## Casos de uso

- Transcripción de boletines meteorológicos de la PMD: el adaptador convierte grabaciones de pronósticos diarios, agrícolas o turísticos en texto con un WER del 15,7 % en el conjunto de test, frente al 25,8 % del base, lo que lo hace adecuado para digitalizar archivos de audio de este tipo de emisiones.
- Generación de subtítulos para vídeos de pronóstico del tiempo: el pipeline de Transformers con `chunk_length_s=30` permite procesar vídeos completos y emitir subtítulos en urdu, siempre con revisión humana de cifras y nombres de ciudades.
- Alimentación de sistemas de alerta meteorológica con verificación humana: el texto transcrito puede servir como entrada a un sistema de extracción de temperaturas y avisos, pero el propio autor advierte que no debe usarse en decisiones críticas sin revisión.
- Archivado y búsqueda de emisiones históricas: al convertir horas de grabaciones en texto indexable, se habilita la búsqueda por ciudad o fecha en archivos de la PMD.
- Punto de partida para otros dominios en urdu: el adaptador sirve como ejemplo reproducible de ajuste LoRA de bajo coste (una T4, 234 clips) que puede reentrenarse con datos de otros dominios (noticias, agricultura, tráfico).
- Evaluación comparativa de ASR en lenguas de bajos recursos: el par base/adaptador con métricas WER y CER publicadas permite medir el efecto de un ajuste LoRA pequeño sobre un modelo grande en urdu.

## Benchmarks y rendimiento

Evaluación sobre 117 clips no usados en entrenamiento (último tercio en orden de grabación), ignorando puntuación al contar errores:

| Modelo | WER % | CER % |
|---|---|---|
| `openai/whisper-large-v3` (sin ajuste) | 25,8 | 12,0 |
| Este adaptador LoRA | 15,7 | 9,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB en fp16 para el modelo base Whisper Large-v3 (1.550 M de parámetros) más el adaptador LoRA, que es despreciable en tamaño (repo de 0,1 GB).
- GPU recomendadas: NVIDIA T4 (la usada en entrenamiento), RTX 3090/4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM en fp16; en cuantización int8 el requisito baja a unos 2 GB.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers con `peft`; también es posible convertir el modelo fusionado a otros runtimes de Whisper (por ejemplo, implementaciones C++ o servidores de inferencia compatibles con Whisper), aunque el autor solo documenta el flujo con Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER urdu (dominio PMD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Whisper Large-v3 + LoRA) | 1.550 M (base) + LoRA r=32 | 30 s por chunk | 15,7 % | Apache 2.0 | Hugging Face (repo 0,1 GB) |
| `openai/whisper-large-v3` sin ajustar | 1.550 M | 30 s por chunk | 25,8 % | Apache 2.0 | Hugging Face |
| `openai/whisper-large-v2` | 1.550 M | 30 s por chunk | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos frente a otros modelos ASR especializados en urdu en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con un dataset muy pequeño (234 clips de entrenamiento), por lo que la precisión fuera del estilo de los boletines puede no mejorar e incluso empeorar respecto al modelo base.
- Los nombres de ciudades, números y temperaturas pueden seguir siendo incorrectos; el autor recomienda verificarlos siempre antes de usar el texto en contextos importantes.
- Riesgo de alucinación típico de Whisper: puede generar texto no pronunciado, especialmente ante silencios, música o audio muy ruidoso.
- Sesgo hacia los hablantes, acentos y formulaciones presentes en los datos de entrenamiento.
- No apto para conversación general en urdu, grabaciones callejeras ruidosas ni otros dominios; el modelo base puede funcionar mejor en esos casos.
- No entrenado para la tarea `translate`; la traducción a inglés puede dar resultados pobres.
- Uso en sistemas de seguridad o alertas (avisos, emergencias) solo con revisión humana del texto.
- Los resultados de test provienen de la misma fuente y estilo que el entrenamiento, por lo que el rendimiento en otros hablantes, canales o grabaciones más ruidosas puede ser peor.
- La licencia Apache 2.0 del adaptador hereda las condiciones del modelo base; el autor remite a la nota de datos y licencia de la model card para el uso del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khaschan/whisper_large_v3_urdu_khaschan
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/khaschan/pmd_news_voice_text
- Metadatos del dataset: https://huggingface.co/datasets/khaschan/pmd_news_voice_text/blob/main/urdu_data/metadata.parquet
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Perfil del autor: https://huggingface.co/khaschan
