# karwin7664/gemma-4-26B-A4B-FITQ-3.25bpw

## Resumen

`gemma-4-26B-A4B-FITQ-3.25bpw` es una cuantizacion de terceros del modelo multimodal `google/gemma-4-26B-A4B`, publicada por el usuario `karwin7664` el 11 de diciembre de 2026. Se distribuye en el formato propietario FITQ 1.0 (*Fewest-Instruction Trellis Quantization*), un esquema de cuantizacion con rejilla en trellis que empaqueta los pesos a una tasa efectiva de 3,25 bits por peso, reduciendo el checkpoint a 12,1 GB.

El objetivo declarado es hacer ejecutable un modelo MoE de 26.000 millones de parametros totales (A4B, es decir, 4.000 millones activos por token) en un presupuesto de 8 GiB de VRAM, tomando como referencia una NVIDIA GeForce RTX 3070 (`sm_86`). Es relevante porque propone una via para llevar modelos multimodales de gran tamano a GPUs de consumo, aunque con una dependencia fuerte de un ecosistema de motores de inferencia propio del autor (CUDAXceed y sus forks por arquitectura) y no de los runtimes habituales (llama.cpp, vLLM, Ollama, TGI).

La ficha documenta exclusivamente lo que aparece en la informacion proporcionada. No hay datos de evaluaciones, composicion del dataset ni detalles del entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A4B del modelo base; detalles internos no disponibles |
| Parametros totales | 26.000 millones (26B), segun la identificacion del modelo base `google/gemma-4-26B-A4B` |
| Parametros activos | 4.000 millones (4B), segun la nomenclatura A4B |
| Longitud de contexto | 64k (contexto objetivo configurado en la conversion) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization) a 3,25 bpw; KV cache en `q8`; el autor menciona tambien FITQ-128 como variante de la herramienta; no disponible el detalle del esquema de bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base `google/gemma-4-26B-A4B`) |
| Formato de pesos | `.fitq`, con verificacion de integridad SHA-256; compatible de forma nativa con CUDA `sm_70` en adelante y Apple Metal |

## Arquitectura y entrenamiento

El checkpoint es una derivacion cuantizada del modelo base `google/gemma-4-26B-A4B`, una arquitectura MoE con 26B de parametros totales y 4B activos por token. La conversion la realiza automaticamente la herramienta "EPYC2 FITQ Model Factory" del autor, junto con `fitq-Volta`, que actua como cuantizador y verificador FITQ 1.0. No se especifican en la informacion disponible ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF, DPO o similar.

La innovacion tecnica destacada es el propio esquema FITQ 1.0: cuantizacion en trellis con un numero minimo de instrucciones de decodificacion, pensada para ejecutarse a velocidad nativa de Tensor Cores. El formato `.fitq` se presenta como *hardware-neutral* y determinista: el mismo fichero funciona en CUDA `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100` y `sm_120`, ademas de Apple Metal, sin reconversion por arquitectura. La asignacion de cuantizacion depende solo del presupuesto de VRAM (8 GiB), el contexto (64k) y el tipo de dato del KV cache (`q8`). Para 3,25 bpw con 8 GiB de VRAM, el plan de `fitq` activa un modo de offload automatico a CPU/RAM, porque los pesos y el KV no caben simultaneamente en la GPU.

## Capacidades

- Generacion de texto y entrada/salida multimodal de imagen y texto (`pipeline_tag: image-text-to-text`).
- Razonamiento, codigo y matematicas: no disponible como datos verificados en la informacion suministrada; las capacidades concretas heredan las del modelo base `google/gemma-4-26B-A4B`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial: decodificacion acelerada mediante el ecosistema CUDAXceed con ejecucion nativa en Tensor Cores; verificacion de integridad criptografica del checkpoint (`fitq verify PASS`, SHA-256).

## Casos de uso

- Inferencia local multimodal en GPU de consumo: un desarrollador con una RTX 3070 de 8 GiB puede cargar el checkpoint en formato `.fitq` y ejecutar tareas de imagen-texto en local con contexto de 64k, usando el modo de offload CPU/RAM que activa el planificador de `fitq`.
- Prototipado de aplicaciones imagen-texto en estaciones de trabajo sin GPU de datacenter: la portabilidad declarada entre Ampere, Ada, Hopper, Volta y Blackwell permite mover el mismo fichero `.fitq` entre maquinas sin reconvertir.
- Analisis de documentos escaneados y capturas de pantalla: la combinacion de pipeline `image-text-to-text` y 64k de contexto permite procesar lotes de imagenes con texto asociado en una sola sesion.
- Despliegue en entornos de borde con GPU Ampere/Turing: los forks `AmpereXceed` (`sm_80/86`) y `TuringXceed` (`sm_75`) permiten ejecutar el modelo en tarjetas como T4 o RTX 30 para tareas de inferencia por lotes.
- Evaluacion comparativa de esquemas de cuantizacion: investigadores que comparan trellis quantization a 3,25 bpw frente a GGUF o AWQ pueden usar este checkpoint junto con `fitq-Volta` para medir degradacion de calidad frente al modelo base en fp16/bf16.
- Integracion en pipelines de vision por computador con transcripcion o descripcion automática: el modelo puede generar descripciones textuales de imagenes en contexto de 64k para alimentar bases de datos de anotacion.
- Uso educativo y de investigacion sobre formato FITQ: al ser un formato abierto documentado con especificacion (`FORMAT.md`), sirve para estudiar la implementacion de kernels CUDA de decodificacion trellis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de integridad indicada es `fitq verify PASS` con SHA-256 `864d96ad2a94999f1c546b5b...`. No hay datos de throughput, latencia ni perplejidad.

## Requisitos de hardware

- VRAM objetivo: 8 GiB, segun la conversion (`--vram 8 GiB`, KV en `q8`, contexto 64k). El propio autor advierte que a 3,25 bpw los pesos mas el KV no caben simultaneamente en GPU, por lo que se activa offload automatico a CPU/RAM.
- Tamano del repositorio: 12,1 GB, lo que exige el almacenamiento correspondiente en disco o RAM paginada.
- GPU de referencia: NVIDIA GeForce RTX 3070 8 GB (`sm_86`).
- GPUs soportadas por arquitectura, segun los forks del autor: Volta (`sm_70`, V100), Ampere (`sm_80/86`, A100, RTX 30), Ada (`sm_89`, RTX 40, L40S), Hopper (`sm_90a`, H100, H200, GH200), Blackwell (`sm_100a/103a/120a/121a`, B200, RTX 50) y Apple Metal.
- Opciones de despliegue: CUDAXceed (hub unificado) o los forks AmpereXceed, TuringXceed, AdaXceed, HopperXceed, VoltaXceed y BlackwellXceed. No consta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor reivindica ejecucion a velocidad nativa de Tensor Cores, pero no aporta cifras en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| `karwin7664/gemma-4-26B-A4B-FITQ-3.25bpw` | 26B totales / 4B activos | 64k | FITQ 1.0 (3,25 bpw) | apache-2.0 | CUDAXceed y forks |
| `google/gemma-4-26B-A4B` (base) | 26B totales / 4B activos | no disponible en esta ficha | safetensors (no indicado) | apache-2.0 | Transformers y similares, no disponible |
| Alternativas cuantizadas GGUF del mismo base | no disponible | no disponible | GGUF | apache-2.0 | llama.cpp, Ollama |

No hay mas modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint depende de un ecosistema de inferencia propietario del autor (CUDAXceed y forks por arquitectura); sin esos motores, el formato `.fitq` no es utilizable con las herramientas habituales.
- A 3,25 bpw la perdida de calidad frente al modelo base no esta medida ni documentada en la ficha.
- El modo de offload CPU/RAM implica que no todo el modelo reside en GPU a la vez, lo que previsiblemente penaliza la latencia; no hay cifras publicadas.
- La cuantizacion agresiva puede incrementar el riesgo de alucinacion y degradar tareas sensibles a precision (codigo, matematicas, vision fina); no se aportan evaluaciones que lo cuantifiquen.
- No se declaran los idiomas soportados en la ficha del derivado; las capacidades multilingues deben verificarse contra el modelo base.
- Es una publicacion de terceros con 69 descargas y 0 likes: no hay validacion independiente de calidad ni de seguridad.
- La licencia apache-2.0 se hereda del modelo base; deben revisarse los terminos upstream de `google/gemma-4-26B-A4B`, particularmente si se usa en produccion.
- La ficha original esta salpicada de banners y enlaces promocionales del propio ecosistema CUDAXceed; conviene tratar sus afirmaciones de rendimiento con cautela ante la ausencia de benchmarks.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/gemma-4-26B-A4B-FITQ-3.25bpw
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
