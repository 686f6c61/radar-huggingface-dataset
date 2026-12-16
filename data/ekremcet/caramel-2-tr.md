# ekremcet/caramel-2-tr

## Resumen

Caramel-2 TR es una adaptación al turco de naklecha/caramel-2, un modelo de síntesis de voz (text-to-speech) de 1.100 millones de parámetros y 48 kHz desarrollado por Cloudy y destilado de openbmb/VoxCPM2. El fine-tuning lo firma ekremcet y está publicado bajo licencia Apache 2.0 con el identificador ekremcet/caramel-2-tr. Su propósito es ofrecer TTS en turco de alta fidelidad que se ejecuta en local sobre Apple Silicon mediante MLX, sin depender de servicios en la nube.

El modelo incorpora cinco voces en turco, seis tonos de entrega expresivos, etiquetas de pausa calibradas (por ejemplo, `<p:200>`, `<p:500>` y `<p:900>`), vacilaciones naturales y normalización automática de números, fechas, horas y moneda en turco. El repositorio ocupa 2,4 GB y los pesos están en formato safetensors con la librería MLX.

Su relevancia actual reside en que cubre un hueco poco atendido: TTS en turco de 48 kHz con control expresivo fino y ejecución offline en hardware de consumo de Apple, con un benchmark propio de 50 prompts que muestra una mejora drástica frente al modelo base en inglés (WER del 2,28 % frente al 177,71 %).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo causal de síntesis de voz (TTS) a 48 kHz; detalles internos no disponibles |
| Parámetros totales | 1.100.845.632 (~1,1 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors para MLX) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |
| Frecuencia de muestreo | 48 kHz |
| Modelo base | naklecha/caramel-2 (fine-tune) |
| Tamaño del repositorio | 2,4 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

La model card describe el modelo base como un TTS causal de 48 kHz con 1,1 B de parámetros, destilado de openbmb/VoxCPM2 y desarrollado por Cloudy. La adaptación al turco es un fine-tune sobre naklecha/caramel-2 (relación `base_model_relation: finetune`). No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens de audio ni si se emplearon técnicas de RLHF o DPO.

Entre las innovaciones destacables que sí aparecen en la documentación están la generación en streaming de baja latencia con fragmentos de 48 kHz de 320 ms por bloque, la selección best-of-4 para ranking de calidad en la generación completa, la normalización automática de texto turco (fechas como 18.11.2026, horas con armonía vocálica como 15:30'da, moneda como 1.850,50 TL, porcentajes y ordinales) y el control expresivo mediante tonos y etiquetas de pausa insertadas en el texto.

## Capacidades

- Síntesis de voz en turco a 48 kHz con salida WAV masterizada.
- Cinco voces: `caramel-2-tr-female` (por defecto, brillante y clara), `caramel-2-tr-male` (barítono cálido), `caramel-2-tr-studio` (narrador de estudio), `caramel-2-tr-female-2` (madura) y `caramel-2-tr-male-2` (tenor energético). Incluye alias de compatibilidad `caramel-2-female` y `caramel-2-male`.
- Seis tonos de entrega: `normal`, `thinking`, `happy`, `excited`, `serious` y `shout`.
- Etiquetas de pausa calibradas en línea: `<p:200>`, `<p:500>` y `<p:900>`.
- Vacilaciones naturales en turco ("şey...", "yani, ııı...", "hım...").
- Normalización automática de números, fechas, horas, moneda, porcentajes, ordinales y cardinales (desactivable con `--no-normalize`).
- Generación completa con ranking best-of-4 y streaming de baja latencia (320 ms por fragmento).
- Ejecución offline en Apple Silicon mediante MLX.
- No dispone de tool calling, capacidades de agente, visión ni audio de entrada; es exclusivamente text-to-speech.

## Casos de uso

- Audiolibros y narración en turco: la voz `caramel-2-tr-studio` está pensada como narrador de estudio y el modelo permite insertar pausas calibradas entre párrafos para dar ritmo natural a capítulos largos.
- Asistentes de voz locales en Mac: al ejecutarse offline con MLX sobre Apple Silicon, puede integrarse en aplicaciones de escritorio que necesiten respuestas habladas sin enviar texto a la nube, con streaming de 320 ms por fragmento para baja latencia.
- Atención al cliente automatizada en turco: las seis voces y los tonos `normal`, `serious` o `happy` permiten ajustar el registro según el contexto de la conversación, y la normalización de fechas, horas y moneda evita errores de lectura en mensajes transaccionales.
- Locuciones para vídeo y publicidad: los tonos `excited` y `shout` y la voz `caramel-2-tr-male-2` (tenor energético) cubren piezas promocionales, mientras que `thinking` con vacilaciones sirve para guiones conversacionales.
- Sistemas de accesibilidad: lectura en voz alta de notificaciones, correos y documentos en turco con pronunciación correcta de caracteres problemáticos (ğ, ş, ı, İ, ö, ü, ç), que el benchmark evalúa específicamente.
- Anuncios y avisos automáticos con datos variables: la normalización integrada de porcentajes, ordinales y cantidades permite generar avisos de transporte, recordatorios de cita o mensajes financieros sin preprocesar el texto manualmente.
- Prototipado de interfaces conversacionales: la API de Python (`CaramelEngine`) expone `generate` y `stream`, lo que facilita iterar sobre guiones y voces antes de pasar a producción.

## Benchmarks y rendimiento

La model card publica una evaluación sobre un benchmark sellado de 50 prompts en turco, ejecutado en MLX nativo de Apple Silicon (`caramel.py`, `steps=16`, `best-of=4`, 48 kHz) y transcrito con `whisper-large-v3-turbo`. Los prompts cubren conversación cotidiana, fonología turca difícil, números/fechas/moneda, pausas y vacilaciones, y los seis tonos.

| Modelo / Voz | WER global ↓ | CER global ↓ | WER 6 tonos ↓ | WER pausas y vacilaciones ↓ | WER números ↓ | HNR medio ↑ | Clean Stop ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| naklecha/caramel-2 (base en inglés) | 177,71 % | 90,79 % | 130,51 % | 262,82 % | 235,90 % | 0,6948 | 100 % |
| ekremcet/caramel-2-tr (`caramel-2-tr-female`) | 2,28 % | 0,62 % | 0,00 % | 1,28 % | 3,09 % | 0,7900 | 100 % |
| ekremcet/caramel-2-tr (`caramel-2-tr-male`) | 2,47 % | 1,11 % | 0,00 % | 3,85 % | 5,15 % | 0,6952 | 100 % |
| ekremcet/caramel-2-tr (`caramel-2-tr-studio`) | 4,75 % | 1,40 % | 0,85 % | 5,13 % | 7,22 % | 0,5872 | 100 % |

No se han publicado resultados de benchmarks adicionales (como MOS subjetivo) en la información disponible.

## Requisitos de hardware

- Ejecución diseñada para Apple Silicon con MLX; requiere un Mac con chip de la serie M.
- El repositorio ocupa 2,4 GB, por lo que se necesita al menos ese espacio en disco más el espacio temporal de generación.
- VRAM o memoria unificada estimada: no disponible de forma explícita; por el tamaño del modelo (1,1 B de parámetros en safetensors) es esperable que quepa en configuraciones de memoria unificada de 8 GB o superiores, aunque el dato no está confirmado en la documentación.
- No se documenta soporte para GPU NVIDIA (CUDA) ni para despliegue con vLLM, llama.cpp, Ollama o TGI; la única vía oficial es MLX en Apple Silicon.
- Entorno: Python 3.12 o superior, `uv` y `ffmpeg` (instalable con `brew install uv ffmpeg`).
- Latencia y throughput: el streaming entrega fragmentos de 320 ms; no se publican cifras de throughput ni de tiempo por segundo de audio generado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| ekremcet/caramel-2-tr | 1,1 B | No disponible | Turco | Apache 2.0 | Hugging Face, MLX | WER 2,28 % en su benchmark turco |
| naklecha/caramel-2 (base) | 1,1 B | No disponible | Inglés | No disponible en la información | Hugging Face | WER 177,71 % en el benchmark turco del fine-tune |
| openbmb/VoxCPM2 (origen de la destilación) | No disponible | No disponible | No disponible | No disponible | Hugging Face | Modelo del que se destiló el base |

No se dispone de datos de benchmarks de los modelos comparables en turco más allá de los publicados por el propio autor del fine-tune, por lo que la comparación de rendimiento se limita a esa tabla.

## Limitaciones y advertencias

- Solo soporta turco; no hay capacidades multilingües documentadas.
- El benchmark de evaluación es propio (50 prompts) y la transcripción se realiza con `whisper-large-v3-turbo`, por lo que los WER pueden estar influidos por errores del transcriptor.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a texto adversario.
- Riesgo de alucinación en el sentido de prosodia o pronunciación incorrecta en palabras fuera de dominio; no hay datos sobre generalización a vocabulario técnico o nombres propios.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base naklecha/caramel-2 no tiene licencia indicada en la información disponible, lo que conviene verificar antes de un despliegue comercial.
- Dependencia exclusiva de Apple Silicon y MLX: no hay soporte documentado para CUDA ni para servidores de inferencia estándar, lo que limita el despliegue en producción fuera del ecosistema Apple.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de historial de versiones hacen recomendable fijar una revisión concreta antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ekremcet/caramel-2-tr
- Modelo base: https://huggingface.co/naklecha/caramel-2
- Modelo del que se destiló el base: https://huggingface.co/openbmb/VoxCPM2
- Web de Cloudy: https://cloudy.so
