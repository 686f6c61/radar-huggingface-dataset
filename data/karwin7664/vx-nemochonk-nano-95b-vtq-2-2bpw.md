# karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw

## Resumen
VX-NemoChonk-Nano-95B-VTQ-2.2bpw es una conversión cuantizada en formato GGUF v3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), desarrollado por el usuario karwin7664 dentro del ecosistema Xceed. Se trata de una cuantización sin calibración mediante VTQ 1.0 (Volta Tensor-Core Lattice Quantization) optimizada para NVIDIA Volta (sm_70, Tesla V100 y Titan V). El modelo conserva la arquitectura MoE original con 95,2.000 millones de parámetros totales y 6.700 millones activos, y mantiene la ventana de contexto de 1M tokens.

La relevancia de esta conversión radica en que permite ejecutar un modelo MoE de gran tamaño en GPUs Volta de 32 GB (o dos V100 de 16 GB) gracias a una tasa de compresión de 2,47 bpw (27,43 GiB en dos shards principales). Incluye además dos sidecars: una cabeza de decodificación especulativa MTP (0,95 GB) y un codificador visual Pixtral en BF16 sin pérdida (3,34 GB), lo que habilita tareas de imagen-texto-a-texto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mistral5), 40 bloques decodificadores, 512 expertos enrutados por capa, con atención SSM y MTP |
| Parametros totales | 95,2B (modelo base); metadatos del Hub: 1.669.615.616 (probablemente solo un subconjunto/tensor) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens (según model card del modelo base) |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T2 up/down) para capas MoE; Q8_0 para proyecciones lineales densas; F32/BF16 sin cuantizar para capas sensibles |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 (VTQ_T2) + sidecar MTP GGUF + sidecar vision BF16 GGUF |

## Arquitectura y entrenamiento
El modelo subyacente sigue la arquitectura mistral5 de Mistral AI con 40 bloques decodificadores y 512 expertos enrutados por capa, sumando 95,2B parámetros totales con 6,7B activos. La model card menciona componentes SSM (conv1d, ssm_a, ssm_dt) y Wide Residual de 3 streams, lo que indica una arquitectura híbrida que combina atención con capas de estado recurrente. También incorpora una cabeza MTP (Multi-Token Prediction) de 3 tokens para decodificación especulativa.

La conversión se realizó directamente desde los bloques MXFP4 nativos de Mistral en GPUs Volta hacia bloques canónicos VTQ de 128 elementos, con un SQNR medido de 10,21 dB frente a la fuente MXFP4. Las capas densas se cuantizaron a Q8_0 (45,28 dB medios), mientras que tensores de control, enrutamiento, indexación, estado SSM y Wide Residual se mantuvieron sin cuantizar (F32/BF16). No se han publicado datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información disponible.

## Capacidades
- Generación de texto conversacional y razonamiento con plantilla de chat Mistral-v15-Reasoning.jinja (etiquetas think).
- Procesamiento de imagen-texto-a-texto gracias al codificador visual Pixtral en BF16 incluido como sidecar.
- Decodificación especulativa mediante cabeza MTP de 3 tokens, lo que acelera la inferencia.
- Soporte multilingüe en 7 idiomas (inglés, coreano, francés, alemán, español, japonés y chino).
- Capacidad de contexto largo (1M tokens según el modelo base).
- Vocabulario Tekken v15 con 262.144 tokens y 532.391 fusiones BPE.
- Compatible con motores de inferencia CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed).

## Casos de uso
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens, ejecutables en V100 de 32 GB.
- Análisis de documentos extensos: resumen y preguntas sobre informes de cientos de miles de tokens sin truncamiento.
- Generación de código asistida: el modelo puede integrarse en pipelines de CI/CD para revisión y generación de código, con decodificación especulativa para reducir latencia.
- Procesamiento de imágenes con texto: descripción, extracción de información y respuesta a preguntas sobre capturas o diagramas mediante el codificador Pixtral.
- Traducción multilingüe entre los 7 idiomas soportados, incluyendo coreano y japonés.
- Investigación en cuantización: banco de pruebas para evaluar VTQ 1.0 frente a MXFP4 en GPUs Volta, dado que el modelo publica SQNR medido.
- Despliegue en entornos con GPUs legadas: permite ejecutar un MoE de 95B en hardware Volta, ampliando la vida útil de infraestructura existente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de calidad de cuantización: SQNR de 10,21 dB frente a la fuente MXFP4 y 45,28 dB medios para las capas Q8_0.

## Requisitos de hardware
- VRAM estimada para inferencia: 32 GB recomendados (1× V100-32GB o 2× V100-16GB), según la model card.
- GPU recomendadas: Tesla V100 (sm_70) y Titan V como objetivo principal; también compatibles con Turing, Ampere, Ada y Blackwell mediante los forks correspondientes de CUDAXceed.
- Cabe en GPU consumer: no se indica compatibilidad con GPUs de consumo; el objetivo declarado son GPUs Volta de datacenter.
- Opciones de despliegue: CUDAXceed (hub unificado) y VoltaXceed (fork principal para sm_70), así como TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed. No se menciona soporte para vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-2.2bpw | 95,2B totales / 6,7B activos | 1M | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, 555 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | No disponible | No disponible | Hugging Face (modelo base) |
| Otras cuantizaciones GGUF del mismo base | 95,2B totales / 6,7B activos | 1M | No disponible | Variable según autor | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas para esta cuantización.
- Limitaciones de contexto o idioma: el modelo declara 1M de contexto y 7 idiomas, pero no se han publicado pruebas de rendimiento en contextos largos ni en idiomas menos representados.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license impone condiciones específicas; debe revisarse el archivo LICENSE.md antes de uso comercial.
- Caveats para producción: el modelo requiere motores de inferencia específicos del ecosistema CUDAXceed; no es compatible con motores estándar como llama.cpp o vLLM. La cuantización VTQ_T2 a 2,47 bpw introduce pérdida (SQNR 10,21 dB frente a MXFP4), por lo que la calidad puede degradarse en tareas sensibles. El modelo base es una versión Preview, lo que implica que puede no ser estable para producción.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
