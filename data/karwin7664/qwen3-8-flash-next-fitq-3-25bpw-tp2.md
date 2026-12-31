# karwin7664/Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2

## Resumen
Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2 es un checkpoint cuantizado del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario karwin7664 (EPYC2 FITQ Model Factory) bajo el formato propietario FITQ 1.0 (Fewest-Instruction Trellis Quantization). No se trata de un modelo entrenado desde cero, sino de una conversion cuantizada y verificada del checkpoint original de Qwen, orientada a reducir la huella de memoria hasta un presupuesto de 24 GiB (2x12 GiB) con una tasa efectiva de 3,25 bits por peso (bpw).

Su relevancia reside en que permite ejecutar un modelo de la familia Qwen3.8-Flash-Next, con pipeline image-text-to-text y una ventana de contexto objetivo de 256k, sobre dos GPUs consumer de gama entusiasta (RTX 3080 Ti, sm_86) mediante ejecucion tensorial paralela (tp2). El repo pesa 106,8 GB y requiere los motores de inferencia de la familia Xceed/CUDAXceed, especificos del ecosistema del autor, no siendo compatible con vLLM, llama.cpp ni Ollama. La licencia heredada es qwen-community-1.0.

No se dispone de informacion proporcionada sobre arquitectura interna, numero de parametros del modelo base, composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.8-Flash-Next; pipeline image-text-to-text) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE en la informacion disponible) |
| Longitud de contexto | 256k (objetivo declarado en el conversion summary) |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization, 3,25 bpw; KV cache q8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (heredada del modelo base) |
| Formato de pesos | .fitq (formato FITQ 1.0, hardware-portable en CUDA sm_70+, sm_80+ y Metal) |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base Qwen3.8-Flash-Next (tipo de transformer, atencion, capas, etc.). El checkpoint derivado emplea el esquema FITQ 1.0 (Fewest-Instruction Trellis Quantization), una cuantizacion tipo trellis que, segun la model card, produce checkpoints deterministas y portables entre arquitecturas CUDA (Volta sm_70, Ampere sm_80/86, Ada sm_89, Hopper sm_90a, Blackwell sm_100a/103a/120a/121a) y Metal de Apple.

El proceso de conversion se realizo en la FITQ Model Factory y la integridad se verifico con `fitq verify PASS`, con un hash SHA-256 parcial (3fcd387f3cea6906620da789...) documentado en SHA256SUMS.txt. Se especifica una configuracion de calidad `--quality fast` y un presupuesto objetivo de 24 GiB totales (2x12 GiB) con KV cache en q8, orientado a ejecucion tensor-parallel sobre dos RTX 3080 Ti. No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones de atencion del modelo base.

## Capacidades
- Generacion de texto conversacional (pipeline declarado: image-text-to-text).
- Procesamiento de entrada multimodal imagen-texto, dado el pipeline image-text-to-text del modelo base.
- Conversacion multi-turno (tag `conversational`).
- Contexto extendido de 256k tokens (objetivo del conversion summary).
- Ejecucion tensor-parallel (tp2) sobre dos GPUs, orientada a sm_86 (RTX 3080 Ti).
- Compatibilidad con los motores de la familia Xceed/CUDAXceed y sus forks por arquitectura.
- Tool calling, agentes, razonamiento, codigo o matematicas: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente multimodal: el modelo puede gestionar conversaciones con imagenes (pipeline image-text-to-text) y contexto de hasta 256k tokens, adecuado para hilos largos con historial e imagenes adjuntas.
- Analisis de documentos con imagenes en equipos de trabajo humilde: con un presupuesto de 2x12 GiB y cuantizacion 3,25 bpw, es ejecutable en estaciones con dos RTX 3080 Ti para procesar paginas escaneadas y texto largo.
- Prototipado e investigacion en entornos sin GPUs de datacenter: el formato .fitq es portable entre sm_70+, sm_80+ y Metal, permitiendo validar el modelo en Volta, Ampere, Ada, Hopper y Blackwell sin reconvertir.
- Evaluacion de la familia Qwen3.8-Flash-Next en local: permite inspeccionar el comportamiento del modelo base a bajo coste de memoria antes de adoptar el checkpoint oficial sin cuantizar.
- Despliegue en clúster compacto de dos GPUs de escritorio: mediante ejecucion tp2 con tensor-parallel sobre dos RTX 3080 Ti, util en laboratorios que quieren experimentar con modelos de contexto extendido sin infraestructura dedicada.
- Flujos de descripcion y etiquetado de imagenes a escala moderada: el pipeline image-text-to-text permite generar descripciones y clasificaciones anotadas para catalogos de imagenes con un modelo de contexto 256k, aunque su ejecucion depende de los motores Xceed.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificacion de integridad (`fitq verify PASS`) y el hash SHA-256 parcial, sin metricas de calidad, MMLU, HumanEval, GSM8K ni latencias.

## Requisitos de hardware
- VRAM objetivo: 24 GiB totales en 2x12 GiB, con KV cache en q8; tamano de repo 106,8 GB (en disco, al tratarse de un checkpoint de 3,25 bpw sobre el tamaño completo del modelo base; el modelo debe distribuirse en dos dispositivos con tp2).
- GPU de referencia: 2x NVIDIA GeForce RTX 3080 Ti 12GB (sm_86, Ampere).
- Compatibilidad arquitectonica declarada: CUDA sm_70+ (Volta), sm_80+ (Ampere), sm_89 (Ada), sm_90a (Hopper), sm_100a/103a/120a/121a (Blackwell) y Apple Metal.
- Motores de despliegue: familia CUDAXceed y forks (AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed); herramienta de conversion/verificacion fitq-Volta.
- No compatible (segun la informacion disponible) con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (original) | no disponible | no disponible en la informacion | safetensors/pesos nativos de Qwen | qwen-community-1.0 | HF: Qwen/Qwen3.8-Flash-Next |
| Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2 (este) | no disponible | 256k (objetivo) | .fitq (3,25 bpw) | qwen-community-1.0 | HF: karwin7664/Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2 |
| Alternativas GGUF/AWQ/EXL2 de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otras cuantizaciones de Qwen3.8-Flash-Next para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias
- No hay datos de benchmarks ni evaluaciones de calidad: la cuantizacion trellis a 3,25 bpw con `--quality fast` puede degradar tareas de razonamiento, vision o generacion prolongada, pero no se cuantifica.
- La informacion proporcionada no incluye arquitectura, parametros ni detalles de entrenamiento del modelo base, lo que impide verificar afirmaciones de capacidades.
- Formato propietario FITQ 1.0: requiere los motores Xceed/CUDAXceed; no es compatible con los runners habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita portabilidad real en produccion.
- Dependencia de un ecosistema de terceros (CUDAXceed y forks) con bajo numero de descargas (64) y sin likes: riesgo de mantenimiento y de precision insuficiente (el autor declara ejecucion "compatible/portable" en algunas arquitecturas, no nativa).
- Licencia qwen-community-1.0: es una licencia comunitaria con terminos especificos; conviene revisar el archivo LICENSE antes de uso comercial.
- Riesgo de alucinacion: inherente a modelos generativos; no hay evaluacion publicada para este checkpoint.
- El hash SHA-256 esta truncado en la model card (solo se muestra el prefijo); la verificacion completa debe consultarse en SHA256SUMS.txt.
- El checkpoint es una conversion de terceros (karwin7664 / EPYC2 FITQ Model Factory) no realizada por Qwen; no esta respaldado oficialmente por el autor del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/Qwen3.8-Flash-Next-FITQ-3.25bpw-tp2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Repositorio de la plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Simulador y configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FQwen3.8-Flash-Next-FITQ-3.25bpw-tp2
- RunPod: https://runpod.io?ref=f5b5tjov
