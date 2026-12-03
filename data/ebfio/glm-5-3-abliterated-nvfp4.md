# ebfio/GLM-5.3-Abliterated-NVFP4

## Resumen

GLM-5.3-Abliterated-NVFP4 es una cuantización NVFP4 (W4A4) del modelo GLM-5.3 de Zhipu AI (zai-org), publicada por el usuario ebfio. Se trata de una variante "abliterated", es decir, con las direcciones de rechazo eliminadas a nivel de pesos (sin LoRA ni fine-tuning adicional), lo que reduce la tendencia del modelo a negarse a responder determinadas peticiones. El checkpoint conserva la arquitectura original GlmMoeDsaForCausalLM de 753.329.940.480 parámetros totales, con aproximadamente 40B activos por token.

La relevancia de esta ficha radica en su formato de cuantización: NVIDIA ModelOpt NVFP4 con escalas de bloque FP8 E4M3 cada 16 elementos y escalas de activación estáticas por tensor, pensado para GPUs Blackwell (B200, B300, GB300, RTX PRO 6000). El checkpoint ocupa unos 433 GiB en 79 shards safetensors, lo que permite desplegar un modelo de 753B en 8 GPUs Blackwell con tensor parallelism, o en una única DGX Station GB300 mediante el runtime Flare del mismo autor.

El modelo mantiene un contexto nativo de 202.752 tokens, decodificación especulativa vía MTP integrado y compatibilidad con el drafter DFlash2. Está pensado para cargas de razonamiento, generación de código y uso agéntico con tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GlmMoeDsaForCausalLM (transformer MoE con MLA y shared-indexer DSA) |
| Parametros totales | 753.329.940.480 |
| Parametros activos | ~40B (256 expertos enrutados, top-8) |
| Longitud de contexto | 202.752 tokens nativos |
| Tipos de cuantizacion | NVFP4 (W4A4) con escalas de bloque FP8 E4M3 grupo 16 y escalas de activación estáticas; módulos sensibles en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (79 shards, ~464,8 GB; ~433 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mezcla de expertos con 78 capas: 3 densas (L0 a L2) y 75 MoE. Cada capa MoE dispone de 256 expertos enrutados con top-8 activos, dimensión oculta de 6144 y dimensión intermedia de experto de 2048. Incorpora atención multi-cabeza latente (MLA) junto con un indexador DSA (DeepSeek Sparse Attention) de índice compartido, lo que reduce el coste de atención en contextos largos. Incluye además una capa MTP (multi-token prediction) para decodificación especulativa integrada.

La cuantización afecta al 96,2% de los parámetros (los expertos MoE enrutados), que pasan a NVFP4 W4A4. Permanecen en BF16 la atención (MLA y el indexador DSA), los expertos compartidos, los routers, las capas densas, las normas, embed_tokens, lm_head y la capa MTP. La calibración se realizó con el dataset cnn_nemotron_v2_mix (1.024 muestras de 512 tokens) complementado con prompts próximos a rechazos para preservar las direcciones abliterated en las escalas de activación estáticas. No se dispone de información sobre el volumen de tokens de preentrenamiento del modelo base ni sobre las etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento de varios pasos, con presupuesto de razonamiento recomendado de al menos 16.384 tokens.
- Generación de código y matemáticas, coherente con el perfil del modelo base GLM-5.3.
- Tool calling y function calling: la configuración de vLLM incluye `--tool-call-parser glm47` y `--enable-auto-tool-choice`.
- Uso agéntico con parser de razonamiento `deepseek_r1`.
- Contexto largo de 202.752 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa mediante MTP integrado y compatibilidad con el drafter `incoai/GLM-5.3-DFlash2` (k = 7, block-diffusion paralelo).
- Variante abliterated: reduce los rechazos a nivel de pesos, sin fine-tuning adicional.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento agéntico multi-paso: el modelo puede encadenar llamadas a herramientas y mantener estado en conversaciones largas gracias a su ventana de 202.752 tokens y al parser de razonamiento de vLLM.
- Generación de código en producción: con tool calling habilitado y decodificación especulativa, se integra en pipelines de CI/CD para revisión, generación y refactorización de código.
- Análisis de documentos extensos: informes, contratos o bases de código completas que caben en el contexto nativo sin chunking.
- Asistentes de investigación: resumen y razonamiento sobre corpus técnicos largos con presupuesto de razonamiento amplio.
- Despliegue en clúster Blackwell de 8 GPUs: mediante SGLang o vLLM con tensor parallelism 8, para servir cargas concurrentes con baja latencia.
- Despliegue en DGX Station GB300 única: usando el runtime Flare del mismo autor para ejecutar el modelo completo en un solo nodo sin GPU auxiliar.
- Evaluación de robustez y seguridad: la variante abliterated sirve para estudiar el comportamiento del modelo sin capas de rechazo, en entornos controlados de red teaming.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa ~433 GiB; se recomienda al menos 8 GPUs Blackwell de 80 GB o superior para tensor parallelism 8, o una DGX Station GB300 con 250,7 GiB HBM3e más 496 GiB de memoria Grace LPDDR5X.
- GPUs compatibles: NVIDIA B200, B300, GB300 y RTX PRO 6000 (arquitectura Blackwell, SM103 para el runtime Flare).
- No cabe en GPUs de consumo (RTX 4090, 5090) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: SGLang (`--quantization modelopt_fp4 --tp 8`), vLLM (`--quantization modelopt_fp4 --tensor-parallel-size 8`), TensorRT-LLM y HyperFlare Ignition. Requiere `--trust-remote-code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Abliterated-NVFP4 (este) | 753B (~40B activos) | 202.752 | NVFP4 W4A4 | MIT | Hugging Face |
| zai-org/GLM-5.3 (base) | 753B (~40B activos) | 202.752 | BF16 original | MIT | Hugging Face |
| incoai/GLM-5.3-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (drafter) |

## Limitaciones y advertencias

- La variante abliterated elimina las direcciones de rechazo, lo que aumenta el riesgo de generar contenido dañino o inapropiado; no es recomendable para aplicaciones de cara al público sin filtros externos.
- Riesgo de alucinación inherente a los modelos de razonamiento de gran escala; no se han publicado evaluaciones específicas de esta cuantización.
- La cuantización NVFP4 introduce pérdida de precisión en los expertos MoE; el impacto exacto en calidad no está documentado.
- Requiere hardware Blackwell; no es desplegable en GPUs Ampere, Hopper ni Ada.
- El uso de `--trust-remote-code` implica ejecutar código del autor del checkpoint.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá del modelo base.
- Licencia MIT heredada, pero conviene verificar las condiciones del modelo base GLM-5.3 para uso comercial.
- El repositorio tiene pocas descargas (150) y ningún like, lo que sugiere escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ebfio/GLM-5.3-Abliterated-NVFP4
- Runtime Flare para GB300: https://huggingface.co/ebfio/GLM-5.3-Abliterated-FLARE
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Drafter especulativo: https://huggingface.co/incoai/GLM-5.3-DFlash2
