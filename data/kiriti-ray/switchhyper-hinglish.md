# Kiriti-Ray/switchhyper-hinglish

## Resumen

SwitchHyper Hinglish es un adaptador experimental para transcripción de voz con code-switching entre hindi (devanagari) e inglés (latino), desarrollado por Kiriti-Ray. No es un modelo completo, sino un conjunto de pesos entrenables (proyector, LoRA, enrutamiento y acondicionamiento de acento) que se acoplan a dos modelos base congelados: el encoder acústico de openai/whisper-small y el modelo de lenguaje Qwen/Qwen2.5-1.5B-Instruct. El cargador reconstruye ambos modelos base y aplica el adaptador encima.

El modelo aborda un problema concreto: la transcripción de habla mixta hindi-inglés, frecuente en contextos técnicos de la India, donde los sistemas ASR convencionales fallan en los puntos de cambio de script. La evaluación reportada por el autor sobre 60 clips del conjunto MUCS-Hinglish arroja un 47,62 % de WER y un 36,88 % de CER, con un 68,36 % de recall exacto en palabras adyacentes a cambios de script.

Es relevante como prueba de concepto de acoplamiento encoder ASR + LLM mediante adaptadores de bajo rango, pero sus cifras de error son altas para producción y su dominio de entrenamiento está muy sesgado hacia tutoriales técnicos. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador (proyector + LoRA + enrutamiento + acondicionamiento de acento) sobre encoder Whisper-small y LLM Qwen2.5-1.5B-Instruct congelados |
| Parametros totales | No disponible (el adaptador no declara recuento; los base suman ~1.500 M aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; audio de entrada limitado a 12 segundos por clip |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (devanagari) e inglés (latino), con code-switching |
| Licencia | No disponible |
| Formato de pesos | No disponible (repo de 0,1 GB; el README indica descarga con `hf download`) |

## Arquitectura y entrenamiento

El sistema combina dos modelos congelados: whisper-small como encoder acústico y Qwen2.5-1.5B-Instruct como decodificador de lenguaje. Sobre ellos se entrenan cuatro componentes: un proyector que alinea las representaciones acústicas con el espacio del LLM, adaptadores LoRA, un mecanismo de enrutamiento y pesos de acondicionamiento de acento. El checkpoint liberado corresponde al paso 5.000 de la segunda etapa de entrenamiento.

El entrenamiento se realizó en dos etapas: primero 2.000 clips de la etapa uno y después 3.500 clips de ASR mixto de la etapa dos, cada una durante dos épocas. El corpus procede de MUCS-Hinglish (derivado de MUCS 2021), con predominio de tutoriales técnicos. No se documenta el uso de RLHF ni DPO. La selección del checkpoint se hizo sobre 60 clips del conjunto de test de MUCS-Hinglish, que también actuaron como validación.

## Capacidades

- Transcripción de voz con code-switching hindi-inglés en un único flujo, incluyendo cambios de script dentro de la misma frase.
- Tarea `mixed_asr` como modo principal de inferencia, invocada mediante `scripts/infer.py --task mixed_asr`.
- Acondicionamiento de acento: el adaptador incorpora pesos específicos para variación de acento.
- Procesamiento de clips de audio de hasta 12 segundos.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio generativo ni modo de pensamiento.
- La calidad en traducción y QA hablado está explícitamente sin medir según el autor.

## Casos de uso

- Transcripción de soporte técnico en la India: el modelo puede procesar consultas donde el usuario mezcla términos ingleses técnicos con hindi, aprovechando el enrutamiento y el acondicionamiento de acento para mantener ambos scripts en la salida.
- Subtitulado de tutoriales técnicos: dado que el dominio de entrenamiento son tutoriales, es el escenario donde el adaptador está mejor alineado; útil para generar subtítulos bilingües de contenido formativo.
- Anotación asistida de corpus de code-switching: el modelo puede preanotar clips cortos de MUCS-Hinglish para revisión humana, con la advertencia de su WER del 47,62 %.
- Investigación en acoplamiento ASR-LLM: sirve como referencia reproducible para estudiar proyectores y LoRA entre un encoder Whisper y un LLM pequeño en tareas de ASR mixto.
- Prototipado de asistentes de voz bilingües: con clips de hasta 12 segundos, puede integrarse en demos de dictado que alternen hindi e inglés, siempre con revisión posterior.
- Evaluación comparativa de adaptadores: su configuración congelada permite medir el efecto de LoRA y enrutamiento frente a fine-tuning completo en el mismo corpus.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER | 47,62 % |
| CER | 36,88 % |
| Recall exacto de palabras adyacentes a cambios de script | 68,36 % |
| Recall de términos en inglés | 61,45 % |
| Conjunto de evaluación | 60 clips de test de MUCS-Hinglish (usados también como validación) |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los modelos base suman aproximadamente 1.500 M de parámetros, por lo que en fp16 se situarían en torno a 3 GB, más el adaptador.
- GPU recomendadas: no documentadas por el autor.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño de los base, aunque no está verificado en la información disponible.
- Opciones de despliegue: el autor solo documenta el script `scripts/infer.py` del repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SwitchHyper Hinglish | Adaptador sobre ~1.500 M (base) | Clips de 12 s | ASR code-switching hi-en | No disponible | Hugging Face + GitHub |
| Whisper-small (openai) | ~244 M | 30 s de audio | ASR multilingüe general | MIT (según modelo upstream) | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1.500 M | No disponible en esta ficha | LLM instruct general | No disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- WER del 47,62 % y CER del 36,88 %: insuficiente para transcripción automática sin revisión humana en producción.
- La evaluación se realizó sobre los mismos 60 clips usados como validación, lo que puede inflar las métricas reportadas.
- Dominio de entrenamiento sesgado hacia tutoriales técnicos; el rendimiento fuera de ese dominio es incierto.
- El autor advierte de omisiones y sustituciones en números, terminaciones de palabras y términos en inglés.
- La calidad en traducción y QA hablado está sin medir.
- Límite de 12 segundos por clip, lo que restringe conversaciones largas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución.
- Es un adaptador experimental con 0 descargas y 0 likes; no hay evidencia de uso en producción.
- Requiere reconstruir los modelos base congelados, lo que añade complejidad de despliegue frente a un checkpoint único.

## Enlaces

- Hugging Face: https://huggingface.co/Kiriti-Ray/switchhyper-hinglish
- Repositorio de implementación y resultados: https://github.com/Kiriti96-Ray/hinglish-speech-llm
- Dataset MUCS-Hinglish: https://huggingface.co/datasets/dianavdavidson/MUCS-Hinglish
- MUCS 2021 (OpenSLR): https://www.openslr.org/104/
- Modelo base Whisper-small: https://huggingface.co/openai/whisper-small
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
