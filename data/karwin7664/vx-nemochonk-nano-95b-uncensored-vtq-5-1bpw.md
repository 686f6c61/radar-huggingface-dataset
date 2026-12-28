# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw es una conversión cuantizada en formato GGUF v3 del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, publicado por el usuario karwin7664. Se trata de una variante "uncensored" (abliterated) de la arquitectura Mistral 5 (mistral5), con pipeline image-text-to-text y capacidad de procesamiento multimodal (etiquetas pixtral).

El modelo emplea una arquitectura Mixture-of-Experts (MoE) con 40 capas de tronco (28 MoE, 4 FFN densas y 8 solo-mixer) y 512 expertos enrutados con 10 activos, además de una ventana de contexto de 1M de tokens. La cuantización VTQ 1.0 (Volta Tensor-Core Lattice Quantization) a 5.1 bits por peso está optimizada específicamente para GPUs NVIDIA Volta (sm_70) y Turing (sm_75), mediante el ecosistema CUDAXceed/VoltaXceed.

Es relevante para desarrolladores que trabajan en entornos con GPUs Volta (V100) o Turing y necesitan desplegar un modelo MoE multimodal de gran tamaño sin depender de cuantizaciones estándar que no aprovechan los Tensor Cores de estas generaciones. La conversión es calibration-free y mantiene el backbone denso en Q8_0/BF16/F32 para preservar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mistral5), 40 capas tronco (28 MoE, 4 densas, 8 mixer-only), 512 expertos enrutados, 10 activos, D_lat=768, exp_ff=4096 |
| Parametros totales | 95B (segun nombre del modelo; no verificado) |
| Parametros activos | A7B (aproximadamente 7B activos; no verificado) |
| Longitud de contexto | 1M (segun model card) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T5 up/down) a 5.3173 bpw efectivo; Q8_0 para proyecciones densas; BF16 para ssm_alpha/ssm_beta/indexer; F32 para normas, routers, ssm_conv1d, ssm_a, ssm_dt.bias y wide_res_* |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF v3 (4 shards, 63.271 GB / 58.926 GiB) + sidecar MTP GGUF |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Mistral 5 (mistral5) con diseño Mixture-of-Experts: 40 capas de tronco, de las cuales 28 son MoE, 4 son FFN densas y 8 son solo-mixer. Cuenta con 512 expertos enrutados por capa y 10 expertos activos, dimensión latente D_lat=768 y expansión ffn exp_ff=4096. El modelo incluye etiquetas pixtral, lo que indica capacidad multimodal de imagen y texto (pipeline image-text-to-text), así como soporte de speculative decoding mediante MTP (multi-token prediction) con un sidecar nativo de 3 tokens.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La conversión a VTQ 1.0 es calibration-free y transforma directamente los pesos MXFP4 originales (OCP) a bloques canónicos de 128 elementos en layout uniforme 3D (768, 4096, 512) / (4096, 768, 512), con SQNR medido de 28.36 dB tanto en las proyecciones up como down de las 28 capas MoE principales (14.336 expertos) y la capa MTP MoE (512 expertos). El backbone denso (323 proyecciones BF16) se cuantiza a Q8_0 con SQNR medio de 45.27 dB y mínimo de 41.07 dB. La operación de conversión se ejecuta con `--no-ragged-dead-prune`, sin tensores de metadatos rearregados.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno (pipeline conversational).
- Procesamiento de entradas de imagen y texto (image-text-to-text; etiquetas pixtral).
- Generación de código y matemáticas (capacidad esperada del modelo base; sin benchmarks disponibles).
- Soporte de speculative decoding mediante MTP (multi-token prediction) con sidecar dedicado de 3 tokens.
- Capacidad multimodal y MoE con 10 expertos activos.
- Soporte multilingüe en inglés, coreano, chino y japonés.
- Variante uncensored/abliterated (eliminación de rechazos en el modelo base).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de "thinking" (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Inferencia en GPUs Volta (V100) y Turing: el modelo está optimizado nativamente para Tensor Cores de sm_70 y sm_75 mediante VTQ 1.0 y VoltaXceed/TuringXceed, lo que permite desplegar un MoE de ~95B en hardware que de otro modo quedaría fuera del soporte estándar de cuantizaciones estándar.
- Atención al cliente multimodal: el modelo acepta entradas de imagen y texto con contexto de hasta 1M tokens, adecuado para conversaciones con adjuntos gráficos y turnos largos.
- Generación de código en pipelines: el modelo soporta speculative decoding con el sidecar MTP, lo que puede aumentar el throughput en tareas de generación de código secuencial (aunque el tool calling no está confirmado).
- Procesamiento de documentos largos multilingües: la ventana de 1M tokens permite manejar corpus extensos en en/ko/zh/ja sin chunking agresivo.
- Investigación en modelos uncensored/abliterated: útil para experimentos sobre comportamiento de modelos con filtros de seguridad reducidos en entornos controlados.
- Despliegue con el ecosistema CUDAXceed: el repositorio ofrece forks específicos por arquitectura (Volta, Turing, Ampere, Ada, Hopper, Blackwell), facilitando la integración en infraestructura NVIDIA existente.
- Experimentos de speculative decoding con MTP: el sidecar de 3 tokens permite medir ganancias de velocidad frente a decodificación autorregresiva estándar en GPUs de gama Volta/Turing.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas aportadas son las de calidad de cuantización: SQNR de 28.36 dB para las proyecciones MoE up/down frente al MXFP4 original, SQNR medio de 45.27 dB (mínimo 41.07 dB) para las 323 proyecciones densas Q8_0, y 5.3173 bpw efectivo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 68.8 GB en total; los pesos GGUF VTQ suman 63.271 GB (58.926 GiB) en 4 shards. Se requiere al menos ~60-64 GB de VRAM para cargar el modelo completo, más el sidecar MTP (2.01 GB en la información disponible) y espacio para el contexto KV.
- GPUs recomendadas: Tesla V100 (sm_70) y Titan V para el build primario VoltaXceed; Quadro RTX 6000/8000, 2080 Ti y T4 (sm_75) como compatibles Turing; también A100, RTX 30/40, H100, H200 y Blackwell mediante los forks correspondientes de CUDAXceed.
- Cabe en consumer GPU: no en GPUs consumer típicas de 24 GB; sí en configuraciones multi-GPU o en V100/RTX 6000/8000 con suficiente memoria.
- Opciones de despliegue: CUDAXceed (hub unificado, sm_61..sm_121a), VoltaXceed (primario para sm_70), TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed; VTQ como herramienta de cuantización. Otros motores (vLLM, llama.cpp, Ollama, TGI) no están confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponibles. La model card destaca "native Tensor-Core speed" con CUDAXceed v1.1.0, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw | 95B (A7B activos, no verificado) | 1M | mistral-5-ecosystem-open-weight-license | GGUF v3 VTQ, 68.8 GB |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B (A7B activos, no verificado) | 1M (segun base) | no disponible | modelo base sin cuantizar |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B (A7B activos, no verificado) | 1M | no disponible | preview oficial Mistral |
| Cuantizaciones GGUF estándar (Q4_K_M, Q5_K_M) del mismo base | 95B (A7B activos) | 1M | misma licencia base | GGUF estándar |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada. La diferencia clave de la VTQ-5.1bpw es su orientación a GPUs Volta/Turing (sm_70/sm_75) con Tensor Cores y su proceso calibration-free de conversión directa desde MXFP4.

## Limitaciones y advertencias

- Variante "uncensored" y "abliterated": los filtros de seguridad del modelo base han sido eliminados o reducidos, lo que implica riesgo de generar contenido inapropiado o dañino; no apto para despliegues de cara al público sin moderación adicional.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay benchmarks que cuantifiquen la fiabilidad en este modelo concreto.
- Idiomas soportados limitados a inglés, coreano, chino y japonés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La licencia mistral-5-ecosystem-open-weight-license ("other") impone restricciones de uso comercial que deben revisarse en el archivo LICENSE.md antes de cualquier despliegue en producción.
- El tamaño del repositorio (68.8 GB) exige hardware de gama alta o multi-GPU; no es desplegable en GPUs consumer de 24 GB sin cuantización adicional.
- El soporte de motores está restringido al ecosistema CUDAXceed y sus forks; la compatibilidad con vLLM, llama.cpp estándar, Ollama o TGI no está confirmada.
- Los parámetros totales (95B) provienen del nombre del modelo y no han sido verificados con los pesos.
- Al ser una cuantización a 5.1 bpw, existe una pérdida de calidad frente al modelo base en BF16/MXFP4, mitigada parcialmente por el esquema de precisión mixta (Q8_0, BF16, F32 en componentes sensibles).
- La versión "preview" del modelo base Mistral puede no representar la versión final.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-5.1bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base (Mistral preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork primario Volta): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter) del autor: https://x.com/CudaXceed
- Sponsors del autor: https://github.com/sponsors/wjsghk7664
