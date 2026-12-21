# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp es una cuantización nativa en formato oMLX oQ4e del modelo multimodal NemoChonk-Nano-95B-A7B, derivado de Mistral Large 5 / NemoChonk Nano 95B-A7B y publicado por el usuario dsif2012. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 95.000 millones de parámetros totales y 7.000 millones activos, equipado con un codificador visual Pixtral de 30 capas y un cabezal especulativo Lightning MTP de profundidad 3. La variante "Uncensored" incorpora 72 ediciones residuales en BF16 procedentes de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, orientadas a eliminar los mecanismos de rechazo del modelo base.

La relevancia de esta ficha radica en que el checkpoint está optimizado específicamente para Apple Silicon mediante la librería oMLX, con un tamaño en disco de 54,0 GiB y un consumo de memoria activa de 58,4 GB, lo que permite ejecutar un modelo de 95B parámetros en Macs de 96 o 128 GB de memoria unificada. Preserva los 512 expertos enrutados por capa en precisión MXFP4 original y mantiene intacto el codificador de visión, habilitando tareas de image-text-to-text con decodificación especulativa que alcanza 81,1 tok/s en un Apple M5 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (model_type: mistral_large5) con codificador visual Pixtral de 30 capas y cabezal especulativo Lightning MTP de profundidad 3 |
| Parametros totales | 95B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | Hasta 262.144 tokens (256K), según ajustes recomendados |
| Tipos de cuantizacion | oQ4e (oQ level 4, enhanced, group_size=64, bfloat16) con expertos enrutados en MXFP4 nativo (group_size=32, 4 bits) e indexer.wq_b en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Mistral Research License (mistral-research) |
| Formato de pesos | Safetensors (12 shards, 54,0 GiB) + config.json, tokenizer.json, chat_template.jinja, preprocessor_config.json, processor_config.json, oq_imatrix_report.json |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de tipo transformer con 512 expertos enrutados por capa, todos ellos preservados en precisión OCP MXFP4 original sin recuantización. Las capas densas, proyecciones de atención, expertos compartidos y el lm_head emplean cuantización oQe de precisión mixta guiada por sensibilidad, calibrada con el conjunto oqe_code_multilingual (128 muestras × 512 tokens, con una cobertura de expertos del 99,84%, 28.626 de 28.672). Se mantienen en punto flotante los parámetros w_decay_beta, conv1d, indexer.wk e indexer.weights_proj.

El componente multimodal integra un codificador visual Pixtral completo de 30 capas con hidden_size=2048 y un fusionador espacial de parches, conservado a la precisión de la versión original; las peticiones puramente textuales omiten el codificador visual sin coste de cómputo. El cabezal especulativo Lightning MTP de profundidad 3 permite decodificación especulativa secuencial MoE+DSA. La variante Uncensored retiene las 72 ediciones residuales en BF16 del modelo base OpenUncensored. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento nativo mediante etiquetas think.
- Comprensión de imágenes y respuesta a preguntas visuales (pipeline image-text-to-text) con codificador Pixtral de 30 capas.
- Generación de código y matemáticas (el autor recomienda temperatura 0,3 para coding y razonamiento).
- Decodificación especulativa mediante Lightning MTP con profundidades configurables (2 o 3 tokens de borrador).
- Procesamiento de contexto largo de hasta 256K tokens.
- Conversación multiturno con plantilla de chat incluida (chat_template.jinja).
- Variante "uncensored" con los mecanismos de rechazo atenuados mediante ablación.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están declarados).

## Casos de uso

- Asistente de programación local en Mac: con temperatura 0,3 y contexto de hasta 256K tokens, el modelo puede analizar repositorios completos y generar código en un flujo de trabajo sin conexión a la nube, aprovechando la decodificación especulativa para reducir la latencia.
- Análisis de documentos con imágenes: el codificador Pixtral permite extraer información de capturas, diagramas o documentos escaneados, con un tiempo medido de 2,34 s para una VQA de 336×336 píxeles en M5 Max.
- Investigación en seguridad y alineamiento: la variante ablacionada permite estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados de laboratorio.
- Prototipado de agentes multimodales: la ventana de 256K tokens y el modo de razonamiento con etiquetas think facilitan tareas de razonamiento multi-paso sobre contexto extenso.
- Evaluación de cuantización oMLX: el checkpoint sirve como referencia para medir el impacto de oQ4e frente a oQ3e y oQ2e en la misma familia, con tamaños de 54,0, 47,0 y 36,0 GiB respectivamente.
- Despliegue en estaciones de trabajo Apple Silicon: con 58,4 GB de memoria activa, encaja en Macs de 96 o 128 GB para servir inferencia local mediante omlx serve en el puerto 8000.
- Generación de documentación técnica multilingüe: aunque los idiomas no están declarados, la calibración con oqe_code_multilingual sugiere cobertura de código y texto en varios idiomas.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Apple M5 Max con 128 GB de memoria unificada, usando jundot/omlx main (commit 89611ae) y mlx 0.32.5:

| Modo | Velocidad de decodificación | Memoria pico | Notas |
|---|---:|---:|---|
| Decodificación greedy (MTP desactivado) | 61,7 – 62,5 tok/s | 58,74 GB | Razonamiento nativo con etiquetas think verificado |
| Lightning MTP (profundidad 2) | 81,1 tok/s | 58,83 GB | Tasa de aceptación del 58,1%, media de 2,15 tok/paso |
| Lightning MTP (profundidad 3) | 77,8 tok/s | 58,83 GB | Tasa de aceptación del 45,5%, media de 2,37 tok/paso |
| VQA con visión (imagen 336×336) | 2,34 s totales (68 tokens) | 58,8 GB | Identificación correcta de color y forma con etiquetas think |

Tiempo de carga del checkpoint: 8,94 s en carga en frío a memoria unificada. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 58,4 GB de memoria activa (VLM + MTP) para la variante oQ4e; 50,0 GB para oQ3e; 38,7 GB para oQ2e.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 o 128 GB para oQ4e (Mac M5 Max medido); 64 GB para oQ3e; 48 o 64 GB para oQ2e.
- Compatibilidad con GPU de consumo: no está soportada en GPU NVIDIA o AMD; el formato oMLX está orientado exclusivamente a Apple Silicon.
- Opciones de despliegue: oMLX (jundot/omlx main, commit 89611ae o posterior, PR #6567), con comando omlx serve --model-dir ./models --port 8000. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 61,7–62,5 tok/s en greedy sin MTP; 81,1 tok/s con MTP profundidad 2; 77,8 tok/s con MTP profundidad 3; carga en frío de 8,94 s.
- Ajustes recomendados: temperature 0,3 (coding/razonamiento) a 0,7 (chat general); mtp_enabled=true; mtp_draft_tokens=2.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño en disco | Memoria activa | Mac objetivo | Licencia |
|---|---|---:|---:|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp (este) | oQ4e | 54,0 GiB | 58,4 GB | 96 / 128 GB | Mistral Research |
| NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp | oQ3e | 47,0 GiB | 50,0 GB | 64 GB | Mistral Research |
| NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp | oQ2e | 36,0 GiB | 38,7 GB | 48 / 64 GB | Mistral Research |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | oQ4e | 54,5 GiB | 58,4 GB | 96 / 128 GB | Mistral Research |
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP | MXFP4/MXFP8 | no disponible | no disponible | no disponible | Mistral Research |

Las variantes se diferencian por el nivel de cuantización (oQ4e, oQ3e, oQ2e), el modelo base (Uncensored frente a Preview) y el formato (oQ frente a MXFP4/MXFP8 para mlx-lm). Todas comparten la misma arquitectura 95B-A7B, el codificador Pixtral y el cabezal MTP. No se dispone de comparativas con modelos externos a la familia.

## Limitaciones y advertencias

- La licencia Mistral Research restringe el uso comercial; es imprescindible revisar LICENSE.md antes de cualquier despliegue en producción.
- El modelo ha sido "abliterado" (72 ediciones residuales en BF16), lo que elimina o atenúa los mecanismos de rechazo; puede generar contenido inapropiado o inseguro sin filtros.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni benchmarks académicos.
- Los idiomas soportados no están declarados, por lo que la cobertura multilingüe es incierta.
- El recuento de parámetros (95B totales, 7B activos) procede del nombre del modelo y no está verificado.
- El formato oQ4e requiere oMLX desde main (commit 89611ae o posterior); versiones anteriores no cargarán el checkpoint correctamente.
- El consumo de 58,4 GB de memoria activa impide su ejecución en Macs de 64 GB o menos con esta cuantización.
- La decodificación especulativa MTP puede degradar la calidad si la tasa de aceptación es baja; el autor recomienda profundidad 2 para mayor throughput.
- No se dispone de información sobre sesgos conocidos, datos de entrenamiento ni composición del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ4e-mtp
- Modelo base Uncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Colección de la familia oMLX oQ: https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- Variante oQ3e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ3e-mtp
- Variante oQ2e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-oQ2e-mtp
- Variante Preview oQ4e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Variante Preview oQ3e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Variante Preview oQ2e: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Checkpoints MXFP4/MXFP8 (Uncensored): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Checkpoints MXFP4/MXFP8 (Preview): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request mlx-lm #2203: https://github.com/ml-explore/mlx-lm/pull/2203
