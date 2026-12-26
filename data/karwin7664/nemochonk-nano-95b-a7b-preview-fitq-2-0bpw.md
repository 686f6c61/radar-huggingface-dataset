# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664. La cuantizacion reduce el peso efectivo a 2,01 bits por peso (27,13 GB en disco, 27,1 GB de repositorio), con el objetivo declarado de ejecutar el modelo en un presupuesto de 24 GiB de VRAM manteniendo una ventana de contexto de 128k y KV cache en q8.

El interes practico reside en que el formato .fitq se presenta como hardware-neutral: el mismo fichero puede ejecutarse en runtimes CUDA (sm_70, sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y Apple Metal sin reconversion por arquitectura, lo que facilita desplegar un modelo MoE de gran tamano total en GPU de consumo o en estaciones de trabajo con 24 GB. La conversión se realizo en EPYC2 (3x Tesla V100 sm_70) con la herramienta fitq-Volta, derivada del proyecto Morrowmake/fitq (Apache-2.0).

El modelo hereda la licencia mistral-5-ecosystem-open-weight-license del modelo base, por lo que las condiciones de uso comercial y redistribucion dependen integramente de los terminos del upstream.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MoE segun el sufijo A7B; detalles de arquitectura no publicados en lainformacion disponible) |
| Parametros totales | 95B (segun el nombre del modelo) |
| Parametros activos | 7B (segun el sufijo A7B del nombre) |
| Longitud de contexto | 128k (contexto objetivo declarado en la conversion) |
| Tipos de cuantizacion | FITQ 1.0 trellis, 2,01 bpw (checkpoint publicado a 2.0 bpw); KV cache en q8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (upstream; el repo figura como license: other) |
| Formato de pesos | .fitq (FITQ 1.0), 27,13 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). El nombre del checkpoint (NemoChonk-Nano-95B-A7B) indica un modelo de mezcla de expertos con 95B parametros totales y 7B activos, pero no se publica en la model card el numero de expertos, el enrutador ni la dimension de las capas.

La innovacion tecnica destacada en esta ficha es el proceso de cuantizacion: FITQ 1.0 emplea cuantizacion trellis con el minimo numero de instrucciones, generando un fichero determinista y hardware-neutral. Segun la especificacion citada (Morrowmake/fitq FORMAT.md), el mismo .fitq se ejecuta en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120 y en Apple Metal sin reconversion; la asignacion de cuantizacion depende solo del presupuesto de VRAM (24 GiB), el contexto (128k) y el tipo de KV (q8). La conversion se verifico con `fitq verify PASS` y se publica un SHA-256 en SHA256SUMS.txt.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base, no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta publicado).
- Capacidad especial: no disponible; la model card no menciona modos de pensamiento, vision ni audio.
- Ejecucion en motores propios: CUDAXceed (hub unificado), AmpereXceed, VoltaXceed, TuringXceed, AdaXceed y BlackwellXceed, con soporte declarado para MoE y Dense en sm_61 a sm_121a.

## Casos de uso

- Despliegue de un MoE de 95B en GPU de 24 GB: el checkpoint de 2,01 bpw cabe en el presupuesto de 24 GiB de VRAM con KV q8, lo que permite servir un modelo de gran tamano total en RTX 4090, RTX 3090 o A10 sin recurrir a offload a CPU.
- Procesamiento de documentos largos: la ventana de 128k permite pasar contratos, informes o expedientes completos en una sola peticion sin troceado previo.
- Entornos con hardware heterogeneo: al ser .fitq hardware-neutral, el mismo fichero puede servir en un cluster con V100, A100, RTX 40 y RTX 50, y en Apple Metal para desarrollo local, evitando mantenimiento de varias cuantizaciones.
- Inferencia en estaciones de trabajo sin datacenter: con una unica GPU de 24 GB se puede montar un servicio interno de generacion de texto o asistencia a la programacion, usando CUDAXceed o los forks de arquitectura.
- Evaluacion comparativa de cuantizacion trellis: util para investigadores que quieran medir la perdida de calidad de 2,01 bpw frente al modelo base sin cuantizar en tareas de generacion.
- Prototipado de pipelines de CI/CD: al reducir la huella de memoria, se puede incluir el modelo en runner con GPU para pruebas de generacion o validacion de prompts, aunque el rendimiento frente a un modelo denso de 7B no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos de conversion y verificacion de integridad: bitrate efectivo de 2,01 bpw, tamano de 27,13 GB, contexto objetivo de 128k, calidad declarada como `--quality fast` y verificacion `fitq verify PASS`.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GiB declarados como presupuesto objetivo, con KV cache en q8 y contexto de 128k. El peso en disco es de 27,13 GB, por lo que el checkpoint completo no cabe en una GPU de 24 GB sin offload; no se detalla en la informacion disponible como se resuelve esa diferencia.
- GPU recomendadas segun la tabla de compatibilidad del proyecto: Ampere (A100, CMP 170HX, RTX 30), Volta (V100, Titan V), Turing (Quadro RTX 6000/8000, 2080 Ti, T4) como targets nativos primarios; Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) como compatibles. Hopper (H100) aparece en la nota de portabilidad CUDA sm_90.
- GPU de consumo: cabe en el presupuesto de 24 GB de RTX 3090, RTX 4090 y RTX 5090, con el caveat del punto anterior sobre el tamano en disco.
- Opciones de despliegue: CUDAXceed y sus forks por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed), mas Apple Metal. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica mediciones de tokens por segundo.

## Comparativa con modelos similares

No hay en la informacion disponible datos de benchmarks ni de rendimiento que permitan comparar frente a alternativas. La tabla siguiente recoge solo los datos estructurales conocidos.

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw | 95B totales / 7B activos | 128k | .fitq, 2,01 bpw | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de degradacion por cuantizacion: 2,01 bpw es una precision muy agresiva; la model card no publica evaluacion de calidad frente al modelo base, por lo que el impacto en razonamiento, codigo y matematicas es desconocido.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas: el campo de idiomas no esta publicado; no se puede garantizar el rendimiento multilingue.
- Compatibilidad limitada: el formato .fitq solo se ejecuta en el ecosistema CUDAXceed/fitq; no hay soporte declarado en vLLM, llama.cpp, Ollama, TGI ni transformers estandar.
- Licencia: hereda mistral-5-ecosystem-open-weight-license (marcada como other en la propia etiqueta del repositorio); hay que revisar LICENSE.md del upstream para condiciones comerciales y de redistribucion. La model card advierte explicitamente de que los pesos son derivados cuantizados y siguen sujetos a la licencia upstream.
- Procedencia: el checkpoint lo publica un usuario individual (karwin7664), con 109 descargas y 0 likes en el momento de la consulta; no es una publicacion oficial de Mistral.
- Inconsistencia de almacenamiento: 27,13 GB en disco frente al presupuesto de 24 GiB de VRAM; no se detalla en la informacion disponible como se gestiona.
- Documentacion incompleta: no hay datos de arquitectura detallada, idiomas, benchmarks ni instrucciones de inferencia dentro de la model card aportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion interactiva de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil X de CUDAXceed: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Proyecto FITQ upstream: https://github.com/Morrowmake/fitq
- Especificacion del formato FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
