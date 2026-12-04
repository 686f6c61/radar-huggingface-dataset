# manifestro/caesura-0.5B-pretrain

## Resumen

Caesura 0.5B — pretrain (v2) es un checkpoint de preentrenamiento de un modelo de lenguaje de habla desarrollado por Manifestro. Opera exclusivamente sobre código acústico de Mimi (los primeros 8 codebooks, a 12,5 Hz y 24 kHz) y su tarea consiste en continuar habla conversacional en inglés a partir de un prompt de audio. No es un sistema de texto a voz (TTS) en esta etapa: la condicionalidad por texto, el prompt de voz y el audio de contexto llegarán en la fase 2 del proyecto.

El modelo tiene 515.491.584 parámetros y emplea una arquitectura de transformer con bucle (looped transformer) en el eje temporal, complementada con un modelo de profundidad sobre los codebooks. Se entrenó durante una época sobre aproximadamente 94.600 horas de pódcasts conversacionales en inglés convertidos a códigos Mimi, lo que supone unos 4.300 millones de tramas.

Su relevancia radica en que documenta de forma transparente una receta de preentrenamiento de un modelo de habla puramente acústico, con métricas de entropía cruzada por codebook y evaluación sobre audio en directo no visto (YODAS v3). Es un artefacto de investigación, no un producto listo para producción, y su licencia Apache 2.0 facilita la experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle temporal (prelude 2 + core 4 × 4 loops + coda 2) y modelo de profundidad de 6 capas × 1024 para los codebooks 1–7 |
| Parametros totales | 515.491.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con ventanas de 2048 tramas por lote; retardo acústico de 1) |
| Tipos de cuantizacion | no disponible (checkpoint en precisión de entrenamiento, bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`pretrain_step014000.pt` con `model`, `cfg`, `step`, `eval`); no hay safetensors ni GGUF |

Detalles adicionales de la arquitectura temporal: dimensión d 2048, 16 cabezas con GQA de 4 grupos, SwiGLU de 5632, RoPE y QK-norm. La entrada y la salida son tensores de códigos Mimi con forma `[B, P, 8]` en `int64`.

## Arquitectura y entrenamiento

El modelo separa dos ejes. En el eje temporal usa un transformer con bucle: dos bloques de preludio, un núcleo de cuatro bloques que se aplica cuatro veces (16 pasadas efectivas) y dos bloques de coda, con atención de 16 cabezas y 4 grupos GQA, normalización QK, RoPE y SwiGLU. En el eje de profundidad, un modelo de 6 capas de dimensión 1024 predice los codebooks 1 a 7 a partir del codebook 0, con un retardo acústico de 1. La tokenización procede del códec Mimi de Kyutai, limitado a los 8 primeros codebooks a 12,5 Hz.

El entrenamiento usó aproximadamente 94.600 horas de audio de pódcasts conversacionales en inglés convertidas a códigos Mimi (una época, 4,3 mil millones de tramas), con cerca de 1.000 horas de emisiones reservadas para evaluación. Se optimizó con AdamW (betas 0,9 y 0,95, weight decay 0,1), tasa de aprendizaje 3e-4, 1000 pasos de calentamiento, decaimiento lineal WSD sobre el último 15 % hasta el 10 %, lotes de 128 × 2048 tramas, bf16 y z-loss de 1e-4, todo en una única RTX PRO 6000. El checkpoint publicado corresponde al paso 14.000 de 14.317 (`best.pt`).

## Capacidades

- Continuación de habla conversacional en inglés a partir de un prompt de audio codificado en Mimi.
- Generación autorregresiva de códigos Mimi con muestreo por temperatura (`PT.generate(prompt, n=125, temp=0.8)`).
- Modelado jerárquico de codebooks: predice el codebook 0 en el eje temporal y los codebooks 1–7 con el modelo de profundidad.
- Trabajo con audio a 24 kHz y tramas de 12,5 Hz, lo que permite generar fragmentos de audio de forma eficiente.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta visión, texto ni audio de entrada más allá del prompt acústico.
- No es un sistema TTS: no acepta texto como condición en esta etapa.

## Casos de uso

- Investigación en modelos de habla acústicos: sirve como punto de partida reproducible para estudiar preentrenamiento sobre códigos Mimi con una receta y métricas publicadas.
- Experimentos de continuación de diálogo: dado un fragmento de conversación en inglés, el modelo genera la continuación acústica, útil para analizar coherencia prosódica y de turnos.
- Base para el desarrollo de un sistema TTS en dos etapas: la fase 2 del proyecto añadirá condicionalidad por texto y prompt de voz, por lo que este checkpoint es el sustrato acústico de esa arquitectura.
- Evaluación de códecs neuronales: permite medir entropía cruzada por codebook sobre audio reservado y comparar el comportamiento de Mimi frente a otros códecs.
- Generación de datos sintéticos de habla para aumento de corpus: con las salvaguardas de consentimiento oportunas, puede producir audio conversacional para entrenar otros componentes.
- Estudio de arquitecturas con bucle: el diseño prelude/core/coda con 4 repeticiones del núcleo es un caso práctico para investigar el equilibrio entre profundidad efectiva y coste computacional.

## Benchmarks y rendimiento

Los datos publicados son de entropía cruzada sobre emisiones reservadas (menor es mejor) y precisión del codebook 0:

| Metrica | Paso 1000 | Paso 5000 | Paso 8000 | Paso 10000 | Paso 14000 |
|---|---|---|---|---|---|
| `ce_book0` | 3,569 | 3,182 | 3,106 | 3,068 | 2,976 |

En el paso 14.000: `acc_book0` 0,324, `ce_acoustic` 4,130 y brecha de memorización (reservado − visto) de −0,007. Sobre 8 ventanas de 20 s de habla en directo de YODAS v3 nunca vistas en entrenamiento, `ce_book0` es 2,861. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 2,1 GB en el repositorio; con 515 M de parámetros, en bf16 ocupa aproximadamente 1 GB de pesos, más estados de atención y búferes, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4–6 GB de VRAM para inferencia en bf16; el entrenamiento se realizó en una RTX PRO 6000.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: al ser un checkpoint PyTorch con código propio (`pt_model.py`), la inferencia se hace cargando el estado con `torch.load` y ejecutando `PT.generate`; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caesura 0.5B pretrain (v2) | 515 M | no disponible | Audio (Mimi) | Apache 2.0 | Hugging Face (manifestro) |
| Moshi (Kyutai) | 7 B | no disponible | Audio + texto | CC-BY 4.0 | Hugging Face (kyutai) |
| MusicGen (Meta) | 300 M – 3,3 B | no disponible | Audio musical | CC-BY-NC 4.0 | Hugging Face (facebook) |

La comparación con Moshi es la más directa por compartir el códec Mimi y el enfoque de modelo de habla, aunque Moshi es mucho mayor y ya incluye condicionalidad textual. MusicGen pertenece a otro dominio (música) y su licencia no permite uso comercial. No se dispone de benchmarks comunes que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Es un checkpoint de investigación en fase de preentrenamiento: no acepta texto ni prompt de voz, por lo que no puede usarse como TTS.
- Solo cubre inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación acústica: al ser generativo sobre códigos, puede producir habla incoherente o artefactos, especialmente fuera de la distribución de pódcasts conversacionales.
- La evaluación se limita a entropía cruzada y precisión de codebook; no hay métricas perceptuales (MOS) ni de inteligibilidad publicadas.
- La model card exige usar únicamente voces para las que se tenga consentimiento; es una restricción ética explícita del autor.
- Licencia Apache 2.0 permite uso comercial del código y los pesos, pero la procedencia de los datos de entrenamiento (pódcasts) puede plantear dudas legales que el usuario debe evaluar.
- No hay soporte de tooling estándar (vLLM, llama.cpp), lo que complica el despliegue en producción.
- El contexto máximo efectivo no está documentado; el entrenamiento usó ventanas de 2048 tramas, lo que limita la longitud de las continuaciones fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manifestro/caesura-0.5B-pretrain
- Perfil del autor: https://huggingface.co/manifestro
- Códec Mimi de Kyutai: https://huggingface.co/kyutai/mimi
- Dataset YODAS (evaluación con habla en directo): no disponible enlace directo en la información proporcionada
