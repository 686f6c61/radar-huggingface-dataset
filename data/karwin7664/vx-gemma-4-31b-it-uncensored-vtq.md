# karwin7664/VX-Gemma-4-31B-it-Uncensored-VTQ

## Resumen

VX-Gemma-4-31B-it-Uncensored-VTQ es una conversión cuantizada en formato GGUF del modelo llmfan46/gemma-4-31B-it-uncensored-heretic-v1, una variante "uncensored" (heretic) del Gemma 4 31B Instruct de Google. La publica el usuario karwin7664 bajo la librería propietaria voltaxceed-dense y está pensada para ejecutarse en GPUs NVIDIA mediante los motores CUDAXceed / VoltaXceed-Dense, con soporte de decodificación especulativa nativa.

El modelo conserva los 30.697.345.340 parámetros del base (arquitectura densa, no MoE) y se distribuye en cuantizaciones vectoriales VTQ 1.0 sin calibración (T3P5 y T4), reduciendo el peso a 12,05 GiB y 14,76 GiB respectivamente. Incluye además un drafter DFlash de 5 capas y bloque 16 para decodificación especulativa, lo que permite ejecutar el modelo completo en una única V100 de 16 GB con ventana de contexto de 32K.

Su relevancia radica en tres factores: la eliminación de los filtros de contenido del modelo original, el empaquetado específico para GPUs Volta y posteriores (V100, Turing, Ampere, Ada, Hopper y Blackwell) y la integración de especulación con drafter incluido, algo poco habitual en cuantizaciones GGUF de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), según etiqueta `voltaxceed-dense`; detalles internos no disponibles |
| Parametros totales | 30.697.345.340 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K mencionado en la tabla de ficheros (contexto nativo del base no disponible) |
| Tipos de cuantizacion | VTQ_T3P5 (FFN T3P5 + atención/cabeza T4, ~3,65 bpw) y VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | No disponibles en los metadatos; la model card menciona verificación de generación coherente en inglés y coreano |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (VTQ 1.0, GGUF v3) |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento nuevo. Parte de llmfan46/gemma-4-31B-it-uncensored-heretic-v1, una variante "heretic" del Gemma 4 31B Instruct que modifica el comportamiento de rechazo del modelo original. Sobre esos pesos se aplica la cuantización VTQ 1.0 (vector/lattice, sin calibración) implementada por la herramienta VTQ del ecosistema Xceed, que produce dos variantes: T3P5, con las capas FFN a 3,5 bits y atención/cabeza a 4 bits, y T4 uniforme a 4,13 bits por peso.

La innovación principal es el empaquetado para inferencia en GPUs NVIDIA con kernels nativos por arquitectura (sm_70 a sm_121a) y la inclusión de un drafter de decodificación especulativa: z-lab/gemma-4-31B-it-DFlash, un modelo de 5 capas con bloque de 16 tokens, también cuantizado en VTQ_T4 (SQNR 22,31 dB). La model card indica verificación end-to-end en GPU física con generación coherente en inglés y coreano y verificación especulativa sin pérdida, con sumas de comprobación en SHA256SUMS.txt. No se documentan datos de entrenamiento, composición del dataset ni fases de RLHF/DPO específicas de esta conversión.

## Capacidades

- Generación de texto en inglés y coreano verificada según la model card; otros idiomas no disponibles.
- Comportamiento "uncensored": el modelo base heretic reduce los rechazos ante contenido sensible.
- Decodificación especulativa con drafter DFlash incluido (5 capas, bloque 16), con verificación sin pérdida.
- Ejecución nativa en GPUs NVIDIA Volta (V100/Titan V), Turing, Ampere, Ada, Hopper y Blackwell mediante los forks de CUDAXceed.
- Compatibilidad con endpoints (etiqueta endpoints_compatible del Hub).
- Razonamiento, código, matemáticas, tool calling o capacidades multimodales: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y censura: el modelo permite estudiar cómo cambia el comportamiento de rechazo al eliminar los filtros del Gemma 4 original, comparando respuestas frente al modelo oficial en el mismo prompt.
- Generación creativa sin restricciones: escritura de ficción con temáticas adultas o violentas donde el Gemma 4 estándar rechaza la petición, con la ventaja de calidad de un modelo de 30B.
- Despliegue en hardware heredado: gracias a la cuantización T3P5 (12,05 GiB) cabe en una V100 de 16 GB con drafter DFlash y 32K de contexto, lo que permite servir un modelo de 31B en infraestructura Volta ya amortizada.
- Evaluación de cuantización: los dos ficheros VTQ (T3P5 y T4) permiten medir el impacto de 3,65 vs 4,13 bpw sobre calidad de generación con el mismo modelo base.
- Pruebas de decodificación especulativa: el drafter DFlash incluido sirve para evaluar ganancias de throughput en servidores con GPUs Ampere, Ada o Hopper usando los forks AmpereXceed/AdaXceed/HopperXceed.
- Pipelines de generación de datos sintéticos: al no rechazar contenido sensible, puede usarse para crear datasets de entrenamiento o evaluación en dominios donde otros modelos filtran.
- Desarrollo de kernels CUDA: el repositorio VTQ y los forks de CUDAXceed suponen un caso de prueba real de cuantización vectorial en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de fidelidad de cuantización: SQNR de 22,3 dB para VTQ_T4 uniforme y 22,31 dB para el drafter DFlash VTQ_T4.

## Requisitos de hardware

- VRAM estimada: 12,05 GiB para `gemma4_31b_it_uncensored_vtq_t3p5.gguf` (~3,65 bpw) y 14,76 GiB para `gemma4_31b_it_uncensored_vtq_t4.gguf` (~4,13 bpw), más el KV cache y el drafter DFlash.
- GPU recomendadas: la model card indica ajuste completo en una V100 de 16 GB con la variante T3P5 (con DFlash y 32K de KV) y en una V100 de 32 GB o RTX 3090 de 24 GB con la T4 y DFlash.
- GPU compatibles: todas las NVIDIA desde Volta (V100, Titan V, sm_70) hasta Blackwell (B200, RTX 50, DGX Spark, sm_121a); Turing, Ampere, Ada y Hopper tienen forks propios.
- Consumer GPU: sí, en tarjetas de 24 GB o más como la RTX 3090 con la variante T4; con T3P5 también cabría en GPUs de 16 GB (por ejemplo RTX 4060 Ti 16GB) si el motor lo soporta, aunque la model card solo verifica V100 16 GB.
- Opciones de despliegue: CUDAXceed como hub unificado y los forks VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y BlackwellXceed-Dense; también plantillas de despliegue en Vast.ai y RunPod.
- Latencia y throughput: no disponibles; la model card solo indica soporte de decodificación especulativa para acelerar la generación.

## Comparativa con modelos similares

| Aspecto | VX-Gemma-4-31B-it-Uncensored-VTQ | llmfan46/gemma-4-31B-it-uncensored-heretic-v1 | Gemma 4 31B Instruct (oficial) |
|---|---|---|---|
| Origen | Conversión GGUF VTQ de tercero | Base heretic del oficial | Modelo oficial de Google |
| Parametros | 30,70B | No disponible en la búsqueda | ~30B (según nombre) |
| Formatos | GGUF VTQ (T3P5, T4) | No disponible | Pesos originales de Google |
| Decodificación especulativa | Sí, drafter DFlash incluido | No | No disponible |
| Restricciones de contenido | Sin filtros ("uncensored") | Sin filtros ("heretic") | Filtros del Instruct |
| Licencia | gemma | gemma | gemma |
| Ejecución en V100 | Verificada nativa | No disponible | No disponible |

## Limitaciones y advertencias

- Herramienta propietaria: requiere los motores CUDAXceed/VoltaXceed; no hay confirmación de compatibilidad con llama.cpp, vLLM, Ollama o TGI, por lo que la portabilidad fuera del ecosistema Xceed no está garantizada.
- Sesgos y alucinación: al ser una variante "uncensored" derivada de Gemma 4, mantiene el riesgo de alucinación típico de un modelo de 30B y puede producir contenido sensible sin rechis, lo que exige moderación propia en producción.
- Idiomas: solo hay verificación documentada en inglés y coreano; el soporte de otros idiomas (incluido el español) no está confirmado.
- Licencia Gemma: restricciones específicas de uso comercial y de redistribución; la modificación "heretic" y su redistribución deben verificarse frente a los términos de Gemma.
- Fidelidad de cuantización: 22,3 dB de SQNR en T4 y 3,65 bpw en T3P5 implican pérdida de calidad medible frente al modelo en precisión completa.
- Contexto: los 32K citados corresponden a la configuración de ejemplo con la V100 16 GB; el contexto máximo nativo del base no está documentado.
- Integridad: la model card remite a SHA256SUMS.txt para verificación; conviene comprobarlo antes de desplegar.
- Reputación: el autor no tiene likes publicados en el Hub y la librería voltaxceed-dense es de nicho; sin benchmarks ni tests de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Gemma-4-31B-it-Uncensored-VTQ
- Modelo base: https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v1
- Drafter especulativo: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Forks por arquitectura: https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantillas de despliegue: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Gemma-4-31B-it-Uncensored-VTQ y https://runpod.io?ref=f5b5tjov
