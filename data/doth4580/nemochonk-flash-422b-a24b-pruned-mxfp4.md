# doth4580/NemoChonk-Flash-422B-A24B-Pruned-MXFP4

## Resumen

NemoChonk-Flash-422B-A24B-Pruned-MXFP4 es un checkpoint derivado de mistralai/NemoChonk-Flash-422B-A24B-Preview publicado por el usuario doth4580. Se trata de un modelo MoE multimodal (texto e imagen) de 422B parametros totales y 24B activos por token, al que se han aplicado dos transformaciones: una poda estructurada de neuronas de baja energia en las 16 capas MoE tempranas (L05..L40) y un empaquetado en formato OCP MXFP4 para los expertos enrutados. El resultado reduce el peso en disco de 240,53 GiB a 206,50 GiB (-34,03 GiB) con una caida maxima de energia por capa inferior al 0,40%, manteniendo intactos los 512 expertos enrutados por capa, las capas MoE tardias (L42..L86), la torre de vision Pixtral de 30 capas, el especulador nativo mtp_layers.0 y las 409 proyecciones densas en BF16.

No es un modelo de proposito general listo para usar con librerias convencionales: la propia model card indica que el artefacto existe para ejecutarse con VeloEngine (velo_inference v0.9.0+) en configuraciones tensor-parallel de 2 a 8 GPUs, y usa una libreria custom en lugar de transformers, vLLM o llama.cpp. Su interes actual es de nicho: demuestra una receta de poda sobre bytes MXFP4 ya empaquetados, sin recuantizar, aplicable a despliegues de gran escala en DGX Spark GB10 o RTX PRO 6000.

La licencia heredada es la Mistral Research License, lo que condiciona fuertemente su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida GDP-J3 + DSA + Latent-MoE, con torre de vision Pixtral de 30 capas y especulador nativo MTP (mtp_layers.0, MTP-3 multi-step) |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | Hasta 262.144 tokens (256K) segun la configuracion de ejemplo de VeloEngine |
| Tipos de cuantizacion | Expertos enrutados en OCP MXFP4 (empaquetado uint8); proyecciones densas, torre Pixtral y MTP en BF16 (con opcion de servidor --dense-dtype mxfp8) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Mistral Research License (license: other, license_name: mistral-research-license) |
| Formato de pesos | Shards consolidados propios (13 shards + params.json, pruning_summary.json, tekken.json); no safetensors estandar ni GGUF |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE hibrida que combina GDP-J3, DSA (atención dispersa) y Latent-MoE, con 512 expertos enrutados por capa y 86 capas MoE (L05..L86 segun la descripcion de la poda), ademas de una torre de vision Pixtral de 30 capas y una capa MTP nativa para decodificacion especulativa de tres pasos. Las 409 proyecciones densas, las normas, los embeddings y la torre de vision permanecen en BF16 sin modificar.

La intervencion de doth4580 es una poda estructurada de neuronas de baja energia en las capas MoE tempranas (L05..L40), ordenadas mediante un proxy de energia cubica ReLU^2 sobre los pesos ya desrecuantizados: ||w1_row||_2^4 * ||w2_col||_2^2. La caida de energia por capa oscila entre el 0,003% y el 0,399%, con un coseno de salida del forward del experto entre 0,9914 y 0,9998. El recorte se realiza directamente sobre los bytes uint8 de MXFP4, sin recuantizacion. Las capas tardias L42..L86, el especulador mtp_layers.0 y la torre de vision son 100% identicos bit a bit. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos, ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multilingue (idiomas concretos no disponibles).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision Pixtral de 30 capas.
- Razonamiento multi-paso y uso como modelo de base para agentes, con ventana de hasta 256K tokens.
- Decodificacion especulativa integrada: MTP-3 multi-step, mas CopySpan y SuffixDraft, tanto para temperatura 0 como con muestreo (T > 0).
- Soporte de modo de razonamiento extendido ("thinking mode") heredado del modelo base, no documentado en detalle en la informacion disponible.
- Tool calling y function calling: no se explicita en el material proporcionado; se asume la herencia del modelo base, sin verificacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion en compresion de modelos MoE: el checkpoint sirve para reproducir y auditar la receta de poda ReLU^2 sobre bytes MXFP4, comparando la caida de energia declarada (0,003%-0,399%) frente a metricas de evaluacion del modelo original.
- Despliegue multimodal de contexto largo en cluster GB10: con TP=2 en dos nodos DGX Spark (2x128 GB) se cubre el peso de ~194,3 GiB con --dense-dtype mxfp8, dejando margen para 256K de KV cache y 32 carriles concurrentes, adecuado para analisis de documentos extensos con imagenes intercaladas.
- Servicio de atencion al cliente multirronda: la ventana de 262.144 tokens y el prefijo cacheado (--prefix-cache on) permiten mantener historiales muy largos sin reenvio completo del contexto.
- Generacion y revision de codigo asistida por capturas de pantalla: la combinacion de vision Pixtral y un MoE de 24B activos encaja en tareas de interpretacion de diagramas, logs o UI junto a codigo fuente.
- Escalado horizontal para throughput: con TP=8 el peso baja a ~24,3 GiB por rango, lo que permite montar inferencias de alta concurrencia (max-batch 32) con KV cache en BF16 o FP8 segun memoria disponible.
- Evaluacion de decodificacion especulativa: el especulador MTP-3 bit-identico permite medir aceleraciones de inferencia sin sesgo introducido por la poda en las capas tardias.
- Prototipado de pipelines image-text-to-text sobre hardware Blackwell (GB10), donde la integracion de MXFP4 nativo es relevante para el rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la poda (caida de energia por capa y coseno del forward de experto), no evaluaciones de calidad tipo MMLU, GSM8K o HumanEval.

## Requisitos de hardware

- VRAM estimada: ~194,3 GiB totales con --dense-dtype mxfp8; ~206,50 GiB en disco. Reparto por rango: ~97,1 GiB/rank en TP=2, ~48,6 GiB/rank en TP=4, ~24,3 GiB/rank en TP=8. Con TP=1 hace falta streaming de expertos por niveles (--expert-tier auto).
- GPU recomendadas: 2x DGX Spark GB10 (128 GB cada una) para TP=2; cluster de 4 u 8 nodos GB10 para TP=4/8; 2x RTX PRO 6000 de 96 GB con --expert-tier auto o --dense-dtype mxfp8.
- GPU consumer: no cabe en acomodacion de consumo individual; el requisito minimo documentado es TP=2 sobre hardware de 128 GB o 96 GB por GPU, o TP=1 con streaming de expertos desde almacenamiento.
- Despliegue: exclusivamente VeloEngine (velo_inference v0.9.0+), con topologias TP en {2,3,4,6,8} o TP=1 con --expert-tier auto; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles numericamente. La configuracion de ejemplo usa --max-batch 32, --max-seq-len 262144 y --max-tokens 65536; el modelo incluye especulacion MTP-3 para reducir latencia de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| doth4580/NemoChonk-Flash-422B-A24B-Pruned-MXFP4 | 422B / 24B | 256K | Mistral Research License | MXFP4 + BF16, shards propios | Hugging Face, solo VeloEngine |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B | no disponible | Mistral Research License | BF16 (240,53 GiB) | Hugging Face, modelo base |
| Otros MoE equivalentes | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia Mistral Research License: restringe el uso comercial; es obligatorio revisar LICENSE.md antes de cualquier despliegue en produccion.
- Compatibilidad muy limitada: requiere VeloEngine v0.9.0+ y un formato de pesos propio con params.json, pruning_summary.json y tekken.json; no es cargable por transformers, vLLM, llama.cpp u Ollama.
- La poda cubre 16 capas MoE tempranas (L05..L40): aunque la caida de energia declarada es inferior al 0,40%, puede degradar capacidades finas dependientes de esas capas, y no se aportan evaluaciones de calidad que lo acoten.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; debe evaluarse en el caso de uso concreto antes de servir el modelo.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingue sin verificar frente al modelo base.
- Requisitos de hardware muy altos (~194 GiB de pesos en GPU): inviable fuera de clusters GB10 o GPUs de 96-128 GB.
- Repositorio recien creado (0 descargas, 0 likes), sin comunidad ni mantenedores externos: riesgo de mantenimiento si VeloEngine cambia de formato.
- Seguridad del propio runtime: la ejecucion depende de codigo de terceros (VeloEngine) y de una libreria custom; conviene auditar el codigo antes de exponerlo como servidor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doth4580/NemoChonk-Flash-422B-A24B-Pruned-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- VeloEngine (runtime): https://github.com/sf-stav/VeloEngine
- Licencia (LICENSE.md, referenciada en el repositorio del modelo): no disponible como URL directa en la informacion proporcionada
