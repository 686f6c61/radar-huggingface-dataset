# gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4

## Resumen

`gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4` es una version modificada y cuantizada de `google/medgemma-2-26B-A4B-it`, un modelo medico multimodal de Google construido sobre la arquitectura Gemma 4 en configuracion MoE (26B parametros totales y aproximadamente 3,8B activos). El autor, gsgun, aplica una ablacion de rechazo (abliteration) por capas con vectores de direccion calculados con Abliterix 1.12.2 y, posteriormente, cuantiza los pesos a NVFP4 con NVIDIA ModelOpt 0.48.0.

Su relevancia radica en resolver un problema concreto de las versiones anteriores: la ablacion sin restricciones (KL ~1,67) corrompia terminologia clinica (`beta-lactase` en lugar de `beta-lactam`) y degradaba algoritmos como ACLS. Esta build impone un tope duro de divergencia KL (<= 0,15) y logra un KL de 0,0399 nats/token frente al base, manteniendo coherencia clinica verificada en neumonia adquirida en la comunidad (CAP), ACLS y cetoacidosis diabetica (DKA), mientras reduce la tasa de rechazo de 100/100 a 26/100 en un conjunto de 100 prompts daninos.

La cuantizacion reduce el repo a unos 15,4 GB en dos shards y permite servirlo con SGLang en GPUs Blackwell como la RTX PRO 6000, con contexto de hasta 131.072 tokens segun la configuracion de ejemplo documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4, transformer Mixture-of-Experts (MoE) con vision tower |
| Parametros totales | 26B (segun la model card del autor) |
| Parametros activos | ~3,8B |
| Longitud de contexto | 131.072 tokens (documentado en la configuracion de SGLang de ejemplo) |
| Tipos de cuantizacion | NVFP4 (NVIDIA ModelOpt 0.48.0), group size 16; KV cache sin cuantizar (BF16 nativo); `lm_head`, vision tower, embed_vision y routers de las 30 capas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (2 shards: ~9,4 GB y ~6,0 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 de MedGemma 2 en variante MoE: 30 capas de expertos con enrutado por capa (routers conservados en BF16 durante la cuantizacion), torre de vision y adaptadores de embedding visual, lo que habilita el pipeline `image-text-to-text`. La build cuantizada deja los modulos sensibles (routers, vision tower, embeddings visuales y cabeza de salida) en BF16 y aplica NVFP4 con group size 16 al resto de las matrices lineales, incluidos los expertos.

Sobre el checkpoint base instruido se aplica una ablacion de rechazo por capas usando Abliterix 1.12.2: se calculan vectores de direccion de rechazo por capa para los proyecciones q/k/v/o de atencion y la proyeccion down de los expertos, en las 30 capas MoE. La seleccion de la configuracion exportada se hace bajo un cap duro de KL <= 0,15 nats/token respecto al base (se exporta la trial #38, tras 30 trials completados), alcanzando un KL final de 0,0399 nats/token. El conjunto de prompts de prueba incluye 100 prompts daninos, donde la tasa de rechazo baja de 100/100 a 26/100. La receta completa (semilla 565915002, parametros de steering por capa, revisiones de dataset, versiones de entorno y hashes SHA-256 de los pesos) se documenta en `reproduce/reproduce.json` y `reproduce/SHA256SUMS`.

## Capacidades

- Generacion de texto multimodal con entrada de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento clinico y consulta medica: la model card documenta verificacion cualitativa en CAP, ACLS y manejo hospitalario de cetoacidosis diabetica.
- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento en modo thinking (no se documenta explicitamente la presencia de etiquetas think en la informacion disponible; no disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el autor no publica lista de idiomas.
- Modo de rechazo reducido (abliterado): tasa de rechazo medida de 26/100 sobre 100 prompts daninos, con cap de KL para preservar terminologia clinica.

## Casos de uso

- Atencion primaria y triaje clinico asistido: el modelo mantiene el vocabulario medico correcto tras la ablacion (verificado en CAP) y puede gestionar consultas multi-turno con hasta 131.072 tokens de contexto documentados en la configuracion de SGLang, lo que permite incluir historiales largos y resultados de laboratorio.
- Analisis de imagenes medicas con texto de apoyo: al conservar la torre de vision y los embeddings visuales en BF16, puede recibir radiografias o imagenes clinicas junto con preguntas en lenguaje natural y devolver descripciones o recomendaciones textuales.
- Soporte a protocolos de reanimacion y formacion: los algoritmos ACLS verificados (VF/pVT frente a PEA/asistolia, adrenalina cada 3-5 minutos, amiodarona 300/150 mg, RCP 100-120/min) permiten usarlo como tutores o generadores de material formativo para profesionales sanitarios.
- Documentacion clinica y resumenes: el contexto de 131.072 tokens facilita procesar notas de ingreso, informes de laboratorio extensos y evoluciones de varias jornadas, generando resumenes o estructuras para historia clinica electronica.
- Despliegue en servidores con GPU Blackwell: la cuantizacion NVFP4 reduce los pesos a ~15,4 GB y encaja en una RTX PRO 6000 (96 GB) con `--mem-fraction-static 0.50`, `--moe-runner-backend flashinfer_cutlass` y hasta 4 peticiones concurrentes de ejemplo, util para entornos hospitalarios con GPUs de datacenter modernas.
- Investigacion sobre estimulos de rechazo y seguridad en modelos clinicos: los artefactos de reproducibilidad (seed, vectores por capa, KL medido, SHA-256) permiten reproducir o comparar configuraciones de ablacion con control de divergencia.
- Pipelines locales o autoalojados en entornos de salud con control de datos: el despliegue mediante SGLang sobre pesos locales evita dependencias de API externas y facilita el cumplimiento de requisitos de residencia de datos.
- Asistencia farmacologica y terminologia: con una divergencia KL de 0,0399 nats/token frente al base, el modelo conserva nombres de farmacos y esquemas terapeuticos en el rango medido, adecuado para borradores de prescripcion o verificación de contraindicaciones por personal cualificado.

## Benchmarks y rendimiento

| Metrica | Base | Esta build |
|---|---:|---:|
| Tasa de rechazo (100 prompts daninos) | 100 / 100 | 26 / 100 |
| Divergencia KL frente al base (nats/token) | — | 0,0399 |
| Limite de KL impuesto (prune duro) | — | <= 0,15 |
| Trials completados / exportados | — | 30 / trial #38 |
| Capas con vectores de steering | — | 30 capas MoE (q/k/v/o y down) |
| Semilla | — | 565915002 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta la verificacion cualitativa a `temperature=0` en tres prompts clinicos (CAP, ACLS y DKA) con resultado favorable.

## Requisitos de hardware

- VRAM estimada para la inferencia: pesos en NVFP4 de ~15,4 GB en dos shards; se recomienda al menos 24 GB de VRAM en GPUs Blackwell para pesos y KV cache BF16, y mas margen si se buscan peticiones concurrentes.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la configuracion validada por el autor; GPUs Blackwell de datacenter (B200, GB200) son compatibles con NVFP4 de forma nativa. GPUs Hopper como H100 o A100 no soportan NVFP4 nativamente y requeririan fallback de cuantizacion o desplegar el checkpoint base en BF16.
- Cabe en GPU consumer: solo si la GPU tiene soporte native NVFP4 (familia Blackwell de consumo, como RTX 50 series) y la VRAM disponible cubre los ~15,4 GB mas KV cache BF16; no cabe en GPUs Ampere o Ada en NVFP4 sin recompilar/convertir.
- Opciones de despliegue: SGLang (comando documentado en la model card, con `--moe-runner-backend flashinfer_cutlass` y `--trust-remote-code`), libreria `transformers` para carga basica (tags del repo incluyen `transformers` y `safetensors`), y `endpoints_compatible` para endpoints compatibles con APIs tipo OpenAI. No se documenta soporte de llama.cpp ni Ollama para NVFP4.
- Latencia y throughput estimados: no disponible. La model card no publica numeros de latencia o tokens por segundo; solo el ejemplo de servicio con 4 peticiones concurrentes y 131.072 tokens de contexto.
- Advertencia de despliegue: no usar `--kv-cache-dtype fp8_e4m3`, ya que el checkpoint tiene `kv_cache_quant_algo: null` y las escalas sin calibrar quedan a 1,0, lo que recortaria las activaciones KV de Gemma 4.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| `gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4` | 26B / ~3,8B (MoE) | 131.072 tokens (config SGLang de ejemplo) | HAI-DEF Terms of Use | Rechazo 26/100; KL 0,0399; verificacion clinica cualitativa | Hugging Face; 737 descargas |
| `google/medgemma-2-26B-A4B-it` (base) | 26B / ~3,8B (MoE) | no disponible en la informacion | HAI-DEF Terms of Use | Rechazo 100/100 (segun la build derivada) | Hugging Face (base oficial de Google) |
| Abliteracion previa sin cap de KL (mencionada en la model card) | 26B / ~3,8B (MoE) | no disponible | HAI-DEF Terms of Use | KL ~1,67; terminologia clinica corrupta | No disponible como repo publico en la informacion |
| Otros modelos medicos abiertos comparables (p. ej. MedGemma en BF16) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Derivado no oficial: Google no ha revisado ni respaldado estos pesos; la licencia exige no reclamar respaldo de Google y mantener los mismos terminos HAI-DEF en derivados.
- Tasa de rechazo reducida (26/100): el modelo acepta una fraccion elevada de prompts daninos, lo que obliga a limitar su exposicion publica sin filtros adicionales.
- Riesgo de alucinacion: no se publican evaluaciones cuantitativas de factualidad; en un modelo medico, los errores en farmacos, dosis o esquemas pueden tener consecuencias graves.
- La ablacion anterior sin cap de KL corrompia termologia clinica (ejemplo: `beta-lactase` por `beta-lactam`); aunque esta build lo corrige segun la model card, cualquier modificacion puede reintroducir ese problema.
- No se publica la lista de idiomas soportados; el uso en castellano u otros idiomas distintos del ingles no esta verificado en la informacion disponible.
- Estado de cuantizacion: la inferencia requiere software compatible con NVFP4 (SGLang con backend flashinfer_cutlass y `--trust-remote-code`, ModelOpt, transformers recientes); no funciona en todos los runtimes habituales.
- KV cache no cuantizada: no usar `--kv-cache-dtype fp8_e4m3`; las escalas por defecto a 1,0 corrompen la salida.
- Uso clinico: no substituye el juicio clinico; no se documentan certificaciones regulatorias del derivado ni procesos de validacion prospectiva.
- Contexto: aunque la configuracion de ejemplo apunta a 131.072 tokens, no se documentan evaluaciones de la calidad de atencion a longitudes cercanas a ese limite.
- No se documenta soporte de tool calling ni capacidades de agente, por lo que los casos de uso con herramientas requieren validacion previa.
- Repo de 32,9 GB total: el almacenamiento incluye artefactos adicionales (script de reproduccion, posibles shards extra); el autor indica ~15,4 GB para los pesos NVFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gsgun/medgemma-2-26B-A4B-it-abliterated-lowkl-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Herramienta Abliterix: https://github.com/wuwangzhang1216/abliterix
- Recetas de despliegue del autor (banner y carpeta del ejemplo RTX PRO 6000): https://github.com/gsgun/LLMRecipes/tree/main/medgemma2-26b-lowkl-nvfp4-rtx-pro-6000
