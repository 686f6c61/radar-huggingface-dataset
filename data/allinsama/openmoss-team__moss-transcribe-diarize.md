# Allinsama/OpenMOSS-Team__MOSS-Transcribe-Diarize

## Resumen
MOSS-Transcribe-Diarize 0.9B es un modelo de comprensión de audio de extremo a extremo desarrollado por OpenMOSS para transcripción de audio largo con múltiples hablantes, diarización, marcas temporales y conciencia de eventos acústicos. Integra en un único modelo las tareas de ASR y diarización que tradicionalmente requieren dos sistemas separados, y genera transcripciones etiquetadas por hablante (`[S01]`, `[S02]`, etc.) en una sola pasada.

El modelo destaca por procesar grabaciones de hasta 90 minutos sin fragmentación, con soporte para más de 50 idiomas y prompting personalizado mediante hotwords para terminología de dominio. Su relevancia actual se apoya en haber ganado el primer puesto del 2nd MLC-SLM Challenge en INTERSPEECH 2026, un certamen que abarcó 14 idiomas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 0.9B (según nombre del modelo; no verificado en el recuento de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (soporta audio de hasta 90 minutos en una pasada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (tag de HF); la model card declara soporte de transcripción y diarización en más de 50 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El repositorio incluye el código remoto de Transformers necesario para cargar el modelo con `trust_remote_code=True`. La model card no detalla la arquitectura interna (tipo de transformer, componentes de codificación de audio, etc.), los datos de entrenamiento ni técnicas de ajuste como RLHF o DPO.

Las innovaciones declaradas son la inferencia en una sola pasada sobre audio de hasta 90 minutos, la generación conjunta de transcripción y etiquetas de hablante, y el soporte de instrucciones personalizadas, hotwords y anotaciones de eventos acústicos.

## Capacidades
- Transcripción de audio largo con marcas temporales.
- Diarización integrada con etiquetas de hablante anónimas (`[S01]`, `[S02]`, etc.) generadas conjuntamente con la transcripción.
- Salida de transcripción compacta y consciente del hablante en una sola pasada.
- Prompting personalizable: instrucciones de transcripción, hotwords para términos de dominio y anotación de eventos acústicos.
- Procesamiento de archivos de audio o vídeo.
- Multilingüe: más de 50 idiomas declarados en la model card.
- No se indica soporte de tool calling ni de agentes.

## Casos de uso
- Actas de reuniones: transcribir grabaciones largas (hasta 90 minutos) con etiquetas de hablante, aplicable a reuniones de empresa con múltiples participantes sin preprocesado.
- Podcasts e entrevistas: obtener transcripciones con marcas temporales y oradores diferenciados para sumarios y búsqueda posterior.
- Subtitulado de vídeo: usar la Web UI de subtítulos mayoritariamente en chino simplificado e inglés o la salida del modelo como base para subtítulos sincronizados.
- Investigación en lingüística: analizar patrones de habla en grabaciones largas gracias a la diarización y el soporte multilingüe.
- Atención al cliente: procesar llamadas completas con separación de agentes y clientes en una única ejecución.
- Indexación de archivos: generar transcripciones con timestamp y hablante para sistemas de búsqueda sobre auditorios o medios.

## Benchmarks y rendimiento
La model card publica resultados de evaluación con tres métricas: Character Error Rate (CER), concatenated minimum-permutation Character Error Rate (cpCER) y Delta-cp (cuanto menor, mejor). Comparativa parcial publicada:

| Modelo | AISHELL-4 CER | Alimeeting CER | Podcast CER | Movies CER |
|---|---|---|---|---|
| Doubao | 18.18 | 25.25 | 7.93 | 9.94 |
| ElevenLabs | 19.58 | 25.70 | 8.50 | 11.49 |
| GPT-4o | - | - | - | 14.37 |
| Gemini 2.5 Pro | 42.70 | 27.43 | 7.38 | 15.46 |
| Gemini 3 Pro | 22.75 | 26.75 | - | 8.62 |
| VIBEVOICE ASR | 21.40 | 27.40 | 27.94 | - |

La tabla de la model card fue truncada en la información proporcionada, por lo que no se dispone de los valores correspondientes a MOSS-Transcribe-Diarize ni de las métricas cpCER y Delta-cp de los modelos listados.

## Requisitos de hardware
- VRAM estimada: no disponible. La model card no publica requisitos de VRAM; el repositorio ocupa 1.8 GB.
- GPU recomendadas: no disponibles.
- Cabeza en GPU de consumo: no disponible.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, vLLM y SGLang (la model card incluye secciones para servirlos) y una Web UI de subtítulos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Transcribe-Diarize 0.9B | 0.9B (según nombre) | hasta 90 minutos | más de 50 declarados | apache-2.0 | HF y GitHub |
| Doubao | no disponible | no disponible | no disponible | propietaria | servicio |
| ElevenLabs | no disponible | no disponible | no disponible | propietaria | servicio |
| VIBEVOICE ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos comparativos de benchmarks para estos modelos aparecen parcialmente en la tabla anterior. El modelo destaca además por su resultado en el 2nd MLC-SLM Challenge (primer puesto, 14 idiomas).

## Limitaciones y advertencias
- No se han publicado datos sobre sesgos conocidos.
- Riesgo de alucinación no cuantificado; la evaluación se centra en CER y cpCER.
- La model card declara más de 50 idiomas, pero el tag de HF solo lista en y zh; conviene verificar el rendimiento en otros idiomas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución habituales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- La tabla de benchmarks está incompleta en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/Allinsama/OpenMOSS-Team__MOSS-Transcribe-Diarize
- Modelo original: https://huggingface.co/OpenMOSS-Team/MOSS-Transcribe-Diarize
- GitHub: https://github.com/OpenMOSS/MOSS-Transcribe-Diarize
- arXiv: https://arxiv.org/abs/2601.01554
- Demo (MOSS Playground): https://platform.moss.cn/app/playground/
- 2nd MLC-SLM Challenge: https://www.nexdata.ai/competition/mlc-slm
