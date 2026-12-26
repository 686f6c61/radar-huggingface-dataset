# mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-APEX-GGUF es una colección de cuantizaciones GGUF publicada por mudler (equipo de LocalAI) sobre el checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante sin filtros de rechazo del modelo Qwen4-35B-A3B. El checkpoint base es un transformer MoE (mixture-of-experts) multimodal con capacidades de imagen-a-texto, y el paquete repackaging conserva la interfaz `image-text-to-text` mediante un proyector multimodal separado (`mmproj`, BF16, 0,90 GB).

El valor diferencial de esta publicación no es el modelo en sí, sino el método APEX: un esquema de cuantización mixta que asigna precisión por rol de tensor y por capa en lugar de aplicar un único formato global. Se ofrecen siete variantes con distintos compromisos de tamaño y fidelidad, desde 26,85 GB (I-Mini) hasta 38,01 GB (Balanced), más un bloque MTP (multi-token prediction) cuantizado a Q8_0.

Es relevante ahora porque permite ejecutar un MoE de la clase 35B activos sobre hardware de consumo y de gama profesional con llama.cpp, sin depender de inferencia en la nube, y porque el autor documenta explícitamente los límites de la cuantización (divergencia KL medida sólo sobre el modelo base, no sobre esta variante). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) multimodal, con atención lineal en algunas capas y bloque MTP (`blk.40`) |
| Parámetros totales | 56.376.690.560 (metadatos del Hub); la nomenclatura del repo indica 35B totales y ~3B activos |
| Parámetros activos | ~3B (según el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF: Q5_K, IQ4_XS, Q3_K, IQ3_S, IQ3_XXS, IQ2_S, Q4_K, Q6_K, Q8_0, F16 (asignación mixta por tensor/capa, método APEX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del checkpoint base no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia Qwen4 con decodificación autoregresiva, capas de atención estándar combinadas con proyecciones de atención lineal, y un bloque adicional de predicción multi-token (`blk.40`) que contiene seis tensores `nextn` (`eh_proj`, `hc_head_down`, `hc_head_up` y tres matrices de mezcla/expertos). El checkpoint tiene 912 tensores en total y una capa `blk.1.ple_conv1d.weight` de cuatro columnas que no admite cuantización imatrix y se mantiene en F16.

El proceso de cuantización APEX asigna precisión según el rol de cada tensor: las proyecciones de atención q/k/v/o y la salida de atención lineal van en Q8_0; la proyección fusionada de atención lineal en Q6_K; los expertos enrutados de las capas intermedias varían entre Q5_K, IQ4_XS, IQ3_S, IQ3_XXS e IQ2_S según el nivel. Las variantes con prefijo `I-` usan estadísticas de calibración imatrix del propio checkpoint (bloques 0-39); el bloque 40 no tiene cobertura imatrix y sus proyecciones `nextn` quedan fijadas en Q8_0. En bloques 9 y 11, uno de cada 256 slots de experto no recibió muestras en las tres matrices de expertos enrutados.

No se documentan en la información disponible datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) del modelo base ni del ajuste "Uncensored".

## Capacidades

- Generación de texto autoregresiva en formato conversacional.
- Razonamiento multimodal imagen-a-texto mediante el proyector `mmproj` opcional.
- Modo de predicción multi-token (bloque `nextn`) para decodificación especulativa dentro de llama.cpp.
- Soporte de conversaciones multi-turno con plantilla de chat (etiquetas think, según la model card).
- Compatible con `endpoints_compatible`, lo que permite servir el modelo como endpoint estilo API.
- Ejecución en CPU y GPU mediante llama.cpp.
- Variante "Uncensored": ausencia de filtros de rechazo en las respuestas del checkpoint base.

## Casos de uso

- Despliegue local en DGX Spark o workstations con ~120 GB de memoria unificada: las variantes Balanced/Q5_K (38 GB) permiten ejecutar el MoE completo en memoria con contexto razonable, sin GPUs de datacenter.
- Asistente conversacional con entrada de imagen: el modelo acepta imágenes junto con texto usando el `mmproj` de 0,90 GB, útil para describir capturas, diagramas o documentos escaneados en local.
- Generación de código en pipelines de desarrollo: el modelo se sirve mediante llama.cpp o endpoints compatibles y puede integrarse en clientes que consumen modelos MoE con baja activación (3B activos), reduciendo coste de cómputo por token.
- Incrustación en aplicaciones de escritorio: las variantes I-Mini (26,85 GB) e I-Compact (29,16 GB) están pensadas para equipos con memoria de gama alta pero sin GPU dedicada, ejecutando en CPU con llama.cpp.
- Investigación académica sobre cuantización: el repo documenta divergencias KL entre recetas (I-Mini 258,3 → 152,3; I-Compact 126,7 → 110,6, en unidades KL×1000), útil como referencia para estudiar el impacto del método APEX en modelos MoE.
- Experimentación con modelos sin alineación estricta: proyectos de investigación que necesitan respuestas no filtradas para análisis de sesgos, seguridad o evaluación de robustez, siempre asumiendo el riesgo ético y legal asociado.
- Servidores locales compatible con endpoint: al marcar `endpoints_compatible`, puede desplegarse en infraestructura LocalAI para dar servicio a herramientas internas que consumen APIs estilo OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint es un preview no evaluado y que no hay resultados de perplejidad, calidad de tareas ni comparativas de velocidad. Los únicos datos numéricos son las divergencias KL frente al modelo BF16, medidas sobre el modelo base Qwen4-35B-A3B (no sobre la variante Uncensored):

| Nivel | Receta anterior | Receta nueva | Cambio |
|---|---:|---:|---:|
| I-Mini | 258,3 (26,2 GB) | 152,3 (26,8 GB) | -41,0 % (IC 95 %: -42,6 a -39,7) |
| I-Compact | 126,7 (29,3 GB) | 110,6 (29,2 GB) | -12,7 % (IC 95 %: -14,6 a -10,9) |

Valores en KL×1000, media geométrica sobre 10 dominios de texto reservado; menor es mejor.

## Requisitos de hardware

- VRAM/memoria estimada: 26,85 GB (I-Mini) a 38,01 GB (Balanced) sólo para los pesos; sumar contexto (KV cache) y buffers de ejecución en llama.cpp.
- GPU recomendadas: NVIDIA H100 o H200 para los niveles mayores con contexto largo; A100 80 GB para variantes Balanced/Quality con margen.
- Memoria unificada: encaja cómodamente en un NVIDIA DGX Spark (122 GB), que el autor cita como su hardware local.
- GPU de consumo: una RTX 4090 (24 GB) o RTX 5090 (32 GB) no puede alojar el modelo completo; sólo sería viable con offloading parcial o en combinación con RAM del sistema.
- CPU: las variantes I-Mini e I-Compact se han probado en CPU con llama.cpp (builds del 21-22 de diciembre de 2026) y producen respuestas coherentes en un prompt determinista.
- Opciones de despliegue: llama.cpp (incluye soporte del bloque `nextn`), LocalAI (proyecto del mismo autor) y cualquier runtime compatible con endpoints cuando se marca la etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles. La model card no publica medidas de velocidad; sólo indica smoke tests.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantizaciones GGUF | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-APEX-GGUF (este) | 56,4B totales (metadatos), ~3B activos según nombre | No disponible | Apache 2.0 | 7 niveles APEX, 26,8-38 GB | Multimodal, bloque MTP, sin benchmarks publicados |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | Apache 2.0 | No (checkpoint safetensors) | Checkpoint base del que deriva este repo |
| Qwen4-35B-A3B (base original) | 35B totales, ~3B activos (según nombre) | No disponible | Apache 2.0 | Disponibles en otros repos, no en esta info | Referencia para las divergencias KL publicadas |
| No disponible | — | — | — | — | No hay otras alternativas comparables documentadas en la información proporcionada |

## Limitaciones y advertencias

- Es un preview no evaluado: no hay benchmarks de calidad, velocidad ni perplejidad publicados; los archivos sólo han pasado smoke tests.
- Las divergencias KL publicadas se midieron sobre el modelo base, no sobre esta variante Uncensored, y sobre builds de estudio con una calibración anterior; los archivos publicados no se volvieron a medir.
- Las variantes I-Mini e I-Compact se reemplazaron el 23 de diciembre de 2026; los usuarios deben comprobar la fecha de descarga y la integridad del hash si dependen de una receta concreta.
- El bloque 40 (MTP) no tiene cobertura imatrix; sus proyecciones `nextn` quedan fijadas en Q8_0/Q4_K, lo que añade tamaño y limita la optimización en ese bloque.
- En los bloques 9 y 11, algunos slots de experto enrutado no recibieron muestras de calibración, lo que puede afectar a la fidelidad de la cuantización en esos tensores.
- Requiere versiones recientes de llama.cpp para aprovechar el bloque `nextn`; el autor no documenta el commit exacto usado en los smoke tests.
- La etiqueta "Uncensored" implica ausencia de filtros de rechazo: riesgo de alucinaciones, respuestas inapropiadas y contenido potencialmente dañino. No es adecuado para producción orientada al usuario final sin moderación adicional.
- No hay información sobre idiomas soportados, longitud de contexto oficial ni sesgos conocidos del checkpoint.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint base de OpenUncensored debe verificarse por separado para confirmar términos equivalentes.
- La conversión de la capa `blk.1.ple_conv1d.weight` a F16 implica mayor huella que su versión hipotética cuantizada; el autor la excluye de imatrix pero no de la matriz.
- El repositorio ocupa 851,5 GB en total: hay que descargar únicamente el archivo del nivel elegido (`Qwen4-35B-A3B-Uncensored-APEX-<tier>.gguf`) y, si se necesitan imágenes, `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf`.

## Enlaces

- Hugging Face: https://huggingface.co/mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Patreon del autor: https://www.patreon.com/cw/mudler
- Buy Me a Coffee del autor: https://buymeacoffee.com/mudler
- GitHub Sponsors del autor: https://github.com/sponsors/mudler
