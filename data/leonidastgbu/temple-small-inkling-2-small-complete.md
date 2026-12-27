# LeonidasTGBU/Temple-Small-Inkling-2-Small-Complete

## Resumen

Temple-Small-Inkling-2-Small-Complete es un paquete de publicación autocontenido del modelo Inkling2, identificado como Temple-Small, desarrollado por el usuario LeonidasTGBU. Se distribuye como un bundle completo que incluye los pesos en formato safetensors (25 shards, 366,46 GiB), parches de motor para vLLM, kernels de serving, scripts de utilidades y un manifiesto SHA-256 de integridad.

Técnicamente se trata de un modelo de arquitectura MoE con 48 capas de atención, dimensión oculta de 4608, 48 cabezas de atención y 8 cabezas KV, con un vocabulario de 201.024 tokens y una longitud máxima declarada de 32.768 posiciones. El bundle incluye además evidencias de pruebas internas de serving que reportan soporte de MLA (Multi-head Latent Attention) con compresión de KV y una prueba de recuperación en contexto largo de hasta 200.000 tokens con recall de 1,0.

Su relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes, la licencia no está especificada y los resultados de las pruebas de arquitectura provienen del propio autor sin verificación externa. Es un artefacto de interés para investigadores que quieran evaluar la arquitectura Inkling2, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2 (Inkling2ForConditionalGeneration), MoE, 48 capas de atención, head_dim 128, rope_theta 1.000.000 |
| Parametros totales | no disponible (tamaño del repo: 393,5 GB; shards: 25 safetensors de 366,46 GiB) |
| Parametros activos | 26,979 B (declarado en el recibo del autor) |
| Longitud de contexto | 32.768 posiciones en `max_position_embeddings`; el recibo reporta pruebas a 200.000 tokens |
| Tipos de cuantizacion | 8-bit (tag `modelopt`); el bundle incluye scripts de kernel `packed_5trit_kernel.py` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (25 shards), bfloat16 en el checkpoint maestro |

## Arquitectura y entrenamiento

Inkling2 es un transformer denso en atención con arquitectura MoE, configurado con 48 capas (`num_attn_layers` = 48), `hidden_size` de 4608, 48 cabezas de consulta y 8 cabezas KV (GQA con ratio 6:1), `head_dim` de 128, `rope_theta` de 1.000.000 y vocabulario de 201.024 tokens. El recibo de serving del autor (flag `eval.fleet_200k_mla_3x_gate_v1`) documenta una implementación de MLA con dimensión latente `d_c` = 256 y `d_r` = 64, con una compresión de KV de 31,03x respecto a bf16 (196.608 bytes/token en bf16 frente a 6336 bytes/token con MLA sub-4). La prueba de absorción reporta una diferencia máxima absoluta de 6e-08.

En cuanto a entrenamiento, la model card no aporta ningún dato sobre número de tokens, composición del dataset, proceso de RLHF/DPO ni método de alineación. El recibo interno documenta que, con el factor YaRN en 1,0, la prueba de aguja en un pajar a 200.000 tokens (depths 0,1/0,4/0,7/0,95 y posiciones 20k/80k/140k/190k) obtuvo 4 aciertos sobre 4, y que el error máximo de RoPE en fp64 fue 1,192e-07. También se insinúa una prueba `check2b_dense_256_uuid_niah` cuyo resultado viene truncado en el README. El bundle incluye un cartucho `engram_cartridge_v2.py` y un script `dual_engram_coadapt.py`, lo que sugiere una mecanismo de memoria externa denominado "Engrams" cuya descripción técnica no se detalla.

## Capacidades

- Generación de texto conversacional, con plantilla de chat (`conversational`).
- Procesamiento multimodal de entrada imagen-texto (`image-text-to-text`).
- Razonamiento y matemáticas básicas: el ejemplo de la model card es "Explain why 17 is prime."
- Inferencia en contexto largo: las pruebas declaradas por el autor reportan recuperación correcta a 200.000 tokens.
- Compatibilidad con vLLM mediante un plugin empaquetado (`engine_patches/temple_vllm_plugin`) y endpoints compatibles.
- Ejecución condensada en 8 bits: el bundle incluye kernel de 5 trits empaquetado y scripts de coadaptación de Engrams.
- Soporte de `trust_remote_code` en `transformers` para carga con código propio del repositorio.

## Casos de uso

- Evaluación de la arquitectura Inkling2: investigadores que quieran comparar el comportamiento de MLA con compresión de KV frente a GQA estándar en contextos largos, usando las pruebas NIAH incluidas en el bundle.
- Procesamiento de documentos extensos con memoria KV reducida: el esquema MLA documentado (6336 bytes/token frente a 196.608 bytes/token en bf16) permite abrir contextos muy largos en menos memoria, adecuado para análisis de corpus largos en investigación.
- Servicio con vLLM en clúster: el bundle trae plugin de motor y kernels de serving que permiten integrar el modelo en infraestructura de inferencia existente con `temple_vllm_plugin` y ejecución en bf16 con `--max-model-len 16384`.
- Experimentación con cuantización de 5 trits: el kernel `packed_5trit_kernel.py` permite estudiar formatos de pesos sub-8-bit en modelos MoE con 26,98B parámetros activos.
- Prototipado multimodal imagen-texto: el pipeline `image-text-to-text` admite pruebas de descripción de imagen y pregunta-respuesta visual en entornos de laboratorio.
- Verificación de integridad de artefactos: el manifiesto `SHA256SUMS.txt` y los scripts `runa_flags.py` sirven como plantilla para desplegar bundles verificables en pipelines internos de MLOps.
- Estudio de sistemas de memoria externa (Engrams): los scripts `engram_cartridge_v2.py` y `dual_engram_coadapt.py` permiten reproducir y auditar el mecanismo de memoria fuera de los pesos, útil en investigación aplicada a memoria de largo plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas métricas presentes son pruebas de arquitectura y serving internas del autor:

| Prueba | Metrica | Valor |
|---|---|---|
| MLA sub-4 KV | Compression ratio KV | 31,03x (6336 vs 196.608 bytes/token) |
| MLA sub-4 KV | Absorption max abs diff | 6e-08 |
| MLA sub-4 KV | Contexto a 200k, bf16 | 36,621 GiB |
| MLA sub-4 KV | Contexto a 200k, MLA | 1,1802 GiB |
| NIAH a 200.000 tokens | Needle recall | 1,0 (4/4) |
| RoPE fp64 | Max err | 1,192e-07 |
| Configuración | Parámetros activos | 26,979 B |

## Requisitos de hardware

- VRAM para inferencia en bfloat16: el recibo del autor asume `cuda:0` y el checkpoint maestro se declara `master_bf16_hf`, con `weight_bytes` de 390.056.448.320 bytes (≈ 363,2 GiB). En bf16, los pesos solos superan 363 GiB, por lo que se requiere un nodo multi-GPU de al menos 8x80 GB o 8x141 GB (H100/H200) para la carga completa en un solo grupo de tensor parallelism.
- En 8 bits (la cuantización anunciada en los tags): estimación aproximada de 195 GiB de pesos, lo que permite despliegue en 4x80 GB o 2x141 GB.
- No cabe en GPU consumer: ni RTX 4090 (24 GB) ni RTX 3090/4090 pueden alojar los pesos completos ni con cuantización agresiva a 4 bits (≈ 100+ GiB).
- Contexto muy largo: el recibo indica 1,18 GiB de caché KV para 200.000 tokens con MLA, frente a 36,621 GiB en bf16 sin compresión, lo que facilita contextos extensos si la GPU tiene capacidad para el modelo.
- Opciones de despliegue previstas: `transformers` con `trust_remote_code=True`, `vLLM` con `--dtype bfloat16 --trust-remote-code --max-model-len 16384 --gpu-memory-utilization 0.85` usando el plugin incluido, y scripts propios (`run_with_engrams.py`). No se publican adaptadores para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no reporta tokens por segundo ni latencia p50/p99.

## Comparativa con modelos similares

No disponible con rigor: el repositorio no publica una descripción completa del modelo ni resultados comparables con benchmarks estándar, y la licencia e idiomas no están especificados. La arquitectura MoE con ~27 B parámetros activos y ~67 B totales estimados por tamaño de pesos (366 GiB en bf16 ÷ 2 bytes ≈ 183B parámetros; se advierte que este cálculo no está verificado) sugiere comparación con modelos MoE abiertos de escala similar, pero no hay datos de rendimiento público para sostener una comparativa.

| Criterio | Temple-Small-Inkling-2-Small-Complete | Referencias comparables |
|---|---|---|
| Parametros activos | 26,979 B (autor) | no disponible |
| Contexto | 32.768 (config); 200k en pruebas del autor | no disponible |
| Licencia | no disponible | no disponible |
| Disponibilidad | 0 descargas, 0 likes | no disponible |
| Benchmarks publicos | no disponibles | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no hay permiso otorgado explícitamente para uso comercial, redistribución ni modificación. Tratar como uso solo para investigación interna hasta obtener aclaración del autor.
- Idiomas no documentados: no existe información sobre rendimiento multilingüe; el único ejemplo de prompt está en inglés.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni similares que permitan evaluar calidad frente a modelos comparables.
- Código remoto obligatorio: la carga requiere `trust_remote_code=True`, lo que ejecuta código del autor en la máquina del usuario. Auditar `modeling_*.py` y el plugin vLLM antes de desplegar.
- Riesgo de alucinación no cuantificado: no se aportan datos sobre tasas de alucinación, calibración ni evaluaciones de seguridad.
- Pruebas internas no verificadas: las métricas de NIAH, compresión MLA y RoPE provienen de un recibo del autor sin revisión independiente; se reporta con el caveat correspondiente.
- Volumetría muy elevada: 393,5 GB de repo y 25 shards de safetensors hacen inviable la descarga en estaciones de trabajo convencionales y dificultan el despliegue en producción.
- Metadatos incompletos: la plantilla de chat, la tokenización y los parámetros de generación recomendados no están documentados; el `AutoModelForCausalLM` usado en el ejemplo contrasta con `Inkling2ForConditionalGeneration` del recibo, lo que puede indicar inconsistencias en la integración con `transformers`.
- Etiquetas de razonamiento: la model card no documenta etiquetas think ni modo de razonamiento explícito; no debe asumirse su soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Small-Inkling-2-Small-Complete
- No se han encontrado papers, blogs, repositorios de código o demos adicionales en la información disponible.
