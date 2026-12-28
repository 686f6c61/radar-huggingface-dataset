# 1rvyn/Decision-Speakers-1.7B-v0.1

## Resumen

Decision-Speakers-1.7B-v0.1 es un adaptador LoRA de solo atención publicado por el usuario 1rvyn sobre el modelo de audio PolyAI/Dialog-DCN-1-1.7B. Su función es puntuar hablantes candidatos para un turno de voz mono a 16 kHz, incluyendo la opción explícita de que ninguno de los candidatos coincida con el hablante detectado. Se trata de un modelo de atribución de hablante (speaker attribution) orientado a diálogo, no de generación de texto.

El adaptador se distribuye como repositorio PEFT con pesos en safetensors bajo licencia Apache 2.0, lo que permite uso comercial. Su relevancia radica en que resuelve un problema concreto de los sistemas de reuniones y transcripción: decidir a quién pertenece cada intervención cuando hay voces conocidas inscritas previamente, voces desconocidas y cambios de rol tempranos, sin necesidad de reentrenar el modelo base.

El proyecto ofrece tres niveles de uso: el adaptador aislado con puntuaciones relativas sin calibrar, una pila calibrada con codificadores externos ReDimNet2 B6 y WeSpeaker ResNet293 LM, y una sesión de audición local con inscripción causal, gestión de incertidumbre y corrección humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de solo atención sobre un transformer de audio (base: PolyAI/Dialog-DCN-1-1.7B) |
| Parametros totales | 1,7B en el modelo base; rango LoRA r=16, alpha=32 en q_proj, k_proj, v_proj, o_proj |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en BF16; el repo incluye conversión MLX en otro repositorio) |
| Idiomas soportados | No disponible en la model card; los datos de entrenamiento son audio y transcripciones en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors y adapter_config.json); calibradores en JSON y NPZ |

## Arquitectura y entrenamiento

El adaptador es un LoRA de solo atención (r=16, alpha=32) aplicado a las proyecciones q_proj, k_proj, v_proj y o_proj del modelo base PolyAI/Dialog-DCN-1-1.7B en la revisión fijada 014d2986c9a2f305f92824ab85ba97a83eeb9d03. El codificador de audio del modelo base permanece congelado durante la adaptación. La versión seleccionada corresponde al paso 1.600 del entrenamiento en precisión BF16.

Los datos de entrenamiento consisten en audio alineado con transcripciones de procedimientos judiciales, sesiones parlamentarias y reuniones públicas en inglés. Cubren tres tareas: emparejamiento de voz con candidatos inscritos, turnos con hablante retenido o sin coincidencia (no-match) e identificación temprana de rol. No se emplearon ejemplos de EARS. La calibración (calibrador logístico QMF de seis características y temperatura escalar 1,1356) se ajustó exclusivamente sobre particiones de desarrollo retenidas. El preprocesamiento utiliza log-mel de Whisper al estilo de Dialog-DCN-1 con umbral absoluto de -7,0.

## Capacidades

- Puntuación de hablantes candidatos para turnos de voz mono a 16 kHz, incluida la opción de no coincidencia.
- Atribución de hablante en diálogo con voces conocidas inscritas previamente.
- Identificación temprana de rol en la conversación.
- Modo aislado con puntuaciones relativas sin calibrar (nivel 1).
- Pila calibrada con codificadores externos ReDimNet2 B6 (192 dimensiones) y WeSpeaker ResNet293 LM (256 dimensiones), centralización por media de sesión en RAM, compuerta QMF, prefijo de prompt `[SpeakerStateV2]`, cabeza de omisión de opción coincidente y escalado de temperatura automático (nivel 2).
- Sesión de audición local con inscripción causal, diferimiento por incertidumbre, corrección y deshacer humana, reinicio de flujo y reinicio completo (nivel 3).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Atribución de intervenciones en actas parlamentarias: el modelo asigna cada turno de voz a uno de los diputados inscritos previamente, usando la opción de no coincidencia para intervenciones de personal no registrado.
- Transcripción de vistas judiciales con etiquetado de hablante: permite separar juez, fiscal y testigos en grabaciones de sala, aprovechando que el entrenamiento incluyó audio de procedimientos judiciales.
- Diarización asistida en reuniones públicas: la sesión de nivel 3 permite inscribir voces al inicio de la reunión y corregir manualmente errores puntuales mediante la API de corrección y deshacer.
- Control de acceso por huella vocal en aplicaciones de voz de baja latencia: la puntuación frente a candidatos inscritos con umbral configurable (por ejemplo 0,90 en la sesión) sirve como compuerta de verificación.
- Sistemas de asistencia en directo: la gestión de incertidumbre y el diferimiento permiten posponer la decisión cuando la confianza es baja en lugar de etiquetar erróneamente.
- Integración en pipelines de investigación sobre atribución de hablante: el adaptador aislado permite comparar puntuaciones relativas sin dependencias de codificadores externos.
- Prototipado en Apple silicon: el repositorio hermano con pesos MLX fusionados facilita la inferencia local en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la calibración se ajustó sobre particiones de desarrollo retenidas y que los umbrales y la precisión deben validarse con audio propio antes de interpretar las puntuaciones.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle. El modelo base de 1,7B en BF16 ocupa aproximadamente 3,4 GB de pesos, más la memoria del adaptador LoRA y de los codificadores externos opcionales (ReDimNet2 B6 y ResNet293 LM).
- GPU recomendadas: no indicadas. El backend PyTorch/NVIDIA se ha verificado con pruebas unitarias sintéticas y con mocks; la inferencia real en GPU CUDA debe validarse en el entorno de destino.
- GPU de consumo: por el tamaño de 1,7B, el modelo base cabe previsiblemente en GPUs de consumo con 8 GB o más en BF16, aunque no hay validación publicada.
- Opciones de despliegue: PEFT con PyTorch (`PeftModel.from_pretrained`), el paquete `mlx-speakers` con backend torch/cuda y pesos MLX fusionados en 1rvyn/Decision-Speakers-1.7B-MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision-Speakers-1.7B-v0.1 | 1,7B base + LoRA r=16 | No disponible | Atribución de hablante con opción no-match | Apache 2.0 | Hugging Face (42 descargas) y repo mlx-speakers |
| ReDimNet2 B6 Vox2 LM | No disponible | No aplica | Embeddings de hablante | MIT | GitHub de PalabraAI y conversión MLX de 1rvyn |
| WeSpeaker ResNet293 LM | No disponible | No aplica | Embeddings de hablante | CC BY 4.0 | Hugging Face Wespeaker y conversión MLX de 1rvyn |
| PolyAI/Dialog-DCN-1-1.7B | 1,7B | No disponible | Modelo base de audio para diálogo | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo puntúa candidatos probabilísticamente; con voces fuera del dominio de entrenamiento puede asignar con confianza un hablante incorrecto en lugar de activar la opción no-match.
- Idiomas: los datos de entrenamiento son en inglés; no hay evidencia de generalización a otros idiomas.
- Dominios: el entrenamiento cubrió procedimientos judiciales, sesiones parlamentarias y reuniones públicas; el comportamiento en otros entornos acústicos no está documentado.
- Calibración: las puntuaciones del nivel 1 no están calibradas; la temperatura y el calibrador QMF se ajustaron sobre particiones de desarrollo y requieren validación con audio propio.
- Dependencias externas: los niveles 2 y 3 requieren el modelo base, codificadores externos con licencias propias (MIT y CC BY 4.0), SHA-256 verificables y el paquete mlx-speakers, distribuidos por separado.
- Validación GPU: el backend PyTorch/NVIDIA solo está verificado con pruebas sintéticas; la inferencia en CUDA debe probarse en el entorno objetivo.
- Privacidad: la model card indica que no se persisten embeddings de voz ni grabaciones (persisted_bio_count = 0), pero el tratamiento de datos biométricos en producción está sujeto a normativa aplicable.
- Licencia: Apache 2.0 permite uso comercial, con las obligaciones de conservar los avisos de NOTICE y LICENSE-Qwen3-ASR.
- Madurez: repositorio de muy reciente creación (fecha 2026-12-22) con 0 likes y 42 descargas; madurez limitada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/1rvyn/Decision-Speakers-1.7B-v0.1
- Modelo base: https://huggingface.co/PolyAI/Dialog-DCN-1-1.7B/tree/014d2986c9a2f305f92824ab85ba97a83eeb9d03
- Pesos MLX fusionados: https://huggingface.co/1rvyn/Decision-Speakers-1.7B-MLX
- Paquete de inferencia: https://github.com/1rvyn/mlx-speakers
- ReDimNet2: https://github.com/PalabraAI/redimnet2/releases/tag/v1.0.0
- Conversión MLX de ReDimNet2: https://huggingface.co/1rvyn/ReDimNet2-B6-Vox2-LM-MLX
- WeSpeaker ResNet293 LM: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet293-LM
- Conversión MLX de WeSpeaker: https://huggingface.co/1rvyn/WeSpeaker-ResNet293-LM-MLX
