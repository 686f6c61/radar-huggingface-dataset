# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw

## Resumen

VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw es una cuantización GGUF v3 de tipo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview. La publica el usuario karwin7664 y está diseñada específicamente para GPUs NVIDIA Volta (sm_70, como la Tesla V100 y la Titan V) y Turing (sm_75), con el runtime VoltaXceed.

El modelo base emplea arquitectura Mistral 5 en configuración MoE: 40 capas de tronco (28 MoE, 4 FFN densas y 8 solo de mezclador), 512 expertos enrutados con 10 activos, dimensión latente de 768, FFN de experto de 4096 y una ventana de contexto de 1M tokens. La cuantización aplicada reduce el núcleo a 29,448 GB (27,426 GiB) en dos shards, con 2,2 bpw en los bloques MoE y 2,4748 bpw efectivos, lo que permite ejecutarlo en una sola Tesla V100 de 32 GiB.

Su relevancia reside en hacer viable un MoE de etiqueta 95B-A7B en hardware Volta sin calibración, mediante conversión directa desde MXFP4 a bloques canónicos VTQ de 128 elementos, y en incluir sidecars para decodificación especulativa MTP y visión Pixtral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (mistral5), transformer MoE con capas de mezclador adicionales, MTP y vision Pixtral |
| Parametros totales | Etiqueta 95B-A7B; metadatos del Hub: 1.669.615.616 parametros en pesos |
| Parametros activos | 10 de 512 expertos enrutados por capa MoE (A7B) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | VTQ_T2 (2,2 bpw MoE; 2,4748 bpw efectivos), Q8_0 en 323 matrices densas, BF16 exacto en ssm_alpha, ssm_beta e indexer DSA, F32 exacto en routers, normas, conv1d y afines |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF v3 (2 shards de nucleo) + sidecar MTP GGUF + sidecar Vision BF16 GGUF |

## Arquitectura y entrenamiento

La arquitectura es Mistral 5 (general.architecture = "mistral5") con 40 capas de tronco: 28 capas MoE, 4 capas FFN densas y 8 capas solo de mezclador. Cada capa MoE dispone de 512 expertos enrutados, de los cuales se activan 10, con dimensión latente de 768 y FFN de experto de 4096. Se incluyen capas MTP (multi-token prediction) para decodificación especulativa y un codificador de visión Pixtral como sidecar independiente.

La conversión aplicada por el autor es una cuantización VTQ 1.0 sin calibración que decodifica directamente desde el formato aguas arriba OCP MXFP4 hacia bloques canónicos VTQ de 128 elementos, con disposición 3D uniforme (768, 4096, 512) y sin metadatos ragged de ffn_exp_ff. Los 28 expertos enrutados de capa MoE (14.336 expertos enrutados) y la capa MoE MTP (512 expertos) mantienen un SQNR medido de 10,21 dB en up y 10,21 dB en down respecto al MXFP4 original. Las 323 matrices de proyección densas (atención, FFN densa, gdn/gdp, experto compartido, embeddings y salida) se cuantizan a Q8_0 con SQNR medio de 45,27 dB y mínimo de 41,07 dB; los parámetros sensibles (ssm_alpha, ssm_beta, indexer DSA, routers, normas, conv1d y wide_res) se conservan exactos en BF16 o F32.

No consta en la información disponible detalles sobre volumen de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO del modelo base más allá de que procede de la familia Mistral 5 y de un derivado "uncensored / abliterated".

## Capacidades

- Generación de texto conversacional multilingüe en inglés, coreano, chino y japonés.
- Razonamiento y respuestas multi-turno con plantilla de chat Mistral v15 Reasoning.
- Capacidades de imagen a texto mediante el codificador de visión Pixtral incluido como sidecar BF16 de 276 tensores.
- Decodificación especulativa nativa mediante sidecar MTP de 3 tokens (aritmética MTP MoE en VTQ_T2 y densa en Q8_0).
- Ejecución de MoE con enrutamiento de 512 expertos y 10 activos por capa.
- El modelo base es un derivado "uncensored" y "abliterated", con los ajustes que ello implica en el filtrado de contenido.
- No consta explícitamente en la información disponible soporte de function calling ni de agentes multi-paso; los tags no lo declaran.

## Casos de uso

- **Inferencia en Tesla V100 de 32 GiB**: el núcleo VTQ_T2 ocupa 27,43 GiB y está pensado para cargar completo en una sola V100, permitiendo ejecutar un MoE 95B-A7B en hardware Volta sin dividir entre GPUs.
- **Despliegue en infraestructura legacy Volta/Turing**: con el runtime VoltaXceed y las extensiones sm_70/sm_75, se pueden reutilizar clústeres de V100 y Titan V que no soportan FP4 nativo ni kernels más recientes.
- **Asistentes conversacionales con contexto muy largo**: la ventana de 1M tokens permite cargar documentos extensos o historiales completos de conversación en tareas de resumen y preguntas y respuestas.
- **Análisis de documentos e imágenes**: mediante el sidecar de visión Pixtral (3,11 GiB BF16), el modelo puede procesar capturas, diagramas o tablas en tareas de extracción de información.
- **Generación de texto con latencia reducida**: el sidecar MTP de 3 tokens permite aplicar decodificación especulativa para acelerar la generación en pipelines de inferencia interactiva.
- **Investigación sobre cuantización de bajo bit**: el repositorio documenta SQNR por capa (manifest.json) y disposición de bloques, lo que lo convierte en una referencia reproducible para estudiar VTQ 1.0 y MXFP4.
- **Modelos de investigación en IA abierta sin filtros**: al ser un derivado abliterated, se usa en entornos de análisis de sesgos, red teaming y evaluación de comportamiento de modelos alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica cuantitativa reportada es el SQNR de la cuantización: 10,21 dB en up y 10,21 dB en down para los bloques MoE VTQ_T2 (14.336 expertos enrutados + 512 MTP), y SQNR medio de 45,27 dB (mínimo 41,07 dB) para las 323 matrices densas Q8_0. El autor también reporta verificación de layout con vx inspect (1048 tensores, 0 desconocidos, 0 faltantes) y comprobación de cabeceras GGUF v3 con escalas finitas no nulas.

## Requisitos de hardware

- VRAM estimada: núcleo de 27,426 GiB (29,448 GB) en VTQ_T2; sidecar MTP de 0,88 GiB; sidecar de visión BF16 de 3,11 GiB. Huella total con densa + MoE reportada por el autor: 27,43 GiB.
- GPU objetivo: NVIDIA Volta (Tesla V100, Titan V; sm_70) y Turing (sm_75). Diseñado para una única Tesla V100 de 32 GiB.
- No está pensado para Blackwell (sm_120) ni para inferencia FP4 nativa: el autor remite a BX-NemoChonk-Nano-95B-Uncensored-MXFP4 para CUDAXceed y a los checkpoints FITQ 1.0 (Ampere/Ada/Hopper/Blackwell/Metal) para ejecución portable.
- Opciones de despliegue: runtime VoltaXceed con los GGUF VTQ 1.0; para conversiones cuantizadas estándar en herramientas portables se dispone de los checkpoints FITQ 1.0. En esta ficha no se confirma compatibilidad directa con vLLM, llama.cpp u Ollama para los tensores VTQ_T2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw | 95B-A7B (metadatos 1.669.615.616) | 1M | VTQ_T2 2,2 bpw MoE + Q8_0 denso | mistral-5-ecosystem-open-weight-license | GGUF v3, 2 shards + sidecars MTP y vision |
| BX-NemoChonk-Nano-95B-Uncensored-MXFP4 | 95B-A7B | no disponible | MXFP4 nativo | no disponible | GGUF para CUDAXceed Blackwell (sm_120) |
| FITQ 1.0 NemoChonk-Nano-95B (checkpoints .fitq) | 95B-A7B | no disponible | FITQ 1.0 portable | no disponible | .fitq para Ampere/Ada/Hopper/Blackwell/Metal |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B-A7B | 1M | MXFP4 aguas arriba | no disponible | Hugging Face (modelo base) |

Comparativa de rendimiento: no disponible; ninguno de los modelos citados publica resultados de benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Al ser un derivado abliterated y uncensored, el modelo puede producir contenido sensible con menos restricciones que el modelo original; requiere controles adicionales en producción.
- La cuantización VTQ_T2 a 2,2 bpw con SQNR de 10,21 dB en los bloques MoE implica una loss de calidad considerable respecto al MXFP4 de origen; las tareas de razonamiento fino y generación de código pueden degradarse.
- Los tensores VTQ solo son utilizables con la cadena VoltaXceed (sm_70/sm_75); no hay garantía de ejecución en GPUs Ampere, Ada, Hopper o Blackwell sin los checkpoints alternativos FITQ o MXFP4.
- Idiomas limitados a inglés, coreano, chino y japonés: el español no figura entre los idiomas soportados.
- Licencia mistral-5-ecosystem-open-weight-license (license: other): es necesario revisar LICENSE.md para conocer las condiciones de uso comercial y redistribución.
- Riesgo de alucinación: no hay benchmarks publicados ni evaluación de fiabilidad; la cuantización agresiva de bajo bit puede incrementar la generación de contenido incorrecto.
- El modelo tiene 0 descargas y 0 likes en el Hub; no hay evidencia pública de uso en producción.
- El repositorio ocupa 33,8 GB, con sidecars adicionales que deben descargarse aparte del núcleo.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-2.2bpw
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio VTQ: https://github.com/wjsghk7664/VTQ
- Checkpoint MXFP4 para Blackwell (según la model card): karwin7664/BX-NemoChonk-Nano-95B-Uncensored-MXFP4 (no se proporciona URL directa; ruta del repositorio en Hugging Face)
