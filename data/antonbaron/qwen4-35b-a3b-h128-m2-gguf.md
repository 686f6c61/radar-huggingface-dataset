# AntonBaron/Qwen4-35B-A3B-H128-M2-GGUF

## Resumen

Qwen4-35B-A3B-H128-M2-GGUF es una cuantización GGUF de 4 bits de clase publicada por AntonBaron sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos (de ahí el sufijo A3B). El paquete redistribuye los pesos en dos ficheros GGUF (parte principal de 22,8 GB y parte PLE/n-gram de 21,8 GB) y está pensado para su uso con llama.cpp.

La particularidad técnica es que la cuantización se realizó sin datos de calibración (sin imatrix ni GPTQ) y sin fine-tuning: en su lugar se aplica una transformación de Walsh-Hadamard normalizada por bloques de 128 elementos a lo largo de la dimensión de entrada antes de cuantizar. Según el autor, esto reduce la curtosis de los pesos de un rango de 10-27 a 3-6, lo que permite usar tipos de cuantización estándar de llama.cpp (IQ4_XS y Q5_K) manteniendo una divergencia KL más baja que la cuantización sin rotación.

Su relevancia actual es metodológica: demuestra que la rotación Hadamard sin calibración, deshecha en tiempo de ejecución mediante el soporte `prism.hadamard` de llama.cpp, puede acercar un GGUF sin datos a compresiones calibradas tipo imatrix, con errores de peso medidos (0,078 para Hadamard+IQ4_XS frente a 0,087 de IQ4_XS plano). La licencia heredada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base Qwen4-35B-A3B); el GGUF incluye capa MTP (`blk.40`) y tablas PLE |
| Parámetros totales | ~35.000 millones (derivados del nombre del modelo base Qwen4-35B-A3B) |
| Parámetros activos | ~3.000 millones (derivados del nombre A3B; dato no confirmado explícitamente por el autor) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de lanzamiento usa `-c 32768`) |
| Tipos de cuantización | Expertos enrutados `ffn_gate_exps`/`ffn_up_exps`: IQ4_XS; `ffn_down_exps`: Q5_K; atención, expertos compartidos, `ssm_out`, indexer, hyper-connections, tablas PLE, capa MTP, embeddings y salida: Q8_0 |
| Idiomas soportados | no disponible (el autor mide perplejidad/KL en ruso, inglés y código) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards: `...-00001-of-00002.gguf` y `...-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen. El repositorio no entrena el modelo: redistribuye una cuantización de 4 bits aproximados con dos decisiones técnicas. La primera es una rotación de Walsh-Hadamard normalizada por bloques de 128 aplicada a las proyecciones de `blk.0..39` (atención, expertos enrutados y expertos compartidos); la lista completa está en `prism.hadamard.weight_names`. La capa MTP `blk.40` no se rota. La segunda es la ausencia total de conjunto de calibración: no hay imatrix, GPTQ ni fine-tuning, de modo que la cuantización no asume ninguna distribución de entradas.

La rotación se deshace en tiempo de ejecución con el soporte `prism.hadamard` integrado en llama.cpp, sin kernels personalizados. El autor indica que las build antiguas cargan el fichero pero ignoran la rotación y producen texto corrupto; la build de referencia probada es el commit `fd36a77`. Los datos de calidad se midieron con `llama-perplexity -c 512 --chunks 40` frente a Q8_0, no frente a BF16. Además, el v1 se recuantizó a partir del GGUF Q8_0 de unsloth, no desde BF16, por lo que los tensores no-expertos se redondean a Q8 dos veces; el autor advierte que una reconstrucción desde BF16 podría sustituir los ficheros.

## Capacidades

- Generación de texto y modelado de lenguaje en el modelo base Qwen4-35B-A3B (capacidades heredadas, no evaluadas en el repositorio).
- Razonamiento y código: el autor mide perplejidad y KL en código, ruso e inglés, lo que indica evaluación sobre tareas de código y dos idiomas.
- Cuantización apta para inferencia local en llama.cpp, con degradación de calidad cuantificada (KL 0,064 en ruso y 0,033 en código frente a Q8_0).
- Uso de `-ngl 99` y servidor HTTP integrado mediante `llama-server`.
- No disponible: soporte de tool calling, agentes, multimodalidad, thinking mode o audio; el repositorio no documenta ninguna de estas capacidades.

## Casos de uso

- Inferencia local en GPU con VRAM limitada: el paquete usa 22,8 GB en la parte principal, de modo que cabe en GPU de 24 GB (RTX 4090, L4, A5000, RTX 3090/4090 con descarga parcial de capas) y, con los 21,8 GB de la parte PLE/n-gram, en configuraciones de 48 GB o más. Es el caso de uso principal: servir Qwen4 sin depender de un clúster.
- Despliegue en entornos sin datos de calibración propios: al ser libre de calibración, la compresión no está sesgada hacia el idioma o dominio de un dataset de calibration, algo relevante en despliegues multinacionales o con datos confidenciales que no se pueden usar para calibrar.
- Investigación sobre cuantización sin datos: el repositorio aporta una receta reproducible (rotación H128 + tipos estándar de llama.cpp) y métricas de KL y error de peso frente a IQ4_XS plano, NVFP4 y MXFP4, útil para quien evalúe alternativas de 4 bits.
- Prototipado y evaluación de modelos MoE de 35B en equipos de desarrollo: `llama-server --hf-repo ... -ngl 99 -c 32768` levanta un endpoint de 32K de contexto con una sola GPU de 24 GB.
- Tareas de código en local: la variante M2 obtiene KL 0,033 en código frente a Q8_0, el mejor valor de la tabla del autor, lo que la hace adecuada para asistencia de código en entornos sin acceso a la nube.
- Evaluación comparativa de motores de inferencia: sirve para validar el soporte `prism.hadamard` y medir el impacto de la rotación Hadamard (KL 0,129 en ruso con rotación frente a 0,136 sin ella, a igual tamaño de 20,4 GB).
- Servir modelos de razonamiento en hardware de 32-48 GB con la capa MTP incluida: el fichero incorpora `blk.40` (MTP), lo que habilita decodificación especulativa en llama.cpp si el motor y el modelo base lo soportan.

## Benchmarks y rendimiento

No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente divergencia KL y perplejidad frente a Q8_0 de unsloth:

| Variante | Parte principal | ru (KL) | code (KL) | en (KL) |
|---|---|---|---|---|
| Todo rotado, IQ4_XS | 20,4 GB | 0,129 | 0,064 | 0,113 |
| Igual, sin rotación | 20,4 GB | 0,136 | 0,071 | — |
| Expertos IQ4_XS, resto Q8_0 | 21,1 GB | 0,075 | 0,040 | — |
| M2 (este repo) | 22,8 GB | 0,064 | 0,033 | — |
| M2 + gate/up IQ4_NL | 23,5 GB | 0,064 | 0,032 | 0,057 |
| unsloth UD-Q4_K_XL (imatrix, referencia) | 24,7 GB | 0,059 | 0,023 | — |

Perplejidad de referencia de Q8_0: ru 8,55, en 3,88, code 2,11. Medición con `llama-perplexity -c 512 --chunks 40`, KL en nats/token.

Error a nivel de peso (‖W−Q‖/‖W‖) en tensores muestreados de Qwen4:

| Método | Error de peso |
|---|---|
| Hadamard + IQ4_XS | 0,078 |
| IQ4_XS plano | 0,087 |
| NVFP4 | 0,094 |
| MXFP4 | 0,123 |

El autor advierte de que Qwen4 es muy sensible a perturbaciones: un único redondeo Q8 extra de un grupo pequeño de tensores ya produce KL ≈ 0,02-0,03 frente a Q8_0, por lo que buena parte de las cifras anteriores es ese suelo de error.

## Requisitos de hardware

- VRAM estimada: 22,8 GB para la parte principal del GGUF M2 (más 21,8 GB si se carga la parte PLE/n-gram completa); con cuantizaciones más agresivas de la tabla, 20,4 GB (todo rotado a IQ4_XS) o 21,1 GB (expertos IQ4_XS, resto Q8_0).
- GPU recomendadas: una A100 40/80 GB, H100 o RTX A6000 sin problemas; en 24 GB (RTX 4090, RTX 3090, L4, A5000) cabe la parte principal con contexto corto y descarga parcial de capas (`-ngl`).
- Cabe en GPU de consumo: sí, en RTX 4090/3090 de 24 GB con la parte principal, aunque con margen limitado para KV cache a 32K de contexto.
- Opciones de despliegue: llama.cpp o llama-server (requiere una build maestra reciente con soporte de metadatos `prism.hadamard`, probada en el commit `fd36a77`); no se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad.
- Comando de referencia: `llama-server --hf-repo AntonBaron/Qwen4-35B-A3B-H128-M2-GGUF --hf-file Qwen4-35B-A3B-H128-M2-00001-of-00002.gguf -ngl 99 -c 32768`.

## Comparativa con modelos similares

| Modelo | Tamaño | Calibración | KL ru | KL code | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (M2, H128) | 22,8 GB | Sin datos (rotación Hadamard) | 0,064 | 0,033 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B Q8_0 de unsloth | ~35 GB aprox. | Sin cuantizar más allá de Q8 | referencia (0) | referencia (0) | Apache 2.0 | Hugging Face |
| unsloth UD-Q4_K_XL | 24,7 GB | imatrix | 0,059 | 0,023 | Apache 2.0 | Hugging Face |
| Variante IQ4_XS sin rotación | 20,4 GB | Sin datos | 0,136 | 0,071 | Apache 2.0 | cuantización derivada del mismo repo |

Datos de contexto, benchmarks de calidad estándar y comparaciones con otros modelos Qwen o de otros fabricantes: no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Requiere una build reciente de llama.cpp con soporte de metadatos `prism.hadamard` (probado en el commit `fd36a77`). Builds anteriores cargan el fichero pero ignoran la rotación y generan salida corrupta, sin aviso.
- El v1 se recuantizó desde el GGUF Q8_0 de unsloth en lugar de BF16, de modo que los tensores no-expertos pasan por Q8 dos veces. El propio autor indica que una reconstrucción desde BF16 podría sustituir los ficheros.
- La calidad de la cuantización se mide frente a Q8_0, no frente a BF16, y una parte significativa de la KL observada corresponde al suelo de error de Qwen4 (≈ 0,02-0,03 por un único redondeo Q8 extra).
- Repositorio con 0 descargas y 0 likes en la fecha de creación (2026-12-27): no hay validación comunitaria ni historial de uso en producción.
- No se documentan el pipeline, los idiomas soportados, la longitud de contexto oficial, las capacidades de tool calling o agentes, ni posibles sesgos.
- Riesgo de alucinación y sesgos heredados del modelo base: no evaluados ni documentados en esta información.
- Licencia Apache 2.0 heredada del modelo base; no se especifican restricciones adicionales ni términos del autor de la cuantización.
- Rivaliza con cuantizaciones calibradas (imatrix) que obtienen mejor KL a mayor tamaño (UD-Q4_K_XL, 24,7 GB, KL 0,059 en ruso y 0,023 en código): la ventaja del enfoque sin calibración es la independencia de dominio, no la calidad bruta.

## Enlaces

- Hugging Face: https://huggingface.co/AntonBaron/Qwen4-35B-A3B-H128-M2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF Q8_0 origen (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
