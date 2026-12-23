# IteraCompute/Apriel-Agent-26B-A4B-Preview-NVFP4

## Resumen

Apriel-Agent-26B-A4B-Preview-NVFP4 es una cuantización de precisión mixta NVFP4 (W4A16) del modelo ServiceNow-AI/Apriel-Agent-26B-A4B-Preview, publicada por IteraCompute. El modelo base es un MoE disperso de 30 capas y 128 expertos (26B parámetros totales, 4B activos) con torre de visión SigLIP, orientado a uso empresarial, agentic y multimodal (tool-use, razonamiento multi-paso). La cuantización reduce el checkpoint de 48,07 GiB en BF16 a 16,78 GiB (-65,1%), permitiendo despliegue en una sola GPU de 24-32 GB (RTX 5090, RTX 4090, L4).

La propuesta de valor es doble: por un lado, hacer viable en hardware consumer un modelo agéntico multimodal de 26B parámetros; por otro, preservar en BF16 nativo todos los módulos sensibles (las 30 capas de self-attention, los routers MoE, la torre de visión completa, `embed_vision`, `layer_scalar`, los layer norms y los `embed_tokens` atados de 262K), de modo que el enrutamiento de expertos y la atención de contexto largo no sufran degradación por la cuantización. El formato emplea NVFP4 E2M1 con `group_size=16`, escalas FP8-E4M3 por bloque y un `weight_global_scale` FP32 co-fusionado, con una SQNR media de 20,461 dB (mínima de 20,01 dB) sobre 7.770 proyecciones cuantizadas.

La relevancia actual radica en que combina tres tendencias: modelos MoE eficientes en cómputo activo, cuantización de 4 bits con microscaling para acelerar en Blackwell, y modelos multimodales con capacidades de agente listos para producción bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso (Gemma4ForConditionalGeneration), 30 capas, 128 expertos, más torre de visión SigLIP |
| Parametros totales | 26B (26B total / 4B activos segun la model card) |
| Parametros activos | 4B |
| Longitud de contexto | No disponible (la model card menciona atención de contexto largo pero no cifra el máximo) |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3, weight_global_scale FP32); módulos sensibles en BF16 nativo; pesos en compressed-tensors |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, NVFP4), 4 shards, 1.313 tensores, 16,78 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso de 30 capas con 128 expertos por capa (26B parámetros totales, 4B activos por token), acoplado a una torre de visión SigLIP para entrada image-text-to-text. La cuantización NVFP4 de IteraCompute aplica formato E2M1 con bloques de 16 elementos y escalas FP8-E4M3 a 7.770 proyecciones lineales elegibles (12,24 GiB), mientras que 4,53 GiB de módulos permanecen en BF16/FP32 nativo: todas las capas de self-attention, los routers MoE, la torre de visión completa, `embed_vision`, `layer_scalar`, los layer norms y los `embed_tokens` atados de 262K. Esta protección selectiva busca mantener logits de enrutamiento exactos y estabilidad en atención de contexto largo.

La cuantización se generó mediante un proceso de streaming reproducible desde el commit fijado `744fa2d243bc242d217e595352ecb8040f4f8838`, con preflight estructural (`scripts/validate_artifact.py`), `SHA256SUMS` y `quantization-run.json`. No se dispone de detalles sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicó RLHF o DPO; esa información no está en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a agentes.
- Soporte de tool calling / function calling (etiqueta `tool-use`).
- Capacidades multimodales image-text-to-text: comprensión de imágenes, documentos e interfaces de usuario mediante la torre SigLIP.
- Uso en flujos agénticos empresariales (etiquetas `agentic`, `enterprise`).
- Multilingüe con foco en inglés y chino.
- Despliegue optimizado para vLLM con cuantización NVFP4 en GPUs Blackwell.
- No se documentan capacidades de audio ni modo de razonamiento explícito (thinking).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, facturas, formularios) gracias a su torre de visión y a su naturaleza MoE de 4B activos, que mantiene latencia baja en una sola GPU.
- Automatización de flujos empresariales con tool calling: integración en pipelines que invocan APIs internas (ERP, CRM, ticketing) mediante function calling, aprovechando el entrenamiento orientado a agentes.
- Agentes de navegación y grounding de UI: análisis de capturas de pantalla para localizar elementos y ejecutar acciones, un caso típico de modelos image-text-to-text con torre SigLIP preservada en BF16.
- Generación y revisión de código en CI/CD: el modelo puede actuar como revisor automático de pull requests o generador de parches con llamadas a herramientas, desplegado en vLLM sobre una RTX 4090 o L4.
- Extracción estructurada de documentos: procesamiento de PDFs e imágenes para extraer campos tabulares o entidades, con salida JSON validada por herramientas.
- Asistente local en estación de trabajo: despliegue en una RTX 5090 de 32 GB para un asistente multimodal con privacidad de datos, sin depender de la nube.
- Enrutamiento y orquestación multi-agente: uso como planificador que descompone tareas y delega en sub-agentes mediante tool calling, aprovechando el contexto largo y el enrutamiento MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 20,461 dB |
| Min Linear SQNR | 20,01 dB |
| RMSE | ~9,48% |
| Proyecciones cuantizadas | 7.770 |
| Tamano checkpoint | 16,78 GiB (-65,1% vs 48,07 GiB BF16) |
| SQNR build MXFP4 hermana | 18,961 dB |

## Requisitos de hardware

- VRAM estimada para inferencia: ~16,78 GiB de pesos en NVFP4; con overhead de KV cache y activaciones, encaja en una GPU de 24-32 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) para NVFP4 nativo; RTX 4090 y L4 también soportadas según la model card.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) y RTX 4090 (24 GB).
- Opciones de despliegue: vLLM (librería declarada), con soporte de compressed-tensors; la build MXFP4 hermana añade compatibilidad con Marlin y AMD ROCm.
- Latencia y throughput: no disponibles en la información proporcionada; el modelo activa 4B parámetros por token, lo que reduce el coste de cómputo frente a un denso de 26B.
- Alternativa sin cuantizar: BF16 requiere 48,07 GiB, es decir, una A100/H100 de 80 GB o dos GPUs de 32 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| IteraCompute/Apriel-Agent-26B-A4B-Preview-NVFP4 | 26B total / 4B activos | No disponible | MIT | NVFP4 W4A16, 16,78 GiB, vLLM |
| ServiceNow-AI/Apriel-Agent-26B-A4B-Preview (BF16) | 26B total / 4B activos | No disponible | MIT | BF16, 48,07 GiB, A100/H100 |
| IteraCompute/Apriel-Agent-26B-A4B-Preview-MXFP4 | 26B total / 4B activos | No disponible | MIT | MXFP4, 16,10 GiB, Marlin/ROCm |

No se dispone de datos de benchmarks que permitan comparar rendimiento con modelos de otras familias; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce error de reconstrucción de pesos (RMSE ~9,48%, SQNR medio 20,461 dB); aunque los módulos sensibles están protegidos en BF16, puede haber degradación en tareas de precisión fina no evaluada en la model card.
- No se han publicado benchmarks de calidad del modelo cuantizado frente al BF16, por lo que la pérdida real de rendimiento en tareas agénticas o multimodales no está cuantificada.
- La longitud máxima de contexto no está documentada; no debe asumirse un valor concreto en producción sin verificar la configuración del modelo base.
- Cobertura lingüística declarada limitada a inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a modelos de lenguaje; en flujos agénticos con tool calling conviene validar las llamadas y las salidas estructuradas.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base es un preview y puede cambiar en versiones posteriores.
- El despliegue NVFP4 está orientado a GPUs Blackwell; en Ampere u Hopper puede requerir la build MXFP4 hermana o kernels específicos.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Apriel-Agent-26B-A4B-Preview-NVFP4
- Modelo base: https://huggingface.co/ServiceNow-AI/Apriel-Agent-26B-A4B-Preview
- Build MXFP4 hermana: https://huggingface.co/IteraCompute/Apriel-Agent-26B-A4B-Preview-MXFP4
- Colección NVFP4/MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
