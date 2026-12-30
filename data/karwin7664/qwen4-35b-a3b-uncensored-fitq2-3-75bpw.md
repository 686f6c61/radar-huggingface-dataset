# karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-3.75bpw

## Resumen

Qwen4-35B-A3B-Uncensored-FITQ2-3.75bpw es un checkpoint cuantizado del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un fine-tune sin censura de la arquitectura Qwen4 de tipo mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La cuantizacion la firma el usuario karwin7664 con la herramienta FITQ 2.0 (v2.0.1), que aplica una codificacion trellis de 15 codigos a una tasa efectiva de 3,75 bits por peso.

El objetivo del checkpoint es reducir la huella de memoria para que un modelo MoE de este tamano pueda ejecutarse en GPU de 24 GB de VRAM combinadas con 48-64 GB de RAM del sistema, manteniendo una fidelidad alta frente al modelo original en BF16. Segun la model card, la evaluacion en 94.347 tokens mide una KL media de 0,02861, una concordancia top-1 del 95,03 % y una delta relativa de perplejidad de +0,02 %.

Su relevancia actual radica en que combina tres tendencias: modelos MoE dispersos de gran tamano util, cuantizacion de muy baja tasa de bits (sub-4 bpw) con verificacion frente al modelo base y una capa de vision y un modulo MTP (multi-token prediction) que se conservan tambien en formato cuantizado (fq6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa de vision y MTP; cuantizacion trellis FITQ 2.0 |
| Parametros totales | ~35B nominales (25.750.568.328 parametros por metadatos del Hub) |
| Parametros activos | ~3B (A3B, segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 trellis a 3,75 bpw efectivos; pesos fq6 para vision y MTP; tabla Engram en BF16 sin perdida (--table exact) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (18 shards, contenedor FITQ 2.0 v2.0.1) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, de arquitectura MoE qwen4_moe con ~35B parametros totales y ~3B activos, al que se anade una torre de vision (pipeline image-text-to-text) y un modulo MTP de prediccion multi-token. La transformacion a FITQ 2.0 emplea cuantizacion trellis de 15 codigos con redondeo simetrico H_out, una pasada de comprobacion de "row-scale healing" con presupuesto +0 B y una tabla Engram en BF16 que se mantiene exacta en RAM del host (38,15 GiB).

El procedimiento de cuantizacion se verifico contra el modelo BF16 original mediante la herramienta `fitq eval`. La puerta de no-regresion confirmo el checkpoint base como optimo (KL de validacion 0,03878, alpha=0,0). En 94.347 tokens de evaluacion reservados se obtuvo una KL media de 0,02861, KL macro por dominio de 0,02750, concordancia top-1 del 95,03 % y top-5 del 99,87 %, con una delta relativa de perplejidad de +0,02 %. No se dispone de informacion sobre los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4 MoE.
- Capacidades de vision e imagen-texto a texto (pipeline image-text-to-text), con pesos de vision en fq6.
- Fine-tune sin censura ("uncensored") que reduce los rechazos del modelo original.
- Prediccion multi-token (MTP) para decodificacion especulativa si el motor de inferencia lo soporta.
- Soporte de tabla Engram externa en RAM del host para preservar el comportamiento del modelo base.
- No se ha confirmado soporte de tool calling, function calling ni uso agente en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en GPU de 24 GB: el checkpoint permite cargar los pesos en una RTX 4090 o L40S junto con 48-64 GB de RAM para la tabla Engram, algo inviable con el modelo BF16 (~70 GB en GPU).
- Experimentacion en investigacion sobre seguridad y alineamiento: al ser un fine-tune sin censura, permite estudiar comportamiento del modelo sin rechazos sistematicos en un entorno controlado.
- Analisis multimodal ligero: la torre de vision conservada en fq6 habilita tareas de imagen-texto a texto (descripcion, VQA) sin separar la carga del modelo de lenguaje.
- Despliegue privado en una unica maquina: la combinacion de 16,78 GiB en GPU mas 38,15 GiB en RAM del host permite servir un MoE de 35B sin cluster ni GPUs de 80 GB.
- Evaluacion comparativa de cuantizaciones: el checkpoint incluye metricas KL y concordancia frente al BF16, util como referencia para replicar el protocolo `fitq eval` con otros modelos.
- Servicio en entornos con CPU/RAM abundante y GPU humilde: la arquitectura MoE (3B activos) reduce el coste por token frente a un modelo denso de 35B, aunque el motor CUDAXceed esta todavia en fase v1.1 para soporte nativo FITQ 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Metrica (evaluacion FITQ) | Valor |
|---|---|
| KL media (94.347 tokens) | 0,02861 |
| KL macro por dominio | 0,02750 |
| Concordancia top-1 | 95,03 % |
| Concordancia top-5 | 99,87 % |
| Delta de perplejidad relativa | +0,02 % |
| KL de validacion (checkpoint base) | 0,03878 (alpha=0,0) |

## Requisitos de hardware

- VRAM estimada: 16,78 GiB totales en GPU (15,86 GiB pesos de texto + 0,32 GiB vision fq6 + 0,61 GiB MTP fq6), mas 38,15 GiB en RAM del host para la tabla Engram exacta; 54,96 GiB en disco.
- GPU recomendadas: cualquier GPU NVIDIA de 24 GB o mas (RTX 4090, L40S, RTX 6000 Ada) cumple el requisito de VRAM; H100/A100 son opciones de mayor rendimiento, aunque el cuello de botella de memoria lo marca la tabla Engram en host.
- Cabe en GPU de consumo: si, en una RTX 4090 (24 GB), siempre que el sistema tenga 48-64 GB de RAM del host.
- Opciones de despliegue: el checkpoint esta pensado para CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-FITQ2-3.75bpw | ~35B (3B activos) | no disponible | FITQ 2.0 trellis (safetensors) | Apache-2.0 | Cuantizado, 16,78 GiB en GPU, requiere tabla Engram en RAM |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (BF16) | ~35B (3B activos) | no disponible | safetensors BF16 | Apache-2.0 | Modelo base sin cuantizar, mayor huella de memoria y sin tabla host |
| Otros MoE sub-4 bpw comparables | no disponible | no disponible | no disponible | no disponible | No constan referencias en la informacion disponible |

## Limitaciones y advertencias

- Sesgos: no se detallan sesgos conocidos; el fine-tune "uncensored" puede incrementar la generacion de contenido sensible o no alineado.
- Alucinacion: un modelo sin censura con fines generales mantiene el riesgo estandar de alucinacion; la cuantizacion introuce una KL pequena pero no nula frente al BF16.
- Idioma y contexto: la informacion no especifica longitud de contexto ni idiomas soportados.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo "uncensored" no incluye politicas de uso que eximan al desplegador de responsabilidad sobre el contenido generado.
- Integracion: el formato FITQ 2.0 no es compatible con motores estandar (vLLM, llama.cpp, Ollama, TGI); requiere CUDAXceed (soporte nativo FITQ 2.0 anunciado para v1.1).
- Memoria: el despliegue depende de la disponibilidad de 48-64 GB de RAM del host para la tabla Engram en BF16; sin ella el comportamiento del modelo no esta garantizado.
- Metadatos: el modelo declara ~35B parametros pero el Hub registra 25.750.568.328; los nombres y cifras deben validarse contra el checkpoint antes de su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-Uncensored-FITQ2-3.75bpw
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- CUDAXceed Simulator: https://wjsghk7664.github.io/CUDAXceed/
- CUDAXceed Discussions: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- FITQ (herramienta de cuantizacion): https://github.com/Morrowmake/fitq
