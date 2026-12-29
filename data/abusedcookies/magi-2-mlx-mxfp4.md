# AbusedCookies/MAGI-2-MLX-mxfp4

## Resumen
MAGI-2-MLX-mxfp4 es una derivación cuantizada no oficial del modelo multimodal generativo MAGI-2 de Sand AI, publicada por el usuario AbusedCookies. Su objetivo es hacer viable la inferencia del modelo completo de 482.000 millones de parámetros en memorias unificadas de Apple Silicon mediante MLX, cuantizando a `mxfp4` los bancos de expertos del bloque MoE y transmitiendo desde SSD los expertos no residentes. El paquete se publica como pipeline `text-to-video`, con generación de vídeo y audio, y el repositorio ocupa 283,80 GB en disco.

La arquitectura combina capas densas en BF16/FP32 con 36 bancos de expertos MoE (capas 2 a 37, 147.456 expertos) cuantizados a 4 bits con microscaling y `group_size=32`. El autor incluye un motor MLX propio con streaming `F_NOCACHE` de doble búfer para reducir la memoria residente a valores entre 35 y 85 GiB según la configuración. Es relevante porque demuestra un patrón de despliegue fuera de los vendors habituales: el modelo no cabe completo en memoria, pero los expertos se leen bajo demanda desde disco durante el forward pass.

El modelo depende de cinco repositorios complementarios: el propio checkpoint, TurboVAED, el VAE de Wan2.2, EAR-VAE y el codificador de texto Qwen3.5-27B en 4 bits. La verificación incluida en la model card se realizó en un Apple M5 Max con 128 GiB de memoria unificada, con un tiempo de carga de 31,81 s, 85,81 GiB de memoria MLX activa tras la carga y un único paso de forward de 168 tokens en 138,53 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques Mixture-of-Experts (36 bancos de expertos, capas 2 a 37) y capas densas en 0, 1, 38 y 39; adaptadores pre y post; hyper-connections; routers y expertos compartidos |
| Parametros totales | 482.000 millones (482B), segun la model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `mxfp4` (4 bits, microscaling floating point, `group_size=32`) solo en bancos de expertos `W_gate_up` y `W_down`; adaptadores, atencion, hyper-connections, routers, expertos compartidos y capas densas en BF16/FP32 originales |
| Idiomas soportados | No disponible |
| Licencia | MAGI Model Community License Agreement v1.0 (nombre de licencia: `magi-model-community-license`) |
| Formato de pesos | Safetensors por shards: `adapters.safetensors`, `layer_00_dense.safetensors` a `layer_39_dense.safetensors`, `layer_02_experts.safetensors` a `layer_37_experts.safetensors`, `audio_latent_stats.safetensors` |

## Arquitectura y entrenamiento
El modelo base MAGI-2 de Sand AI es un transformer multimodal con bloques MoE en las capas 2 a 37 y capas densas en los extremos (0, 1, 38 y 39). La derivación publicada mantiene intactos los componentes críticos para la estabilidad numérica: adaptadores (`pre_adapter` y `post_adapter` en FP32), pesos de atención, hyper-connections, routers, expertos compartidos y capas densas. Solo los bancos de expertos `W_gate_up` y `W_down` se cuantizan a `mxfp4`, lo que reparte el peso en 37,37 GB de componentes densos y 246,42 GB de expertos cuantizados.

El motor incluido en `code/magi2_mlx/` implementa un transformer MLX independiente con streaming de expertos desde SSD mediante `F_NOCACHE` y doble búfer, un wrapper del codificador de texto Qwen3.5-27B en MLX, wrappers de VAE y una CLI. El parámetro `--resident-layers` controla cuántas capas MoE se mantienen en memoria: con 8 capas residentes el proceso ocupa unos 85,81 GiB tras la carga; con 4 capas baja a unos 60 GiB; con 0 capas baja a unos 35 GiB. La model card no detalla datos de entrenamiento, número de tokens, composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades
- Generación de vídeo a partir de texto (`text-to-video`), con resolución y duración configurables (el ejemplo de la CLI usa 540p, 5 s y 12,5 fps).
- Generación de vídeo a partir de imagen (etiqueta `image-to-video` en el repositorio).
- Generación de audio conjunta, mediante el módulo EAR-VAE y las estadísticas de latentes de audio incluidas en `audio_latent_stats.safetensors`.
- Condicionamiento por texto en inglés mediante el codificador Qwen3.5-27B en 4 bits.
- Inferencia en Apple Silicon mediante la librería MLX, con streaming de expertos desde SSD.
- Despliegue con reducción de memoria residente mediante el parámetro `--resident-layers`.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explícito.

## Casos de uso
- Generación de clips de vídeo de 5 segundos con audio sincronizado en equipos Apple Silicon: el motor MLX y los wrappers VAE incluidos en el paquete permiten ejecutar la tubería completa desde línea de comandos con una sola orden `python -m magi2_mlx.cli generate`.
- Prototipado de vídeo a partir de texto en un Mac de 128 GB: la configuración `--resident-layers 8` mantiene el modelo cargado en 85,81 GiB y sirve para iterar sobre prompts sin recompilar pesos.
- Ejecución en Mac de 64 GB con una ventana reducida de capas residentes: con `--resident-layers 0` el modelo se mantiene en unos 35 GiB y descarga los expertos restantes desde SSD, lo que habilita pruebas puntuales en estaciones de trabajo de gama alta con Apple Silicon.
- Investigación sobre streaming de expertos MoE desde almacenamiento: el paquete incluye `smoke.json` con el registro de lectura directa `F_NOCACHE` (191,66 GB leídos a 3,11 GB/s), útil como referencia para estudios de offload de pesos.
- Generación de audio acompañante para vídeo mediante EAR-VAE, aprovechando que el paquete incluye el wrapper y las estadísticas de normalización de latentes de audio.
- Evaluación comparativa de cuantización en producción audiovisual: al mantener en BF16/FP32 los componentes sensibles (adaptadores, routers, atención) y cuantizar solo los expertos, sirve para medir el impacto de `mxfp4` en la calidad de las salidas.
- Reproducción de experimentos de generación vídeo-a-audio en entornos de laboratorio con licencia no comercial, dado que la licencia permite uso, modificación y cuantización no comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta cifras de verificación de ejecución en un Apple M5 Max (128 GiB, `mlx 0.32.5`, macOS `27.3.1`):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 31,81 s (8 capas MoE fijadas en memoria y todos los pesos densos) |
| Memoria MLX activa tras la carga | 85,81 GiB |
| Memoria MLX pico durante el forward | 98,96 GiB |
| Aciertos de capas residentes | 8 |
| Lecturas directas `F_NOCACHE` desde disco | 28 |
| Volumen leido desde SSD | 191,66 GB a 3,11 GB/s |
| Forward de un paso (168 tokens) | 138,53 s, todas las salidas de velocidad de vídeo y audio finitas |

## Requisitos de hardware
- Memoria estimada: unos 35 GiB residentes con `--resident-layers 0`, unos 60 GiB con 4 capas residentes y unos 85,81 GiB con 8 capas residentes (98,96 GiB de pico durante el forward).
- Equipo de referencia verificado: Apple M5 Max con 128 GiB de memoria unificada, mlx 0.32.5 y macOS 27.3.1.
- Equipos recomendados: Mac con 128 GiB para la configuración de 8 capas residentes; Mac con 64 GiB para la configuración de 0 capas residentes.
- Compatibilidad con GPU NVIDIA o AMD: no disponible. El paquete está diseñado para Apple Silicon con MLX; no se documentan pesos GGUF ni despliegue en vLLM o TGI.
- Opciones de despliegue: motor MLX incluido en `code/magi2_mlx/` con CLI propia y streaming `F_NOCACHE`; no se documentan integraciones con Ollama, llama.cpp, vLLM ni TGI.
- Almacenamiento: el repositorio ocupa 283,80 GB (264,31 GiB) repartidos en 36 shards de expertos de 6,85 GB cada uno, más los pesos densos y los cinco repositorios complementarios.
- Rendimiento en inferencia: un único paso de forward de 168 tokens tarda 138,53 s; no se documenta latencia ni throughput para una generación completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2-MLX-mxfp4 | 482B | No disponible | Safetensors en `mxfp4` + motor MLX | MAGI Model Community License v1.0, solo no comercial | Hugging Face (AbusedCookies) |
| sand-ai/MAGI-2 | No disponible | No disponible | Pesos originales del modelo base | Licencia de Sand AI, no detallada en la informacion disponible | Hugging Face (sand-ai) |
| Wan-AI/Wan2.2-TI2V-5B | 5B (según nombre del repositorio) | No disponible | VAE complementario del paquete | No disponible | Hugging Face (Wan-AI) |
| mlx-community/Qwen3.5-27B-4bit | 27B en 4 bits | No disponible | Cuantización MLX de 4 bits | No disponible | Hugging Face (mlx-community) |

Nota: los dos últimos modelos no son alternativas directas a MAGI-2, sino componentes complementarios que el propio paquete requiere. No se dispone de otros modelos comparables en la misma categoría (generación de vídeo y audio con MoE de gran escala) en la información disponible.

## Limitaciones y advertencias
- Licencia: la MAGI Model Community License Agreement v1.0 permite uso, modificación y cuantización no comerciales, pero cualquier uso comercial exige una licencia por escrito de Sand AI. Prohibido entrenar o destilar otros modelos con los pesos o las salidas.
- Redistribución: se deben conservar `LICENSE` y `NOTICE`.
- Derivación no oficial: el repositorio lo publica un tercero (AbusedCookies), sin respaldo de Sand AI; la calidad de la conversión `mxfp4` no está certificada por el autor original.
- Rendimiento muy limitado: 138,53 s por paso de forward de 168 tokens en un M5 Max; no se ha documentado el tiempo total de una generación completa ni el número de pasos necesarios.
- Memoria: requiere al menos 35 GiB residentes y recomendablemente 128 GiB para mantener 8 capas en memoria; no es viable en GPUs de consumo convencionales.
- Almacenamiento y E/S: el streaming mide 3,11 GB/s en el equipo de referencia; discos SSD más lentos o con menos ancho de banda aumentarán el tiempo de forward de forma proporcional.
- Dependencias complejas: necesita cinco repositorios y código upstream clonado (`SandAI-org/MAGI-2`), con wrappers de tres VAE distintos.
- Idiomas: no se documentan idiomas soportados; los ejemplos de prompt están en inglés.
- Inestabilidad numérica: aunque el autor reporta salidas finitas en la verificación, la cuantización de expertos puede degradar la calidad de las salidas respecto al modelo base.
- Sesgos: no se documenta análisis de sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación en prompts de vídeo: no evaluado; no hay benchmarks de fidelidad vídeo-texto en la información disponible.
- Uso en producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no se documenta soporte, mantenimiento ni versionado estable.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AbusedCookies/MAGI-2-MLX-mxfp4
- Modelo base: https://huggingface.co/sand-ai/MAGI-2
- VAE complementario TurboVAED: https://huggingface.co/sand-ai/MAGI-2-TurboVAED
- VAE complementario Wan2.2: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE de audio EAR-VAE: https://huggingface.co/earlab/EAR_VAE
- Codificador de texto Qwen3.5-27B en 4 bits: https://huggingface.co/mlx-community/Qwen3.5-27B-4bit
- Código upstream de referencia: https://github.com/SandAI-org/MAGI-2.git
- Registro de verificación incluido en el repositorio: `smoke.json`
- Manifiesto de shards y cuantización: `manifest.json`
- Licencia: `LICENSE` (MAGI Model Community License Agreement v1.0) y `NOTICE`
