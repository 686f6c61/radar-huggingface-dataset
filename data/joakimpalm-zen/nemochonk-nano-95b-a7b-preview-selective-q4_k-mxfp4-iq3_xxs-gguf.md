# Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-selective-Q4_K-MXFP4-IQ3_XXS-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI como parte de su ecosistema de pesos abiertos. Esta ficha documenta una cuantizacion GGUF derivada del checkpoint oficial `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Joakimpalm-Zen con el nombre `selective-Q4_K-MXFP4-IQ3_XXS-GGUF`. La cuantizacion emplea una estrategia de precision mixta selectiva: mantiene los 512 expertos enrutados por capa sin podar, conserva los 80 expertos mas activos de cada capa MoE (que representan el 60,93 % de las selecciones del enrutador) y todos los expertos MTP en MXFP4 sin perdidas, y aplica Q4_K e IQ3_XXS al resto.

El modelo resuelve el cuello de botella de memoria de la variante Q8_0-MXFP4 oficial (55,11 GB): esta compilacion ocupa 41,70 GB en disco y reduce la RAM mapeada en CUDA de 42,30 GB a 29,13 GB, lo que permite ejecutar contextos de 1.048.576 tokens con decodificacion especulativa MTP en 13,66 GiB de VRAM y 32,39 GiB de RAM, o en Macs Apple Silicon de 64 GB. Incluye ademas un proyector multimodal Pixtral en BF16 de 3,34 GB. Su relevancia radica en hacer viable un modelo de ~95B parametros con vision y contexto de 1M tokens en hardware de consumo (RTX 5060 Ti 16 GB, Macs de 64 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 512 expertos enrutados por capa, con torre de vision Pixtral de 30 capas y modulo MTP para decodificacion especulativa |
| Parametros totales | 98.492.739.727 (~95B nominales; A7B indica ~7B activos) |
| Parametros activos | ~7B (denominacion A7B del modelo base; no se detalla el valor exacto) |
| Longitud de contexto | 1.048.576 tokens (1M, hibrido, verificado con `-c 1048576` y `--draft mtp`) |
| Tipos de cuantizacion | Precision mixta selectiva: Q4_K / IQ3_XXS en expertos en frio, MXFP4 en top-80 expertos calientes por capa y en expertos MTP; proyector multimodal BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (otra; enlazada como LICENSE.md) |
| Formato de pesos | GGUF (41,70 GB el backbone de texto + 3,34 GB el mmproj Pixtral) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Transformer MoE con 512 expertos enrutados por capa. La cuantizacion conserva todos los expertos sin podar y aplica un perfil de calibracion empirica de 28 capas para identificar los expertos calientes (top-80 por capa, 60,93 % de las selecciones del enrutador), que se mantienen en MXFP4 sin perdidas; el resto se comprime a Q4_K o IQ3_XXS. Incluye una torre de vision Pixtral de 30 capas con un merger de parches 2x2, convertida a BF16/F32 sin perdidas. Tambien incorpora un mecanismo MTP (multi-token prediction) para decodificacion especulativa, con todos sus expertos enrutados en MXFP4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Las innovaciones tecnicas destacables de esta compilacion son la precision mixta selectiva con perfil de expertos calientes, el soporte de contextos de 1M tokens mediante arenas Sparse-MQA en FP8 mapeadas en host y BFloat16 MTP, y la colocacion de doble buffer en Metal 4 para Macs de 64 GB (respetando el limite de 36 GiB por buffer de macOS). La compatibilidad requiere Xyntetik Runner PR #1278 (1.29.0+) con kernels Q4_K/Q6_K/IQ3_XXS para CPU AVX-512 VNNI, CUDA INT8 Tensor Cores `sm_120` y Metal 4 `mpp::tensor_ops`.

## Capacidades

- Generacion de texto conversacional multilingue (idiomas concretos no disponibles en la informacion).
- Comprension de imagenes y texto (pipeline image-text-to-text) via proyector Pixtral de 30 capas, cargable con `--mmproj`.
- Razonamiento y generacion de codigo (capacidades generales del modelo base; sin benchmarks especificos publicados en esta ficha).
- Tool calling y function calling: protocolo verificado 6/6 en casos A, B y C, en modo buffered y streaming, con `--mmproj` y `--draft mtp` activos.
- Decodificacion especulativa nativa con MTP (`--draft mtp`), con invarianza de colocacion verificada a 0 ULP entre distintas configuraciones de expertos calientes y contextos.
- Contexto largo de hasta 1.048.576 tokens en configuraciones de 16 GB de VRAM CUDA + 64 GB de RAM.
- Capacidad multimodal nativa con paridad numerica frente a la referencia float32 de transformers 5.27.0 (coseno = 1,00000000 en CPU SIMD, CUDA y Metal 4).
- Compatibilidad con endpoints conversacionales (`endpoints_compatible`).

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno extensas con historial completo y documentos de referencia sin truncamiento, usando el modo conversacional y el soporte de tool calling para consultar sistemas internos.
- Analisis de documentos extensos con imagenes: el proyector Pixtral permite procesar contratos, informes o articulos escaneados junto con texto largo en una sola ventana, adecuado para extraccion de datos y resumenes sobre corpus de cientos de miles de tokens.
- Generacion de codigo en produccion: el tool calling verificado (6/6) y la compatibilidad con endpoints permiten integrarlo en pipelines de CI/CD para generacion, revision y correccion de codigo con llamadas a herramientas.
- Asistentes de agentes multi-paso: la decodificacion especulativa MTP (53,86 tok/s en chat en RTX 5060 Ti 16 GB) reduce la latencia por paso, haciendo viable razonamiento multi-paso y planificacion en entornos interactivos.
- Despliegue en Macs Apple Silicon de 64 GB: la colocacion de doble buffer en Metal 4 bajo el limite de 36 GiB por buffer permite ejecutar el modelo completo (incluida vision) en estaciones de trabajo Mac sin GPU dedicada.
- Procesamiento de imagenes medicas o tecnicas en investigacion: el pipeline image-text-to-text con proyector de paridad numerica exacta (coseno = 1,0) es adecuado para tareas experimentales de descripcion y razonamiento visual, siempre bajo revision humana.
- Inferencia de contexto masivo en escritorio: los 1M tokens con solo 13,66 GiB de VRAM y 32,39 GiB de RAM habilitan tareas de recuperacion y sintesis sobre bibliotecas enteras en equipos de consumo.

## Benchmarks y rendimiento

Las mediciones publicadas corresponden a la fidelidad de la cuantizacion frente al padre, no a benchmarks estandar de tareas.

| Metrica | Este build (41,70 GB) | Q8_0-MXFP4 (55,11 GB) | Referencia float32 |
|---|---|---|---|
| Mean KL (full-vocab-f64, 262.144 tokens) | 0.097385 | no disponible | 0 (referencia) |
| Median KL | 0.062222 | no disponible | 0 (referencia) |
| Top-1 con margen >= 0.50 nats | 95,27 % (1.411/1.481) | no disponible | no disponible |
| Top-1 plano (2.047 posiciones) | 84,17 % | no disponible | no disponible |
| Tokens siguientes acertados | 1.017/2.047 (49,68 %), NLL 2,559724 | 1.029/2.047 (50,27 %), NLL 2,472812 | NLL 2,469399 |
| Decode plano (RTX 5060 Ti 16 GB) | 50,53 tok/s | no disponible | no disponible |
| Decode chat con `--draft mtp` | 53,86 tok/s | no disponible | no disponible |
| Decode a contexto 1M | 41,31–48,13 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica que el build no alcanza los objetivos internos de su casa (mean KL <= 0,05 y top-1 con margen >= 97 %).

## Requisitos de hardware

- VRAM estimada: 13,66 GiB para contexto de 1M con `--draft mtp`; el resto del backbone puede residir en RAM mapeada en host (32,39 GiB necesarios para 1M).
- RAM mapeada en CUDA: 29,13 GB (frente a 42,30 GB del build Q8_0-MXFP4).
- GPU probadas: GeForce RTX 5060 Ti 16 GB (50,53 tok/s plano, 53,86 tok/s chat con MTP, 41,31–48,13 tok/s a 1M); requiere CUDA `sm_120` INT8 Tensor Cores para los kernels mixtos.
- Apple Silicon: compatible con Macs de 64 GB mediante doble buffer Metal 4 bajo el limite de 36 GiB por buffer; verificado en M5 con `mpp::tensor_ops`.
- CPU: kernels AVX-512 VNNI para CPU SIMD.
- Despliegue: exclusivamente mediante Xyntetik Runner PR #1278 (1.29.0+) con soporte de `--mmproj`, `--draft mtp` y `--hot-experts`; otros runners GGUF estandar no implementan los kernels mixtos Q4_K/Q6_K/IQ3_XXS de NemoChonk.
- Latencia: no se publican latencias p50/p99; los throughputs anteriores son las unicas mediciones disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Este build (selective Q4_K-MXFP4-IQ3_XXS) | ~95B (A7B) | 1M | GGUF, 41,70 GB + 3,34 GB mmproj | mistral-5-ecosystem-open-weight-license | Mean KL 0,097; top-1 margen 95,27 %; pensado para 64 GB Mac y 16 GB CUDA |
| NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF (hermano) | ~95B (A7B) | no disponible | GGUF, 55,11 GB | misma | Mean KL no reportado; NLL 2,472812; excede los 48 GiB de working set en Mac de 64 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (padre) | ~95B (A7B) | no disponible | safetensors (float32/PyTorch) | misma | Referencia de calidad; NLL 2,469399; requiere hardware de datacenter |
| Otras alternativas MoE abiertas | no disponible | no disponible | no disponible | no disponible | No se proporcionan modelos comparables en la informacion disponible |

## Limitaciones y advertencias

- Fidelidad de cuantizacion insuficiente para los objetivos del autor: mean KL 0,097385 frente al umbral de 0,05, y 95,27 % de top-1 con margen frente al 97 % objetivo. Perdida medible respecto al modelo base.
- Riesgo de alucinacion inherente a la cuantizacion a Q4_K/IQ3_XXS; se recomienda validacion en tareas criticas.
- Practicamente sin adopcion: 0 descargas y 0 likes en el momento del registro; es un artefacto de investigacion sin comunidad de usuarios.
- Dependencia estricta de Xyntetik Runner PR #1278 (1.29.0+); no es ejecutable con llama.cpp, Ollama, vLLM o TGI estandar sin implementar los kernels mixtos.
- Licencia `mistral-5-ecosystem-open-weight-license`: no es una licencia de codigo abierto OSI; deben revisarse las restricciones de la licencia del ecosistema Mistral antes de uso comercial.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- El proyector Pixtral es un componente adicional de 3,34 GB que debe cargarse con `--mmproj`; sin el, no hay capacidades de vision.
- Colocacion de memoria especifica: el soporte de 64 GB en Mac depende de la estrategia de doble buffer del runner y de mantenerse por debajo de los 36 GiB por buffer de macOS.
- Contexto de 1M tokens verificado solo en el entorno del autor (16 GB CUDA + 64 GB RAM); no hay verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-selective-Q4_K-MXFP4-IQ3_XXS-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview (revision `9cd610c3f4de`)
- Build hermano Q8_0-MXFP4: https://huggingface.co/Joakimpalm-Zen/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-GGUF
- Repositorio Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- PR #1278 (kernels mixtos): https://github.com/Joakimpalm-Zen/xyntetik-runner/pull/1278
- Registro de derivacion: `./NemoChonk-Nano-95B-A7B-Preview-selective-Q4_K-MXFP4-IQ3_XXS.gguf.derive.json` (en el repo)
- Perfil de calibracion de expertos calientes: `./nemochonk_hot_profile.json` (en el repo)
- Checksums: `./SHA256SUMS` (en el repo)
- Licencia: `./LICENSE.md` (en el repo)
