# karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-4.2bpw es una conversión cuantizada en formato GGUF v3 del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), un modelo de mezcla de expertos (MoE) con 95.200 millones de parámetros totales y 6.700 millones activos, y una ventana de contexto de 1 millón de tokens. Lo publica el usuario karwin7664 dentro del ecosistema VoltaXceed/VTQ, orientado específicamente a GPUs NVIDIA Volta (sm_70, como la Tesla V100 y la Titan V), una arquitectura que suele quedar fuera del soporte nativo de los kernels modernos de MoE.

La cuantización aplica VTQ 1.0 (Volta Tensor-Core Lattice Quantization), un esquema de cuantización vectorial de bloques de 128 elementos sin calibración, a 4,37 bits por peso, reduciendo el modelo a unos 52 GB repartidos en tres shards (el repositorio ocupa 57,1 GB en total, incluyendo un sidecar MTP de 1,75 GB y un codificador de visión Pixtral en BF16 sin pérdidas de 3,34 GB). Las capas densas y las proyecciones sensibles se protegen en Q8_0, mientras que las 28 capas MoE con 512 expertos enrutados por capa se decodifican directamente desde los bloques MXFP4 originales a bloques VTQ canónicos.

La relevancia del modelo radica en que permite ejecutar un MoE multimodal de gama alta en hardware Volta ya existente en muchos centros de datos y clústeres académicos, manteniendo capacidades de decodificación especulativa mediante MTP (multi-token prediction) y entrada imagen-texto. El pipeline declarado es image-text-to-text y los idiomas oficiales son inglés, coreano, francés, alemán, español, japonés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Mistral 5 Nano Preview; 28 capas MoE con 512 expertos enrutados por capa, 32L GDP y 8L DSA; codificador de visión Pixtral |
| Parametros totales | 95.200 millones (95,2B); metadatos de pesos del Hub: 1.669.615.616 tensores |
| Parametros activos | 6.700 millones (6,7B) |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | VTQ 1.0 (4,37 bpw en el núcleo MoE), Q8_0 en proyecciones densas y capas sensibles, BF16 sin pérdidas en el codificador de visión Pixtral, MTP nativo en sidecar |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF v3 (3 shards principales de 52,00 GB / 48,43 GiB; sidecar MTP de 1,75 GB; codificador de visión de 3,34 GB) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE con 95,2B de parámetros totales y 6,7B activos y contexto de 1M. La estructura descrita en la información disponible incluye 28 capas MoE con 512 expertos enrutados por capa (90,19B de parámetros en el núcleo enrutado) más una capa MoE adicional de MTP con 3,22B de parámetros, así como bloques GDP de 32 capas, DSA de 8 capas, atención con proyecciones q/k/v/o/gate, FFN densa y expertos compartidos. No se dispone de detalles sobre la composición del corpus de entrenamiento ni sobre si el modelo base usó RLHF o DPO.

La innovación destacable de esta ficha es el proceso de cuantización: VTQ 1.0 (Volta Tensor-Core Lattice Quantization) es un esquema de cuantización vectorial de bloques de 128 elementos sin calibración, que decodifica directamente los bloques OCP MXFP4 nativos de Mistral en GPUs Volta y los convierte a bloques VTQ canónicos con cuantización ascendente y descendente VTQ_T4. El SQNR medido frente a la fuente MXFP4 es de 22,31 / 22,31 dB. Las proyecciones densas (token_embd, output, proyecciones de atención, FFN densa, shared_experts, ffn_routed_down/up) se mantienen en Q8_0 con un SQNR medio de 45,28 dB, y los tensores sensibles de control, enrutamiento, indexación y estado SSM se protegen con precisión mixta. El MTP de 3 tokens nativo permite implementar decodificación especulativa en el mismo ecosistema de ejecución.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1.000.000 de tokens.
- Razonamiento y procesamiento de tareas complejas empleando el enrutamiento MoE de 512 expertos por capa (6,7B de parámetros activos por token).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el codificador de visión Pixtral en BF16 sin pérdidas.
- Decodificación especulativa mediante MTP nativo de 3 tokens integrado como sidecar.
- Capacidades multilingües en inglés, coreano, francés, alemán, español, japonés y chino.
- Ejecución orientada a GPUs Volta (sm_70) a través de VoltaXceed y del hub CUDAXceed, compatible también con Turing, Ampere, Ada, Hopper y Blackwell mediante sus respectivos forks.
- No se dispone de información sobre soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la documentación proporcionada.
- No se dispone de información sobre un modo de razonamiento extenso (etiquetas think) en la documentación proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso aprovechando su ventana de 1M de tokens, manteniendo el coste por token bajo gracias a los 6,7B de parámetros activos.
- Análisis de documentos largos e imágenes en una sola pasada: la combinación de contexto de 1M y codificador de visión Pixtral permite procesar informes extensos con figuras o capturas integradas sin trocear el contenido en fragmentos que pierdan contexto.
- Despliegue en clústeres con GPUs Volta heredadas: el formato VTQ 1.0 está diseñado para ejecutarse a velocidad nativa de Tensor Core en sm_70 (Tesla V100, Titan V), lo que permite reutilizar infraestructura existente en lugar de migrar a Ampere u Hopper.
- Generación de código asistida con latencia reducida: la decodificación especulativa por MTP permite reducir el número de pasos de decodificación en tareas de autocompletado o relleno de código, útil en integraciones de IDE o pipelines de revisión.
- Soporte multilingüe global: con siete idiomas oficiales (en, ko, fr, de, es, ja, zh), el modelo sirve para traducción asistida, resúmenes y atención en mercados europeos y asiáticos con un único despliegue.
- Investigación sobre cuantización vectorial y MoE: el repositorio publica cifras de SQNR frente al modelo MXFP4 original, siendo una referencia para evaluar cómo afecta la cuantización a 4,37 bpw a un MoE de 95B con routing de 512 expertos.
- Evaluación comparativa de motores de inferencia en Volta: al ser compatible con CUDAXceed y sus forks por arquitectura, sirve para medir throughput y latencia entre builds sobre V100 frente a A100 o H100 con el mismo modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica objetiva publicada es el SQNR de la cuantización frente a la fuente MXFP4: 22,31 dB en la ida y 22,31 dB en la vuelta para el núcleo MoE, y un promedio de 45,28 dB en las proyecciones densas en Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 52 GB (48,43 GiB) para el núcleo GGUF de tres shards, más 1,75 GB del sidecar MTP y 3,34 GB del codificador de visión. El repositorio completo ocupa 57,1 GB, por lo que se recomienda al menos 64 GB de VRAM totales o repartir carga entre GPUs.
- Basado en una Tesla V100 de 32 GB, son necesarias al menos dos unidades para cubrir el núcleo MoE; con el sidecar y la visión se recomienda un tercer dispositivo o mayor capacidad por GPU (V100 32 GB en configuraciones de 2 a 3 tarjetas, Titan V con 12 GB queda insuficiente por unidad, siendo necesario agrupar varias).
- GPU recomendadas: Tesla V100 (sm_70, objetivo nativo), con compatibilidad declarada para Turing (Quadro RTX 6000/8000, RTX 2080 Ti, T4), Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark).
- En GPU de consumo: cabe en RTX 4090 de 24 GB únicamente mediante reparto multi-GPU o descarga parcial a memoria del sistema; el conjunto completo no cabe en una sola consumer GPU.
- Opciones de despliegue: motores del ecosistema Xceed (CUDAXceed como hub unificado y forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed), más el cuantizador VTQ. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la documentación proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Formato y cuantización | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-4.2bpw | 95,2B / 6,7B | 1M | GGUF v3, VTQ 1.0 4,37 bpw + Q8_0 + BF16 (visión) | mistral-5-ecosystem-open-weight-license | Volta nativo; forks para Turing, Ampere, Ada, Hopper y Blackwell |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M | Pesos originales de Mistral (MXFP4 nativo en MoE) | Licencia de Mistral | Requiere kernels compatibles con MXFP4; no está orientado a Volta |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es frente al modelo base del que deriva esta conversión; no se han proporcionado datos de terceros comparables en la información de la búsqueda web.

## Limitaciones y advertencias

- La cuantización a 4,37 bpw introduce pérdida frente al modelo original: el SQNR medido es de 22,31 dB en el núcleo MoE, por lo que puede haber degradación en tareas de precisión alta o razonamiento de cola larga.
- El modelo está optimizado para Volta (sm_70); en otras arquitecturas, la ejecución nativa depende de los forks correspondientes, lo que añade una dependencia de mantenimiento sobre un ecosistema comunitario fuera del soporte oficial de Mistral.
- La licencia mistral-5-ecosystem-open-weight-license es "open weight" bajo condiciones de Mistral, no una licencia permisiva estándar; conviene revisar restricciones comerciales antes de usar en producción.
- No se dispone de benchmarks publicados que permitan estimar el impacto real de la cuantización en MMLU, HumanEval u otras tareas.
- No se confirma en la documentación el soporte de tool calling o de razonamiento agéntico multi-paso.
- El repositorio combina múltiples componentes (núcleo MoE, sidecar MTP y codificador de visión) que deben cargarse y coordinarse correctamente; un despliegue parcial invalida las capacidades multimodales o la decodificación especulativa.
- La model card incluye recursos de terceros (CUDAXceed, forks y templates de proveedores cloud) asociados al autor del modelo; evaluar su origen antes de desplegar en entornos productivos.
- Riesgo habitual de alucinaciones en modelos generativos; el autor no documenta evaluaciones de seguridad o alineación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork principal VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla cloud y hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-NemoChonk-Nano-95B-VTQ-4.2bpw
- Despliegue en RunPod: https://runpod.io?ref=f5b5tjov
