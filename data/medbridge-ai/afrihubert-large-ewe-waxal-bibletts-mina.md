# medbridge-ai/afrihubert-large-ewe-waxal-bibletts-mina

## Resumen

afrihubert-large-ewe-waxal-bibletts-mina es un modelo de reconocimiento automático del habla (ASR) desarrollado por medbridge-ai, consistente en un AfriHuBERT-large de 315 millones de parámetros afinado para el idioma ewe (código ISO `ee`), hablado principalmente en Ghana, Togo y Benín. El modelo parte de la familia HuBERT, una arquitectura de representaciones auto-supervisadas del habla, y se ha especializado en transcripción mediante ajuste fino supervisado sobre datos de habla en ewe.

El problema que aborda es la escasez de sistemas ASR de calidad para lenguas africanas de bajos recursos, donde los modelos multilingües comerciales rinden de forma deficiente. El autor reporta un WER del 40,95 % en crudo y del 36,73 % sin puntuación sobre un conjunto de evaluación fijo de 1.443 enunciados del corpus WAXAL, particionado en hablantes vistos y no vistos.

El modelo combina tres fuentes de datos: WAXAL, BibleTTS y Common Voice en la variante mina del ewe. Es relevante por su enfoque en evaluación estrictamente disjunta por hablante, un protocolo más riguroso que el habitual en ASR de bajos recursos, aunque su adopción es aún nula (0 descargas) y la licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HuBERT (AfriHuBERT-large), transformer encoder auto-supervisado |
| Parámetros totales | 315.542.245 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | ewe (`ee`), variante mina |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 1,3 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo se basa en HuBERT-large, un encoder transformer que aprende representaciones del habla de forma auto-supervisada mediante predicción de unidades acústicas discretas obtenidas por clustering de características MFCC. Sobre esta base, el autor ha realizado un ajuste fino supervisado con cabeza CTC para la tarea de transcripción, dando lugar a un modelo de 315 millones de parámetros orientado a ASR en ewe.

Los datos de entrenamiento combinan tres corpus: WAXAL, BibleTTS y Common Voice en la variante mina del ewe. La model card no especifica el número total de horas de audio, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización. Tampoco se documenta el uso de RLHF ni de decodificación especulativa; se trata de un ajuste fino supervisado convencional con evaluación por WER y CER.

## Capacidades

- Reconocimiento automático del habla en ewe (variante mina), con salida de transcripción textual.
- Evaluación reportada con y sin puntuación (WER en crudo y WER sin puntuación).
- Robustez parcial ante hablantes no vistos: el protocolo separa hablantes vistos (37) y estrictamente disjuntos (18).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del ewe.
- No se documentan modos especiales (thinking, visión, audio adicional) más allá del propio ASR.

## Casos de uso

- Transcripción de audio en ewe para archivos y documentación: el modelo convierte grabaciones de habla mina en texto, útil para digitalizar material oral de comunidades ghanesas, togolesas y beninesas.
- Subtitulado automático de contenido audiovisual en ewe: permite generar subtítulos para vídeos divulgativos o educativos donde no existe transcripción previa.
- Investigación lingüística de bajos recursos: sirve como base para estudiar fonética y léxico del ewe a partir de corpus transcritos automáticamente.
- Preservación del patrimonio oral: transcripción de grabaciones de tradición oral, cuentos y sermones (BibleTTS sugiere este dominio) para su conservación digital.
- Evaluación comparativa de ASR para lenguas africanas: su protocolo de partición por hablante lo hace útil como referencia en estudios de generalización.
- Prototipos de asistentes de voz en ewe: punto de partida para pipelines de dictado o búsqueda por voz en aplicaciones locales, siempre con revisión humana por el WER reportado.
- Anotación asistida de corpus: pretranscripción de audio para acelerar el etiquetado manual en proyectos de datos lingüísticos.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| WAXAL `test_full` (1.443 enunciados) | WER en crudo | 40,95 % |
| WAXAL `test_full` (1.443 enunciados) | WER sin puntuación | 36,73 % |

La model card menciona particiones `test_seen` (37 hablantes) y `test_unseen` (18 hablantes) pero no publica los resultados desglosados por partición. No se dispone de comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,3 GB de pesos más activaciones; en fp16 aproximadamente 0,7 GB.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- GPU de datacenter recomendadas para alto throughput: A100, H100, L4.
- Despliegue posible con Hugging Face Transformers (pipeline ASR), vLLM no aplica directamente a CTC, y TGI para modelos de encoder; llama.cpp y Ollama no soportan esta arquitectura de forma estándar.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| afrihubert-large-ewe-waxal-bibletts-mina | 315 M | no disponible | no disponible | Hugging Face |
| Wav2Vec2-base multilingüe | ~95 M | no disponible | según checkpoint | Hugging Face |
| XLS-R (wav2vec 2.0) | 300 M–2 B | no disponible | según checkpoint | Hugging Face |

No se dispone de resultados de benchmarks comparativos en la información proporcionada; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- WER elevado (36,73 % sin puntuación), lo que limita su uso en producción sin revisión humana.
- Rendimiento no desglosado entre hablantes vistos y no vistos; la generalización a nuevos hablantes no está cuantificada en la model card.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sesgos potenciales derivados de los corpus de entrenamiento (WAXAL, BibleTTS, Common Voice), con posible sobrerrepresentación de registros religiosos y de determinadas variedades.
- Riesgo de alucinación y de transcripciones erróneas en audio con ruido, acentos no representados o vocabulario fuera de dominio.
- Solo soporta ewe (mina); no es multilingüe.
- Adopción nula (0 descargas, 0 likes) y creación reciente; sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medbridge-ai/afrihubert-large-ewe-waxal-bibletts-mina
- Dataset de referencia: https://huggingface.co/datasets/medbridge-ai/Nufo
- Corpus WAXAL: no disponible en la información proporcionada
- BibleTTS: no disponible en la información proporcionada
- Common Voice: no disponible en la información proporcionada
