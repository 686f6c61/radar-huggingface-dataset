# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw

## Resumen

VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw es una cuantizacion en formato GGUF de un modelo vision-lenguaje de 30.000 millones de parametros, derivada del modelo base `meta-models/Muse-Glimmer-1.5-30B` y publicada por el usuario `karwin7664`. El modelo emplea una cuantizacion vectorial propia denominada VTQ_T5 a 5,125 bits por peso (bpw), con un SQNR medio declarado de 28,37 dB, y se distribuye junto a un draft model de decodificacion especulativa (DFlash-2) y dos variantes del proyector de vision (mmproj).

El objetivo del paquete es permitir inferencia completa de un modelo de 30B con torre de vision y 32K de contexto KV dentro de una unica GPU Tesla V100 de 32 GB (arquitectura Volta, sm_70), usando el motor VoltaXceed-Dense (`vxd` v0.1.1). La propuesta destaca por el mapeo directo de VTQ a los Tensor Cores FP16 `m8n8k4` de Volta, con mejoras declaradas de entre el 27 % y el 55 % en prefill y del 25 % al 35 % en decode frente a Q4_K o FITQ-128.

Su relevancia inmediata es de nicho pero concreta: facilita el despliegue de un VLM de 30B en hardware Volta antiguo (V100 32GB o 24 GB o mas en general) sin necesidad de GPUs Ampere o superiores, algo poco frecuente en cuantizaciones de modelos multimodales de este tamano. La licencia del paquete es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (Vision Language Model); motor de ejecucion VoltaXceed-Dense (`vxd` v0.1.1) y decodificacion especulativa DFlash-2 |
| Parametros totales | 2.772.159.744 parametros reportados en metadatos del Hub; el nombre y la model card indican un backbone de 30B (no disponible la cifra exacta de parametros totales en el commit) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.000 tokens (segun la model card: "32K KV" para el calculo de memoria) |
| Tipos de cuantizacion | VTQ_T5 (5,125 bpw, SQNR medio 28,37 dB) para el backbone y el mmproj recomendado; VTQ_T4 (SQNR 22,30 dB) para el mmproj compacto; VTQ_T4 + Q8_0 para el drafter DFlash-2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (versiones GGUF v3 del cuantizador VTQ) |

Desglose de ficheros incluidos:

| Fichero | Precision / rol | Tamano |
|---|---|---:|
| `muse_glimmer_1_5_30b_vtq_t5.gguf` | Backbone 30B (All-VTQ_T5, 5,125 bpw) | 16,64 GiB |
| `muse_glimmer_1_5_30b_dflash2_vtq_t4.gguf` | Drafter especulativo DFlash-2 de 5 capas (VTQ_T4 + Q8_0) | 1,39 GiB |
| `muse_glimmer_1_5_30b_mmproj_vtq_t5.gguf` | Proyector multimodal de 50 capas (VTQ_T5, 28,36 dB SQNR) | 1,15 GiB |
| `muse_glimmer_1_5_30b_mmproj_vtq_t4.gguf` | Proyector multimodal de 50 capas (VTQ_T4, 22,30 dB SQNR) | 954 MiB |

## Arquitectura y entrenamiento

La model card disponible no detalla la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` mas alla de que se trata de un modelo denso con torre de vision (`vision-language-model`, pipeline `image-text-to-text`). El paquete de cuantizacion incluye dos componentes adicionales claramente descritos: un drafter especulativo DFlash-2 de 5 capas, cuantizado con VTQ_T4 y Q8_0 (1,39 GiB), y un proyector mmproj de 50 capas para la torre de vision, ofrecido en dos niveles de precision (VTQ_T5 y VTQ_T4).

La innovacion tecnica destacable esta en el metodo de cuantizacion: VTQ (quantizacion por vectores y retículos, "calibration-free") en su version 1.0, con formato GGUF v3. La model card advierte que en Volta (sm_70) conviene usar VTQ nativo en lugar de Q4_K o FITQ-128, porque VTQ se mapea directamente a los Tensor Cores `m8n8k4` FP16 de Volta, con mejoras declaradas de +27-55 % en prefill y +25-35 % en decode, y mayor SQNR. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto e inferencia vision-lenguaje (`image-text-to-text`): descripcion de imagenes, preguntas y respuestas sobre imagenes y conversaciones multimodal.
- Decodificacion especulativa mediante drafter DFlash-2 de 5 capas, para reducir la latencia de generacion.
- Cuantizacion de alta precision (5,125 bpw) orientada a preservar fidelidad cercana a FP16, segun el autor.
- Soporte de ventana de contexto de 32K tokens.
- Ejecucion nativa en GPUs Volta (sm_70), y compatibilidad declarada con forks del motor para Turing, Ampere, Ada y Blackwell.
- Tool calling y function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se menciona).
- Capacidades multilingues: no disponible (la model card no especifica idiomas).
- Modo thinking: no disponible (no se menciona).

## Casos de uso

- Inferencia de un VLM de 30B en V100 32GB: el paquete integra backbone (16,64 GiB), drafter (1,39 GiB), mmproj (1,15 GiB) y 32K KV en una unica GPU, permitiendo desplegar analisis de imagenes en infraestructura legacy con Tensor Cores FP16.
- Atencion al cliente multimodal: conversaciones de varios turnos con imagenes (capturas, fotos de producto) aprovechando los 32K tokens de contexto para mantener el historial completo.
- Procesamiento de documentos escaneados: extraccion de informacion de facturas, formularios y tickets mediante el proyector mmproj y generacion de respuestas estructuradas.
- Aplicaciones en entornos con restricciones de licencia permisivas: al ser Apache 2.0, el modelo puede redistribuirse e integrarse en productos propietarios con atribucion.
- Despliegue en entornos sin GPUs Ampere: el motor VoltaXceed-Dense y VTQ evitan el cuello de botella de kernels no optimizados para sm_70, permitiendo usar V100 existentes en clústeres de investigacion.
- Experimentacion academica con cuantizacion: el bundle permite comparar directamente VTQ_T5 frente a VTQ_T4 en el mmproj y evaluar el impacto en calidad y memoria.
- Demostraciones con baja latencia: el drafter DFlash-2 de 1,39 GiB puede acelerar la generacion en comparacion con decode autoregresivo puro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de calidad de cuantizacion: SQNR medio de 28,37 dB para el backbone VTQ_T5 y 28,36 dB para el mmproj VTQ_T5, frente a 22,30 dB del mmproj VTQ_T4, ademas de mejoras relativas de velocidad estimadas del motor (+27-55 % prefill, +25-35 % decode). No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks multimodales.

## Requisitos de hardware

- VRAM estimada: el autor indica que cabe completo en una V100 de 32 GB con backbone 16,64 GiB + drafter 1,39 GiB + mmproj 1,15 GiB + KV de 32K.
- GPU objetivo principal: Tesla V100 32GB (sm_70) como caso optimizado. Tambien se declara compatibilidad con GPUs de 24 GB o mas, y con forks para Turing, Ampere, Ada y Blackwell.
- Cabe en GPU de consumo: si, el autor menciona "24 GB+ GPUs", por lo que una RTX 4090 (24 GB) entra en el rango declarado, aunque el bundle completo con KV de 32K puede ser ajustado.
- Motores y despliegue: VoltaXceed-Dense (`vxd` v0.1.1) como motor principal en Volta; CUDAXceed como hub unificado; forks TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed. La model card no menciona vLLM, llama.cpp ni Ollama, y el formato GGUF v3 de VTQ no es compatible con llama.cpp sin soporte especifico.
- Latencia y throughput: no disponible de forma absoluta; solo se reportan mejoras relativas frente a Q4_K y FITQ-128.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw (esta ficha) | 30B (denso) | 32K | SQNR 28,37 dB; sin benchmarks publicados | Apache 2.0 | Hugging Face, motor vxd |
| Muse-Glimmer-1.5-30B (modelo base) | 30B (denso) | No disponible | No disponible | No disponible (no consta en la info) | No disponible |
| Cuantizaciones Q4_K de VLM 30B | 30B (denso) | Depende del base | En Volta, segun el autor, menor SQNR y entre 27 % y 55 % mas lento en prefill | Depende del base | Amplia |
| FITQ-128 | Variable | Depende del base | En Volta, segun el autor, menor SQNR y mas lento que VTQ | Depende del base | No disponible |

La comparativa se limita a las referencias de la model card; no se dispone de datos de modelos equivalentes de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una derivacion de un modelo base no se documenta la procedencia de los datos ni evaluaciones de sesgo.
- Riesgo de alucinacion: no se reportan evaluaciones; al tratarse de una cuantizacion a 5,125 bpw, el autor la califica como "casi sin perdidas", pero no hay verificacion independiente de la fidelidad en tareas multimodales.
- Idiomas: no disponibilidad documentada; la model card esta redactada en ingles y coreano, pero no confirma el soporte real de idiomas del modelo.
- Licencia: Apache 2.0 para el paquete; hay que verificar tambien la licencia del modelo base y de los componentes de vision antes de uso comercial.
- Compatibilidad de motores: el bundle VTQ esta pensado para CUDAXceed/VoltaXceed; no se confirma compatibilidad con llama.cpp, Ollama, vLLM o TGI y el formato GGUF v3 de VTQ puede requerir el motor especifico.
- Rendimiento en hardware no Volta: las mejoras de velocidad declaradas son especificas de sm_70 y no estan verificadas en Turing, Ampere, Ada o Blackwell.
- Metadatos inconsistentes: el Hub reporta 2.772.159.744 parametros para los pesos subidos, mientras que el nombre del modelo y la model card indican un backbone de 30B; conviene verificar el contenido real de los ficheros antes de desplegar en produccion.
- Dependencia de un ecosistema propio: el motor vxd y los forks CUDAXceed son proyectos del mismo autor y su mantenimiento a largo plazo no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw
- README en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-5.1bpw/blob/main/README.ko.md
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense (motor principal): https://github.com/wjsghk7664/VoltaXceed-Dense
- VoltachXceed (fork MoE + Dense): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador interactivo y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
