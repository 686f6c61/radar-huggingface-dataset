# Atlas3D/Qwen4-35B-A3B-GGUF

## Resumen

Atlas3D/Qwen4-35B-A3B-GGUF es un conjunto de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, publicado por Atlas 3D bajo licencia Apache-2.0. El modelo base es un transformer MoE de 35.896.231.808 parámetros totales con aproximadamente 3.000 millones de parámetros activos (según la nomenclatura A3B), orientado a tareas de imagen-texto-a-texto y conversación. La cuantización se realizó con llama.cpp fijado a un commit concreto y calibración imatrix abierta.

El repo incluye 38 ficheros (108,80 GiB en total) que preservan los 256/256 expertos MoE en las 40 capas sin usar tensores INT2/IQ2/IQ1, con cuatro variantes de tronco (Atlas-Q4_K_M, Atlas-IQ4_XS, Atlas-Q3_K_M, Atlas-IQ3_M), dos tablas PLE de capa 2 separadas para CPU, un módulo MTP, un proyector multimodal mmproj-BF16 y ficheros de verificación SHA-256. Su relevancia radica en que permite ejecutar un modelo MoE de ~35B en GPUs de consumo de 8 a 24 GB manteniendo todos los expertos vivos, a costa de alojar la tabla PLE de 20,5B parámetros en RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas SSM y atención QSA (según nombres de tensores: attn_*, ssm_*, ffn_*_shexp, ffn_gate_inp) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M (troncos); PLE-IQ4_NL, PLE-Q8_0; MTP-Q8_0; mmproj-BF16; imatrix GGUF |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), más FP8 nativo para atlas-ingine |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, complementado con componentes SSM y atención QSA (Qwen Sparse Attention). La cuantización de Atlas 3D mantiene token_embd.weight, output.weight, attn_*, ssm_* y ffn_*_shexp en Q8_0; los 41 routers (ffn_gate_inp) en F32; el indexer de QSA y blk.1.ple_conv1d.weight en BF16; y los 256 expertos enrutados (123 tensores MoE en blk.0..blk.40) a 3 bits o más, sin tensores INT2/IQ2/IQ1.

La tabla per_layer_token_embd.weight (160.003.584 x 128 = 20,48B valores) se separa a la carpeta PLE/ para residir en RAM del host con 0 B de VRAM en GPU. La calibración se realizó con el fichero abierto atlas_imatrix_qwen4.gguf, verificado con 0 solapamiento de seis-gramas respecto al conjunto de evaluación de perplejidad retenido. No se han publicado detalles sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en modo multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la inferencia multimodal no se ha probado en vivo en este repo.
- Razonamiento multi-paso y soporte de agentes mediante el formato conversacional.
- Capacidades de código (se realizaron pruebas con funciones Python en los receipts del autor).
- Generación de salida estructurada JSON (verificada con una prueba).
- Recuperación de aguja en contexto largo (needle retrieval a 44K tokens probada en Atlas-Q4_K_M y Atlas-IQ3_M).
- Decodificación especulativa mediante el módulo MTP-Q8_0 incluido.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional local en estaciones de trabajo con GPU de 24 GB: el tronco Atlas-Q4_K_M cabe completo en VRAM y la tabla PLE reside en RAM del host, permitiendo conversaciones multi-turno con calidad de cuantización Q4_K_M.
- Despliegue en portátiles con GPU de 8 GB: usando Atlas-IQ3_M con offload de expertos superiores a RAM/NVMe en llama.cpp, se mantienen todos los 256 expertos activos sin degradar a cuantizaciones de 2 bits.
- Procesamiento de documentos con contexto largo: la variante Atlas-IQ4_XS está optimizada para contexto largo y se recomienda en GPUs de 24 GB cuando la ventana de contexto es prioritaria.
- Servicio de inferencia en producción con atlas-ingine en FP8 nativo: el repo documenta comandos de serving nativos para Stage-2A que aprovechan el modo LRU para GPUs de 8 GB.
- Generación de código asistida en pipelines de CI/CD: el modelo base Qwen4-35B-A3B con soporte de tool calling y salida JSON puede integrarse en flujos automatizados de revisión de código.
- Análisis de imágenes en entornos con restricciones de VRAM: el proyector mmproj-BF16 (0,84 GiB) acompaña al tronco, aunque la inferencia multimodal no está verificada en vivo en este repo.
- Investigación reproducible de cuantizaciones MoE: el repo incluye SHA256SUMS.txt, recibos de GPU y un script verify_local_gguf.py en stdlib-only para auditar la integridad de los ficheros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente:

| Metrica | Resultado |
|---|---|
| Perplejidad retenida | 9 ventanas de 512 tokens (atlas_heldout_ppl_eval.txt) |
| Aguja a 44K tokens | Probada en Atlas-Q4_K_M y Atlas-IQ3_M; no probada en Atlas-IQ4_XS ni Atlas-Q3_K_M |
| Pico VRAM GPU completa (V100 32GB) | 17,54-22,64 GiB según variante |
| VRAM con offload MoE (V100, 3.522 tokens de prompt) | 9,43-9,61 GiB (<= 12 GiB) |
| Pruebas de humo | N=10 hechos, N=3 funciones Python, N=1 comprobación JSON |

## Requisitos de hardware

- VRAM estimada para inferencia: 17,54-22,64 GiB con tronco completo en GPU (medido en Tesla V100-PCIE-32GB); 9,43-9,61 GiB con offload de expertos MoE superiores a CPU (<= 12 GiB).
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para tronco completo; RTX 4060 Ti 16G, RTX 5070 Ti para offload parcial; RTX 3060 12G, RTX 4070 para offload con -ot; RTX 4060 Laptop 8G para offload agresivo o modo LRU de atlas-ingine.
- Cabe en GPU de consumo: sí, con las estrategias de offload descritas, aunque las tarjetas físicas de 8/12/16/24 GB no se probaron en vivo en este repo.
- RAM del host: 16-32 GB para PLE-IQ4_NL (10,73 GiB); 32-64+ GB para PLE-Q8_0 (20,27 GiB).
- Opciones de despliegue: llama.cpp (con soporte nativo qwen4exp y --ple, commit c3e91d61a262592ee475a3f8fd4c48253a0e4432), atlas-ingine (FP8 nativo Stage-2A), y alineado con Niko1221/Strata (no probado).
- Latencia y throughput: no disponibles; las comparaciones entre variantes están confundidas por cuantización concurrente en segundo plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Atlas3D/Qwen4-35B-A3B-GGUF | 35,9B (MoE, ~3B activos) | No disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35,9B (MoE, ~3B activos) | No disponible | Apache-2.0 | BF16 en Hugging Face |
| Niko1221/Strata | No disponible | No disponible | No disponible | GGUF alineado en formato (no probado) |

## Limitaciones y advertencias

- La inferencia de visión con mmproj-BF16 no se ha probado en vivo; solo se verificaron SHA-256 y cabecera GGUF.
- La recuperación de aguja a 44K no se probó en Atlas-IQ4_XS ni Atlas-Q3_K_M.
- Las pruebas en vivo se realizaron en Tesla V100-PCIE-32GB (sm_70), no en tarjetas RTX de 8/12/16/24 GB ni en WSL2.
- Las comparativas de velocidad entre variantes están confundidas por cuantización en segundo plano concurrente en tres de las cuatro variantes.
- Las pruebas de humo comparten conceptos introductorios con el fichero de calibración (2/3 de código, 3/10 de hechos), lo que puede inflar resultados.
- El conjunto de perplejidad retenido repite 16 párrafos 4 veces (9 ventanas de 512 tokens), por lo que no es una evaluación amplia.
- Los pesos cuantizados heredan las limitaciones y sesgos del modelo base Qwen/Qwen4-35B-A3B.
- El autor declara certifies_zero_unknowns: false; existen áreas no auditadas.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Uso comercial permitido por la licencia Apache-2.0, pero sujeta a las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- Modelo alineado en formato: https://huggingface.co/Niko1221/Strata
