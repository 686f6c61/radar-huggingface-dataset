# dots-studio/dots.scribe-mini

## Resumen
dots.scribe-mini es un modelo de reconocimiento automático del habla (ASR) con diarización de hablantes y marcas temporales, desarrollado por dots-studio. Está afinado a partir de Qwen/Qwen3-ASR-1.7B y transcribe reuniones en mandarín e inglés devolviendo, por cada turno de palabra, una etiqueta de hablante local a la grabación, tiempos de inicio y fin en segundos y el texto pronunciado. No identifica personas: las etiquetas solo distinguen voces dentro de una misma grabación.

Con unos 2,35 B de parámetros totales (incluido el codificador de audio) y pesos BF16 de 4,70 GB, el modelo se sitúa en el segmento ligero frente al resto de la familia dots.scribe, que incluye variantes de 30 B en BF16 y FP8. Se obtuvieron destilando conocimiento desde dots.scribe 30B y aplicando después el mismo enfoque de aprendizaje por refuerzo usado en el modelo grande.

Su relevancia actual reside en que combina ASR multi-hablante, diarización y marcas temporales en una sola pasada de extremo a extremo, con licencia Apache 2.0 y despliegue factible en CPU, GPU de consumo y vLLM. El repositorio declara una ventana práctica de hasta 20 minutos por llamada con speech.cpp y hasta 40 minutos con vLLM offline, aunque la evaluación a esa longitud todavía es incompleta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio basado en Qwen3-ASR-1.7B; el codificador de audio está incluido en el total de parámetros) |
| Parametros totales | 2.349.217.408 (aproximadamente 2,35 B, codificador de audio incluido) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; en la práctica se documentan ventanas de audio de hasta 20 minutos (speech.cpp) y hasta 40 minutos (vLLM offline) |
| Tipos de cuantizacion | BF16 (pesos oficiales, 4,70 GB); FP32 en inferencia local en CPU; conversión a GGUF documentada por el autor |
| Idiomas soportados | chino (mandarín) e inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF tras conversión |

## Arquitectura y entrenamiento
dots.scribe-mini parte de Qwen/Qwen3-ASR-1.7B y se afina mediante destilación de conocimiento desde dots.scribe 30B, seguida de una fase de aprendizaje por refuerzo idéntica en enfoque a la empleada en el modelo de 30 B. El resultado es un modelo de extremo a extremo que, a partir de audio, emite directamente turnos estructurados con etiqueta de hablante, marcas temporales en segundos y texto transcrito, en lugar de encadenar un ASR y un sistema de diarización independientes.

El pipeline de inferencia recomendado por el autor incorpora dos mecanismos de control: XGrammar para forzar la estructura JSON de salida y AntiRep para limitar repeticiones. Además, la integración con vLLM inserta automáticamente los marcadores temporales TM2S. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF o DPO.

## Capacidades
- Transcripción automática de voz en mandarín e inglés con salida estructurada por turnos.
- Diarización de hablantes integrada: etiquetas de hablante locales a cada grabación (no identifican personas).
- Marcas temporales de inicio y fin en segundos para cada turno.
- Manejo de solapamiento de voz (los benchmarks evalúan eventos de solapamiento de al menos 600 ms con al menos 50 % de cobertura).
- Reconocimiento de habla multi-hablante en reuniones cortas y largas.
- Salida JSON garantizada mediante XGrammar en vLLM y control de repeticiones con AntiRep.
- Despliegue en CPU (FP32) y en GPU con soporte BF16 (CUDA), además de vLLM offline y speech.cpp.

## Casos de uso
- Actas de reuniones internas en empresas bilingües mandarín-inglés: el modelo produce un JSON con hablante, inicio, fin y texto por turno, listo para generar resúmenes y actas sin pasar por un diarizador externo.
- Subtitulado con marcas de hablante: los tiempos en segundos por turno permiten generar subtítulos con identificación de quién habla, útil en grabaciones de AMI, AliMeeting o AISHELL-4.
- Análisis de llamadas de atención al cliente: procesando segmentos de hasta 20 minutos con vLLM offline se obtienen transcripciones etiquetadas que alimentan métricas de tiempo de palabra, solapamiento y calidad de conversación.
- Investigación en ASR multi-hablante: el modelo sirve como línea base reproducible (checkpoint BF16 en Hugging Face y ModelScope) sobre NOTSOFAR-1 y los seis splits bilingües, con métricas de tcp@5s, DER@0.25s y SOR@0.6s publicadas.
- Despliegue en portátiles o equipos sin GPU: la inferencia en CPU con FP32 (alrededor de 9,4 GB de pesos más memoria de carga y decodificación) permite transcribir grabaciones en local sin subir el audio a la nube.
- Pipeline de transcripción en servidor con vLLM: para grabaciones de 20 a 40 minutos, el comando offline amplía automáticamente la caché de audio y el presupuesto de salida hasta 44.000 tokens, integrándose en procesos por lotes.
- Segmentación previa a modelos de lenguaje: al entregar turnos con hablante y tiempos, se pueden construir bases de datos de conversaciones etiquetadas para búsqueda y análisis posteriores sin postprocesado de diarización.

## Benchmarks y rendimiento
Resultados declarados por el autor (Mini con vLLM BF16 + XGrammar + AntiRep). Seis splits bilingües de AMI, AliMeeting y AISHELL-4 (2.359 clips) y NOTSOFAR-1 (160 sesiones ciegas de canal único):

| Evaluacion | Modelo | tcp@5s ↓ | DER@0.25s ↓ | SOR@0.6s ↑ |
|---|---|---:|---:|---:|
| Seis splits bilingües | dots.scribe 30B | 14,62 % | 6,28 % | 84,57 % |
| Seis splits bilingües | dots.scribe-mini | 15,23 % | 6,26 % | 81,42 % |
| NOTSOFAR-1 | dots.scribe 30B | 23,25 % | 5,43 % | 91,90 % |
| NOTSOFAR-1 | dots.scribe-mini | 25,56 % | 6,26 % | 93,02 % |

Notas de evaluación: tcp@5s puntúa palabras en inglés y caracteres en mandarín con una restricción temporal de 5 segundos; SOR cuenta eventos de solapamiento de al menos 600 ms con al menos 50 % de cobertura; DER usa normalización `final600` en los seis splits y la referencia oficial sin modificar en NOTSOFAR-1, con un collar de ±250 ms. Los resultados con Transformers local pueden diferir de los obtenidos con vLLM.

## Requisitos de hardware
- Inferencia en GPU con BF16: pesos de 4,70 GB, más memoria de activaciones y decodificación; se recomienda una GPU NVIDIA con soporte BF16. El autor no publica una cifra de VRAM total ni un listado de GPU concretas.
- Inferencia en CPU: FP32, alrededor de 9,4 GB solo para los pesos, más memoria de carga y decodificación.
- Despliegue: vLLM 0.35.0 en entorno propio (Python 3.12) para inferencia offline; Transformers local en CPU o CUDA; speech.cpp para conversión a GGUF y ejecución en Metal o CPU.
- Latencia y throughput: no disponible.
- Ventana práctica: hasta 20 minutos por llamada con speech.cpp; hasta 40 minutos con vLLM offline (presupuesto de salida de 44.000 tokens); 22.000 tokens de salida reservados para grabaciones de hasta 20 minutos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / ventana de audio | Diarizacion | Marcas temporales | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dots.scribe-mini | 2,35 B | hasta 20 min (speech.cpp) / 40 min (vLLM offline) | Si (etiquetas locales) | Si (inicio y fin en segundos) | Apache 2.0 | Hugging Face y ModelScope |
| dots.scribe 30B | 30 B (BF16) | no disponible en la informacion proporcionada | Si | Si | no disponible | Hugging Face (BF16 y FP8) |
| Qwen3-ASR-1.7B | 1,7 B | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

dots.scribe-mini se sitúa por encima de su base Qwen3-ASR-1.7B en la tarea específica de transcripción de reuniones con hablante y tiempos, y muy cerca del modelo de 30 B en DER@0.25s (6,26 % frente a 6,28 % en los seis splits bilingües) y en SOR@0.6s de NOTSOFAR-1 (93,02 % frente a 91,90 %), con una brecha mayor en tcp@5s.

## Limitaciones y advertencias
- Solo cubre mandarín e inglés; no se declara soporte para otras lenguas.
- Las etiquetas de hablante son locales a cada grabación y no identifican a las personas; no deben usarse para biometría de identidad.
- Riesgo de repetición, parada temprana o truncado en diálogos densos o con silencios largos; el autor recomienda segmentos de 20 minutos y reintentar cuando ocurra.
- La evaluación con vLLM a 40 minutos está incompleta, por lo que el rendimiento a esa longitud no está validado.
- Los resultados con Transformers local pueden diferir de las cifras publicadas con vLLM BF16 + XGrammar + AntiRep.
- El repo ocupa 9,4 GB y los pesos BF16 4,70 GB; la ejecución en CPU en FP32 exige alrededor de 9,4 GB solo para los pesos.
- No se detallan datos de entrenamiento, sesgos, ni si hubo RLHF/DPO, lo que dificulta auditar la composición del corpus.
- Riesgo de alucinación y errores de transcripción propio de los sistemas ASR, especialmente en solapamiento y ruido; no se publican tasas de error por segmento.
- La combinación de hablantes con nombres reales no está prevista; cualquier vinculación a personas requiere un sistema externo y revisión legal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dots-studio/dots.scribe-mini
- Checkpoint en ModelScope: https://modelscope.ai/models/dots-studio/dots.scribe-mini
- dots.scribe 30B (BF16): https://huggingface.co/dots-studio/dots.scribe
- dots.scribe-fp8 30B (FP8): https://huggingface.co/dots-studio/dots.scribe-fp8
- Colección dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe-6b23c70afeaa16e8424cd0a4
- Modelo base Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de inferencia: https://github.com/studio-dots-ai/dots.scribe
- Documentación de inferencia Mini: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/MINI.md
- Resultados completos: https://github.com/studio-dots-ai/dots.scribe/blob/main/docs/MINI.md#results
- Repositorio en el commit documentado: https://github.com/studio-dots-ai/dots.scribe/commit/eece12870cecc3bc68911c2dde66edd39a48ae8c
- Informe técnico: https://arxiv.org/pdf/2612.37240
