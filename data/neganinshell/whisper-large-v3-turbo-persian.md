# NeganInShell/whisper-large-v3-turbo-persian

## Resumen

`NeganInShell/whisper-large-v3-turbo-persian` es un modelo de reconocimiento automático del habla (ASR) en persa (farsi) publicado por el usuario NeganInShell en Hugging Face. Se trata de un fine-tune mediante LoRA sobre el modelo persa `givia/whisper-large-v3-turbo-persian`, que a su vez deriva de `openai/whisper-large-v3-turbo`. El objetivo es mejorar la transcripción de habla persa cotidiana y, de forma específica, de vocabulario médico y farmacéutico.

El ajuste se realizó con 10.863 muestras de audio en persa (10.391 de habla real procedente de datos propios, FLEURS y Common Voice, más 472 muestras sintéticas TTS para cubrir terminología farmacéutica) y 60 muestras de validación. El modelo base permaneció congelado durante el entrenamiento. Se distribuyen dos formatos: pesos de Transformers en `safetensors` en la raíz del repositorio y una versión cuantizada a `int8` en CTranslate2 para su uso con `faster-whisper`.

Su relevancia radica en que cubre un nicho poco atendido (ASR persa con énfasis en dominio sanitario) y ofrece una ruta de despliegue ligera mediante CTranslate2 int8, aunque las mejoras medidas frente al modelo base son modestas (WER de 18,50 % a 17,65 % en el conjunto de validación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) en variante large-v3-turbo |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado; no se infiere el tamano de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | `int8` en CTranslate2; pesos originales en fp16/safetensors |
| Idiomas soportados | persa (`fa`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `safetensors` (Transformers) y CTranslate2 `int8` (carpeta `ct2_int8`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Whisper de OpenAI, un transformer encoder-decoder diseñado para transcripción y traducción de voz, en su variante `large-v3-turbo`. El fine-tuning se aplicó mediante LoRA con rango 32 y alpha 64 sobre las capas `q_proj`, `k_proj`, `v_proj` y `out_proj`, y los adaptadores se fusionaron posteriormente en los pesos base. El modelo base se mantuvo congelado durante todo el entrenamiento.

El entrenamiento consistió en 600 pasos con `batch_size=4`, acumulación de gradiente de 2, tasa de aprendizaje `6e-5`, precisión fp16 y una única GPU. El conjunto de datos incluyó 10.391 muestras de habla real (datos propios, FLEURS y Common Voice) y 472 muestras sintéticas TTS destinadas a cubrir vocabulario médico y farmacéutico, con 60 muestras de validación. Según la model card, la inclusión de datos TTS no tuvo un efecto concluyente en el reconocimiento de nombres de fármacos.

## Capacidades

- Transcripción automática de voz en persa (`fa`) a partir de audio mono a 16 kHz.
- Reconocimiento de habla persa cotidiana, con ajuste específico para vocabulario médico y farmacéutico.
- Integración con la librería `transformers` mediante `WhisperForConditionalGeneration` y `WhisperProcessor`.
- Despliegue optimizado con `faster-whisper` mediante la versión CTranslate2 `int8`.
- Soporte de la tarea de transcripción (`task="transcribe"`) con selección explícita de idioma (`language="fa"`).
- No se documentan capacidades de traducción, diarización de hablantes, tool calling ni agentes.

## Casos de uso

- Transcripción de consultas médicas en persa: el modelo está ajustado con vocabulario médico y farmacéutico, por lo que puede emplearse para convertir grabaciones de consulta en texto como apoyo documental (siempre con revisión profesional).
- Atención al cliente en persa: integración en un pipeline de ASR para transcribir llamadas o mensajes de voz y alimentar sistemas de análisis o búsqueda.
- Generación de subtítulos para contenido audiovisual en persa: transcripción de audio a texto con marcas de tiempo mediante `faster-whisper`.
- Procesamiento por lotes de corpus de voz: transcripción de conjuntos como Common Voice o FLEURS para investigación lingüística o construcción de datasets de texto.
- Dictado clínico o farmacéutico asistido: captura de notas dictadas con terminología de medicamentos, usando la versión `ct2_int8` para despliegue en equipos con recursos limitados.
- Sistemas de accesibilidad: conversión de voz a texto en aplicaciones para personas con discapacidad auditiva en entornos persa-hablantes.
- Análisis de llamadas en centros de contacto: transcripción masiva con `faster-whisper` en GPU de gama media para extracción de métricas y palabras clave.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validación de 60 muestras:

| Metrica | Antes del fine-tuning | Despues del fine-tuning |
|---|---|---|
| WER | 18,50 % | 17,65 % |
| CER | 4,71 % | 4,22 % |
| eval_loss | 0,829 | 0,165 |

Resultados en conjuntos de prueba independientes (según documentación interna del proyecto):

| Conjunto de prueba | WER | CER |
|---|---|---|
| FLEURS persa (200 muestras) | 8,76 % | 2,92 % |
| Prueba propia (24 muestras) | 7,69 % | 2,14 % |
| Common Voice persa (200 muestras) | 11,08 % | 2,19 % |

No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 4,1 GB, lo que da una referencia del tamaño de los pesos en `safetensors`; la versión `ct2_int8` reduce el consumo de memoria.
- GPU recomendadas: no se especifican en la información proporcionada. El entrenamiento se realizó en una única GPU con fp16.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; la variante `int8` de CTranslate2 está pensada para despliegues con menos memoria.
- Opciones de despliegue: `transformers` (PyTorch, fp16) y `faster-whisper` con CTranslate2 (`int8`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NeganInShell/whisper-large-v3-turbo-persian` | no disponible | no disponible | WER 8,76 % en FLEURS persa; 11,08 % en Common Voice persa | CC-BY-4.0 | Hugging Face |
| `givia/whisper-large-v3-turbo-persian` (modelo base) | no disponible | no disponible | WER 18,50 % antes del fine-tuning en validación (referencia) | no disponible | Hugging Face |
| `openai/whisper-large-v3-turbo` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está ajustado para habla persa cotidiana y vocabulario médico/farmacéutico; puede presentar mayor tasa de error con acentos poco habituales o audio fuera de dominio.
- La incorporación de datos sintéticos TTS no produjo una mejora concluyente en el reconocimiento de nombres de fármacos.
- La calidad de la versión `ct2_int8` puede ser ligeramente inferior a la de los pesos `safetensors`.
- Solo soporta persa (`fa`); no se documenta multilingüismo.
- Riesgo de alucinación en segmentos de audio con ruido o silencios, inherente a los modelos Whisper.
- La licencia CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor y respetar los términos de la licencia.
- El modelo es una herramienta de apoyo y no sustituye a un profesional, especialmente en contextos médicos.
- Las métricas de los conjuntos de prueba independientes proceden de documentación interna del proyecto, no de una evaluación externa verificada.
- No se han publicado datos sobre sesgos específicos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeganInShell/whisper-large-v3-turbo-persian
- Modelo base persa: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Perfil del autor: https://huggingface.co/NeganInShell
