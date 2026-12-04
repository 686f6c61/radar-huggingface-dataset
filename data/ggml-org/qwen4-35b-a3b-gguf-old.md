# ggml-org/Qwen4-35B-A3B-GGUF-old

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal desarrollado por el equipo Qwen (Alibaba), distribuido en formato GGUF por ggml-org para su uso con llama.cpp y llama.app. Se trata de un modelo híbrido de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, más una tabla adicional de embeddings n-gram por capa de 20.000 millones de parámetros. Acepta entradas de imagen y vídeo, y declara una ventana de contexto nativa de 1.048.576 tokens.

La arquitectura combina 40 capas que alternan tres capas de atención lineal Gated DeltaNet con una capa de Qwen Sparse Attention (QSA), con 256 expertos enrutados (8 activos más 1 compartido) y residuales de hiperconexión de cuatro ramas. Incorpora además una cabeza opcional de decodificación especulativa multi-token (MTP) de una capa, empaquetada como sidecar para no engordar la descarga base.

Esta ficha cubre la variante cuantizada GGUF publicada por ggml-org, cuyo repositorio ocupa 527,3 GB e incluye múltiples niveles de cuantización (BF16, Q8_0, Q6_K, Q4_K_M), el codificador de visión en BF16 y la cabeza MTP opcional. La licencia es Apache 2.0. El modelo base de referencia es Qwen/Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal Gated DeltaNet y Qwen Sparse Attention (QSA), 40 capas |
| Parametros totales | 55.518.065.792 (incluye 20B de embeddings n-gram por capa; 35B en el modelo nominal) |
| Parametros activos | 3B (MoE: 256 expertos enrutados, 8 activos + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (más mmproj BF16 y cabeza MTP en BF16/Q8_0/Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido de 40 capas que alterna tres capas de atención lineal Gated DeltaNet con una capa de Qwen Sparse Attention (QSA). La componente MoE cuenta con 256 expertos enrutados de los que se activan 8 por token, más un experto compartido, y emplea residuales de hiperconexión de cuatro ramas. En la capa 2 se incorpora una tabla de embeddings n-gram por capa de 20.000 millones de parámetros, que en llama.cpp puede mantenerse en disco y leerse bajo demanda con `--lazy-mode auto`, lo que reduce sustancialmente la RAM residente necesaria.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Sí documenta una innovación relevante en el plano de la inferencia: una cabeza MTP de una capa para decodificación especulativa multi-token, activable con `--spec-type draft-mtp --spec-draft-n-max 3`. En las cuantizaciones GGUF, los pesos de hiperconexión (`hc_*`), las proyecciones de compuerta de atención lineal (`ssm_beta`, `ssm_alpha`) y la convolución depthwise PLE (`ple_conv1d`) se mantienen en BF16, lo que según el autor reduce la divergencia KL entre un 25 % y un 29 % con menos del 1 % de sobrecoste de tamaño. Q4_K_M se calibra con una imatrix calculada sobre el modelo BF16.

## Capacidades

- Generación de texto y razonamiento con profundidad configurable mediante `reasoning_effort`: `off`, `low`, `high` (por defecto) o `xhigh`.
- Entrada de imagen y vídeo (pipeline image-text-to-text), con codificador de visión empaquetado como `mmproj` en BF16.
- Conversación multi-turno con ventana de contexto nativa de 1M tokens.
- Decodificación especulativa multi-token opcional mediante cabeza MTP de una capa.
- Modo thinking con parámetros de muestreo recomendados (temp=1.0, top_p=0.95, top_k=20) y modo no-thinking (temp=0.7, top_p=0.80, top_k=20, presence_penalty=1.5).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos con imágenes intercaladas: la ventana de 1M tokens permite ingerir manuales, informes o expedientes completos junto con sus figuras y tablas en una sola pasada, sin trocear el contexto.
- Análisis de vídeo para moderación o etiquetado: el modelo acepta entrada de vídeo además de imagen, lo que habilita pipelines de descripción, clasificación o extracción de eventos sobre clips.
- Asistente conversacional de contexto extendido: útil para atención al cliente o soporte técnico donde el historial de la sesión y la documentación de producto deben convivir en el mismo contexto.
- Despliegue local en hardware de consumo: con Q4_K_M (36 GB de fichero, 21,9 GB residentes) funciona en un Mac de 32 GB gracias a la lectura bajo demanda de la tabla de embeddings n-gram; Q6_K requiere 48 GB y Q8_0 64 GB.
- Razonamiento con coste controlado por consulta: el modo `reasoning_effort` permite apagar el razonamiento (`off`) para tareas simples y elevarlo (`high` o `xhigh`) para problemas complejos, ajustando latencia y tokens generados.
- Generación asistida con decodificación especulativa: en servicios con requisitos de latencia estrictos, la cabeza MTP con `--spec-draft-n-max 3` acelera la generación sin cambiar el modelo base.
- Prototipado e investigación sobre modelos MoE multimodales: la disponibilidad de cuatro niveles de cuantización con métricas de divergencia KL publicadas facilita estudios de compromiso precisión/rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye métricas de fidelidad de cuantización frente al modelo BF16 (20 x 512 tokens):

| Cuantizacion | Divergencia KL | Coincidencia top token | Tamano | RAM residente |
|---|---|---|---|---|
| Q8_0 | 0,0359 | 94,0 % | 59,4 GB | 37,6 GB |
| Q6_K | 0,0479 | 92,9 % | 51,0 GB | 29,2 GB |
| Q4_K_M | 0,1252 | 87,9 % | 36,0 GB | 21,9 GB |
| BF16 | referencia | referencia | 111,1 GB | 70,1 GB |

## Requisitos de hardware

- VRAM/RAM residente estimada: 70,1 GB en BF16, 37,6 GB en Q8_0, 29,2 GB en Q6_K y 21,9 GB en Q4_K_M (cifras del autor para llama.cpp con `--lazy-mode auto`).
- La tabla de embeddings n-gram por capa (14,1 GB en Q4_K_M; 21,8 GB en Q6_K y Q8_0) permanece en disco y se lee bajo demanda, por lo que no computa en la RAM residente.
- Cabe en GPU de consumo: un Mac de 32 GB ejecuta Q4_K_M, uno de 48 GB ejecuta Q6_K y uno de 64 GB ejecuta Q8_0. Para BF16 se necesita al menos 70 GB residentes, lo que exige GPU de datacenter (A100 80 GB, H100) o configuraciones multi-GPU.
- Codificador de visión: 903 MB adicionales en BF16.
- Cabeza MTP opcional: 3,76 GB (BF16), 2,02 GB (Q8_0) o 1,29 GB (Q4_K_M).
- Opciones de despliegue: llama.cpp y llama.app (`llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q6_K`). Otros runners (vLLM, TGI, Ollama) no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP está pensada para reducir la latencia de generación, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; deben evaluarse empíricamente antes de un despliegue en producción.
- Riesgo de alucinación: no cuantificado en la model card; el modo de razonamiento elevado (`xhigh`) incrementa el consumo de tokens y no garantiza por sí solo la veracidad.
- Idiomas soportados: no disponibles, por lo que no puede confirmarse la cobertura multilingüe.
- Tool calling, agentes y otras capacidades no están confirmados en la documentación disponible.
- El repositorio es una variante "old" con 0 descargas y 527,3 GB de tamaño; conviene verificar que es la versión deseada frente a la publicación principal.
- Las cuantizaciones bajas introducen divergencia medible: Q4_K_M coincide con el top token del BF16 en el 87,9 % de los casos, lo que puede afectar a tareas sensibles a la precisión.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B y las condiciones de los pesos originales.
- El rendimiento real depende del runner: las cifras de RAM residente presuponen llama.cpp con `--lazy-mode auto` y lectura bajo demanda de la tabla de embeddings.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.app: https://llama.app
- Imatrix de calibración: imatrix-Qwen4-35B-A3B.gguf (referenciada en la model card dentro del repositorio)
