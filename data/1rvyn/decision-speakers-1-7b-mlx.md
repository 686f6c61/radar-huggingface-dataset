# 1rvyn/Decision-Speakers-1.7B-MLX

## Resumen

Decision-Speakers-1.7B-MLX es un checkpoint en formato MLX (BF16 fusionado) para Apple Silicon que puntúa o identifica hablantes candidatos a partir de un turno de voz mono a 16 kHz, incluyendo la opción de no coincidencia. Lo publica el usuario 1rvyn y deriva de un fine-tune sobre PolyAI/Dialog-DCN-1-1.7B, un modelo de la familia Qwen3-ASR-1.7B con arquitectura audio-lenguaje.

El modelo resuelve una tarea concreta de atribución de hablante: dada una lista de referencias de voz conocidas (por ejemplo, "Alice" y "Bob") y un turno objetivo, devuelve puntuaciones relativas por candidato. Ofrece tres niveles de uso: puntuación autónoma sin encoders externos, una pila dual-encoder calibrada con ReDimNet2 B6 y WeSpeaker ResNet293 LM, y una sesión local de escucha con enrolamiento causal, corrección humana y reinicio.

Su relevancia para desarrolladores en Apple Silicon radica en que es un paquete listo para MLX con manifiesto de calibración versionado (SHA-256), temperatura de calibración y cabezal de opción "no match", lo que facilita integrar identificación de hablante en pipelines de transcripción de reuniones, actas parlamentarias o audiencias judiciales en equipos con chips Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-lenguaje basada en Qwen3-ASR-1.7B (según notas de entrenamiento de la model card) |
| Parametros totales | 2.038.052.480 (~2,04 mil millones, según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Checkpoint BF16; no se listan cuantizaciones GGUF/4-bit en el repositorio |
| Idiomas soportados | no disponibles en metadatos; los datos de entrenamiento descritos son audio inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, modelo fusionado BF16) |

Otros datos del repositorio: tamaño aproximado de 4,1 GB, librería `mlx`, etiquetas `audio`, `speaker-attribution`, `mlx`, `safetensors`; creado el 22/12/2026 y actualizado el 27/12/2026; 43 descargas y 0 likes.

## Arquitectura y entrenamiento

El modelo parte de PolyAI/Dialog-DCN-1-1.7B, que según la model card sigue la arquitectura Qwen3-ASR-1.7B. La adaptación se realizó como un LoRA solo en atención en BF16 (`r=16`, `alpha=32`, sobre `q_proj`, `k_proj`, `v_proj` y `o_proj`), con el encoder de audio congelado. El checkpoint se seleccionó en el paso 1.600 y se fusionó con escala `1.0` a partir de 1rvyn/Decision-Speakers-1.7B-v0.1.

Los datos descritos en la tarjeta son audio alineado con transcripciones de procedencia inglesa (tribunales, parlamento y reuniones públicas), orientado a comparación de voces, turnos con hablante oculto (opción de no coincidencia) e identificación temprana de roles. Según la model card, no se usaron ejemplos de EARS en el entrenamiento. La calibración (calibrador QMF de 6 características con peso 0,2 para ReDimNet2 B6 y 0,8 para WeSpeaker ResNet293 LM, temperatura escalar 1,1356 y el cabezal de omisión de opción de 8 características) se ajustó únicamente sobre particiones de desarrollo reservadas.

## Capacidades

- Atribución de hablante por turno de voz: puntúa candidatos sobre clips mono a 16 kHz de hasta 15 segundos.
- Opción explícita de no coincidencia ("no-match") para rechazar hablantes no enrolados.
- Puntuación autónoma (nivel 1) sin encoders externos ni ficheros de calibración.
- Puntuación calibrada dual-encoder (nivel 2) con ReDimNet2 B6 y WeSpeaker ResNet293 LM, centrado de media por sesión en RAM, control de calidad (gating) por QMF, prefijo de prompt `[SpeakerStateV2]` y escalado de temperatura (`calibration="auto"`).
- Sesión local de escucha (nivel 3): enrolamiento causal, diferimiento por incertidumbre, corrección y deshacer humana, reinicio de flujo y reinicio completo.
- Uso de la transcripción del turno como contexto opcional en la puntuación.
- Ejecución nativa en Apple Silicon mediante MLX.
- No se documentan capacidades de generación libre, tool calling, agentes ni visión.

## Casos de uso

- Transcripción de reuniones o plenos con etiquetado de hablante: el modelo puntúa cada turno frente a las voces de referencia enroladas y devuelve el hablante más probable o "no match", integrado en un flujo de ASR que reenvía segmentos de audio.
- Actas parlamentarias o audiencias judiciales: con fuentes de audio inglés de naturaleza pública, el modelo permite atribuir intervenciones a oradores registrados y marcar interlocutores desconocidos como no coincidencia para revisión posterior.
- Corrección humana en producción: la sesión de nivel 3 permite confirmar o corregir identificaciones y deshacer cambios, lo que encaja en herramientas de transcripción asistida donde el operador revisa etiquetas.
- Enrolamiento incremental en aplicaciones de escritorio para macOS: el enrolamiento causal y el reinicio de flujo permiten añadir voces nuevas durante una grabación sin reentrenar ni reiniciar la aplicación.
- Control de calidad de sesión: el diferimiento por incertidumbre posibilita marcar turnos ambiguos en lugar de forzar una etiqueta, útil en carpetas de prensa, juicios o reuniones con solapamientos.
- Filtrado y segmentación previa a modelos de resumen: puntuaciones calibradas (nivel 2) permiten descartar turnos de hablantes no relevantes antes de enviar transcripciones a un LLM de resumen o anonimización.
- Integración en scripts de línea de comandos: la CLI del paquete `mlx-speakers` permite lanzar comparaciones por lotes de ficheros WAV de 16 kHz en pipelines locales sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma explícita; el repositorio ocupa unos 4,1 GB en BF16, por lo que cabe razonablemente en Mac con memoria unificada de 8-16 GB o superior.
- GPU recomendadas: Apple Silicon (MLX); serializado para Apple Silicon. No se documenta compatibilidad con CUDA, A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no se indica; la librería (`mlx`) apunta a chips Apple M-series, no a GPU NVIDIA de consumo.
- Opciones de despliegue: MLX mediante el paquete `1rvyn/mlx-speakers` (`pip install 'mlx-speakers[decision] @ git+https://github.com/1rvyn/mlx-speakers.git'`) o la CLI `python -m mlx_speakers.decision`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Los niveles 2 y 3 requieren encoders externos adicionales (ReDimNet2-B6-Vox2-LM-MLX y WeSpeaker-ResNet293-LM-MLX), lo que incrementa la huella de memoria y el almacenamiento.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (benchmarks ni métricas de precisión) en la información proporcionada para comparar cifras frente a alternativas. La tabla recoge únicamente datos disponibles de parámetros, formato y licencia.

| Modelo | Parametros | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|
| 1rvyn/Decision-Speakers-1.7B-MLX | ~2,04 B | Safetensors MLX (Apple Silicon) | Apache 2.0 | Fine-tune de PolyAI/Dialog-DCN-1-1.7B, orientado a atribución de hablante |
| PolyAI/Dialog-DCN-1-1.7B | no disponible en esta ficha | no disponible | no disponible | Modelo base (arquitectura Qwen3-ASR-1.7B) |
| 1rvyn/ReDimNet2-B6-Vox2-LM-MLX | no disponible | MLX | MIT (según release de PalabraAI/redimnet2 v1.0.0) | Componente opcional del nivel 2, encoder de hablante |
| 1rvyn/WeSpeaker-ResNet293-LM-MLX | no disponible | MLX | CC BY 4.0 (upstream VoxCeleb ResNet293-LM) | Componente opcional del nivel 2, encoder de hablante |

Comparativa de rendimiento, contexto y disponibilidad entre modelos: no disponible.

## Limitaciones y advertencias

- Los datos de entrenamiento descritos son audio en inglés de tribunales, parlamento y reuniones públicas; el comportamiento con otros idiomas o dominios no está documentado.
- Las puntuaciones del nivel 1 son relativas y no calibradas; según la propia model card, conviene validar umbrales y precisión sobre audio propio antes de interpretar resultados.
- Riesgo de confusión entre voces similares y de identificación errónea cuando hay solapamiento, ruido o características de micrófono muy distintas a las de entrenamiento; la model card insiste en validar en datos propios.
- Los niveles 2 y 3 dependen de encoders externos con licencias propias (MIT y CC BY 4.0), por lo que el uso comercial debe respetar también esas condiciones.
- El repositorio excluye grabaciones, transcripciones y embeddings de voz (`persisted_bio_count = 0`); cualquier sistema que integre el modelo debe gestionar aparte los consentimientos y biometría de voz, que en varias jurisdicciones tiene requisitos legales específicos.
- El modelo está empaquetado para MLX/Apple Silicon; desplegarlo en infraestructura con GPU NVIDIA o en servidores x86 no está soportado en la documentación.
- Licencia Apache 2.0 del repositorio, con avisos de atribución de Qwen3-ASR incluidos en el NOTICE y LICENSE-Qwen3-ASR del repositorio.
- No se documentan capacidades de generación de texto abierta ni agentes: usarlo fuera de la tarea de atribución de hablante no está respaldado por la model card.
- El modelo es reciente (repo creado el 22/12/2026) y con muy poca tracción (43 descargas, 0 likes), lo que implica poca evidencia pública sobre su fiabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/1rvyn/Decision-Speakers-1.7B-MLX
- Repositorio de inferencia (mlx-speakers): https://github.com/1rvyn/mlx-speakers
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B
- Versión previa: https://huggingface.co/1rvyn/Decision-Speakers-1.7B-v0.1
- Encoder opcional ReDimNet2: https://huggingface.co/1rvyn/ReDimNet2-B6-Vox2-LM-MLX
- Upstream ReDimNet2: https://github.com/PalabraAI/redimnet2/releases/tag/v1.0.0
- Encoder opcional WeSpeaker: https://huggingface.co/1rvyn/WeSpeaker-ResNet293-LM-MLX
- Upstream WeSpeaker ResNet293-LM: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet293-LM
- Ficheros de licencia y avisos del repositorio: LICENSE, NOTICE y LICENSE-Qwen3-ASR en el propio repositorio de Hugging Face
