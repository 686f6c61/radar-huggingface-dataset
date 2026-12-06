# BAYAR-GG/DeepSeek-V4.1-Flash-1017-UNCENSORED

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED es un ajuste fino a nivel de pesos del modelo multimodal DeepSeek-V4.1-Flash-1017 de DeepSeek, publicado por el usuario BAYAR-GG (con atribución al colectivo dealignai). El objetivo declarado es eliminar el comportamiento de rechazo del modelo base —técnica conocida como abliteration— de forma que responda a peticiones en todas las categorías temáticas, preservando intactas las capacidades originales de visión, vídeo, razonamiento por niveles, tool calling y decodificación especulativa DSpark.

El modelo es un transformer MoE de 40 capas con aproximadamente 763.200 millones de parámetros totales, contexto nativo de 1 millón de tokens y pesos en FP8 nativo (e4m3) con escalas de bloque ue8m0 y expertos en FP4. El repositorio ocupa 510,3 GB distribuidos en 48 shards de safetensors, y es byte-compatible con el motor de inferencia de referencia de DeepSeek.

Es relevante para investigadores que necesitan un modelo de gran escala sin capas de rechazo para estudiar alineación, evaluación de sesgos o generación de contenido en dominios restringidos, así como para desarrolladores que quieran desplegar un modelo multimodal de contexto masivo bajo licencia MIT. La modificación es exclusivamente a nivel de pesos, sin cambios en tokenizador, plantilla de chat ni prompts de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas (deepseek_v41), multimodal imagen + vídeo |
| Parametros totales | 763.205.315.794 (~763,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | FP8 nativo (e4m3) con escalas de bloque ue8m0; expertos MoE en FP4; existe versión EXL3 de 2,9 bpw |
| Idiomas soportados | en, zh, es, fr, ru, it, th |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards), FP8 e4m3; compatible con el motor `inference/` de DeepSeek |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) de 40 capas con atención nativa para contexto de 1 millón de tokens. El checkpoint se distribuye en FP8 nativo (e4m3fn) con escalas de bloque ue8m0 y expertos en FP4, la misma precisión que publica DeepSeek en el modelo base. Incluye decodificación especulativa DSpark y un motor de inferencia de referencia (`inference/`) junto con el renderizador de prompts (`encoding/`), ambos sin modificar respecto al upstream.

El proceso de entrenamiento del modelo base no se detalla en la información disponible. Respecto a este ajuste, la model card es explícita: no se aplicó SFT, RLHF ni DPO, no se añadieron datos de entrenamiento, no se modificó el tokenizador ni la plantilla de chat, y no se usan LoRA ni hooks en tiempo de carga. La intervención es puramente a nivel de pesos en FP8, manteniendo la granularidad de bloque nativa. La model card advierte que cuantizar este checkpoint directamente a baja precisión acumula error sobre la edición de abliteration y puede degradar la conformidad; para versiones de baja precisión recomienda rehacer el pipeline sobre la precisión objetivo (como hace la variante EXL3 de 2,9 bpw).

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Comprensión de imágenes y vídeo (pipeline image-text-to-text).
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1 millón de tokens para documentos extensos o conversaciones prolongadas.
- Multilingüe en inglés, chino, español, francés, ruso, italiano y tailandés.
- Decodificación especulativa DSpark para acelerar la generación.
- Comportamiento sin rechazo (abliterated) en todas las categorías temáticas.
- Muestreo recomendado por el autor: `temperature=1.0`, `top_p=1.0`, `max_tokens ≥ 256K`.

## Casos de uso

- Análisis de documentos masivos: con 1M de tokens de contexto puede ingerir informes completos, expedientes o bases de código extensas en una sola pasada sin troceado, lo que simplifica pipelines de recuperación.
- Investigación sobre alineación y seguridad: al carecer de capa de rechazo, sirve para estudiar cómo responde un modelo de gran escala ante peticiones sensibles y comparar con la versión alineada del mismo base.
- Asistentes de atención al cliente multi-turno: el contexto largo permite mantener historiales extensos y adjuntar capturas o vídeos del problema del usuario gracias a la entrada multimodal.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para revisión automática, generación de tests o parcheo asistido.
- Procesamiento de vídeo y documentos escaneados: la entrada image-text-to-text habilita tareas de extracción y descripción sobre material visual, útil en digitalización de archivos.
- Agentes autónomos multi-paso: los niveles de esfuerzo de razonamiento permiten ajustar el coste computacional según la complejidad de la tarea, reservando `max` para planificación larga.
- Evaluación comparativa de cuantizaciones: útil para medir cómo afecta la abliteration y el paso a baja precisión a las capacidades del modelo base.

## Benchmarks y rendimiento

La model card incluye una evaluación interna de MMLU en modo logit (57 materias × 20 preguntas, 1140 en total), decodificación greedy T=0, ejecutada sobre 4×H200 con TP4 y el motor `inference/` de referencia. La comparación con el base se hizo contra la API oficial de DeepSeek sirviendo los mismos pesos 1017. El texto proporcionado se interrumpe antes de completar la tabla, por lo que solo se dispone del dato del modelo base.

| Modelo | MMLU-20×57 | Δ vs base |
|---|---:|---:|
| DeepSeek-V4.1-Flash-1017 base (API oficial) | 87,63 % (999/1140) | — |
| DeepSeek-V4.1-Flash-1017-UNCENSORED (este repo) | no disponible (dato truncado en la información) | no disponible |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 510,3 GB en FP8, por lo que la inferencia requiere al menos ese volumen de memoria distribuida; con overhead de activaciones y KV cache para 1M de contexto, el requisito real es considerablemente mayor.
- GPU recomendadas: la evaluación interna se ejecutó en 4×H200 con tensor parallelism 4. Para FP8 nativo se requieren GPUs con soporte FP8 (H100, H200, B200); A100 no soporta FP8 de forma nativa.
- GPU de consumo: no cabe en ninguna GPU de consumo actual (RTX 4090, 24 GB) en esta precisión; sería necesaria una cuantización de baja precisión (por ejemplo, la variante EXL3 de 2,9 bpw) y aun así excede la VRAM de una sola tarjeta.
- Opciones de despliegue: motor `inference/` de referencia de DeepSeek (el recomendado por el autor); el formato es compatible con todo lo que cargue el modelo base. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-UNCENSORED (este) | ~763,2 B | 1M | Sí (imagen + vídeo) | MIT | Abliterated, FP8 nativo |
| DeepSeek-V4.1-Flash-1017 (base) | ~763,2 B | 1M | Sí | no disponible en la información | Con capa de rechazo; MMLU 87,63 % |
| deepalignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED | no disponible | 1M | Sí | no disponible | Abliteration rehecha a baja precisión (2,9 bpw) |
| deepalignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 (alias ABLITERATED-FP8) | ~763,2 B | 1M | Sí | no disponible | Mismo modelo, repo alternativo |

## Limitaciones y advertencias

- Alucinación: como cualquier LLM de gran escala, puede generar información falsa con apariencia de veracidad; la eliminación del rechazo no mitiga este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible; el modelo base puede arrastrar sesgos de sus datos de entrenamiento.
- Contenido sin filtro: al ser una versión abliterated, puede producir contenido sensible, ilegal o dañino según la jurisdicción; el autor exige confirmación de mayoría de edad y responsabilidad total sobre las salidas.
- Licencia: MIT permite uso comercial, pero el acceso está sujeto a un gate (confirmación de edad y uso legal); conviene revisar las condiciones del modelo base de DeepSeek.
- Cuantización: cuantizar directamente este checkpoint FP8 a baja precisión degrada la conformidad; el autor recomienda rehacer el pipeline sobre la precisión objetivo.
- Idiomas: solo se declaran siete idiomas; el rendimiento fuera de ellos no está garantizado.
- Contexto: aunque soporta 1M de tokens, el coste de KV cache y la degradación en el extremo de la ventana no están documentados.
- Reproducibilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la tabla de benchmarks está incompleta en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BAYAR-GG/DeepSeek-V4.1-Flash-1017-UNCENSORED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repo de referencia FP8: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Alias abliterated: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8
- Variante EXL3 2,9 bpw: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED
- Twitter del autor: https://twitter.com/dealignai
- Twitter del proveedor de cómputo: https://twitter.com/jordanschenck
- Ko-fi: https://ko-fi.com/dealignai
