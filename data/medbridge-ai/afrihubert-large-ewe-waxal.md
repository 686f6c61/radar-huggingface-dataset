# medbridge-ai/afrihubert-large-ewe-waxal

## Resumen

AfriHuBERT-large-ewe-waxal es un modelo de reconocimiento automático del habla (ASR) desarrollado por medbridge-ai, consistente en un ajuste fino del modelo AfriHuBERT-large sobre el corpus Nuƒo WAXAL en idioma ewe (código ISO `ee`), una lengua nigerocongolesa hablada principalmente en Ghana y Togo. El modelo parte de una arquitectura HuBERT con 315,5 millones de parámetros y está especializado en transcripción de audio a texto para esta lengua de bajos recursos, un ámbito tradicionalmente desatendido por los sistemas ASR comerciales.

La relevancia del modelo radica en su enfoque en una lengua africana con escasa representación en los datasets multilingües habituales, empleando un protocolo de evaluación que separa hablantes vistos de hablantes estrictamente disjuntos. El autor reporta un WER del 38,58 % en bruto, 33,86 % sin puntuación y 38,18 % en hablantes no vistos, sobre un conjunto de test fijo de 1.443 enunciados.

Se distribuye en formato safetensors con un tamaño de repositorio de 1,3 GB, sin datos públicos de descargas ni interacciones en el momento de la consulta, y sin licencia especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HuBERT (AfriHuBERT-large), transformer encoder para representaciones de habla auto-supervisadas |
| Parametros totales | 315.534.045 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ewe (`ee`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | automatic-speech-recognition |
| Dataset de ajuste | medbridge-ai/Nufo (WAXAL Ewe) |
| Metricas declaradas | WER, CER |

## Arquitectura y entrenamiento

El modelo se basa en HuBERT (Hidden-unit BERT), una arquitectura de transformer encoder entrenada de forma auto-supervisada sobre audio de habla mediante predicción de unidades ocultas derivadas de agrupamiento (clustering) de características acústicas. AfriHuBERT-large es la variante de 315M parámetros adaptada a lenguas africanas, y en este caso se ha ajustado de forma supervisada para la tarea de transcripción ASR en ewe usando el corpus Nuƒo WAXAL.

El ajuste fino se realizó sobre el conjunto de datos `medbridge-ai/Nufo`, orientado a ewe (WAXAL). La evaluación se llevó a cabo sobre un conjunto de test fijo de 1.443 enunciados (`test_full`), particionado en hablantes vistos (`test_seen`, 37 hablantes) y hablantes estrictamente disjuntos (`test_unseen`, 18 hablantes), lo que permite medir la generalización a voces no vistas durante el entrenamiento. No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables habitualmente en ASR). Tampoco se detalla si se empleó decodificación con modelo de lenguaje externo.

## Capacidades

- Reconocimiento automático del habla (ASR) para ewe: transcripción de audio a texto en esta lengua.
- Evaluación con y sin puntuación: el autor reporta métricas separadas para transcripción en bruto y sin puntuación.
- Generalización a hablantes no vistos: evaluación específica en hablantes disjuntos del conjunto de entrenamiento.
- Métricas de calidad declaradas: WER y CER como métricas de referencia.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio además de ASR).
- Cobertura monolingüe: únicamente ewe (`ee`); no se declaran capacidades multilingües.

## Casos de uso

- Transcripción de reuniones y entrevistas en ewe: el modelo convierte audio en texto para documentación de reuniones comunitarias, entrevistas etnográficas o sesiones de trabajo en Ghana y Togo, aprovechando su ajuste específico a esta lengua.
- Subtitulado y accesibilidad: generación de subtítulos automáticos para contenido audiovisual en ewe, facilitando la accesibilidad de vídeos educativos o divulgativos dirigidos a hablantes de esta lengua.
- Archivado y digitalización de patrimonio oral: transcripción de grabaciones de tradición oral, radio comunitaria o testimonios históricos en ewe para su preservación y búsqueda textual.
- Investigación lingüística y sociolingüística: producción de transcripciones a escala para análisis de corpus, estudio de variación dialectal o documentación de lenguas en peligro, con la advertencia de que el WER del ~38 % requiere revisión humana.
- Atención al ciudadano y servicios públicos: transcripción de llamadas o consultas en ewe en entornos de salud o administración local, siempre con supervisión humana dada la tasa de error.
- Evaluación comparativa de ASR para lenguas africanas: uso como línea base reproducible gracias a su protocolo de test fijo con partición de hablantes vistos y no vistos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER bruto (test_full, 1.443 enunciados) | 38,58 % |
| WER sin puntuación | 33,86 % |
| WER hablantes no vistos (test_unseen, 18 hablantes) | 38,18 % |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a un modelo ASR) ni CER numérico, aunque la model card declara CER como métrica sin valor asociado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 315,5M parámetros, en FP32 se requieren aproximadamente 1,3 GB de pesos; en FP16 unos 0,65 GB; en cuantización de 8 bits unos 0,35 GB. El pico real depende del tamaño de lote y de la longitud de audio procesada.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en FP16 con lotes pequeños; A100, H100 o RTX 4090 ofrecen margen amplio para procesamiento por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, e incluso en CPU para volúmenes reducidos.
- Opciones de despliegue: al ser un modelo HuBERT para ASR, es compatible con la pipeline `automatic-speech-recognition` de Transformers; también puede servirse con TGI o mediante ONNX Runtime. No se ha verificado compatibilidad con llama.cpp u Ollama (orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medbridge-ai/afrihubert-large-ewe-waxal | 315,5M | no disponible | ewe | no disponible | Hugging Face |
| AfriHuBERT-large (base, sin ajuste ASR) | ~315M | no disponible | multilingüe africano | no disponible | Hugging Face |
| Whisper large-v3 | ~1.550M | 30 s de audio | multilingüe (incluye ewe con cobertura limitada) | MIT | OpenAI / Hugging Face |
| MMS (Massively Multilingual Speech) | variable | no disponible | >1.000 lenguas | CC-BY-NC | Meta / Hugging Face |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos en ewe dentro de la información proporcionada; la comparativa se limita a parámetros, cobertura y licencia.

## Limitaciones y advertencias

- Tasa de error elevada: un WER del ~38 % implica que más de un tercio de las palabras se transcriben incorrectamente, lo que exige revisión humana en cualquier uso productivo.
- Sesgos de dominio y de hablantes: el rendimiento puede degradarse con acentos, ruido ambiental o registros no representados en el corpus Nuƒo WAXAL.
- Cobertura monolingüe: solo ewe; no es adecuado para otras lenguas sin un ajuste específico.
- Licencia no especificada: la ausencia de licencia explícita impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier despliegue en producción.
- Riesgo de alucinación en ASR: los modelos de transcripción pueden generar texto plausible no presente en el audio, especialmente en segmentos ruidosos o silenciosos.
- Sin datos de CER ni de rendimiento por subgrupos demográficos, lo que limita la evaluación de equidad.
- Modelo con nula tracción pública (0 descargas, 0 likes) y creado recientemente: no hay validación independiente de los resultados reportados.
- No se documentan limitaciones de longitud de audio ni requisitos de muestreo; debe asumirse el preprocesado estándar de HuBERT (16 kHz).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medbridge-ai/afrihubert-large-ewe-waxal
- Dataset Nuƒo: https://huggingface.co/datasets/medbridge-ai/Nufo
- Perfil del autor: https://huggingface.co/medbridge-ai
