# alphaedge-ai/whisper-small-est-32768

## Resumen

`whisper-small-est-32768` es una versión recortada (trimmed) de `openai/whisper-small`, adaptada específicamente para el idioma estonio (et) mediante reducción del vocabulario. Lo publica el usuario `alphaedge-ai` y se apoya en la técnica de trimming descrita por Loïck Bourdois en el blog de Hugging Face, usando el dataset `lbourdois/fineweb-2-trimming` para minar los tokens relevantes del estonio.

El modelo reduce el vocabulario de 51.865 a 32.768 tokens (un 36,82% menos) y el número de parámetros de 241.734.912 a 227.068.416 (un 6,07% menos), lo que se traduce en una huella de memoria menor y un repo de 0,5 GB. Mantiene la arquitectura y el pipeline de Whisper small (reconocimiento automático del habla, ASR) y se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con `transformers`.

Su relevancia radica en que permite desplegar ASR en estonio con menos memoria y menor tamaño de vocabulario, a costa de perder capacidad multilingüe: al eliminar tokens poco frecuentes en estonio, el rendimiento en otros idiomas puede degradarse notablemente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parámetros totales | 227.068.416 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización posterior con herramientas estándar) |
| Idiomas soportados | estonio (et); otros idiomas pueden degradarse por el recorte de vocabulario |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder entrenado para transcripción y traducción de voz, con entrada de audio muestreada a 16 kHz y ventanas de 30 segundos. No se ha reentrenado desde cero; la modificación consiste en una reducción del vocabulario (trimming) que elimina los tokens menos relevantes para el estonio.

El proceso de selección de tokens se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Según la model card, el vocabulario pasa de 51.865 a 32.768 tokens y el modelo resultante debería comportarse de forma similar al original en estonio, con menor huella de memoria. No se detallan en la información disponible datos sobre fine-tuning adicional, RLHF/DPO ni innovaciones de decodificación específicas.

## Capacidades

- Reconocimiento automático del habla (ASR) en estonio, con decodificación de transcripciones a partir de audio a 16 kHz.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers` y con `AutoProcessor` / `AutoModelForSpeechSeq2Seq`.
- Soporte de tareas de transcripción y traducción propias de Whisper (la model card ejemplifica `task: transcribe` con `language: estonian`).
- Capacidad multilingüe reducida: al recortar el vocabulario para estonio, el rendimiento en otros idiomas puede ser peor que el del modelo base.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento (etiquetas think) en la información disponible.

## Casos de uso

- Transcripción de reuniones y llamadas en estonio: el modelo convierte audio de 16 kHz en texto con un pipeline de `transformers`, aprovechando la ventana de 30 s de Whisper para segmentos de conversación.
- Subtitulado automático de vídeo en estonio: se usa como motor ASR en un pipeline de post-procesado que genera ficheros de subtítulos a partir de pistas de audio.
- Atención al cliente con voz en estonio: integrado en un sistema de telefonía o VoIP para transcribir llamadas y alimentar un buscador o un CRM.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones para indexar y permitir búsqueda por texto en estonio.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en contenidos en estonio.
- Evaluación comparativa de trimming: uso como referencia en experimentos sobre reducción de vocabulario y su impacto en ASR de bajo recurso.
- Despliegue en entornos con memoria limitada: al tener un 6,07% menos de parámetros y un vocabulario un 36,82% menor, es adecuado para servidores modestos o edge con requisitos de memoria ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo "debería comportarse de forma similar al original" en estonio, sin cifras de WER, MMLU ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por tamaño (227 M de parámetros) es un modelo pequeño que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; por tamaño, cabría en RTX 3060/4060/4090 y en GPUs de datacenter como A100 o H100, aunque no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se aportan cifras exactas.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints compatibles según los tags del Hub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-est-32768` | 227.068.416 | 32.768 | estonio | apache-2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingüe | apache-2.0 | Hugging Face |
| `openai/whisper-base` | no disponible en la información | no disponible | multilingüe | apache-2.0 | Hugging Face |

El modelo recortado reduce parámetros y vocabulario respecto a `whisper-small`, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparado (WER) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: como todo modelo ASR de Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o poco claro; no hay evaluación publicada para este modelo concreto.
- Limitaciones de idioma: el recorte de vocabulario está optimizado para estonio; el rendimiento en otros idiomas puede degradarse significativamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base `openai/whisper-small`.
- Caveats para producción: no hay benchmarks publicados que validen el rendimiento real en estonio; el modelo tiene pocas descargas (31) y 0 likes, lo que sugiere poca validación comunitaria. La fecha de creación (2026-05-29) y actualización (2026-12-14) indican un modelo reciente y poco contrastado.
- La ventana de audio de Whisper (30 s) limita la transcripción de audios largos sin segmentación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-est-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Imagen de estadísticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-small-32768.png
