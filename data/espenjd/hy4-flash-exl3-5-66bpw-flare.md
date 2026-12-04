# EspenJD/Hy4-flash-EXL3-5.66bpw-FLARE

## Resumen

Hy4-flash EXL3 5.66bpw + Vision para Flare es un paquete de inferencia precompilado y firmado que empaqueta el modelo `tencent/Hy4-flash` (un MoE de 220B parametros con vision) cuantizado a 5.66 bits por peso en formato EXL3, junto con un runtime nativo propietario llamado HyperFlare. Lo publica el usuario independiente EspenJD, no Tencent, y deriva del modelo base oficial de Tencent mediante una cuantizacion mixta de precision. El objetivo no es distribuir pesos en un formato estandar, sino entregar un artefacto listo para ejecutar sobre dos GPU NVIDIA SM120 (Blackwell) de 96 GiB con cero dependencias de Python, PyTorch o compilacion CUDA.

El modelo subyacente combina una arquitectura MoE con un modulo de vision de 27 capas y 3D M-RoPE, ademas de un mecanismo de decodificacion especulativa de cinco borradores (DFly2) y un componente que el autor denomina Engram en FP8. El paquete incluye 714 kernels CUDA compilados para SM120, 99 grafos CUDA capturados y un ejecutable Linux x86-64 firmado con Ed25519.

Su relevancia es acotada pero tecnica: demuestra un pipeline de cuantizacion y despliegue de muy baja latencia (hasta 9.712 tok/s en prefill de 64k y 157,5 tok/s en decodificacion con concurrencia 1) sobre hardware Blackwell, con verificacion de calidad frente a logits BF16 de referencia. No es un modelo para usar con Transformers, vLLM, SGLang o llama.cpp, y su licencia es la Tencent Hy License 1.0, no una licencia open source permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (27 capas), 3D M-RoPE, FP8 Engram y decodificacion especulativa DFly2 de 5 borradores |
| Parametros totales | 220B (MoE) |
| Parametros activos | no disponible |
| Longitud de contexto | 128k tokens (configuracion de KV cache del paquete `gb202-tp2`) |
| Tipos de cuantizacion | EXL3 mixta de 5.66 bpw (K5/K6/K7), `lm_head` en FP32 sin cuantizar, Engram en FP8, vision tower en BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (`tencent-hy-license`) |
| Formato de pesos | Runtime core propietario HyperFlare (safetensors preparados + cubins CUDA + grafos capturados); no compatible con safetensors estandar de Transformers, GGUF ni EXL2/EXL3 convencional |

## Arquitectura y entrenamiento

El modelo base es un MoE de 220B parametros con una torre de vision de 27 capas y codificacion posicional 3D M-RoPE, lo que le permite procesar imagen y texto de forma conjunta. Sobre esa base, el autor aplica una cuantizacion EXL3 de precision mixta a 5.66 bits por peso con esquema K5/K6/K7, manteniendo el `lm_head` en FP32 sin cuantizar y la torre de vision en BF16 para preservar calidad. El componente Engram se almacena en FP8, con las capas L1, L11 y L21 en VRAM y L31 fijada en RAM del host mediante UVA (15,1 GiB de memoria fijada). La decodificacion especulativa usa un borrador DFly2 de cinco propuestas en BF16 completo.

La innovacion principal no esta en el entrenamiento (que corresponde a Tencent y del que la informacion disponible no detalla tokens ni composicion del dataset), sino en el runtime: 714 kernels CUDA compilados para SM120 con acumulacion FP32 y sin VRAM adicional, kernels MLA de decodificacion con Split-K, atencion paginada DSA, solapamiento DMA mediante Copy-Engine `ConcurrentAllReduce`, y 99 grafos CUDA capturados que cubren resoluciones de vision de 256 a 16.384. El autor reporta verificacion de calidad frente a logits BF16 de referencia con KLD mediana de 0,00072 sobre 30 posiciones y coincidencia top-1 exacta en 3 de 3 filas de chat/codigo/herramientas.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de 128k tokens.
- Procesamiento de imagen y texto (`image-text-to-text`): torre de vision de 27 capas con 3D M-RoPE, con grafos capturados para resoluciones de 256 a 16.384.
- Tool calling estricto con parser nativo (`<tool_calls:opensource>`) e identificadores de herramienta de 37 caracteres.
- Razonamiento paso a paso con parser de razonamiento propio del runtime Hy4 (etiquetas think).
- Decodificacion especulativa integrada (DFly2, 5 borradores) para reducir latencia en generacion.
- Soporte de vision OCR verificado en las pruebas funcionales del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes autonomos con tool calling: el runtime incluye parser nativo de herramientas y planificador `srpt`, lo que permite encadenar llamadas a funciones en flujos multi-paso con contexto de 128k tokens sin salir del ejecutable.
- Procesamiento de documentos con OCR y vision: la torre de vision en BF16 sin perdida y los grafos `vision256..vision16384` permiten extraer texto e informacion de imagenes de alta resolucion en un solo paso.
- Analisis de repositorios o corpus largos: con 128k de contexto y un KV cache de 1,085M tokens en la configuracion de 8 usuarios concurrentes, es adecuado para resumir o consultar documentacion extensa.
- Servicio de inferencia de baja latencia en produccion: los 157,5 tok/s a concurrencia 1 y 651,2 tok/s a concurrencia 8 sobre dos GPU Blackwell lo hacen viable para APIs internas con SLA estrictos.
- Prefill masivo de prompts largos: los 9.712 tok/s en prefill de 64k permiten ingerir documentos completos antes de responder, util en pipelines de retrieval aumentado.
- Evaluacion de cuantizacion y kernels: al incluir gates de KLD y pruebas funcionales documentadas, sirve como referencia reproducible para comparar tecnicas de cuantizacion EXL3 sobre hardware SM120.
- Despliegue aislado sin stack Python: el ejecutable firmado y la verificacion Ed25519 permiten montar el modelo en entornos con requisitos de integridad y sin PyTorch, util en infraestructura regulada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| KLD mediana (EXL3-Q1 vs BF16, 30 posiciones) | 0,00072 |
| KLD media | 0,05056 |
| KLD p25-p75 | [0,00001, 0,01330] |
| KLD p95 | 0,12237 |
| KLD maxima | 1,04898 |
| Coincidencia top-1 | 28/30 |
| KLD en chat/codigo/herramientas | 0,00000 / 0,00048 / 0,00000 (3/3 top-1 exacto) |
| Decodificacion C=1 | 157,5 tok/s |
| Decodificacion C=8 | 651,2 tok/s |
| Prefill 64k | 9.712 tok/s |
| AgentX p50 | 178,7 tok/s/usuario |
| Pruebas funcionales (matematicas, tool calling, OCR, needle de 80,6k) | 4/4 PASS |
| Needle frio de 80.560 tokens | 8,5 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 86,0 GiB fijos de pesos por GPU mas 8,45 GiB de KV cache por GPU en la configuracion `gb202-tp2`; el 100% de pesos y KV reside en VRAM.
- GPU: 2× NVIDIA RTX PRO 6000 Blackwell de 96 GiB (SM120), con PCIe P2P, `iommu=off` y Resizable BAR.
- No cabe en GPU de consumo: requiere dos aceleradores de 96 GiB; no es viable en RTX 4090 ni en una sola GPU.
- RAM del host: al menos 48 GiB, con 15,1 GiB fijados para la capa L31 del Engram en FP8.
- Almacenamiento: aproximadamente 180 GiB de NVMe; el paquete `gb202-tp2` ocupa 178,6 GiB.
- Sistema: Linux x86-64 con glibc ≥ 2.35 (por ejemplo Ubuntu 24.04); `ulimit -l unlimited` antes de arrancar.
- Despliegue: exclusivamente mediante el ejecutable `flare-linux-x86_64` incluido; no compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Latencia y throughput: 157,5 tok/s (C=1), 651,2 tok/s (C=8), 9.712 tok/s en prefill de 64k; needle de 80,6k resuelto en 8,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-flash EXL3 5.66bpw FLARE (este) | 220B MoE + vision | 128k | Runtime HyperFlare propietario, 2× SM120 | Tencent Hy License 1.0 | Paquete `gb202-tp2` en Hugging Face |
| tencent/Hy4-flash (base) | 220B MoE + vision | no disponible | Pesos originales (Transformers y otros) | Tencent Hy License 1.0 | Hugging Face |
| EspenJD/Hy4-flash-EXL3-5.66bpw | 220B MoE + vision | no disponible | Pesos EXL3 cuantizados sin runtime | Tencent Hy License 1.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El formato es propietario: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo; solo funciona con el ejecutable `flare` incluido y sobre el hardware exacto especificado.
- Requiere dos GPU SM120 de 96 GiB con PCIe P2P; no hay alternativa en hardware de consumo ni en una sola GPU.
- La licencia Tencent Hy License 1.0 no es open source permisiva; el uso comercial esta sujeto a sus terminos y debe revisarse antes de produccion.
- El autor es un publicador independiente (EspenJD), no Tencent; no hay garantias de soporte ni de mantenimiento a largo plazo.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 5.66 bpw introduce una KLD maxima de 1,04898 en el peor caso medido, con 2 de 30 posiciones sin coincidencia top-1.
- Los idiomas soportados no estan documentados en la informacion disponible, lo que impide garantizar cobertura multilingue.
- El paquete exige verificacion de firma Ed25519 y aceptacion manual de la licencia en el primer arranque, lo que complica despliegues automatizados.
- El rendimiento reportado proviene del propio autor y no ha sido replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EspenJD/Hy4-flash-EXL3-5.66bpw-FLARE
- Revision de ejecucion `gb202-tp2`: https://huggingface.co/EspenJD/Hy4-flash-EXL3-5.66bpw-FLARE/blob/gb202-tp2/README.md
- Pesos EXL3 de origen: https://huggingface.co/EspenJD/Hy4-flash-EXL3-5.66bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Repositorio del runtime: https://github.com/EspenJD/hyperflare-inference
- Recetas de despliegue: https://github.com/EspenJD/hyperflare-recipes
- Kernels CUDA SM120: https://github.com/EspenJD/exllamav3
