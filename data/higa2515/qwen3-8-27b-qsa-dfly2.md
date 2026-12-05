# higa2515/Qwen3.8-27B-QSA-DFly2

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un conjunto de pesos auxiliares (sidecar) para el modelo Qwen3.8-27B, publicado por el usuario higa2515 bajo licencia Apache 2.0. Concretamente, agrupa dos componentes independientes: un adaptador GGUF del indexador QSA (Qwen Sparse Attention) v2, de 201 MiB, y un drafter especulativo DFly2 de 5 capas en formato safetensors, de 4,1 GB.

El indexador QSA permite activar atención dispersa sobre cualquier cuantización GGUF densa de Qwen3.8-27B en el momento de la carga, sin modificar el fichero del modelo base. El drafter DFly2 implementa decodificación especulativa entrenada contra la versión BF16 del modelo, con el objetivo de acelerar la generación de tokens en producción.

La relevancia de estos pesos es operativa: no amplían las capacidades del modelo base, sino que reducen el coste de inferencia (mediante atención dispersa y decodificación especulativa) en despliegues con llama.cpp. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia Apache 2.0 permite uso comercial de los pesos auxiliares, si bien el modelo base arrastra sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pesos auxiliares para transformer denso Qwen3.8-27B (arquitectura `qwen35`); indexador QSA + drafter especulativo DFly2 de 5 capas |
| Parametros totales | 52.434.944 (según safetensors del repositorio; corresponde al drafter, no al modelo base) |
| Parametros activos | No aplica (el modelo base no es MoE según la informacion disponible) |
| Longitud de contexto | No disponible para el sidecar; el entrenamiento del drafter usó `seq_len` de hasta 16.384 tokens |
| Tipos de cuantizacion | Indexador en F32 (GGUF); drafter en safetensors (sin cuantizar). El modelo base admite cuantizaciones GGUF (p. ej. UD-Q4_K_M) |
| Idiomas soportados | El drafter se entrenó con datos en matematicas, codigo, ingles y japones; idiomas del modelo base no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (indexador) y safetensors (drafter) |

## Arquitectura y entrenamiento

El indexador QSA v2 es un adaptador GGUF de tipo `adapter` con subtipo `qsa_indexer`, compuesto por 80 tensores en F32 (con `1 + w` preplegados). Se aplica sobre 16 capas de atención (3, 7, …, 63), con 4 cabezas de 128 dimensiones, tamaño de bloque 4 y un presupuesto top-k de 2048 tokens (512 bloques más el bloque propio). Funciona tanto con GGUFs base de 64 capas como de 65 capas con MTP, y su verificación indica que base más sidecar coincide bit a bit con el GGUF QSA fusionado en logits y conjuntos de bloques seleccionados.

El drafter DFly2 es un transformer de 5 capas emparejado con las capas del target [47, 51, 55, 59, 63], con `hidden_size` 5120, `intermediate_size` 17408, 24 cabezas Q y 4 KV (`head_dim` 256, `rope_dim` 64, `attn_output_gate` activado), atención causal y `gamma = 6`. Incorpora una cabeza de confianza condicional con normalización L2 en la entrada y `mtp_fusion_mode = broadcast`. Se entrenó on-policy durante 3100 pasos con 31,3 millones de tokens de profesor y 57,0 millones de tokens de drafter en matematicas, codigo, ingles y japones, alcanzando `last_loss = 1.3448` y `best_tau = 3.9930`. Comparte `token_embd`, `output_norm` y `output` con el modelo objetivo.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa con el drafter DFly2 (gamma 6, tasa de aceptación `best_tau` cercana a 4 tokens por paso).
- Activación de atención dispersa QSA sobre GGUFs densos de Qwen3.8-27B sin reescribir el fichero base.
- Compatibilidad con GGUFs de 64 y 65 capas (incluidos los que incorporan MTP).
- Integración con llama.cpp mediante las opciones `--qsa-indexer` y `--spec-type draft-mtp` (el soporte `--spec-type draft-dfly2` está planificado para la fase 3).
- Verificación de integridad mediante sumas SHA-256 publicadas en `SHA256SUMS`.
- No aporta capacidades generativas propias: hereda las del modelo base Qwen3.8-27B.

## Casos de uso

- Despliegue de Qwen3.8-27B en llama.cpp con atención dispersa: cargar un GGUF denso (por ejemplo UD-Q4_K_M) junto al indexador con `--qsa-indexer` para reducir el coste de atención en contextos largos sin recompilar ni fusionar pesos.
- Servicio de chat de baja latencia: combinar el modelo base con el drafter DFly2 para aumentar tokens por segundo en cargas de matematicas, codigo, ingles y japones, que son los dominios de entrenamiento del drafter.
- Evaluación de decodificación especulativa en investigación: el repositorio incluye `run_meta.json` y `manifest.json` con el resumen del entrenamiento (pasos, pérdida, tau), útiles para reproducir o comparar políticas de drafting.
- Pipelines de CI/CD con verificación de integridad: usar `SHA256SUMS` y `sha256sum -c` para validar que los artefactos desplegados coinciden con los publicados antes de servir tráfico.
- Pruebas A/B de atención dispersa frente a atención densa: el indexador permite alternar entre ambos modos sobre el mismo GGUF base, aislando el efecto del QSA en calidad y latencia.
- Distribución de artefactos ligeros: el indexador de 200 MiB se puede versionar y desplegar por separado del modelo base de varios GB, simplificando actualizaciones en entornos con ancho de banda limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento son internos al entrenamiento del drafter: `best_tau = 3.9930`, `last_loss = 1.3448`, `gamma = 6`, 3100 pasos, 31,3 millones de tokens de profesor y 57,0 millones de tokens de drafter.

## Requisitos de hardware

- El indexador ocupa 200 MiB en F32 y se carga junto al modelo base; el drafter ocupa 4,00 GiB en safetensors.
- VRAM total = VRAM del GGUF base de Qwen3.8-27B según cuantización + 200 MiB (indexador) + 4,00 GiB (drafter, si se usa decodificación especulativa).
- GPU recomendadas: no disponibles en la información proporcionada; el despliegue documentado es vía llama.cpp, que permite ejecución en CPU y GPU.
- No se dispone de datos sobre si el conjunto cabe en GPU de consumo; el drafter de 4 GiB más una cuantización Q4 de un modelo de 27B excede con toda probabilidad los 24 GB de una RTX 4090, aunque no hay confirmación en la información.
- Opciones de despliegue: llama-server con `--qsa-indexer` y, opcionalmente, `--spec-type draft-mtp`. El soporte `--spec-type draft-dfly2` está planificado para la fase 3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| higa2515/Qwen3.8-27B-QSA-DFly2 | Sidecar (indexador + drafter) | 52,4 M (drafter) | No disponible (entrenamiento hasta 16.384) | Apache 2.0 | Hugging Face, 0 descargas |
| higa2515/Qwen3.8-27B-QSA-BF16 | Modelo base de referencia en BF16 | No disponible | No disponible | No disponible | Hugging Face |
| higa2515/Qwen3.8-27B-QSA-GGUF | GGUFs fusionados con QSA | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de información sobre drafters especulativos alternativos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base Qwen3.8-27B no genera texto.
- El drafter DFly2 solo está disponible en safetensors; su conversión a GGUF y la integración en llama.cpp (`--spec-type draft-dfly2`) están pendientes (fase 3).
- El drafter se entrenó únicamente en matematicas, codigo, ingles y japones; su tasa de aceptación puede degradarse en otros dominios o idiomas.
- El indexador requiere una build de llama.cpp con soporte QSA sidecar; no funciona con versiones estándar sin ese parche.
- La licencia Apache 2.0 cubre estos pesos auxiliares, pero el uso comercial del conjunto depende también de la licencia del modelo base Qwen3.8-27B, que no se detalla en la información.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia externa de robustez en producción.
- Riesgo de alucinación y sesgos: heredados del modelo base; no evaluados en esta información.

## Enlaces

- Hugging Face: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-DFly2
- Modelo base BF16: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-BF16
- GGUFs fusionados QSA: https://huggingface.co/higa2515/Qwen3.8-27B-QSA-GGUF
