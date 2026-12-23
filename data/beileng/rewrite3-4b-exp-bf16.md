# beileng/rewrite3-4b-exp-bf16

## Resumen

rewrite3-exp-4B es un modelo de lenguaje especializado en reescritura de texto generado por IA para que suene más humano, desarrollado por el usuario beileng. Está construido sobre el modelo base Qwen3.5-4B, afinado mediante LoRA SFT y fusionado posteriormente, e incorpora un cabezal MTP (multi-token prediction) entrenado aparte para acelerar la decodificación especulativa. Su tarea concreta es detectar y eliminar los patrones de escritura típicos de AIGC en novelas web: estructuras repetitivas, explicaciones innecesarias, paralelismos forzados y exceso de carga emocional.

La innovación principal de esta tercera generación es la inclusión de cadena de pensamiento (CoT) entrenada, no inyectada por prompt: el modelo analiza oración por oración qué fragmentos son artificiales, cuánto lo son y cómo planea reescribirlos, antes de producir el texto final. El modelo espera como entrada el texto original con una puntuación por oración (generada por un modelo evaluador auxiliar, jevnovel) que indica la probabilidad de que cada oración sea "AIGC". Esta versión concreta es una instantánea experimental (exp) de la rama de "acortamiento", donde la salida es deliberadamente más corta que la entrada (entre el 0,4 y el 1,0 del original, con mediana en 0,7).

El modelo tiene relevancia para equipos que trabajan en pipelines de edición o postprocesado de contenido narrativo generado por IA, donde el objetivo es reducir la huella estilística de AIGC sin alterar el significado. Su licencia hereda la del modelo base Qwen3.5, y se distribuye en formato safetensors bf16 con tres shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con cabezal MTP para decodificación especulativa; SFT con LoRA fusionada |
| Parametros totales | Aproximadamente 4 000 millones (según nombre del modelo y base Qwen3.5-4B); no verificado por el autor del repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (según configuración de despliegue recomendada con `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible en este repositorio (bf16 original). Existe versión GGUF de la generación anterior, no confirmada para esta |
| Idiomas soportados | No disponible explícitamente; el modelo está entrenado y documentado en chino |
| Licencia | Hereda la licencia del modelo base Qwen3.5; no especificada de forma explícita en el repositorio |
| Formato de pesos | safetensors (bf16, 3 shards: dos del modelo principal y uno del cabezal MTP de 230 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B como base y se afina con LoRA SFT sobre un corpus construido específicamente para la tarea. El conjunto de datos se generó a partir de 20 000 textos originales de novelas web de calidad humana (tanto SFW como NSFW), que se "degradaron" aplicando más de 100 patrones de AIGC identificados por el autor (estructuras sintácticas, ritmo, tono, imágenes, transiciones, tendencia explicativa). Cada texto degradado se puntuó oración por oración con un modelo profesor (jevnovel3 27B), obteniendo una probabilidad de "artificialidad" por oración. Finalmente, un modelo externo (gemini 4 argon) generó las cadenas de pensamiento que enlazan el texto degradado, el tipo de patrón AIGC, la puntuación y el texto original correcto.

El resultado del entrenamiento son dos habilidades: reconocer patrones de AIGC y decidir, a partir de las puntuaciones, cuándo una oración requiere reescritura agresiva. Adicionalmente, se entrenó un cabezal MTP (multi-token prediction) para decodificación especulativa, con métricas reportadas de teacher-forced top-1 del 72,8 % y accept_proxy del 83,7 %. El modelo espera como entrada el texto con anotaciones de puntuación por oración en formato `【0.04】` (o `【NA】` si no hay puntuación), y produce primero un análisis y luego el texto reescrito, separados por etiquetas think.

## Capacidades

- Reescritura de texto narrativo en chino con preservación del significado original.
- Análisis oración por oración de patrones de escritura AIGC (CoT entrenado, no inyectado).
- Detección de más de 100 patrones de AIGC: estructuras paralelas, relleno explicativo, exceso emocional, transiciones formulaicas.
- Aprovechamiento de puntuaciones externas (jevnovel) para calibrar la agresividad de la reescritura.
- Tarea de "acortamiento": reduce la longitud del texto a entre el 0,4 y el 1,0 del original (mediana 0,7).
- Decodificación especulativa integrada mediante cabezal MTP.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá de la CoT de reescritura.
- No se documenta capacidad multilingüe fuera del chino.
- No se documenta visión ni audio.

## Casos de uso

- Postprocesado de novelas web generadas por IA: el modelo recibe el texto con puntuaciones por oración (generadas por jevnovel 0.8B) y produce una versión reescrita más corta y con estilo más humano, lista para revisión editorial ligera.
- Integración en SillyTavern (酒馆): el backend oficial `bei-leng/rewrite` permite conectar el modelo como servicio de reescritura en la interfaz de chat, aplicando reescritura en tiempo real sobre las respuestas generadas.
- Servicio de API de reescritura: el backend expone un endpoint HTTP que puede integrarse en pipelines de publicación para reformatear contenido antes de enviarlo a revisión humana.
- Edición asistida en flujos de autor: el análisis CoT intermedio sirve como explicación al autor sobre por qué cada oración se considera artificial, ayudando a la revisión selectiva.
- Reducción de longitud en textos inflados: cuando el material generado por IA tiene una densidad informativa baja, el modelo comprime a un ratio de 0,4–1,0 sin perder información semántica.
- Generación de pares de datos para investigación en detección de AIGC: el modelo produce análisis etiquetados (patrón, puntuación, justificación) que pueden usarse como corpus supervisado.
- Compatibilidad con proyectos heredados: al ser la generación 3 experimental, mantiene compatibilidad con el backend rewrite y permite reproducir resultados de experimentos anteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos numéricos de rendimiento reportados son del cabezal MTP: teacher-forced top-1 del 72,8 % y accept_proxy del 83,7 % en decodificación especulativa.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8–10 GB solo para pesos (4B × 2 bytes + cabezal MTP de 230 MB), más overhead de contexto KV para 32 768 tokens. En la práctica, se recomienda GPU con al menos 24 GB de VRAM para bf16 con contexto completo.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) para bf16 con contexto moderado.
- En consumer GPU: cabe en RTX 4090 en bf16 con contexto reducido; en GPUs de 12–16 GB sería necesario cuantizar (no se distribuye versión cuantizada en este repositorio).
- Opciones de despliegue: vLLM >= 0.28 (con soporte de MTP para Qwen3.5, según el autor); llama.cpp server (soporta el campo `reasoning_content` para separar análisis y texto); el backend oficial `bei-leng/rewrite` para uso con SillyTavern y API.
- Latencia y throughput: no disponibles. El autor indica que activar decodificación especulativa con el cabezal MTP mejora la velocidad en GPUs de gama baja.
- Parámetros de muestreo recomendados por el autor: `temperature=0.9, top_p=0.95, repetition_penalty=1.05, max_tokens=6144`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-exp-4B | ~4B | 32 768 | Reescritura anti-AIGC en chino | Qwen3.5 (heredada) | Hugging Face, bf16 |
| rewrite2-4b | ~4B | No disponible | Reescritura anti-AIGC (sin CoT) | No disponible | Hugging Face, GGUF |
| Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista | Qwen3.5 | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: el autor no publica métricas comparativas entre rewrite3-exp y rewrite2, ni frente al modelo base.

## Limitaciones y advertencias

- Es una instantánea experimental (exp): el autor indica explícitamente que la versión formal de rewrite3 está próxima y ofrece mejor rendimiento; esta rama no recibirá actualizaciones.
- La tarea de esta versión es "acortamiento": la salida es siempre más corta que la entrada (ratio 0,4–1,0, mediana 0,7). No puede preservar la longitud original.
- Requiere puntuaciones por oración (jevnovel) para funcionar de forma óptima; con todas las anotaciones en `【NA】` la reescritura es menos agresiva.
- El modelo está entrenado y documentado en chino; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación: no documentado explícitamente, pero al ser un modelo de reescritura con CoT, existe riesgo de introducir contenido no presente en el original.
- Sesgos: el corpus de entrenamiento incluye contenido SFW y NSFW de novelas web, lo que puede reflejar sesgos de género, violencia o contenido adulto de esas fuentes.
- Licencia: hereda la del modelo base Qwen3.5; las condiciones comerciales dependen de dicha licencia, no especificada en el repositorio.
- Requiere configurar el system prompt específico del modelo en el backend; usar el prompt de otra versión degrada el resultado.
- El CoT consume entre 3 000 y 4 000 tokens; con `max_tokens` insuficiente solo se obtiene el análisis sin texto reescrito.
- El alcance del recuento de parámetros no está verificado por el autor del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite3-exp-4b-bf16
- Backend oficial de reescritura (GitHub): https://github.com/bei-leng/rewrite
- Modelo evaluador jevnovel (0.8B, fp8): https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Generación anterior (rewrite2-4b, GGUF): https://huggingface.co/beileng/rewrite2-4b-gguf
