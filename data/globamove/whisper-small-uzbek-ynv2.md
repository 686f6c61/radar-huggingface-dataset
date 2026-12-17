# GlobaMove/whisper-small-uzbek-ynv2

## Resumen

Whisper Small · Uzbek v2 es un checkpoint de reconocimiento automático del habla (ASR) para uzbeko, obtenido mediante ajuste fino de openai/whisper-small. Lo publica GlobaMove, que preserva los pesos y ficheros de procesador del checkpoint original de Yorkinjon. El modelo transcribe audio en uzbeko a texto y se distribuye en formato transformers/safetensors con licencia Apache 2.0.

Se trata de un modelo encoder-decoder de tipo transformer con 241,7 millones de parámetros, pensado para un único idioma (uz) y entrenado sobre el split uzbeko de Common Voice 17.0. Su relevancia radica en que el uzbeko es un idioma de bajos recursos con pocas alternativas ASR abiertas; este checkpoint ofrece una base funcional con una tasa de error de palabras (WER) reportada del 34,61 % en el conjunto de test de Common Voice 17.0.

El modelo está orientado a desarrolladores que necesiten transcripción de voz en uzbeko dentro de pipelines de transformers, con despliegue sencillo mediante la pipeline `automatic-speech-recognition`. No incluye capacidades multimodales ni de otro tipo: su alcance es exclusivamente ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | uz (uzbeko) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de openai/whisper-small, un transformer encoder-decoder diseñado para ASR. El entrenamiento se realizó sobre el split uzbeko del dataset mozilla-foundation/common_voice_17_0, con los siguientes hiperparámetros: learning rate 1e-5, train_batch_size 4, eval_batch_size 2, gradient_accumulation_steps 4 (batch total 16), optimizador AdamW (betas 0.9/0.999, epsilon 1e-8), scheduler lineal con 500 pasos de warmup, 6000 pasos de entrenamiento, seed 42 y precisión mixta nativa (AMP).

La evolución del entrenamiento muestra una reducción del WER de validación desde 48,77 % en el paso 1000 hasta 34,61 % en el paso 6000, con una pérdida de validación que baja de 0,5630 a 0,3621. El framework utilizado fue Transformers 4.49.0, PyTorch 2.6.0+cu118, Datasets 3.3.2 y Tokenizers 0.21.0. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, RLHF/DPO, etc.).

## Capacidades

- Transcripción de voz a texto en uzbeko (ASR).
- Generación de transcripciones a partir de audio mediante la pipeline de transformers.
- Compatibilidad con la librería transformers y con endpoints compatibles del Hub.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la propia tarea ASR.
- Capacidad multilingüe limitada al uzbeko (etiqueta de idioma `uz`).

## Casos de uso

- Transcripción de reuniones y entrevistas en uzbeko: el modelo convierte grabaciones de audio en texto para actas o búsqueda posterior, usando la pipeline de transformers con ficheros WAV.
- Subtitulado de contenido audiovisual en uzbeko: generación de subtítulos a partir de pistas de audio para vídeos o podcasts en ese idioma.
- Atención al cliente con voz en uzbeko: integración en flujos de IVR o call centers para transcribir llamadas y derivarlas a agentes o sistemas de análisis.
- Archivado y búsqueda de audio histórico: digitalización de grabaciones en uzbeko para indexarlas como texto y permitir búsquedas por palabras clave.
- Accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en contenidos en uzbeko.
- Análisis de datos de voz para investigación lingüística: obtención de transcripciones para estudios de corpus en uzbeko, teniendo en cuenta el WER reportado del 34,61 %.
- Prototipado rápido de aplicaciones ASR en uzbeko: al cargarse con `pipeline("automatic-speech-recognition")`, sirve como base para demos y validaciones tempranas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| WER | 34,6135 % | Common Voice 17.0, split de test en uzbeko |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card advierte que las comparaciones de WER solo son válidas cuando coinciden los datos de test y el procedimiento de puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 241,7 millones de parámetros en safetensors (tamaño del repo 1,0 GB), la inferencia en fp32 requiere aproximadamente 1 GB de pesos más overhead, y en fp16 alrededor de 0,5 GB.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4090 o superiores, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints compatibles del Hub; no se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobaMove/whisper-small-uzbek-ynv2 | 241,7 M | no disponible | WER 34,61 % (CV 17.0 uz) | apache-2.0 | Hugging Face |
| openai/whisper-small | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Yorkinjon/whisper-small-uzbek-ynv2 | no disponible en la informacion | no disponible | WER 34,61 % (según card fuente) | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con otras alternativas ASR en uzbeko (por ejemplo, modelos de otros tamaños o familias); se indica "no disponible".

## Limitaciones y advertencias

- Riesgo de errores en nombres, fechas y números: la model card recomienda revisar estos elementos contra la grabación antes de confiar en una transcripción.
- WER elevado (34,61 %) en el conjunto de test de Common Voice 17.0, lo que implica una tasa significativa de errores en condiciones reales.
- Limitado al idioma uzbeko; no está entrenado ni evaluado para otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del dataset Common Voice 17.0 y del checkpoint base.
- Caveat para producción: el modelo es un ajuste fino sobre un dataset concreto (Common Voice) y su rendimiento fuera de ese dominio (audio ruidoso, acentos, jerga) no está documentado.
- No se documentan capacidades de puntuación, diarización ni marcas de tiempo.

## Enlaces

- Hugging Face: https://huggingface.co/GlobaMove/whisper-small-uzbek-ynv2
- Checkpoint original (Yorkinjon): https://huggingface.co/Yorkinjon/whisper-small-uzbek-ynv2/tree/d2718a8e7f6c0d7d24454fb9a62bdaa4f71c8fee
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Perfil del autor: https://huggingface.co/GlobaMove
