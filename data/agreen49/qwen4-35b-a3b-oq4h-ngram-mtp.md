# agreen49/Qwen4-35B-A3B-oQ4h-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-ngram-mtp es una cuantizacion de 4 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, publicada por el usuario agreen49 mediante el cuantizador oMLX con el esquema `oQ4h` calibrado por matriz de importancia (imatrix). El modelo base es un mixture-of-experts (MoE) de Qwen con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, capaz de procesar imagen y texto (pipeline image-text-to-text) con una ventana de contexto de hasta 1.048.576 tokens.

La relevancia de esta ficha radica en que el checkpoint conserva los componentes de ngram-embedding y de prediccion multi-token (MTP) del modelo base, lo que permite decodificacion especulativa en runtimes compatibles. La cuantizacion reduce los pesos del transformer a unos 10,7 GiB, pero las tablas de embedding ngram/PLE en bf16 dominan el consumo de memoria con 38,2 GiB, lo que obliga a estrategias de offload a SSD en equipos con poca RAM.

El modelo esta pensado para ejecutarse en Apple Silicon mediante el servidor oMLX, no siendo compatible de forma garantizada con `transformers`, `mlx-lm` ni vLLM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal y atencion completa, mas torre de vision |
| Parametros totales | 35B (aproximadamente, segun nombre del modelo base) |
| Parametros activos | 3B (aproximadamente) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | 4-bit affine (grupo 64) por defecto; 6-bit y 8-bit en componentes seleccionados; 363 overrides por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (13 shards, unos 60 GB), formato oMLX `oQ4h` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas y atencion hibrida: 30 capas de atencion lineal (GDN) y 10 capas de atencion completa con un indexador de atencion dispersa (`full_attention_interval: 4`). Cada capa MoE dispone de 256 expertos enrutados con top-8 mas un experto compartido. La dimension oculta es 2048, con `head_dim` 256, 16 cabezas de consulta y 2 de clave-valor, y conexiones hiper (hyper-connections) a lo largo de toda la red. Incorpora capas de ngram-embedding y cabezas MTP con embeddings dedicados. La torre de vision tiene 27 capas, dimension oculta 1152, patch de 16 y fusion espacial 2. El vocabulario es de 248.320 tokens.

La cuantizacion aplica 4 bits (affine, grupo 64) a los expertos MoE, atencion, torre de vision y componentes generales, mientras que los mixers de hyper-connection, gates de expertos compartidos, embeddings de tokens, proyecciones de entrada de atencion lineal, proyecciones clave-valor de ngram/PLE y la atencion MTP se mantienen en 8 bits. El `lm_head` se cuantiza a 6 bits. La calibracion imatrix se realizo sobre el dataset `oqe_code_multilingual` con 788 entradas, con cobertura consciente por experto (se excluyen los expertos con cero activaciones) y se aplico a 365 tensores. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de imagenes mediante torre de vision integrada (pipeline image-text-to-text).
- Decodificacion especulativa mediante cabezas MTP (multi-token prediction), activable con `mtp_enabled`.
- Ventana de contexto muy larga de hasta 1.048.576 tokens, con coste de KV cache reducido gracias a la atencion lineal en 30 de las 40 capas.
- Capacidad de generacion de codigo y matematicas inferida del dataset de calibracion `oqe_code_multilingual`, aunque no se detallan benchmarks.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el modelo procesa imagenes y texto en un Mac con 24 GB o mas de RAM usando oMLX, con offload de las tablas PLE a SSD para caber en memoria. Es adecuado porque la cuantizacion 4-bit reduce los pesos del transformer a unos 10,7 GiB y el servidor oMLX expone una API compatible con OpenAI.
- Analisis de documentos largos con imagenes: gracias a la ventana de 1.048.576 tokens y al bajo coste de KV cache (unos 20 KiB por token en bf16, aproximadamente 2,5 GiB a 128K), el modelo puede procesar informes extensos con figuras o capturas en una sola pasada.
- Generacion de codigo asistida con decodificacion especulativa: las cabezas MTP permiten acelerar la generacion en rutas de decodificacion compatibles dentro de oMLX, lo que resulta util en tareas de autocompletado o generacion de codigo donde la latencia importa.
- Prototipado de agentes multimodales en local: al exponerse como API compatible con OpenAI, el modelo puede integrarse en frameworks de agentes que envien imagenes y texto, aunque no se confirma soporte de tool calling.
- Investigacion sobre cuantizacion imatrix y MoE: el checkpoint incluye un informe de calibracion (`oq_imatrix_report.json`) y 363 overrides por tensor, lo que lo convierte en un caso de estudio para tecnicas de cuantizacion consciente de expertos.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local con licencia Apache 2.0, es apto para procesar datos sensibles (documentos, imagenes) sin salida a la nube, siempre que el hardware cumpla los requisitos de RAM.
- Evaluacion de decodificacion especulativa con MTP: permite comparar el rendimiento con `mtp_enabled` activado y desactivado, ya que las cabezas MTP ocupan solo unos 0,26 GiB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: unos 49,1 GiB residentes en total (38,2 GiB de tablas ngram/PLE en bf16, 10,7 GiB de pesos del transformer cuantizados, 0,26 GiB de cabezas MTP). Con `qwen4_ple_ssd_offload` activado, el footprint residente baja a unos 11 GiB.
- GPU recomendadas: Apple Silicon (Mac con memoria unificada). No se mencionan GPU NVIDIA ni AMD en la informacion disponible.
- Cabe en consumer GPU: disenado para Mac; en un Mac de 24 GB es necesario el offload a SSD y desactivar MTP. En Mac de 32 GB o mas se puede mantener una mayor parte residente, aunque el limite de memoria cableada de macOS (aproximadamente 75% de la RAM por defecto, ajustable con `sudo sysctl iogpu.wired_limit_mb`) condiciona el contexto disponible.
- Opciones de despliegue: servidor oMLX (`omlx serve --model-dir <directorio>`). No se garantiza compatibilidad con `transformers`, `mlx-lm` ni vLLM.
- Latencia y throughput: oMLX estima una decodificacion aproximadamente 2,5 veces mas lenta con las tablas PLE en SSD. No se proporcionan cifras absolutas de tokens por segundo.
- KV cache: unos 20 KiB por token en bf16; aproximadamente 0,6 GiB a 32K de contexto y 2,5 GiB a 128K. Se recomienda presupuestar unos pocos GiB adicionales para cache y transitorios de prefill, o activar compresion de KV cache (Affine4/Affine8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-ngram-mtp (este) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | safetensors oMLX `oQ4h` | Cuantizacion 4-bit con MTP y ngram; solo oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | safetensors (formato original) | Pesos sin cuantizar; mayor huella de memoria |
| Otros modelos MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales en la documentacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el checkpoint usa el formato `oQ4h` de oMLX y no se garantiza su carga en `transformers`, `mlx-lm` o vLLM; requiere el servidor oMLX.
- Consumo de memoria dominado por las tablas ngram/PLE: 38,2 GiB en bf16, lo que obliga a offload a SSD en equipos de 24 GB y penaliza la velocidad de decodificacion (aproximadamente 2,5 veces mas lenta).
- El offload a SSD depende de un NVMe rapido; en discos lentos la latencia puede degradarse de forma significativa.
- MTP es mutuamente excluyente con DFlash y no se combina con la ruta de offload de expertos MoE.
- Riesgo de alucinacion: no se dispone de evaluaciones especificas del modelo base ni de la cuantizacion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; el dataset de calibracion es multilingue de codigo, pero no se detalla la cobertura linguistica del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y sus componentes deben cumplir tambien dicha licencia.
- El recuento de parametros no esta verificado segun la informacion de Hugging Face; no se deben inferir tamanos de pesos o VRAM a partir de el.
- La cuantizacion a 4 bits puede degradar la calidad en tareas sensibles; no se han publicado comparativas de calidad frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agreen49/Qwen4-35B-A3B-oQ4h-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Servidor oMLX: https://github.com/jundot/omlx
