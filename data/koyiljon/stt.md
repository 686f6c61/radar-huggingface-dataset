# Koyiljon/stt

## Resumen
`Koyiljon/stt` es un modelo de reconocimiento automático del habla (ASR) publicado en Hugging Face por el usuario Koyiljon. Se trata de un ajuste fino (fine-tuning) del modelo base `ai-sage/GigaAM-Multilingual` de la empresa ai-sage, especializado en transcripción de voz en uzbeco, ruso e inglés. El modelo emplea una arquitectura GigaAM con cabecera CTC (Connectionist Temporal Classification) y ha sido adaptado mediante LoRA (Low-Rank Adaptation) sobre el modelo base.

El modelo es relevante porque aborda el reconocimiento de voz para el uzbeco, un idioma con recursos limitados en comparación con el inglés o el ruso, y lo hace partiendo de un modelo multilingüe ya consolidado. El repositorio tiene un tamaño de 87,9 GB, lo que sugiere la inclusión de múltiples artefactos (pesos en safetensors, exportaciones ONNX y posiblemente checkpoints intermedios del entrenamiento LoRA). El acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | GigaAM (modelo de reconocimiento automático del habla) con cabecera CTC y adaptación LoRA |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | uz (uzbeco), ru (ruso), en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura GigaAM de ai-sage, un modelo de reconocimiento automático del habla. La cabecera de salida emplea CTC (Connectionist Temporal Classification), una función de pérdida que permite alinear secuencias de audio con transcripciones sin necesidad de alineamientos previos a nivel de fonema o carácter. El ajuste fino se ha realizado mediante LoRA, una técnica de adaptación de bajo rango que congela los pesos originales del modelo base e introduce matrices de bajo rango entrenables, reduciendo drásticamente el número de parámetros a actualizar y el coste computacional del entrenamiento.

El entrenamiento se ha realizado sobre el conjunto de datos `Koyiljon/uz_speech`, lo que indica una orientación específica hacia el uzbeco. No se dispone de información sobre el número total de tokens de audio, la composición exacta del dataset, la duración de las grabaciones ni si se aplicaron técnicas de alineamiento como RLHF o DPO (poco habituales en tareas ASR). Tampoco se detalla si el fine-tuning cubrió los tres idiomas declarados o si el ruso y el inglés provienen únicamente de las capacidades heredadas del modelo base.

## Capacidades
- Reconocimiento automático del habla (transcripción de audio a texto) en uzbeco, ruso e inglés.
- Alineamiento temporal mediante CTC, adecuado para transcripción de secuencias de audio variable.
- Adaptación LoRA que permite cargar los deltas de bajo rango sobre el modelo base sin duplicar todos los pesos.
- Exportación a ONNX para despliegue en entornos de inferencia optimizados (ONNX Runtime, etc.).
- Capacidades multilingües limitadas a los tres idiomas declarados (uz, ru, en).
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo ASR).
- No se ha documentado soporte de visión, audio como salida ni modo de razonamiento (thinking mode).

## Casos de uso
- Transcripción de llamadas de atención al cliente en uzbeco: el modelo convierte grabaciones de audio en texto para su posterior análisis, búsqueda o archivado, aprovechando su especialización en uzbeco.
- Subtitulado automático de vídeos y contenido audiovisual en uzbeco, ruso o inglés, generando ficheros de subtítulos a partir de la pista de audio.
- Dictado por voz en aplicaciones de productividad: integración del modelo en herramientas de escritorio o móviles para convertir voz en texto en tiempo real o diferido.
- Generación de actas y notas de reuniones: transcripción de reuniones multilingües (uz/ru/en) para producir resúmenes posteriores con un LLM.
- Sistemas de búsqueda sobre archivos de audio: indexación de grabaciones mediante transcripción previa para permitir búsquedas por palabras clave.
- Accesibilidad para personas con discapacidad auditiva: conversión de audio en texto para entornos educativos o institucionales en uzbeco.
- Análisis de contenido radiofónico o podcast: transcripción masiva de emisiones para análisis de temas, sentimiento o cumplimiento normativo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (87,9 GB) incluye múltiples artefactos (safetensors, ONNX y posiblemente checkpoints LoRA), por lo que el peso real de inferencia es inferior a esa cifra, pero no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un modelo ASR basado en GigaAM, es probable que quepa en GPUs de consumo, pero no hay datos confirmados.
- Opciones de despliegue: exportación ONNX disponible, lo que permite usar ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koyiljon/stt | no disponible | no disponible | uz, ru, en | no disponible | Gated en Hugging Face |
| ai-sage/GigaAM-Multilingual (base) | no disponible | no disponible | multilingüe (incluye ru, en) | no disponible | Público en Hugging Face |
| Whisper (OpenAI) | 39M–1.55B según variante | 30 s de audio por ventana | 99 idiomas (incluye uz, ru, en) | MIT (según variante) | Público |
| Vosk / Kaldi | variable | variable | múltiples, con modelos específicos por idioma | Apache 2.0 / otras | Público |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar los términos antes de usarlo en producción.
- Sesgos conocidos: no documentados, pero al estar ajustado sobre un dataset específico de uzbeco, puede presentar sesgos hacia el dominio y acento de ese dataset.
- Riesgo de alucinación: en modelos ASR, el riesgo se manifiesta como transcripciones incorrectas o inventadas en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitaciones de idioma: solo se declaran uz, ru y en; el rendimiento en otros idiomas no está garantizado.
- Limitaciones de contexto: no disponible; no se especifica la duración máxima de audio que el modelo puede procesar de una vez.
- Caveats para producción: al ser un fine-tuning LoRA, es necesario cargar correctamente el modelo base junto con los adaptadores; la exportación ONNX debe validarse para asegurar que incluye los pesos adaptados.

## Enlaces
- Hugging Face: https://huggingface.co/Koyiljon/stt
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual
- Dataset: https://huggingface.co/datasets/Koyiljon/uz_speech
