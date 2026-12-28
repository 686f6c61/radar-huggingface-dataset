# karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw

## Resumen
VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw es una version cuantizada para GPU NVIDIA en formato GGUF v3 mediante VTQ 1.0 (Volta Tensor-Core Lattice Quantization), publicada por el autor karwin7664. Deriva del modelo de 95B con 7B parametros activos (denominado A7B) de la familia NemoChonk-Nano, distribuido originalmente por mistralai como preview con arquitectura `mistral5` (linea Mistral 5), y del modelo sin censura de OpenUncensored. Resuelve el problema de ejecutar un Mixture-of-Experts de 95B parametros con contexto de hasta 1M de tokens en GPU con arquitecturas Volta (Tesla V100, Titan V) y Turing (sm_75), donde las cuantizaciones de 4 bits convencionales con kernels vectoriales suelen perder acceso nativo a Tensor Cores.

El modelo combina decenas de capas MoE con enrutado de 512 expertos (10 activos por token), mecanica de expertos pequeños y un mecanismo de decodificacion especulativa MTP de 3 tokens. Esta ficha describe el artefacto cuantizado de 4.2 bits por peso (up/down), no el modelo base.

Es relevante ahora porque publica sidecars completos (vision Pixtral en BF16 y MTP en VTQ) y un stack de inferencia especifico (CUDAXceed/VoltaXceed) orientado a recuperar de forma económica clusters de V100 existentes, en lugar de migrar a arquitecturas H100/B200. El repo ocupa 57.1 GB y acumula 1744 descargas, lo que indica un uso de nicho pero activo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (`mistral5`), 40 capas de tronco: 28 MoE, 4 FFN densas, 8 capas solo mixer |
| Parametros totales | 95B (designacion del nombre del modelo); metadatos del Hub: 1.669.615.616 parametros cargados (no representa el total del modelo) |
| Parametros activos | 7B (A7B); 10 expertos activos de 512 enrutados por token |
| Longitud de contexto | Hasta 1M de tokens |
| Tipos de cuantizacion | VTQ 1.0 (`VTQ_T4`, 4.2 bpw MoE, 4.37 bpw efectivo en nucleo); Q8_0 para 323 matrices densas; BF16 y F32 para tensores sensibles (normas, routers, projections SSM indexer) |
| Idiomas soportados | Ingles, coreano, chino simplificado y japones |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | GGUF v3 con sidecars separados (MTP y vision Pixtral) |

La arquitectura declarada por la model card incluye `exp_ff = 4096` y `D_lat = 768`, ademas de 512 expertos enrutados por capa MoE y 10 activos por token. El cuantizador empleado es VTQ 1.0 sin calibracion (calibration-free), con bloques canonicos de 128 elementos y disposicion uniforme 3D `(768, 4096, 512)` y `(4096, 768, 512)` sin metadatos `ffn_exp_ff` ragged (opcion `--no-ragged-dead-prune`).

## Arquitectura y entrenamiento
El modelo base (OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored) sigue la arquitectura `mistral5` de Mistral, con un tronco de 40 capas dividido en 28 capas MoE, 4 capas FFN densas y 8 capas solo mixer (atencion/SSM). En cada capa MoE se enrutan 512 expertos, activando 10 por token. El cuantizador VTQ 1.0 convierte los expertos desde el formato original OCP MXFP4 del modelo base a bloques VTQ_T4, midiendo un SQNR de 22.31 dB en subida y 22.31 dB en bajada. Las 323 matrices densas (atencion, FFN densa, gdn/gdp, shared expert, embeddings, output) se cuantizan a Q8_0 con SEQNR medio de 45.27 dB y minimo de 41.07 dB, ocupando 4.616 GB mas 0.856 GB de embeddings. Los tensores sensibles como `ssm_alpha`, `ssm_beta`, proyecciones del indexer DSA, routers (`ffn_gate_inp`, `exp_probs_b.bias`), `ssm_conv1d`, `ssm_a`, `ssm_dt.bias` y `wide_res_*` se conservan en precision exacta (BF16 o F32) para evitar degradacion en el routing y en la atencion hibrida.

El paquete incluye dos sidecars que activan capacidades adicionales: un modulo MTP (Multi-Token Prediction) nativo para decodificacion especulativa de 3 tokens (`VX-NemoChonk-Nano-95B-Uncensored-MTP-VTQ-4.2bpw.gguf`, 1.63 GiB) y un encoder de vision Pixtral en BF16 sin perdidas (`NemoChonk-Nano-95B-Uncensored-Vision-BF16.gguf`, 3.11 GiB, 276 tensores). No se dispone de informacion sobre el volumen total de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; hereda la arquitectura y entrenamiento de los modelos raiz `mistralai/NemoChonk-Nano-95B-A7B-Preview` y `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`.

## Capacidades
- Generacion de texto en ingles, coreano, chino y japones (multilingue limitado a estos cuatro idiomas).
- Razonamiento de multiples pasos y conversacion multiturno gracias a la ventana extendida hasta 1M de tokens.
- Capacidades de codigo y matematicas propias de la arquitectura Mistral 5 (no se detallan benchmarks en la informacion disponible).
- Soporte de entrada de imagen y texto (pipeline `image-text-to-text`) mediante el encoder de vision Pixtral incluido como sidecar BF16.
- Decodificacion especulativa nativa de 3 tokens mediante el modulo MTP, disenada para acelerar la generacion en GPUs Volta/Turing.
- Capacidad de agente y funcion de llamada a herramientas (tool calling) heredada del formato conversacional del modelo base (segun los tags de pipeline).
- Modelo "uncensored" / "abliterated": se ha retirado parcialmente el filtrado de contenido del modelo original, segun los tags y el nombre.
- Enrutado MoE con 10 expertos activos de 512, orientado a mantener 7B parametros activos pese al total de 95B.

## Casos de uso
- Atencion al cliente automatizada multilingue: el modelo puede gestionar conversaciones largas con contexto de hasta 1M de tokens, util para historiales de soporte extensos o bases de conocimiento conversacionales en ingles, coreano, chino y japones.
- Analisis de documentos e imagenes combinados: gracias al encoder de vision Pixtral (276 tensores BF16), se pueden pasar capturas, escaneos o graficos junto con texto para extraer informacion estructurada.
- Investigacion en seguridad de modelos (red-teaming): al tratarse de un modelo abliterated/uncensored, es adecuado para auditar comportamientos sin el filtrado estandar y estudiar riesgos de generacion de contenido nocivo.
- Despliegue economico en clusters legados: en conjuntos de V100 o Turing (sm_70/sm_75), la cuantizacion VTQ_T4 y la disponibilidad de VoltaXceed/CUDAXceed permiten ejecutar el modelo en GPU ya existentes a 4.2 bpw, reduciendo coste frente a migrar a H100.
- Generacion de codigo en pipelines internos: con tool calling y formato conversacional, se integra en entornos de CI/CD para revision de codigo o generacion de parches en lenguajes de programacion habituales (no se detallan resultados por lenguaje).
- Razonamiento de multiples pasos con contexto muy largo: analisis legal o tecnico de repositorios completos o corpus extensos, aprovechando la ventana de hasta 1M de tokens y decodificacion especulativa para reducir latencia.
- Traduccion tecnica entre ingles, coreano, chino y japones, limitado a este conjunto de idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento facilitados por el autor son las metricas de la cuantizacion: SQNR 22.31 dB para las capas MoE VTQ_T4 respecto al MXFP4 original y SQNR medio 45.27 dB (minimo 41.07 dB) para las matrices densas Q8_0, con lo que el cuantizador certifica fidelidad respecto al modelo base, pero no rendimiento de tarea.

## Requisitos de hardware
- VRAM estimada: alrededor de 57.1 GB para el repo completo (incluyendo sidecars); el archivo principal de pesos ronda los 52 GB a 4.2 bpw. Con Q8_0 adicional en matrices densas (4.616 GB) y embeddings (0.856 GB), se espera un pico de memoria de 45-60 GB segun la longitud de contexto y si se cargan MTP (1.63 GiB) y vision (3.11 GiB) simultaneamente.
- GPU objetivo: Volta (Tesla V100, Titan V, sm_70) y Turing (Quadro RTX 6000/8000, RTX 2080 Ti, T4, sm_75). Tambien se indica compatibilidad nativa con Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark).
- No cabe en consumer GPU de 24 GB (RTX 3090/4090) a los 4.2 bpw declarados; requiere al menos dos GPU de 48 GB o proveedores de mayor capacidad.
- Opciones de despliegue: los motores propios del ecosistema Xceed (CUDAXceed como hub unificado, VoltaXceed para sm_70, TuringXceed, AmpereXceed, AdaXceed, BlackwellXceed). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles. El MTP de 3 tokens esta pensado para aumentar el throughput mediante decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw | 95B (7B activos) | hasta 1M | mistral-5-ecosystem-open-weight-license | HF (karwin7664) | no disponible |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B (7B activos) | hasta 1M | no disponible | HF | no disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B (7B activos) | hasta 1M | no disponible | HF | no disponible |
| Otras opciones MoE abiertas de tamano cercano (p. ej. Mixtral 8x22B) | 141B (39B activos) | 64K | licencia propia no disponible | HF | no disponible |

El modelo comparte arquitectura y licencia con sus bases, por lo que la comparativa relevante es principalmente entre el formato original MXFP4 y la cuantizacion VTQ_T4, la cual reduce peso e introduce soporte nativo Tensor-Core en sm_70 a cambio de una ligera perdida de fidelidad (SEQNR ~22 dB en MoE). No se han hallado benchmarks del resto de modelos similares en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo "uncensored"/"abliterated": el filtrado de contenido esta reducido, con riesgo elevado de generar contenido sensible o inadecuado; no es apto para despliegues orientados al publico sin moderacion adicional.
- Riesgo de alucinacion: como cualquier LLM de este tamano, y acentuado por la cuantizacion a 4.2 bpw, puede inventar informacion, especialmente en idiomas distintos del ingles.
- Idiomas soportados limitados: solo ingles, coreano, chino y japones; en castellano o lenguas no listadas el rendimiento no esta validado.
- Licencia `mistral-5-ecosystem-open-weight-license`: hay que revisar las clausulas de uso comercial antes de produccion; no se dispone del texto completo en la informacion proporcionada.
- Compatibilidad de despliegue restringida: la model card recomienda los motores Xceed; el soporte en llama.cpp, vLLM u otros runners no esta confirmado y podria romper el floor de precisión VTQ_T4 (kernels de cuantizacion especializados).
- Cuantizacion no calibrada: el autor declara SQNR 22.31 dB frente al MXFP4, lo que implica una perdida mensurable frente al modelo original; para tareas sensibles a precision conviene validar muestras.
- Requiere hardware de alta VRAM (>=48-60 GB) y, en el caso de Volta, del stack VoltaXceed; no ejecutable en GPU consumer estandar.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-Uncensored-VTQ-4.2bpw
- Modelo base sin censura: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base preview de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (sm_70): https://github.com/wjsghk7664/VoltaXceed
- TuringXceed (sm_75): https://github.com/wjsghk7664/TuringXceed
- AmpereXceed (sm_80/86): https://github.com/wjsghk7664/AmpereXceed
- AdaXceed (sm_89): https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed (sm_100a/120a/121a): https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X/Twitter: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
