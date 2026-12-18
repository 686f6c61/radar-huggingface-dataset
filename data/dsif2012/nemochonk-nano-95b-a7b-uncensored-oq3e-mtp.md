# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp es una cuantización nativa de 3 bits en formato oMLX oQ3e del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview (familia Mistral Large 5 / NemoChonk Nano). Lo publica el usuario dsif2012 en Hugging Face y está pensado específicamente para ejecutarse en Macs con Apple Silicon de 64 GB de memoria unificada.

El checkpoint conserva el codificador visual Pixtral completo (torre de 30 capas), la cabeza nativa de decodificación especulativa Lightning MTP con profundidad 3 y las 72 ediciones de residual-writer en BF16 que caracterizan a la variante "uncensored" (abliterated). La cuantización se calibró con el conjunto oqe_code_multilingüe (128 × 512 muestras, 99,84 % de cobertura de expertos) y se aplicó un refinamiento Gram por capa sobre las 28 capas MoE.

Su relevancia radica en que permite ejecutar un modelo multimodal de arquitectura MoE de gran tamaño (denominación 95B-A7B) en hardware de consumo Apple con un peso en disco de 47,0 GiB y un uso de RAM activa de unos 50 GB con visión y MTP habilitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador visual Pixtral y cabeza MTP (modelo base Mistral Large 5 / NemoChonk Nano) |
| Parametros totales | 95B (según denominación del modelo; recuento sin verificar) |
| Parametros activos | 7B (según denominación A7B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (oQ3e, cuantización nativa oMLX con refinamiento Gram por capa) |
| Idiomas soportados | no disponible |
| Licencia | mistral-research (hereda de mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Formato de pesos | safetensors (formato nativo oMLX, librería omlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 28 capas MoE, denominado NemoChonk Nano 95B-A7B dentro de la familia Mistral Large 5. Incorpora un codificador visual Pixtral de 30 capas para entrada image-text-to-text y una cabeza nativa Lightning MTP de profundidad 3 para decodificación especulativa. La variante "uncensored" aplica 72 ediciones de residual-writer en BF16 (abliteración) sobre el modelo original.

Esta cuantización concreta se generó con oMLX oQ3e: calibración mediante imatrix con el dataset oqe_code_multilingüe (128 × 512 muestras, cubriendo 28.626 de 28.672 expertos, un 99,84 %) seguida de refinamiento Gram por capa en las 28 capas MoE. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el codificador Pixtral de 30 capas.
- Razonamiento paso a paso con modo de pensamiento (etiquetas think), verificado en pruebas aritméticas del autor.
- Decodificación especulativa nativa mediante cabeza Lightning MTP de profundidad 3.
- Comportamiento "uncensored" (abliterated): el autor reporta respuestas limpias en prompts de seguridad y CTF.
- Capacidades multilingües: no disponibles de forma explícita, aunque el dataset de calibración se denomina multilingüe.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imágenes y texto en un Mac de 64 GB con unos 50 GB de RAM activa, lo que permite flujos de preguntas y respuestas sobre capturas, documentos escaneados o diagramas sin depender de la nube.
- Análisis de documentos técnicos con imágenes: gracias al codificador Pixtral de 30 capas, se pueden extraer descripciones de gráficos, tablas o figuras en informes y combinarlas con razonamiento textual en la misma conversación.
- Razonamiento matemático asistido: el modo de pensamiento con etiquetas think permite resolver operaciones paso a paso (el autor verificó 37 * 43 + 19 = 1610), útil en herramientas educativas o de cálculo explicado.
- Investigación en seguridad ofensiva y CTF: la variante abliterated está pensada para prompts de seguridad y CTF sin rechazos, adecuada en entornos de laboratorio y formación en ciberseguridad.
- Generación de código y refinamiento multilingüe: la calibración con oqe_code_multilingüe sugiere buen comportamiento en tareas de código; puede usarse como asistente de programación local en entornos Apple Silicon.
- Evaluación de cuantizaciones: este checkpoint sirve como referencia para comparar oQ3e frente a oQ4e y oQ2e de la misma familia en términos de calidad y consumo de memoria.
- Prototipado de agentes multimodales en local: con MTP activado se reduce la latencia de generación, lo que facilita iterar sobre pipelines de visión y lenguaje sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de ejecución en Apple M5 Max de 128 GB con omlx main (commit 89611ae) y mlx 0.32.5:

| Metrica | Valor |
|---|---|
| Tiempo de carga en frio | 7,93 s |
| Memoria activa (VLM + MTP) | 49,98 GB (pico 50,29 GB) |
| Memoria activa (solo texto + MTP) | 46,64 GB |
| Memoria activa (solo texto, MTP desactivado) | 44,83 GB |
| Tamano en disco | 47,0 GiB (50,0 GB en el repo) |
| Prueba aritmetica con modo think | 37 * 43 + 19 = 1610 (correcto) |

## Requisitos de hardware

- VRAM/RAM estimada: unos 50 GB de RAM activa con visión y MTP; 46,64 GB en modo solo texto con MTP; 44,83 GB en solo texto sin MTP.
- Hardware objetivo: Macs Apple Silicon de 64 GB de memoria unificada (el autor indica que también funciona en configuraciones más ligeras desactivando visión y MTP al cargar).
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato oMLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: no aplica en el formato publicado; requiere Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: omlx (requiere jundot/omlx desde main, commit 89611ae / PR #6567 o posterior) mediante `omlx serve --model-dir ./models --port 8000`. Existe una variante pure-text en formato MLX MXFP4/MXFP8/MTP para ml-explore/mlx-lm#2203.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de carga en frío (7,93 s).

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano en disco | RAM activa (VLM + MTP) | Mac objetivo | Licencia |
|---|---|---:|---:|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp | oQ4e | 54,0 GiB | ~58,4 GB | 96 / 128 GB | mistral-research |
| NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp (este) | oQ3e | 47,0 GiB | ~50,0 GB | 64 GB | mistral-research |
| NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp | oQ2e | en progreso | no disponible | 48 / 32 GB | mistral-research |

Como referencia de la misma categoría, el modelo base sin cuantizar es OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview), del que no se dispone de especificaciones detalladas de tamaño en disco ni benchmarks en la información proporcionada.

## Limitaciones y advertencias

- La licencia mistral-research restringe el uso comercial; es necesario revisar LICENSE.md antes de cualquier despliegue en producción.
- La variante "uncensored" (abliterated) elimina mecanismos de rechazo, por lo que puede generar contenido sensible o inapropiado; requiere filtros y supervisión en aplicaciones expuestas a usuarios.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- El recuento de parámetros (95B totales / 7B activos) no está verificado; no debe inferirse VRAM a partir de él.
- La cuantización de 3 bits puede degradar la calidad frente al modelo en BF16; el autor no publica comparativas de perplejidad ni benchmarks de calidad.
- El despliegue depende de una versión concreta de omlx (main, commit 89611ae o posterior); versiones anteriores pueden no cargar el modelo.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante oQ4e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Variante pure-text MLX: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Repositorio oMLX: https://github.com/jundot/omlx
- PR mlx-lm relacionado: https://github.com/ml-explore/mlx-lm/pull/2203
