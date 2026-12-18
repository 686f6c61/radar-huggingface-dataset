# IteraCompute/Apriel-Agent-26B-A4B-Preview-MXFP4

## Resumen

Apriel-Agent-26B-A4B-Preview-MXFP4 es una cuantizacion en formato OCP MXFP4 del modelo base ServiceNow-AI/Apriel-Agent-26B-A4B-Preview, publicada por IteraCompute. El modelo original es un MoE disperso de 30 capas con 128 expertos (26B parametros totales, 4B activos) y torre de vision SigLIP, disenado como agente multimodal empresarial con soporte de tool use. Esta version cuantizada reduce el checkpoint BF16 de 48,07 GiB a 16,10 GiB (-66,5%), lo que permite desplegarlo en una unica GPU de 24 GB.

La relevancia de esta build radica en que aplica cuantizacion MXFP4 (group_size=32, escalas E8M0 seleccionadas por busqueda MSE de 3 candidatos por bloque) sobre 7.770 proyecciones elegibles, manteniendo en BF16 nativo todas las capas de self-attention, los routers MoE, la torre de vision completa, embed_vision, layer_scalar, los embeddings (262K, atados) y todas las layer norms. El resultado es un checkpoint de 16,10 GiB con SQNR medio de 18,961 dB (minimo 18,39 dB), compatible con vLLM, Marlin y ROCm.

La ficha se centra en la build MXFP4; los datos de arquitectura y entrenamiento del modelo base se indican como heredados del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration: MoE disperso de 30 capas con 128 expertos + torre de vision SigLIP |
| Parametros totales | 26B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 4B (A4B, segun nombre del modelo) |
| Longitud de contexto | no disponible (la model card menciona "262K Tied embed_tokens", no la ventana de contexto) |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, E8M0) en 7.770 proyecciones; BF16 nativo en modulos sensibles |
| Idiomas soportados | en, zh, multilingual |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), 4 shards, 1.163 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso de 30 capas con 128 expertos, 26B parametros totales y 4B activos, mas una torre de vision SigLIP (modulos `model.vision_tower.*` y `embed_vision`) para entrada image-text-to-text. La cuantizacion MXFP4 de IteraCompute aplica OCP MXFP4 con `group_size=32` y escalas E8M0 seleccionadas mediante busqueda MSE de 3 candidatos por bloque, sobre 7.770 proyecciones (11,56 GiB cuantizados) y preserva 4,53 GiB en BF16/FP32 nativo. Se protegen al 100% en BF16 las 30 capas de self-attention, los routers MoE, la torre de vision completa, `embed_vision`, `layer_scalar`, los embeddings atados de 262K y todas las layer norms.

La build se genero desde el commit fijado `744fa2d243bc242d217e595352ecb8040f4f8838` del modelo base mediante cuantizacion en streaming reproducible, con preflight estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo agente (agentic, multi-step reasoning).
- Tool calling / function calling para integracion en pipelines de agentes.
- Capacidades multimodales image-text-to-text mediante torre SigLIP (grounding de UI y documentos).
- Soporte multilingue: ingles, chino y multilingue.
- Orientado a uso empresarial ("enterprise") y a despliegue en produccion con vLLM.
- Razonamiento multi-paso y orquestacion de herramientas en flujos de agente.
- No se documentan capacidades de audio ni modo "thinking" explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos (CRM, ticketing) y responder con contexto empresarial; su naturaleza agentic y su soporte de function calling lo hacen adecuado para flujos de resolucion de incidencias.
- Agentes de automatizacion de back-office: orquestacion de tareas multi-paso (lectura de documentos, extraccion de datos, escritura en sistemas) aprovechando el razonamiento agentic y el tool use.
- Analisis de documentos e interfaces con vision: la torre SigLIP en BF16 nativo permite grounding de capturas de UI y documentos empresariales para extraccion de informacion o verificacion visual.
- Generacion y ejecucion de codigo asistida por herramientas: integracion en pipelines de CI/CD donde el modelo invoca herramientas y valida resultados en varios pasos.
- Despliegue en una unica GPU de 24 GB: al ocupar 16,10 GiB, permite servir el modelo en una RTX 4090, RTX 5090, L4 o GPU AMD ROCm, habilitando entornos de desarrollo y produccion con presupuesto de VRAM reducido.
- Asistentes multilingues empresariales (en/zh): soporte de conversaciones y tareas en ingles y chino dentro de aplicaciones corporativas.
- Evaluacion de cuantizacion en produccion: como build MXFP4 verificable (SHA256SUMS, quantization-run.json), sirve para comparar fidelidad (SQNR 18,961 dB) frente a la version BF16 o NVFP4 en cargas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es la fidelidad de cuantizacion: SQNR medio de 18,961 dB (minimo 18,39 dB), RMSE aproximado del 11,27%, frente a 20,461 dB de la build NVFP4 hermana.

## Requisitos de hardware

- VRAM estimada para inferencia: checkpoint de 16,10 GiB (17,28 GB); con overhead de runtime, encaja en 1x 24 GB.
- GPU recomendadas: 1x 24 GB en Blackwell (RTX 5090, PRO 6000, B200), Marlin (Hopper/Ampere) y AMD ROCm; el modelo base BF16 requeria 1x 80 GB A100/H100 o 2x 32 GB.
- Cabe en GPU consumer: si, en RTX 5090 (24 GB), RTX 4090 (24 GB) y L4 (24 GB).
- Opciones de despliegue: vLLM (libreria declarada), Marlin, ROCm; el formato compressed-tensors es compatible con el stack de vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apriel-Agent-26B-A4B-Preview (BF16) | 26B totales / 4B activos | no disponible | BF16, 48,07 GiB | MIT | Hugging Face (ServiceNow-AI) |
| Apriel-Agent-26B-A4B-Preview-NVFP4 | 26B / 4B activos | no disponible | NVFP4, 16,78 GiB, SQNR 20,461 dB | MIT | Hugging Face (IteraCompute) |
| Apriel-Agent-26B-A4B-Preview-MXFP4 (esta build) | 26B / 4B activos | no disponible | MXFP4, 16,10 GiB, SQNR 18,961 dB | MIT | Hugging Face (IteraCompute) |

La build NVFP4 ofrece mayor fidelidad (group_size=16, escalas FP8-E4M3) y esta orientada a Blackwell; la MXFP4 prioriza compatibilidad cruzada (NVIDIA Blackwell, Marlin y AMD ROCm) con el menor tamano de checkpoint. No se dispone de comparativas con modelos de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de fidelidad (SQNR medio 18,961 dB, RMSE ~11,27%); puede degradar tareas sensibles a precision frente al BF16.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan evaluaciones de seguridad o sesgos.
- Cobertura de idiomas limitada a en, zh y multilingue; no se garantiza calidad en otros idiomas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar los terminos del modelo base y de los componentes de vision.
- Al ser una build "Preview", puede no estar destinada a produccion sin validacion adicional.
- No se documentan limitaciones de contexto especificas ni resultados de benchmarks que permitan comparar rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Apriel-Agent-26B-A4B-Preview-MXFP4
- Modelo base: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Build NVFP4 hermana: https://huggingface.co/IteraCompute/Apriel-Agent-26B-A4B-Preview-NVFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
