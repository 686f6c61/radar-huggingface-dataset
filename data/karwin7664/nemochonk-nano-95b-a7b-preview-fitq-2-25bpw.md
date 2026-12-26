# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 el 18 de diciembre de 2026. Utiliza el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantizacion con trellis que comprime los pesos hasta una tasa efectiva de 2,25 bits por peso (bpw), reduciendo el repositorio a 29,93 GB para un presupuesto objetivo de 32 GiB de VRAM con KV cache en q8 y contexto de 128k.

El modelo hereda la arquitectura MoE del original (95B totales, 7B activos por token, segun la nomenclatura A7B) y resuelve el problema de desplegar modelos de gran escala en hardware de consumo o GPUs de gama media: el formato .fitq es hardware-neutro y se ejecuta sin reconvertir en CUDA sm_70 a sm_121 (Volta, Ampere, Ada, Hopper, Blackwell) y en Apple Metal, mediante los motores CUDAXceed y sus forks por arquitectura. Es relevante ahora porque permite ejecutar un modelo de 95B parametros con 128k de contexto en 32 GiB de VRAM, algo inviable con cuantizaciones convencionales de 4 o 8 bits.

Al ser una derivacion cuantizada de un modelo "Preview", la informacion tecnica disponible es escasa: no hay datos publicados sobre dataset de entrenamiento, benchmarks ni idiomas soportados. Todo lo que sigue distingue explicitamente lo verificado por el autor de lo no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), segun la nomenclatura A7B del modelo base; tipo exacto de bloque (transformer / hybrid) no disponible |
| Parametros totales | 95B (segun denominacion; no confirmado en la model card) |
| Parametros activos | 7B (segun denominacion A7B; no confirmado en la model card) |
| Longitud de contexto | 128k (target de conversion) |
| Tipos de cuantizacion | FITQ 1.0 trellis, 2,25 bpw efectivos; KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (heredada del modelo base) |
| Formato de pesos | .fitq (FITQ 1.0), libreria fitq |

## Arquitectura y entrenamiento

El modelo es una cuantizacion extrerna del checkpoint mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE de 95B parametros totales y 7B activos por token. Este derivado no ha sido reentrenado: el proceso de conversion consiste en aplicar la cuantizacion trellis FITQ 1.0 sobre los pesos originales, manteniendo una tasa efectiva de 2,25 bits por peso y verificando la integridad con `fitq verify PASS` (SHA-256 documentado en SHA256SUMS.txt). La conversion se ejecuto en un servidor con hasta 6 Tesla V100-SXM2 (sm_70) usando el fork publico fitq-Volta, derivado de Morrowmake/fitq (Apache-2.0).

La innovacion tecnica destacable es el propio formato FITQ: un esquema de cuantizacion con trellis que, segun el autor, es determinista y hardware-neutro, de modo que el mismo archivo .fitq se ejecuta en CUDA sm_80, sm_86, sm_89, sm_90, sm_100, sm_120 y Metal sin reconversion especifica por arquitectura. La asignacion de cuantizacion depende solo del presupuesto de VRAM (32 GiB), el contexto (128k) y el tipo de KV (q8). No hay informacion disponible sobre el dataset de entrenamiento del modelo base, el numero de tokens, la composicion de datos ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto con ventana de contexto de hasta 128k tokens.
- Razonamiento y generacion de codigo en funcion de las capacidades heredadas del modelo base (no documentadas en esta model card).
- Soporte de function calling / tool calling: no disponible explicitamente; depende del modelo base y del motor de inferencia.
- Ejecucion multi-paso en agentes: no disponible explicitamente.
- Capacidades multilingues: no disponibles (la model card no lista idiomas).
- Inferencia en hardware amplio: CUDA sm_70+ (Volta, Ampere, Ada, Hopper, Blackwell) y Apple Metal mediante CUDAXceed y sus forks (AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed).
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Despliegue de un MoE de 95B en una GPU de 32 GiB: cargar el .fitq directamente en una RTX 5090, RTX PRO 6000 o A100 de 40 GB usando 32 GiB de VRAM con KV cache q8 y contexto de 128k, sin reconversion previa por arquitectura.
- Procesamiento de documentos largos: analisis de codigo, contratos o informes de hasta 128k tokens en una sola pasada, aprovechando el contexto extendido y la eficiencia del MoE con 7B activos.
- Servicio de generacion de texto en memoria limitada: servir el modelo en un nodo con 32 GiB de VRAM evitando los 190 GB que ocuparia en bf16, usando CUDAXceed o un fork especifico de arquitectura (p. ej. AmpereXceed para A100).
- Migracion entre generaciones de GPU sin recompilar: el mismo .fitq funciona en un nodo Volta de laboratorio y en un nodo Blackwell de produccion, lo que permite desarrollar en V100 y desplegar en RTX 50 sin repetir la cuantizacion.
- Dos servidores en paralelo en una sola GPU Ampere o Ada: con 32 GiB por instancia, una A100 80GB o L40S 48GB puede albergar una o dos replicas, segun el presupuesto de VRAM y el contexto efectivo.
- Evaluacion y benchmarking de formatos de cuantizacion: el checkpoint sirve como caso de estudio para medir la degradacion de calidad a 2,25 bpw frente a cuantizaciones de 4 bits, siempre que se disponga de una referencia del modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 32 GiB con KV cache en q8 y contexto de 128k, segun el autor. Para contextos menores la VRAM necesaria baja proporcionalmente.
- GPU recomendadas: cualquier GPU con 32 GiB o mas de VRAM y CUDA sm_70 o superior; el autor lista como soportadas V100, A100, CMP 170HX, RTX 30, RTX 40, L40S, RTX 6000 Ada, H100, B200, RTX 50, RTX PRO 6000 y DGX Spark, ademas de Apple Metal.
- Cabe en GPU de consumo: si, en modelos con 32 GiB o mas (RTX 5090, RTX PRO 6000 con 48/96 GB). No cabe en GPUs de consumo de 16 GB ni de 24 GB a contexto completo.
- Opciones de despliegue: motores CUDAXceed (repositorio principal y forks AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed) y la herramienta fitq-Volta para conversion/verificacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. El autor solo indica que el formato busca ejecutar a velocidad nativa de Tensor Core con CUDAXceed v1.0.0.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Tamano en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw | 95B / 7B | 128k | FITQ 1.0 (.fitq) | 29,93 GB | mistral-5-ecosystem-open-weight-license | Hugging Face (karwin7664) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | safetensors (presumible) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Otras cuantizaciones FITQ del mismo base | 95B / 7B | 128k | FITQ 1.0 | depende de bpw | misma | Repositorio del propio autor |

No hay modelos comparables de otros autores en la informacion proporcionada; la tabla solo refleja el base y los derivados del mismo fabricante. No se dispone de datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- El modelo base lleva el sufijo "Preview": puede tratarse de una version preliminar no destinada a produccion; no hay documentacion que lo contradiga ni lo confirme.
- La cuantizacion a 2,25 bpw es muy agresiva: cabe esperar degradacion de calidad frente al modelo sin cuantizar, aunque no hay benchmark publicado que la cuantifique.
- No hay informacion sobre sesgos, alucinacion ni idiomas soportados; deben evaluarse empiricamente antes de usarlo en produccion.
- La licencia mistral-5-ecosystem-open-weight-license es "other": las condiciones de uso comercial, distribucion y atribucion no estan detalladas en la informacion disponible y deben leerse en LICENSE.md antes de cualquier uso comercial.
- El formato .fitq requiere motores especificos (CUDAXceed y forks); no es compatible por defecto con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en stacks estandar.
- El checkpoint solo cubre arquitecturas CUDA sm_70+ y Apple Metal; no se mencionan ROCm, TPU ni otras plataformas.
- La verificacion de integridad es local al autor; conviene comprobar SHA256SUMS.txt tras la descarga.
- La model card mezcla contenido en coreano, chino, japones e ingles y enlaza a un ecosistema de repositorios de terceros; revisar su procedencia antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.25bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y set-up de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio fitq original: https://github.com/Morrowmake/fitq
- X (Twitter) del autor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
