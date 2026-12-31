# jamalavedra/cohere-transcribe-2.0-ca-andorra-lora

## Resumen

`jamalavedra/cohere-transcribe-2.0-ca-andorra-lora` es un adaptador LoRA de reconocimiento automático del habla (ASR) para catalán, especializado en el registro oral del Parlamento de Andorra (Consell General d'Andorra). Lo publica el usuario independiente `jamalavedra` y se monta sobre el modelo base `LzByte/cohere-transcribe-2.0-ca`, del que hereda la arquitectura y los pesos; el adaptador en sí ocupa unos 0,3 GB en el repositorio.

El objetivo del adaptador es transcribir literalmente (modo "verbatim"), incluyendo repeticiones y dudas, en lugar de producir transcripciones limpias. Sobre 13 debates del Consell General reduce la tasa de error de palabras (WER) del 6,08 % al 5,08 %, es decir, un 16 % menos de errores (intervalo de confianza del 95 %: 10 % a 22 %), principalmente porque omite menos palabras. La relevancia práctica es acotada: mejora el dominio parlamentario andorrano, pero empeora ligeramente en voz leída y en audio de televisión con mezcla de catalán y español.

No es un lanzamiento oficial del Consell General, de LzByte ni de Cohere, y sus transcripciones no tienen valor de acta oficial. El proyecto es de código abierto bajo licencia Apache 2.0 y está pensado para experimentación e integración con la librería PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de secuencia a secuencia de ASR (arquitectura detallada del modelo base no disponible) |
| Parametros totales | No disponible (repo del adaptador de 0,3 GB; los parámetros del modelo base no se detallan) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Segmentos de audio de hasta 30 segundos a 16 kHz, mono (límite de la ventana de audio de entrada) |
| Tipos de cuantizacion | No especificado por el autor; el modelo base se carga en `bfloat16` |
| Idiomas soportados | Catalán (`ca`); el modelo base admite detección automática de idioma |
| Licencia | Apache 2.0 (adaptador) |
| Formato de pesos | `safetensors` (PEFT), librería `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) entrenado con la librería PEFT sobre el modelo base `LzByte/cohere-transcribe-2.0-ca`, fijado a la revisión `787a96d35112eab51da3edf13489e19e0404ecd1`. La inferencia sigue un esquema de secuencia a secuencia: un procesador `AutoProcessor` prepara una "petición de transcripción" con el modo `verbatim` y la detección automática de idioma (`language=None`), y la generación se hace con decodificación voraz (`num_beams=1`, `do_sample=False`, `max_new_tokens=400`). La arquitectura interna del modelo base (tipo de transformer, encoders, capas, etc.) no se detalla en la información disponible.

El entrenamiento se realizó con 2,6 horas de audio de sesiones públicas del Consell General d'Andorra en dos rondas. Como comparación, el autor entrenó también versiones sobre 10 y 40 horas con una sola pasada; ninguna de ellas superó al adaptador final, que es la que menos palabras omite. Con una sola pasada, 10 horas dio aproximadamente un 6 % menos de errores que 2,6 horas, pero 40 horas no mejoró respecto a 10 horas. El autor advierte que los debates de prueba (2023-2026) no se usaron para entrenar, aunque la mayoría de los clip sí se usaron para comparar versiones durante el desarrollo, por lo que la métrica podría ser optimista. En 16 clip más largos evaluados a posteriori, el WER bajó de 10,83 % a 9,79 %, con un intervalo que incluye cero y no es concluyente.

## Capacidades

- Transcripción de voz a texto en catalán en modo literal (verbatim), preservando repeticiones y dudas ("eh", etc.).
- Detección automática de idioma (`language=None`) heredada del modelo base.
- Reconocimiento de voz para音频 de hasta 30 segundos por segmento, a 16 kHz, mono.
- Procesamiento de habla parlamentaria formal, espontánea (YouTube) y leída.
- Inferencia en Apple Silicon (MPS) y CUDA, con `torch`, `transformers`, `peft` y `soundfile`.
- Atención a la coherencia de transcripción en discurso político: nombres de instituciones, cifras y votaciones requieren verificación manual.
- No identifica hablantes (sin diarización).
- No es un modelo generativo de texto libre ni de razonamiento: tarea única de ASR.

## Casos de uso

- Transcripción de actas parlamentarias en Andorra: el adaptador está afinado sobre sesiones del Consell General, reduce el WER de 6,08 % a 5,08 % y disminuye las omisiones, por lo que puede servir de borrador previo a revisión humana de actas. No sustituye a la transcripción oficial.
- Archivado y búsqueda de intervenciones políticas: segmentar un debate de 30 segundos en clip y generar transcripciones indexables para buscar por tema, con aviso de que los nombres y cifras deben confirmarse contra el audio.
- Análisis de discurso y estudio académico del catalán parlamentario: comparar patrones de repeticiones, dudas y estilo oral gracias al modo verbatim, útil para investigadores de lingüística de corpus.
- Subtitulado de contenido audiovisual en catalán: el modelo puede generar subtítulos en directo o diferidos si el audio es de habla clara; en TV mixta catalán-español el WER sube al 20,38 %, por lo que debe compararse con el base antes de usarlo.
- Evaluación de calidad de ASR para otros dialectos del catalán: como referencia para medir degradación al pasar a valenciano (WER 20,13 % frente a 20,31 % del base, cambio no concluyente) y decidir si conviene un ajuste específico.
- Integración en un pipeline de transcripción sobre Apple Silicon: el código de referencia está probado en MPS y permite desplegar en portátiles Mac sin GPU dedicada para prototipos y evaluación local.
- Generación de borradores de transcripción para subtitulado de YouTube en catalán: el WER en habla espontánea baja de 7,51 % a 6,84 %, lo que permite reducir el trabajo de post-edición humana.

## Benchmarks y rendimiento

El autor compara el adaptador frente al modelo base con el mismo código, modo verbatim, detección automática de idioma y decodificación voraz. Valores de WER (%):

| Test | Clips | Palabras | Base | Adaptador | Cambio (IC 95 %) |
|---|---:|---:|---:|---:|---|
| Consell General d'Andorra, 13 debates | 255 | 15.798 | 6,08 | **5,08** | -1,34 a -0,65 |
| Habla espontánea, YouTube | 711 | 31.638 | 7,51 | **6,84** | -0,90 a -0,44 |
| Parlamento valenciano (Corts Valencianes) | 60 | 1.654 | 20,31 | 20,13 | -1,34 a +0,97 |
| Voz leída (FLEURS) | 60 | 1.626 | **2,83** | 3,51 | +0,12 a +1,33 |
| Televisión catalán-español (CAESAR-TV3) | 60 | 2.164 | **19,04** | 20,38 | +0,30 a +2,42 |

En los debates del Consell se cometen 803 errores frente a 961 (16 % menos, IC 95 %: 10 % a 22 %). En negrita las diferencias con intervalos que no incluyen el cero.

Desglose de errores en los debates del Consell según las horas de entrenamiento:

| Versión | Errores | Palabras reemplazadas | Palabras omitidas | Palabras añadidas |
|---|---:|---:|---:|---:|
| Modelo base | 961 | 378 | 485 | 98 |
| 2,6 h, una pasada | 855 | 454 | 309 | 92 |
| 2,6 h, cuatro pasadas | 817 | 377 | 340 | 100 |
| 10 h, una pasada | 802 | 376 | 329 | 97 |
| 40 h, una pasada | 802 | 367 | 346 | 89 |
| Este adaptador: 2,6 h, dos rondas | 803 | 425 | 279 | 99 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información aportada; el adaptador ocupa 0,3 GB y el modelo base se carga en `bfloat16`. Conviene presupuestar para el modelo base completo en `bfloat16`.
- GPU recomendadas: el autor probó el flujo en Apple Silicon (MPS) además de CUDA; no se especifican GPU concretas.
- Compatibilidad con GPU de consumo: no disponible; en MPS se ejecuta correctamente, por lo que es viable en Apple Silicon.
- Opciones de despliegue: `torch==2.16.0`, `transformers==5.27.1`, `peft==0.22.0` y `soundfile==0.14.0`, probado en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el formato PEFT con revisión fija del base lo dificulta).
- Latencia y throughput: no disponibles. La generación usa decodificación voraz con `num_beams=1` y `max_new_tokens=400` sobre segmentos de hasta 30 segundos.
- Nota de compatibilidad: versiones de `transformers` anteriores a 5.27.0 no conocen este modelo; el adaptador solo carga sobre la revisión `787a96d35112eab51da3edf13489e19e0404ecd1`.

## Comparativa con modelos similares

| Modelo | Relación | Tamaño repo | Idioma | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jamalavedra/cohere-transcribe-2.0-ca-andorra-lora` | Adaptador LoRA | 0,3 GB | Catalán | 30 s | Apache 2.0 | HF, 0 descargas, 0 likes |
| `LzByte/cohere-transcribe-2.0-ca` (base) | Modelo base | No disponible | Catalán | 30 s (heredado) | No indicada en la info | HF |
| `LzByte/cohere-transcribe-2.0-ca-v2` | Versión posterior | No disponible | Catalán | No disponible | No comercial | HF; incompatible con este adaptador |
| Otros sistemas ASR catalán | No disponible | No disponible | Catalán | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador está sobreajustado al registro del Parlamento de Andorra; empeora en voz leída (FLEURS: +0,68 puntos de WER) y en televisión mixta catalán-español (CAESAR-TV3: +1,34 puntos), y no mejora de forma concluyente en valenciano parlamentario.
- Riesgo de alucinación / errores: los nombres propios e instituciones pueden transcriibirse mal; las cifras y votaciones deben verificarse contra la grabación.
- Mezcla de idiomas: pasajes cortos en francés dentro de un discurso catalán se traducen parcialmente al catalán, comportamiento que también puede ocurrir con español.
- Diarización: el modelo no indica quién habla.
- Integridad de las métricas: la referencia del conjunto del Consell fue escrita por una IA a partir del audio, no por personas; la mayoría de los clip se emplearon para comparar versiones durante el desarrollo, por lo que la puntuación puede ser optimista; los conjuntos de TV y valenciano son muestras pequeñas de 60 clip.
- Compatibilidad: no cargar sobre `LzByte/cohere-transcribe-2.0-ca-v2` (pesos distintos y licencia no comercial).
- Licencia: el adaptador es Apache 2.0; conviene revisar la licencia del modelo base antes de uso comercial, ya que no está indicada en la información disponible.
- Otros: proyecto independiente, sin relación oficial con el Consell General, LzByte ni Cohere; las transcripciones no son registro oficial. En el conjunto del Consell, omitir una duda como "eh" no se consideró error, lo que puede inflar ligeramente la mejora percibida.
- Uso comercial: no se han publicado condiciones adicionales más allá de Apache 2.0; los conjuntos de test con licencia no comercial se emplearon solo para evaluación.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/jamalavedra/cohere-transcribe-2.0-ca-andorra-lora
- Modelo base: https://huggingface.co/LzByte/cohere-transcribe-2.0-ca
- Revisión fijada del base: `787a96d35112eab51da3edf13489e19e0404ecd1`
- Versión posterior del base (no compatible): https://huggingface.co/LzByte/cohere-transcribe-2.0-ca-v2
- No se proporcionan papers, blogs, repositorios adicionales ni demos en la información disponible.
