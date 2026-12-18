# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp es una cuantización nativa en formato oMLX oQ4e del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, que a su vez deriva del Mistral Large 5 / NemoChonk Nano 95B-A7B Preview de Mistral AI. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos por token, equipado con un codificador de visión Pixtral de 30 capas y un cabezal especulativo nativo Lightning MTP de profundidad 3.

La ficha corresponde a una cuantización de 4 bits (oQ4e) orientada a Apple Silicon, que preserva los 512 expertos enrutados por capa MoE en su precisión original OCP MXFP4 sin recuantizarlos, mantiene el tronco denso en precisión mixta calibrada con imatrix y conserva íntegro el codificador de visión y el módulo MTP. El resultado ocupa 54,0 GiB en disco y requiere aproximadamente 58,4 GB de RAM unificada, lo que permite ejecutarlo en Mac de 96 GB o 128 GB.

Su relevancia radica en que ofrece un modelo multimodal de gran escala con ventana de contexto de hasta 262.144 tokens (256K) y decodificación especulativa nativa, ejecutable en hardware de consumo de Apple con velocidades de decodificación de entre 61,7 y 81,1 tokens por segundo. La variante "Uncensored" aplica 72 ediciones residuales en BF16 que eliminan parte de los mecanismos de rechazo del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con codificador de vision Pixtral y cabezal especulativo Lightning MTP; `model_type: mistral_large5` |
| Parametros totales | 95B (segun el nombre del modelo; recuento de parametros no verificado en la informacion disponible) |
| Parametros activos | 7B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 262.144 tokens (256K) |
| Tipos de cuantizacion | oMLX oQ4e (4 bits, `oq_level=4`, `enhanced=True`, `group_size=64`, `dtype=bfloat16`); expertos enrutados en MXFP4 nativo (`group_size=32`, `bits=4`); overrides en 8 bits para `indexer.wq_b`; capas en coma flotante para `w_decay_beta`, `conv1d`, `indexer.wk`, `indexer.weights_proj` |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas) |
| Licencia | Mistral Research License (`license: other`, `license_name: mistral-research`) |
| Formato de pesos | safetensors (12 shards, 54,0 GiB en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 95B de parámetros totales y 7B activos, identificado internamente como `mistral_large5` y perteneciente a la familia Mistral Large 5 / NemoChonk Nano. Cada capa MoE contiene 512 expertos enrutados; la cuantización preserva estos expertos en su precisión original OCP MXFP4 (4 bits, `group_size=32`) sin recuantización, lo que según el autor mantiene la calidad de los expertos sin pérdida. Las capas densas, proyecciones de atención, expertos compartidos y `lm_head` se cuantizan con oQe en precisión mixta guiada por sensibilidad, calibrada con el conjunto `oqe_code_multilingual` (128 muestras × 512 tokens, con una cobertura del 99,84% de expertos: 28.626 de 28.672).

El componente multimodal es un codificador de visión Pixtral de 30 capas con `hidden_size=2048` y un fusionador espacial de parches (spatial patch merger), mantenido a precisión de release. Los prompts de solo texto omiten el codificador de visión sin coste de cómputo adicional. Además, el modelo incorpora un cabezal especulativo nativo Lightning MTP de profundidad 3 (`mtp.*`), que acelera la decodificación mediante borrador secuencial MoE+DSA. La variante "Uncensored" retiene 72 ediciones de escritura residual en BF16 procedentes de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo mediante etiquetas think (`[THINK]...[/THINK]`), con parser integrado en oMLX que separa `reasoning_content` y `content`.
- Comprensión de imágenes y respuesta visual a preguntas (VQA) mediante el codificador Pixtral de 30 capas; los prompts de solo texto omiten el codificador de visión.
- Decodificación especulativa nativa con Lightning MTP (profundidades 2 y 3 configurables), con tasas de aceptación del 58,1% (profundidad 2) y 45,5% (profundidad 3).
- Ventana de contexto de hasta 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Cuantización calibrada con un conjunto multilingüe de código (`oqe_code_multilingual`), lo que sugiere capacidad de generación de código, aunque no se detallan benchmarks específicos.
- Variante "Uncensored" (abliterada) que reduce los mecanismos de rechazo del modelo base.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente en la información disponible.

## Casos de uso

- Asistente de razonamiento local en Mac de 96/128 GB: el modelo puede ejecutarse con oMLX en Apple Silicon con una carga en frío de 8,94 s y decodificación de 61,7–81,1 tok/s, lo que permite un asistente conversacional con modo de pensamiento sin depender de la nube.
- Análisis de documentos largos: con una ventana de 256K tokens, el modelo puede procesar contratos, informes o bases de código extensas en una sola pasada, extrayendo resúmenes o respondiendo preguntas sobre el contenido.
- Respuesta visual a preguntas (VQA) sobre imágenes: el codificador Pixtral de 30 capas permite identificar colores, formas y contenido de imágenes; en el ejemplo medido, una consulta VQA sobre una imagen de 336×336 se resolvió en 2,34 s (68 tokens generados).
- Generación de código asistida: la calibración con `oqe_code_multilingual` y el modo de razonamiento con etiquetas think lo hacen adecuado para tareas de programación con temperatura recomendada de 0,3, aunque no hay benchmarks públicos de código en la información disponible.
- Investigación sobre modelos sin censura: la variante abliterada (72 ediciones residuales en BF16) permite estudiar el comportamiento de modelos con mecanismos de rechazo reducidos en entornos de investigación controlados.
- Despliegue de inferencia multimodal en hardware Apple: al requerir ~58,4 GB de RAM unificada, es una opción viable para prototipos y demos locales en Mac de gama alta sin GPU dedicada.
- Evaluación de decodificación especulativa: el módulo MTP nativo permite medir y comparar tasas de aceptación y throughput en configuraciones de profundidad 2 y 3 sobre el mismo checkpoint.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M5 Max con 128 GB de RAM, sobre `jundot/omlx` `main` (commit `89611ae`) y `mlx 0.32.5`:

| Modo | Velocidad de decodificacion | Memoria pico | Notas |
|---|---:|---:|---|
| Decodificacion greedy (MTP desactivado) | 61,7 – 62,5 tok/s | 58,74 GB | Razonamiento nativo con etiquetas think verificado |
| Lightning MTP (profundidad 2) | 81,1 tok/s | 58,83 GB | Tasa de aceptacion del 58,1%, media de 2,15 tok/paso |
| Lightning MTP (profundidad 3) | 77,8 tok/s | 58,83 GB | Tasa de aceptacion del 45,5%, media de 2,37 tok/paso |
| Vision VQA (imagen 336×336) | 2,34 s totales (68 tok) | 58,8 GB | Identificacion correcta de color y forma con etiquetas think |

- Tiempo de carga del checkpoint: 8,94 s (carga en frío en memoria unificada).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: ~58,4 GB de RAM activa con visión y MTP activados; 58,74–58,83 GB de memoria pico medida en Apple M5 Max.
- Tamaño en disco: 54,0 GiB (12 shards safetensors).
- Hardware objetivo: Apple Silicon con 96 GB o 128 GB de memoria unificada (Mac de gama alta). Existe una variante oQ3h-mtp de 3 bits orientada a Mac de 64 GB (en proceso de subida, según el autor).
- No se documenta compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) ni con CUDA; el formato oMLX está orientado a Apple Silicon.
- Opciones de despliegue: oMLX (`jundot/omlx` desde `main`, commit `89611ae` / PR `#6567` o posterior), con `omlx serve --model-dir ./models --port 8000`. Existe un checkpoint de solo texto para `ml-explore/mlx-lm` (PR `#2203`, `model_type: "nemochonk"`) en el repositorio NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP.
- Latencia y throughput: decodificación de 61,7–81,1 tok/s; carga en frío de 8,94 s; VQA de 336×336 en 2,34 s.
- Ajustes recomendados: `temperature` de 0,3 (código/razonamiento) a 0,7 (chat general), `max_context` hasta 262.144, `mtp_enabled: true`, `mtp_draft_tokens: 2` para máximo throughput en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp (este) | 95B totales / 7B activos (no verificado) | 256K | 61,7–81,1 tok/s en M5 Max; 58,4 GB RAM | Mistral Research | Hugging Face (dsif2012) |
| NemoChonk-Nano-95B-A7B-Uncensored-oQ3h-mtp | 95B totales / 7B activos (no verificado) | No disponible | No disponible | Mistral Research | Anunciado como "uploading" por el autor |
| NemoChonk-Nano-95B-A7B-Uncensored (base sin cuantizar) | 95B totales / 7B activos (no verificado) | No disponible | No disponible | Mistral Research | Hugging Face (OpenUncensored) |
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP (solo texto) | 95B totales / 7B activos (no verificado) | No disponible | No disponible | Mistral Research | Hugging Face (dsif2012) |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a modelos de otros autores; la comparativa se limita a variantes de la misma familia.

## Limitaciones y advertencias

- Licencia Mistral Research: el uso comercial puede estar restringido; es necesario revisar el archivo `LICENSE.md` del repositorio antes de cualquier despliegue en producción.
- Variante "Uncensored" (abliterada): las 72 ediciones residuales que reducen los mecanismos de rechazo pueden aumentar el riesgo de generar contenido inapropiado o no filtrado; no es adecuada para aplicaciones orientadas al público sin capas adicionales de moderación.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni benchmarks de calidad; el modelo puede generar información incorrecta con aparente seguridad.
- Idiomas soportados no documentados: no hay lista oficial de idiomas; la calibración usa un conjunto multilingüe de código, pero se desconoce el rendimiento real en castellano u otros idiomas.
- Dependencia de hardware Apple Silicon: el formato oQ4e y la librería oMLX están orientados a Apple Silicon; no hay soporte documentado para CUDA ni para GPUs NVIDIA.
- Requisitos de memoria elevados: ~58,4 GB de RAM unificada excluye Mac de 64 GB o menos (salvo con la variante oQ3h-mtp, aún no disponible).
- Dependencia de versiones concretas: requiere `jundot/omlx` desde `main` (commit `89611ae` / PR `#6567` o posterior); versiones anteriores pueden no cargar el modelo.
- Recuento de parámetros no verificado: los 95B/7B provienen del nombre del modelo y no de un recuento verificado; no deben inferirse tamaños de pesos o VRAM a partir de esa cifra.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: comunidad muy reducida, sin validación independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint de solo texto para mlx-lm: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Repositorio oMLX: https://github.com/jundot/omlx
- PR de mlx-lm relacionado: https://github.com/ml-explore/mlx-lm/pull/2203
