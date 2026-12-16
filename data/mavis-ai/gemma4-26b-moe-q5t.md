# mavis-ai/Gemma4-26B-MoE-Q5T

## Resumen

Gemma4-26B-MoE-Q5T es una derivada cuantizada del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario mavis-ai. Se trata de una cuantización de tipo Q5T (K5 + N8) sin datos de calibración, pensada para ejecutarse en Apple Silicon dentro de R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en Mac. El modelo base es un transformer MoE multimodal con 30 capas, tamaño oculto 2816, 128 expertos enrutados con 8 activos y una longitud de contexto de 262144 tokens.

La relevancia de esta ficha radica en su enfoque de despliegue: los expertos enrutados se almacenan como tensores con codificación trellis (extensiones .trellis, .suh y .svh), lo que exige los kernels de decodificación de Q.E.L.V.A.R.I., el motor de inferencia integrado en R.E.V.I.S. v1.3.4 o posterior. Esto implica que el modelo no funciona actualmente en mlx-lm, mlx-vlm, transformers ni vLLM, por lo que su utilidad práctica está restringida a ese ecosistema concreto.

El paquete incluye además dos borradores de decodificación especulativa (MTP y DFlash) en cuantización Q8, con un total de 1,11 GB, y los pesos principales ocupan 19,36 GB decimales (18,0 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4 26B A4B): 30 capas, hidden size 2816, 128 expertos enrutados con 8 activos, expert width 704 (almacenado con padding a 768) |
| Parametros totales | 26B (denominacion del modelo base); no se detalla el desglose exacto en la informacion disponible |
| Parametros activos | 4B (denominacion A4B del modelo base) |
| Longitud de contexto | 262144 tokens |
| Tipos de cuantizacion | Q5T: expertos enrutados en K5 (trellis de 5 bits por peso, codebook MCG, rotacion Hadamard de 128 puntos, vectores de signo por canal) y capas densas en N8 (8-bit affine, group size 64). Routers, normas, escalares de capa y vision tower en BF16. KV cache en 8-bit en tiempo de ejecucion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (model-core y 6 ficheros de expertos trellis-coded) + borradores en drafts/ |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal de Google DeepMind con 30 capas, dimension oculta de 2816 y 128 expertos enrutados de los que se activan 8 por token, lo que da lugar a la denominacion A4B (aproximadamente 4B parametros activos sobre 26B totales). Acepta texto, imagenes y video como entrada, e incluye una vision tower y una proyeccion multimodal que en esta cuantizacion se mantienen en BF16 sin modificar.

Esta version concreta no ha sido entrenada: es una cuantizacion sin datos (data-free) del checkpoint oficial google/gemma-4-26B-A4B-it (revision fuente 462a98a12e28e2cbcfccaf78fe41e3e50235e6ae). La receta Q5T es fija y no emplea conjunto de calibracion, redondeo basado en Hessiano, matrices de importancia ni entrenamiento con cuantizacion. Los expertos enrutados se codifican con trellis 16x16 (5 bits por peso) minimizando el error cuadratico medio sobre los pesos rotados, con rotacion Hadamard de 128 puntos y vectores de signo por canal; el resto de proyecciones lineales (atencion, MLP denso y embeddings con LM head atado) se cuantizan a 8 bits affine con group size 64 mediante mx.quantize. Los routers se mantienen en BF16 porque la seleccion top-k de expertos es una decision discontinua. El paquete incluye dos borradores de decodificacion especulativa: un drafter MTP Q8 con su ProposalHead y un drafter DFlash Q8 de bloques. Tambien se ha modificado el tokenizer para anadir 70 piezas de etiquetas HTML (ids 168-237) procedentes del tokenizer SentencePiece de referencia de Google, marcadas como special: false.

## Capacidades

- Generacion de texto conversacional y multimodal: entrada de texto, imagenes y video con salida de texto (pipeline image-text-to-text).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 26B A4B; no se detallan capacidades especificas adicionales en la informacion disponible.
- Decodificacion especulativa integrada mediante los borradores MTP (con ProposalHead) y DFlash incluidos en el paquete, orientada a acelerar la generacion en Apple Silicon.
- Contexto largo de hasta 262144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: no disponible (el campo de idiomas no aparece en la informacion proporcionada).
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada, aunque el modelo se distribuye como pieza de un sistema multiagente (R.E.V.I.S.).
- Compatibilidad de ejecucion restringida a R.E.V.I.S. v1.3.4 o posterior con el motor Q.E.L.V.A.R.I.; no es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.

## Casos de uso

- Asistente local multimodal en Mac: el modelo puede procesar texto, imagenes y video en un flujo conversacional completamente local dentro de R.E.V.I.S., lo que resulta adecuado para entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Analisis de documentos extensos: con 262144 tokens de contexto, el modelo puede ingerir contratos, informes tecnicos o bases de codigo completas en una sola pasada y responder preguntas sobre ellas.
- Sistemas multiagente locales: al formar parte de R.E.V.I.S., un Cognitive OS para IA multiagente en Mac, el modelo puede actuar como agente principal o especializado en pipelines donde varios agentes colaboran en tareas de razonamiento.
- Aceleracion de inferencia en Apple Silicon: los borradores MTP y DFlash incluidos permiten aplicar decodificacion especulativa en el motor Q.E.L.V.A.R.I., reduciendo la latencia en generaciones largas sobre hardware de Apple.
- Prototipado de aplicaciones de vision-lenguaje: el pipeline image-text-to-text permite construir demos de descripcion de imagenes, respuesta a preguntas visuales o resumen de video sin depender de servicios externos.
- Evaluacion de recetas de cuantizacion: investigadores interesados en cuantizacion trellis sin calibracion pueden usar este paquete como referencia reproducible de la familia Q5T/Q4T/Q3T, con manifiestos y checksums incluidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de benchmarks, pero el contenido no aparece en los datos proporcionados, por lo que no se incluyen cifras.

## Requisitos de hardware

- VRAM/almacenamiento de pesos: 19,36 GB decimales (18,0 GiB) para el modelo principal, mas 1,11 GB para los borradores MTP y DFlash; el repositorio completo ocupa 20,5 GB.
- Memoria en tiempo de ejecucion: no disponible; depende del KV cache en 8-bit y de la longitud de contexto utilizada, que puede llegar a 262144 tokens.
- Hardware objetivo: Apple Silicon (Mac), segun los tags del repositorio y la documentacion de R.E.V.I.S.
- GPU recomendadas: no disponible para GPUs discretas; el modelo esta disenado para Mac con Apple Silicon.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o posterior con el motor Q.E.L.V.A.R.I.; no es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad de ejecucion |
|---|---|---|---|---|---|
| mavis-ai/Gemma4-26B-MoE-Q5T | 26B totales / 4B activos (base) | 262144 | Q5T (K5 trellis + N8 affine) | apache-2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | 262144 | BF16 (original) | licencia Gemma 4 | Ecosistema estandar (transformers, etc.) |
| No disponible | - | - | - | - | - |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad muy restringida: los expertos enrutados usan tensores trellis-coded que requieren los kernels de Q.E.L.V.A.R.I.; el modelo no funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- La cuantizacion es sin calibracion (data-free), por lo que puede haber degradacion de calidad frente al checkpoint BF16 original; no se aportan metricas que la cuantifiquen.
- El campo de idiomas no esta disponible, por lo que no se puede confirmar el soporte multilingue.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada; al ser una cuantizacion de Gemma 4, hereda las limitaciones del modelo base, que no se detallan aqui.
- La licencia declarada es apache-2.0, pero el enlace de licencia apunta a la licencia de Gemma 4 de Google; conviene revisar las condiciones reales de uso comercial del modelo base antes de desplegarlo en produccion.
- El tokenizer ha sido modificado respecto al publicado por Google (70 piezas HTML anadidas); aunque la model card indica que nada mas cambio, conviene validar la tokenizacion en pipelines propios.
- El manifiesto de conversion registra runtime_forward_verified: false, es decir, la conversion verifico los pesos efectivos pero no una pasada forward completa en Q.E.L.V.A.R.I.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/mavis-ai/Gemma4-26B-MoE-Q5T
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) de mavis-ai: https://x.com/mavis_ai_jp
- Papers referenciados en los tags: arxiv:2602.06036 y arxiv:2607.02770 (sin enlace directo proporcionado)
