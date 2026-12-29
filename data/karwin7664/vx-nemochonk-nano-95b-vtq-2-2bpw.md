# karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw

## Resumen
VX-NemoChonk-Nano-95B-VTQ-2.2bpw es una conversión cuantizada al formato GGUF v3 mediante el algoritmo VTQ 1.0 (Lattice Quantization, sin calibración) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE multilingüe y multimodal con capacidad de visión. El trabajo lo publica el usuario karwin7664 y está diseñado específicamente para GPUs NVIDIA Volta (sm_70, como la Tesla V100 y la Titan V), combinando un pipeline de conversión propio (VTQ) con forks de inferencia del ecosistema CUDAXceed (VoltaXceed).

El modelo cuantizado ocupa 29,45 GB (27,43 GiB) repartidos en dos shards principales a 2,47 bits por parámetro (bpw), al que se le añaden un sidecar MTP nativo de 0,95 GB y un codificador visual Pixtral en BF16 de 3,34 GB. Entre sus atractivos destaca que reduce el modelo base de 95,2B parámetros totales y 6,7B activos a un tamaño manejable para una sola V100, manteniendo el contexto de 1M tokens, el multimodo image-text-to-text y el chat template de razonamiento de Mistral. Todo el ecosistema de cuantización y runners es open source, lo que lo torna relevante para usuarios con hardware obsoleto de Nvidia que quieran ejecutar modelos MoE avanzados en local.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (MoE, transformer; `general.architecture = "mistral5"`) con MTP, SSM, GDP/DSA, Wide Residual y vision encoder Pixtral |
| Parametros totales | 95,2B (base), pesos publicados en cuantización VTQ 2,47 bpw |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (bloques 128, tipo `VTQ_T2` up/down); `Q8_0` para proyecciones densas BF16; F32/BF16 para tensores sensibles; sidecar vision en BF16 |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF v3 (2 shards + MTP sidecar + Pixtral sidecar) |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura Mistral 5 en configuración MoE: 40 bloques de decodificador, 28 capas MoE con 512 expertos enrutados por capa (90,19B parámetros) y una capa MTP MoE (3,22B parámetros). Incluye además mecanismos SSM, GDP y DSA (atención dispersa/lineal), Wide Residual de tres flujos y un vision encoder Pixtral en BF16 sin pérdida. El proceso de cuantización decodifica directamente los bloques MXFP4 nativos de Mistral en bloques canónicos VTQ 1.0 de 128 elementos en GPUs Volta, con un SQNR medido de 10,21/10,21 dB frente a la fuente MXFP4.

La estrategia de precisión mixta preserva sin cuantizar los tensores de control: `ffn_gate_inp`, `exp_probs_b`, `ssm_conv1d`, `ssm_a`, `ssm_dt.bias`, `*_wide_res_*` y las normales 1D (F32), así como `ssm_alpha`, `ssm_beta` e `indexer.*` (BF16). Las proyecciones densas BF16 (embeddings, proyecciones de atención, FFN denso, expertos compartidos) se cuantizan a Q8_0 (SQNR medio 45,28 dB). El tokenizer es Tekken v15 (262.144 tokens, 532.391 merges BPE) y el chat template es `Mistral-v15-Reasoning.jinja`.

## Capacidades
- Generación de texto, razonamiento y conversación multi-turno.
- Capacidad multimodal image-text-to-text (entrada de imágenes mediante el encoder Pixtral).
- Razonamiento explícito a través de chat template `Mistral-v15-Reasoning.jinja` (etiquetas think en el template).
- Decodificación especulativa con MTP nativo de 3 tokens (sidecar de 0,95 GB).
- Soporte multilingüe en 7 idiomas: inglés, coreano, francés, alemán, español, japonés y chino.
- Inferencia optimizada para GPUs Volta (sm_70) mediante el ecosistema CUDAXceed.
- Compatibilidad de ejecución con los forks del ecosistema para Turing, Ampere, Ada, Hopper y Blackwell (tier "Compatible").
- No se documentan en la información disponible capacidades específicas de tool calling, function calling o búsqueda web.

## Casos de uso
- Atención al cliente multimodal: conversaciones multi-turno con contexto de hasta 1M tokens permiten mantener historiales extensos y adjuntar capturas de tickets, productos o formularios en imagen.
- Análisis de documentos con imágenes: OCR y comprensión visual de capturas, PDFs escaneados y diagramas, explotando la entrada image-text-to-text.
- Reutilización de hardware Volta en laboratorio: poner en producción un modelo MoE de 95B en una Tesla V100 (16/32 GB) o Titan V, ampliando la vida útil de infraestructura de investigación.
- Investigación en cuantización: servir como benchmark reproducible de VTQ 1.0 sin calibración frente a GGUF Q/K/IQ convencionales.
- Asistentes internos multilingües: cobertura de en, ko, fr, de, es, ja y zh para equipos globales con documentación mixta.
- Educación e investigación académica: despliegue local de un MoE de 95B en universidades con GPUs Volta, gracias al formato GGUF v3 y a los runners CUDAXceed.
- Chat técnico con reasoning: uso del chat template `Mistral-v15-Reasoning` para tareas que requieren razonamiento paso a paso.
- Generación asistida con decodificación especulativa: el sidecar MTP permite reducir latencia en producción sin reentrenar el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo referido al rendimiento del proceso de cuantización es el SQNR medido frente al origen MXFP4 (10,21/10,21 dB para los bloques MoE VTQ, 45,28 dB de media para los tensores Q8_0).

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio ocupa en total 33,8 GB (27,43 GiB de pesos VTQ + 0,95 GB MTP + 3,34 GB Pixtral BF16). Para texto completo se necesita aproximadamente un V100 de 32 GB, o una V100 de 16 GB sin el sidecar de visión y con margen mínimo de KV cache.
- GPU recomendadas: Tesla V100 y Titan V como objetivo primario (sm_70). Compatible según el ecosistema con Quadro RTX 6000/8000, 2080 Ti y T4 (Turing), A100 y RTX 30 (Ampere), RTX 40/L40S (Ada), H100/H200/GH200 (Hopper) y B200/RTX PRO 6000/RTX 50 (Blackwell).
- ¿Cabe en consumer GPU? Sí, pero de gama alta: RTX 4090 (24 GB) es ajustada para los pesos completos + visión; RTX 50/RTX PRO 6000 (32/48/96 GB) es la opción realisticamente holgada. En GPUs de 16 GB solo es viable descargando el sidecar de visión y usando offload.
- Opciones de despliegue: runners del ecosistema CUDAXceed (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) y el cuantizador VTQ. No se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Params (total/activo) | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-2.2bpw | 95,2B / 6,7B | 1M | Sí (Pixtral) | mistral-5-ecosystem-open-weight-license | HF GGUF v3 (VTQ) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | Sí (Pixtral, según modelo base cuantizado) | mistral-5-ecosystem-open-weight-license | HF (formato original) |
| Otros MoE GGUF de ~95B con 7B activos (p. ej. Mixtral 8x7B GGUF) | no comparable directamente por distinta arquitectura y contexto | no disponible | no | Apache 2.0 (Mixtral) | HG/llama.cpp |
| Qwen2.5-MoE A14B GGUF | 57B / 14B aprox. | hasta 128K en variantes estándar | no | Apache 2.0 | HF/llama.cpp |

La comparativa con modelos fuera de la familia Mistral 5 es aproximada; en la información proporcionada solo se referencia explícitamente el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`.

## Limitaciones y advertencias
- **Licencia restrictiva**: la licencia `mistral-5-ecosystem-open-weight-license` no es Apache/MIT; revisar el `LICENSE.md` antes de uso comercial.
- **Sesgos no auditados**: la model card no documenta evaluaciones de sesgos ni de seguridad del modelo base; asumir el comportamiento del checkpoint original de Mistral.
- **Riesgo de alucinación**: como cualquier LLM, no se documentan mitigaciones específicas; el contexto de 1M no exime de errores de atribución.
- **Cuantización agresiva**: 2,47 bpw puede degradar la precisión en tareas sensibles; se recomienda validar en la aplicación propia frente al modelo base MXFP4/BF16.
- **Compatibilidad de inferencia acotada**: no se indica soporte con llama.cpp, vLLM ni Ollama; está diseñado para el ecosistema CUDAXceed (VoltaXceed como runner primario).
- **Multimodal condicionado**: el encoder de visión Pixtral es BF16 y añade 3,34 GB; en GPUs de 16 GB habría que descargarlo, deshabilitando la capacidad image-text-to-text.
- **Repositorio con pocos likes**: 0 likes y 1.511 descargas a fecha de la ficha; señales de proyecto comunitario reciente, sin validación amplia.
- **Nivel de compatibilidad reducido**: la lecturilla de `execution_tier.h` indica "Compatible" en GPUs no Volta; pueden aparecer diferencias de rendimiento frente a `Primary` (Volta).
- **Idiomas entregados**: los 7 idiomas anunciados no están garantizados en la misma calidad; la model card no aporta métricas por idioma.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil X: https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
- VoltaXceed (runner primario, sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (sm_75): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (sm_89): https://github.com/wjsghk7664/AdaXceed
- HopperXceed (sm_90a): https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed (sm_100a/103a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ 1.0: https://github.com/wjsghk7664/VTQ
