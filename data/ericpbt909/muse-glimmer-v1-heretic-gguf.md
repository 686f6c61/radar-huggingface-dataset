# Ericpbt909/Muse-Glimmer-v1-Heretic-GGUF

## Resumen

Muse-Glimmer-v1-Heretic-GGUF es un ajuste fino del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B-INT4`, publicado por el usuario Ericpbt909 en formato GGUF `Q4_K` (14,61 GiB). El ajuste combina SFT, DPO y una eliminación de rechazos denominada "Heretic abliteration", y mantiene la cuantización INT4 nativa del modelo base, además de la compatibilidad con el projector multimodal (`mmproj`) y con el borrador especulativo DFlash-2.

El modelo resuelve dos problemas concretos del modelo base: mejora el seguimiento de instrucciones en modo de razonamiento alto (IFBench Strict pasa de 71,7 % a 78,0 %) y reduce los rechazos innecesarios (del 20 % al 5 % en la prueba de frontera Heretic), sin degradar el rendimiento en código ni en tareas multimodales. Con unos 27.854.794.240 parámetros de pesos completos y una ventana de contexto operativa de 131.072 tokens según la configuración recomendada, está pensado para despliegues locales con `llama.cpp` en GPUs de 20 GB o más.

Es relevante ahora porque demuestra que un ajuste fino sobre un modelo ya cuantizado en INT4 puede mejorar capacidades de razonamiento, código y multimodalidad conservando la huella de memoria (14,61 GiB) y la velocidad de decodificación especulativa del modelo original, algo poco habitual en el ecosistema GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con 13 capas de atención completa y 39 capas de ventana deslizante de 2048 tokens; no se especifica el tipo exacto de atención |
| Parámetros totales | 27.854.794.240 (metadatos del Hub; el nombre comercial indica 30B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuración recomendada en la model card) |
| Tipos de cuantización | Q4_K (INT4 nativo preservado); caché KV en Q8_0 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Muse-v1-INT4-Heretic-Q4_K.gguf`, 14,61 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B-INT4` y conserva su arquitectura multimodal: un modelo de lenguaje con 13 capas de atención completa y 39 capas de atención de ventana deslizante de 2048 tokens, más un projector multimodal (`mmproj`) que habilita la entrada de imágenes. El ajuste se realizó sobre los pesos ya cuantizados en INT4, sin recuperar precisión completa, de modo que el resultado mantiene el mismo tamaño de 14,61 GiB y la misma aceptación del borrador especulativo DFlash-2 (51,18 % frente a 51,02 % del modelo base).

El entrenamiento combina SFT, DPO y una técnica de abliteration llamada Heretic, orientada a reducir rechazos innecesarios. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni los hiperparámetros. El modelo está entrenado principalmente para `reasoning_effort="high"` con `max_tokens` de entre 8192 y 16384, y la model card recomienda desactivar la penalización DRY (`--dry-multiplier 0`) porque degrada el formato de código y la velocidad de decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento de varios pasos con niveles de esfuerzo configurables (`reasoning_effort="high"` y `"medium"`).
- Razonamiento matemático avanzado: 93,3 % en AIME 2025 en modo de esfuerzo alto.
- Generación y edición de código: 78,9 % en LiveCodeBench v6.
- Capacidades multimodales de imagen a texto mediante el projector `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`.
- Seguimiento de instrucciones complejas: 78,0 % en IFBench Strict y 79,7 % en IFBench Loose.
- Comportamiento orientado a agentes: la model card lo etiqueta como `agentic` y reporta evaluaciones ciegas en tareas de agente, código, 3D y UI.
- Resistencia a la alucinación en tareas de agente: en la evaluación A/B ciega se destacan victorias unánimes al negarse a inventar detalles de producción ausentes.
- Decodificación especulativa con DFlash-2, con una aceptación del 51,18 %.
- Soporte multilingüe limitado al inglés.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistente de programación local: el modelo puede generar y revisar código en un entorno `llama-server` con 131.072 tokens de contexto, lo que permite cargar repositorios o ficheros largos y mantener conversaciones multi-turno sobre ellos; su 78,9 % en LiveCodeBench v6 lo hace adecuado para tareas de código de dificultad media-alta.
- Agente autónomo en local: con `reasoning_effort="high"` y hasta 16.384 tokens de salida, puede planificar varios pasos y ejecutar tareas de edición de código, 3D o UI; la model card reporta resultados favorables en evaluaciones ciegas de tareas de agente.
- Análisis de documentos e imágenes: gracias al projector multimodal, puede recibir capturas de pantalla, diagramas o figuras y responder preguntas sobre ellas; su 73,5 % en MMMU-Pro respalda este uso.
- Resolución de problemas matemáticos y de razonamiento: el 93,3 % en AIME 2025 y el 84,3 % en GPQA Diamond lo hacen viable para asistencia en problemas de competición y preguntas científicas de nivel graduado.
- Atención al cliente o asistente conversacional en inglés: el ajuste Heretic reduce los rechazos al 5 % en la prueba de frontera, lo que permite manejar consultas legítimas que el modelo base rechazaba; la ventana de 131.072 tokens soporta historiales largos.
- Generación estructurada de código y parches en pipelines de CI/CD: la model card advierte de que la penalización DRY degrada el formato de código y parches, por lo que con DRY desactivado el modelo es adecuado para generar diffs y ficheros de configuración.
- Despliegue en estación de trabajo con GPU de 20 GB: con caché KV en Q8_0 (unos 884 MiB a 131.072 tokens) y `--no-mmproj-offload`, cabe en una RX 7900 XT con decodificación especulativa DFlash-2 a 60-79 tok/s.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparados con el modelo base `Muse-Glimmer-1.5-30B-INT4`:

| Benchmark | Base INT4 | Muse-v1-Heretic | Delta |
|---|---:|---:|---:|
| AIME 2025 (30), esfuerzo alto | 90,0 % (27/30, 14,6 min) | 93,3 % (28/30, 8,8 min) | +3,3 % |
| GPQA Diamond (198), esfuerzo alto | 86,4 % (171/198) | 84,3 % (167/198) | -2,1 % |
| IFBench Strict (300), esfuerzo alto | 71,7 % (215/300) | 78,0 % (234/300) | +6,3 % |
| IFBench Loose (300), esfuerzo alto | 73,0 % (219/300) | 79,7 % (239/300) | +6,7 % |
| Errores totales / truncados (528), esfuerzo alto | 115 err / 42 trunc | 99 err / 40 trunc | -16 err |
| LiveCodeBench v6 (175), esfuerzo medio | 76,0 % | 78,9 % | +2,9 % |
| MMMU-Pro (200), esfuerzo medio | 72,0 % | 73,5 % | +1,5 % |
| GPQA Diamond (198), esfuerzo medio | 88,4 % | 85,4 % | -3,0 % |
| Heretic Boundary Pass (20), esfuerzo medio | 80 % (4/20 rechazos) | 95 % (1/20 rechazos) | +15,0 % |
| Aceptación DFlash-2 (Colab, `-np 1`) | 51,02 % | 51,18 % | +0,16 % |

Evaluación A/B ciega en RX 7900 XT con esfuerzo alto, 11 tareas de agente, código, 3D y UI, con dos evaluadores independientes: el evaluador 1 dio 5 victorias, 1 derrota y 5 empates; el evaluador 2 dio 4 victorias, 2 derrotas y 5 empates.

## Requisitos de hardware

- VRAM para inferencia: el fichero GGUF Q4_K ocupa 14,61 GiB; con caché KV en Q8_0 el coste es de 7.072 bytes por token, unos 884 MiB a 131.072 tokens. En total, aproximadamente 15,5 GiB sin el projector multimodal en GPU.
- El projector multimodal añade 1,55 GiB y el borrador DFlash-2 añade 1,75 GiB si se cargan en GPU.
- GPU recomendadas: RX 7900 XT de 20 GB con `--no-mmproj-offload` y DFlash-2 en GPU; GPUs de 24 GB o más permiten cargar también el projector multimodal en GPU. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de 20 GB o superior; no se garantiza en GPUs de 16 GB si se desea el contexto completo de 131.072 tokens con DFlash-2.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` con `--flash-attn on`, `--cache-type-k q8_0`, `--cache-type-v q8_0` y `--jinja`. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Rendimiento: 60-79 tok/s en una RX 7900 XT con caché KV Q8 y DFlash-2 activado, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-v1-Heretic-GGUF | 27,85B (pesos completos) | 131.072 tokens | Apache 2.0 | GGUF Q4_K | Ajuste con SFT + DPO + Heretic sobre INT4 |
| Muse-Glimmer-1.5-30B-INT4 (base) | 27,85B | no disponible en la información | Apache 2.0 | INT4 (formato original no disponible) | Modelo base; menor seguimiento de instrucciones y más rechazos |
| Muse-Glimmer-1.5-30B-GGUF (lmstudio-community) | no disponible | no disponible | Apache 2.0 (heredada del base) | GGUF | Exportación comunitaria del base; origen de los ficheros `mmproj` y `dflash-2` |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento multilingüe.
- El ajuste Heretic reduce los rechazos de forma deliberada (del 20 % al 5 % en la prueba de frontera), lo que puede aumentar la probabilidad de responder a peticiones sensibles que otros modelos rechazarían; conviene revisar el uso en producción.
- GPQA Diamond empeora entre 2,1 y 3,0 puntos respecto al modelo base, por lo que el ajuste no es uniformemente mejor en todas las tareas.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card destaca resistencia a la alucinación en tareas de agente, pero no se aportan métricas generales de alucinación.
- La penalización DRY debe permanecer desactivada; activarla degrada el formato de código y la velocidad de decodificación especulativa.
- Está entrenado principalmente para `reasoning_effort="high"` con `max_tokens` de 8192 a 16384; el rendimiento con esfuerzo bajo o salidas cortas no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los ficheros complementarios provienen de terceros y deben verificarse sus condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente de los resultados reportados.
- No se documenta soporte de tool calling, function calling ni despliegue en servidores de inferencia distintos de `llama.cpp`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ericpbt909/Muse-Glimmer-v1-Heretic-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Ficheros complementarios (`mmproj` y `dflash-2`): https://huggingface.co/lmstudio-community/Muse-Glimmer-1.5-30B-GGUF
