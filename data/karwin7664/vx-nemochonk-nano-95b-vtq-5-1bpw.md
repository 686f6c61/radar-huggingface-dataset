# karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-5.1bpw es una cuantización GGUF v3 realizada con el formato propietario VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE multimodal de la familia Mistral 5 con 95,2B parámetros totales y 6,7B activos. La conversión la firma el usuario karwin7664 y está orientada específicamente a GPUs NVIDIA Volta (sm_70, Tesla V100 y Titan V), donde los formatos estándar de cuantización no aprovechan los Tensor Cores de forma nativa.

El paquete ocupa 68,8 GB e incluye los pesos cuantizados a 5,32 bpw (4 shards, 63,27 GB), una cabecera de decodificación especulativa MTP de 2,15 GB y un codificador de visión Pixtral en BF16 sin pérdida de 3,34 GB. El modelo soporta 1M de tokens de contexto, siete idiomas y tiene capacidad de entrada imagen-texto, además de draft especulativo integrado.

Su relevancia actual radica en que permite ejecutar un MoE de 95B multimodales en hardware Volta de segunda mano (V100-16GB o V100-32GB en multi-GPU) con una pérdida de calidad medida de 28,36 dB SQNR frente al MXFP4 original, algo que las cuantizaciones estándar GGUF no están diseñadas para hacer a velocidad de Tensor Core.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con SSM (bloques híbridos 32L GDP y 8L DSA), atención estándar y sidecar MTP; 40 bloques decodificadores, 1.048 tensores core |
| Parametros totales | 95,2B (según model card); 90,19B en 28 capas MoE + 3,22B en capa MTP |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | VTQ 1.0 (bloques de 128 elementos, VTQ_T5 up/down, 5,32 bpw); Q8_0 para proyecciones lineales densas BF16; F32 y BF16 sin cuantizar para capas sensibles (routing, SSM, wide residual); MXFP4 como fuente; Pixtral vision encoder en BF16 sin pérdida |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF v3 (shards), con sidecars GGUF separados para MTP y visión; tokenizer Tekken v15 (262.144 tokens) y plantilla Mistral-v15-Reasoning.jinja |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido de Mistral 5: 40 bloques decodificadores que combinan capas de estado espacial (SSM, con convolución 1D fusionada q/k/v y parámetros A_log plegados) con atención clásica, más 28 capas MoE con 512 expertos enrutados por capa. Se añade una capa MoE MTP (multi-token prediction) para decodificación especulativa nativa y un codificador de visión Pixtral BF16.

La cuantización VTQ 1.0 decodifica directamente bloques MXFP4 de Mistral en bloques canónicos de 128 elementos con retículos de precisión mixta: proyecciones densas BF16 y atenciónd e referencia en Q8_0, y tensores de control (enrutamiento de expertos, probabilidades, estado SSM, wide-residual) preservados sin cuantizar en F32/BF16. No se ha publicado información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento integrado vía plantilla Mistral-v15-Reasoning.jinja.
- Comprensión visual de imágenes (pipeline image-text-to-text con codificador Pixtral BF16 integrado).
- Cuantización deliberadamente orientada a decodificación especulativa: incluye un draft head MTP de 3 tokens con pesos VTQ alineados a los expertos enrutados del modelo principal.
- Soporte multilingüe en 7 idiomas: inglés, coreano, francés, alemán, español, japonés y chino.
- Vocabulario Tekken v15 de 262.144 tokens y 532.391 merges BPE.
- Arquitectura MoE con 512 expertos enrutados por capa para activación dispersa (6,7B activos de 95,2B totales).
- Ejecución optimizada en GPUs Volta mediante los kernels CUDAXceed/VoltaXceed.

## Casos de uso

- **Inferencia en granjas de V100**: el modelo está diseñado para ejecutarse íntegro en 5-6 V100-16GB o 3 V100-32GB con kernels VoltaXceed, algo relevante para quien ya dispone de hardware Volta y quiere servir un MoE de 95B sin adquirir GPUs Hopper o Blackwell.
- **Atención al cliente multimodal con contexto largo**: el ventana de 1M de tokens permite ingerir historiales extensos o documentación completa sin truncar, y la entrada de imágenes posibilita adjuntar capturas o documentos escaneados.
- **Asistente de código con razonamiento**: el modo de razonamiento de la plantilla Mistral-v15-Reasoning y el vocabulario Tekken v15 cubren generación de código y debugging multi-turno, aunque no hay benchmarks de HumanEval publicados.
- **Procesamiento en lotes con decodificación especulativa**: el sidecar MTP incluido acelera la generación mediante draft de 3 tokens, útil en pipelines de generación masiva (resúmenes, extracción de información) siempre que el motor CUDAXceed soporte el draft head.
- **Análisis de documentos escaneados**: el codificador Pixtral BF16 sin pérdida permite tareas OCR-adyacentes y comprensión de figuras o tablas, combinándolo con el contexto largo para documentos completos.
- **Soporte multilingüe interno**: los siete idiomas (con español, francés, alemán, coreano, japonés y chino) cubren despliegues europeos y asiáticos con un único modelo.
- **Evaluación de cuantizaciones**: útil como referencia técnica para comparar la degradación de VTQ 1.0 (28,36 dB SQNR) frente a MXFP4 y otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de calidad es la relación señal-ruido de cuantización: 28,36 dB (up) / 28,36 dB (down) frente a la fuente MXFP4, y 45,28 dB de media en las proyecciones Q8_0.

## Requisitos de hardware

- **VRAM estimada**: 68,8 GB de repositorio; 63,27 GB de pesos core a 5,32 bpw, más 2,15 GB del sidecar MTP y 3,34 GB del codificador de visión BF16. El propio autor recomienda 80-96 GB en configuración saturada.
- **GPUs objetivo principales**: Tesla V100 (sm_70) y Titan V; la model card recomienda 5-6× V100-16GB o 3× V100-32GB.
- **GPUs compatibles**: Turing (sm_75: T4, Quadro RTX 6000/8000, 2080 Ti), Ampere (sm_80/86: A100, RTX 30), Ada Lovelace (sm_89: RTX 40, L40S, RTX 6000 Ada) y Blackwell (sm_100a/120a/121a: B200, RTX 50, DGX Spark) mediante los forks correspondientes de CUDAXceed.
- **Consumer GPU**: no cabe en consumidor estándar; con cuantizaciones de ese tamaño y 95B de parámetros totales (aunque activos 6,7B) no es viable en RTX 4090 de 24 GB sin repartir en múltiples GPUs y con cabeceras compatibles.
- **Motores de despliegue**: CUDAXceed/VoltaXceed (nativo, requerido para Tensor Cores Volta), TTuringXceed/AmpereXceed/AdaXceed/BlackwellXceed según arquitectura; el repositorio no menciona soporte directo de llama.cpp, vLLM, Ollama o TGI para este formato VTQ.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-5.1bpw | 95,2B | 6,7B | 1M | mistral-5-ecosystem-open-weight-license | HF (karwin7664), GGUF VTQ |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B | 6,7B | 1M | mistral-5-ecosystem-open-weight-license | HF (mistralai), MXFP4 original |
| Cuantizaciones GGUF estándar del base | 95,2B | 6,7B | 1M | idem base | no disponibles en la información proporcionada |

No hay datos de benchmarks públicos que permitan comparar el rendimiento cuantitativo de esta conversión frente a otras cuantizaciones del mismo modelo o frente a modelos de tamaño similar.

## Limitaciones y advertencias

- **Licencia**: mistral-5-ecosystem-open-weight-license no es una licencia abierta estándar (tipo MIT o Apache); conviene revisar sus condiciones antes de uso comercial.
- **Dependencia de kernels propietarios**: el formato VTQ 1.0 y la estructura del GGUF requieren CUDAXceed/VoltaXceed; no se indica compatibilidad con llama.cpp, vLLM u otros motores.
- **Estado de modelo de investigación**: el base es una Preview; las cuantizaciones posteriores heredan posibles sesgos, alucinaciones y limitaciones de idioma del modelo original.
- **Sin benchmarks publicados**: no hay evidencia cuantitativa de MMLU, HumanEval ni tareas similares para esta conversión.
- **Cuantización a 5,32 bpw**: aunque el SQNR medido es alto frente a MXFP4, la precisión efectiva en tareas sensibles (matemáticas, código) no está medida de forma independiente.
- **Hardware muy específico**: el diseño prioriza Volta; rendimiento en Blackwell/Ampere depende de los forks de CUDAXceed, no del soporte oficial del ecosistema.
- **Metadatos no disponibles**: no hay datos de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO en la información proporcionada.
- **Recuento de parámetros sin verificar**: la propia información advierte de que el recuento de 95B no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork Volta): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantización): https://github.com/wjsghk7664/VTQ
- Simulador y setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Foro de benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X / Twitter: https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
