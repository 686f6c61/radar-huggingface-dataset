# karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw

## Resumen
VX-NemoChonk-Nano-95B-VTQ-3.4bpw es una cuantización GGUF v3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, una arquitectura MoE de Mistral 5 Nano Preview con 95,2B parámetros totales y 6,7B activos, ventana de contexto de 1M tokens y capacidades multimodales. La conversión la publica el usuario karwin7664 y emplea el formato propio VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un esquema de cuantización vectorial sin calibración a 3,66 bits por peso (aproximadamente 3,4 bpw efectivos), diseñado específicamente para GPUs NVIDIA Volta (sm_70, como las Tesla V100 y Titan V).

El repositorio ocupa 48,4 GB e incluye tres shards principales de 43,54 GB (40,55 GiB), además de dos artefactos auxiliares: un sidecar MTP de decodificación especulativa (1,45 GB) y un codificador de visión Pixtral en BF16 sin pérdida (3,34 GB). La conversión decodifica los expertos enrutados directamente del formato nativo OCP MXFP4 de Mistral a bloques VTQ 1.0 de 128 elementos, preservando las capas sensibles (enrutamiento, estados SSM, proyecciones densas) en Q8_0, F32 o BF16 según su criticidad.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de casi 100B parámetros en hardware Volta, habitualmente excluido por los kernels habituales basados en Tensor Cores modernos, como las V100 de 16GB. Se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license y soporta siete idiomas: inglés, coreano, francés, alemán, español, japonés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Transformer híbrida (Mistral 5, 28 capas MoE con 512 expertos enrutados por capa, más 40 bloques decodificadores, componentes SSM y Wide Residual de 3 flujos) |
| Parametros totales | 95,2B (metadatos Hub: 1.669.615.616 acciones de peso en el repo cuantizado) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T3 up / VTQ_T3P5 down, bloques de 128 elementos, ~3,66 bpw), Q8_0 (proyecciones densas), F32 y BF16 (tensores sensibles) |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" personalizada) |
| Formato de pesos | GGUF v3 (shards core, sidecar MTP y sidecar visión BF16) |

## Arquitectura y entrenamiento
El modelo base, mistralai/NemoChonk-Nano-95B-A7B-Preview, es un MoE Mistral 5 Nano Preview con 95,2B parámetros totales y 6,7B activos. Incluye 28 capas MoE con 512 expertos enrutados por capa (90,19B parámetros en expertos), una capa MTP MoE de 3,22B parámetros, componentes de tipo SSM (ssm_conv1d, ssm_a, ssm_dt, ssm_alpha, ssm_beta), tensores Wide Residual de 3 flujos, un indexador DSA y 40 bloques decodificadores en el GGUF resultante. El codificador de visión es un Pixtral de 3,34 GB preservado en BF16/F32 sin pérdida. El tokenizador es Tekken v15 con 262.144 tokens y 532.391 merges BPE, y la plantilla de chat es Mistral-v15-Reasoning.jinja.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Esta conversión no entrena: transforma los pesos del modelo original. Los expertos enrutados se decodifican del formato nativo OCP MXFP4 de Mistral a bloques canónicos VTQ 1.0 de 128 elementos (VTQ_T3 para proyecciones up y VTQ_T3P5 para down), con una SQNR medida de 16,17 dB y 18,93 dB respecto al MXFP4 original. Las proyecciones densas se cuantizan a Q8_0 (media de 45,28 dB de SQNR), mientras que los tensores de control e indexado (ffn_gate_inp, exp_probs_b, ssm_conv1d fusionado, ssm_a, ssm_dt.bias, tensores wide_res, normas 1D) se preservan en F32, y ssm_alpha, ssm_beta e indexer.* en BF16. La conversión incluye además un cabezal MTP de drafting especulativo de tres tokens y un codificador de visión completo.

## Capacidades
- Generación de texto y razonamiento multi-turno gracias a una ventana de contexto de 1M tokens.
- Comprensión de imagen y texto (pipeline image-text-to-text), con codificador de visión Pixtral integrado como sidecar BF16.
- Decodificación especulativa mediante cabezal MTP de tres tokens, que acelera la generación en GPUs Volta.
- Capacidades multilingües en siete idiomas: inglés, coreano, francés, alemán, español, japonés y chino.
- Arquitectura MoE con 512 expertos enrutados por capa, orientada a un razonamiento eficiente con solo 6,7B parámetros activos.
- Plantilla de chat de razonamiento (Mistral-v15-Reasoning.jinja) con soporte de modo pensamiento, aunque las etiquetas think concretas no están documentadas en la información disponible.
- Compatibilidad con los motores CUDAXceed y sus forks (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed) con kernels nativos para MoE.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente automatizada: la ventana de 1M tokens permite mantener conversaciones multi-turno extensas con historial completo sin truncar, y el MoE activa solo 6,7B parámetros, lo que reduce el coste por consulta en GPUs Volta.
- Procesamiento de documentos extensos con imagen: pipeline image-text-to-text con Pixtral permite analizar informes escaneados o documentos con gráficos junto al texto, con contextos largos de hasta 1M tokens.
- Generación de código con contexto de repositorio: la ventana de 1M tokens permite incluir varios ficheros fuente completos en el prompt para tareas de refactorización o revisión de código asistida.
- Asistentes multilingües en producción: soporte de siete idiomas (incluido español) para chats, resúmenes y traducción técnica sin cambiar de modelo.
- Inferencia económica en clusters V100: la cuantización VTQ 1.0 a 3,66 bpw permite ejecutar el modelo en 3× V100-16GB (configuración recomendada de 48 GB) sin requerir Ampere o superior, apropiado para equipos con hardware Volta ya amortizado.
- Despliegue con decodificación especulativa: el cabezal MTP de tres tokens reduce la latencia en la generación autoregresiva, útil en aplicaciones interactivas donde la primera respuesta importa.
- Investigación sobre cuantización vectorial: útil para comparar personas que estudian la calidad SQNR de VTQ frente a MXFP4 en arquitecturas MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La única métrica de calidad numérica reportada es la SQNR frente al MXFP4 original: 16,17 dB (VTQ_T3) y 18,93 dB (VTQ_T3P5) para expertos enrutados, y una media de 45,28 dB para capas densas en Q8_0.

## Requisitos de hardware
- VRAM estimada: 43,54 GB para los shards core en 3,66 bpw, más 1,45 GB del sidecar MTP y 3,34 GB del codificador de visión BF16; total aproximado de 48 GB (40,55 GiB más sidecars).
- Configuración recomendada por el autor: 3× Tesla V100-16GB (o combinación 16+32 GB) como punto dulce de 48 GB.
- GPU objetivo: NVIDIA Volta sm_70 (Tesla V100 y Titan V) con VoltaXceed como fork de referencia; compatible también con Turing, Ampere, Ada y Blackwell a través de los forks correspondientes de CUDAXceed.
- No cabe en GPUs de consumo estándar de 24 GB (RTX 4090/3090) sin comprimir más, ya que el peso total ronda los 44 GB solo de shards core.
- Opciones de despliegue: CUDAXceed (hub unificado) y forks por arquitectura; soporte en vLLM, llama.cpp u Ollama: no disponible explícitamente en la información proporcionada.
- Latencia y throughput: no disponible; el autor destaca la decodificación especulativa con tres tokens MTP para acelerar la generación.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formatos / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-3.4bpw (este) | 95,2B / 6,7B | 1M | GGUF v3 VTQ 1.0 + sidecar MTP + visión BF16 | mistral-5-ecosystem-open-weight-license | HF (karwin7664) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | Pesos nativos Mistral (MXFP4 en expertos) | licencia del modelo base | HF (Mistral) |
| Otros forks CUDAXceed del mismo modelo base | 95,2B / 6,7B | 1M | VTQ 1.0 adaptado a otras arquitecturas GPU | misma licencia | Repos GitHub de wjsghk7664 |

No hay disponibles otros modelos comparables de la misma categoría con datos verificables en la información proporcionada.

## Limitaciones y advertencias
- La cuantización VTQ 1.0 introduce pérdida de precisión: la SQNR de 16,17 dB en los expertos up frente al MXFP4 original es moderada y puede degradar tareas sensibles como razonamiento matemático o código complejo.
- El modelo base es un preview (NemoChonk-Nano-95B-A7B-Preview): sus capacidades pueden no ser definitivas y no hay benchmarks publicados.
- Licencia "other" (mistral-5-ecosystem-open-weight-license); se debe revisar el LICENSE.md antes de cualquier uso comercial, ya que las restricciones concretas no vienen documentadas en la información disponible.
- Requiere motores específicos (CUDAXceed o sus forks) y no hay confirmación de soporte para vLLM, llama.cpp, Ollama u otros stacks habituales.
- La arquitectura "mistral5" con tensores SSM y Wide Residual personalizados puede no ser compatible con tokenizadores o formatos GGUF estándar.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de seguridad del modelo.
- El soporte multilingüe está declarado para siete idiomas, pero no se han dado métricas por idioma; la calidad en español no está verificada.
- Las etiquetas think propias de la plantilla de razonamiento no están documentadas en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussions y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
