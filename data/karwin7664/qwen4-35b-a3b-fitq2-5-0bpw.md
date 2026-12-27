# karwin7664/Qwen4-35B-A3B-FITQ2-5.0bpw

## Resumen
Qwen4-35B-A3B-FITQ2-5.0bpw es una cuantizacion trellis en formato FITQ 2.0 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario karwin7664. El modelo base es un MoE multimodal (pipeline image-text-to-text) de 35.000 millones de parametros totales con 3.000 millones activos, segun la nomenclatura A3B. Esta version Reduce el peso de los pesos GPU de texto a 21,11 GiB (22,66 GB) con una tasa efectiva de 5,00 bpw, lo que permite ejecutarlo en GPU de 24-32 GB de VRAM junto con 48-64 GB de RAM del host.

La relevancia de esta publicacion es practica: ofrece un checkpoint cuantizado "near-lossless" del modelo base, con una evaluacion frente al BF16 original sobre 94.347 tokens que reporta un KL medio de 0,02061, una tasa de acuerdo top-1 del 95,86 % y un delta de perplejidad relativo del -0,14 %. El checkpoint utiliza decodificacion trellis con redondeo bilateral H_out y mantiene una tabla Engram BF16 sin perdida en el host (38,15 GiB).

La ficha corresponde a un lanzamiento reciente (27 de diciembre de 2026) sin descargas ni likes, y depende de un ecosistema de inferencia en desarrollo (CUDAXceed v1.1) para soporte nativo FITQ 2.0. Es relevante para desarrolladores que quieran evaluar el modelo base en hardware de gama alta pero con menos memoria que la requerida por BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); cuantizacion trellis FITQ 2.0 |
| Parametros totales | 35B en el nombre del modelo; 28.094.055.624 en los metadatos del Hub (no se aclara la discrepancia) |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (trellis) a 5,00 bpw; pesos de vision y MTP en fq6; tabla Engram BF16 exacta en host |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (19 shards, formato FITQ 2.0) |

## Arquitectura y entrenamiento
El modelo base es un MoE multimodal con 35B de parametros totales y 3B activos, segun la nomenclatura del repositorio. El checkpoint cuantizado emplea FITQ 2.0, una cuantizacion trellis con redondeo bilateral basada en H_out, producida con la herramienta Morrowmake/fitq v2.0.1. La distribucion de pesos GPU es de 21,11 GiB para el texto, 0,32 GiB para vision en fq6 y 0,61 GiB para MTP en fq6, sumando 22,03 GiB (23,66 GB) en total; la tabla Engram BF16 ocupa 38,15 GiB en host y el total en disco es de 60,21 GiB. La salida utiliza cabeza plain8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La calidad de la cuantizacion se evalua frente al BF16 original con `fitq eval`: 0,02061 de KL medio, 0,01984 de KL macro por dominio, 95,86 % de acuerdo top-1, 99,92 % top-5, 0,015 % de tasa de inversion en alta confianza y una variacion de perplejidad relativa del -0,14 % (de 2,3911 a 2,3877).

## Capacidades
- Generacion de texto y razonamiento en un MoE de 3B parametros activos.
- Procesamiento multimodal image-text-to-text, con pesos de vision en fq6.
- Decodificacion especulativa o MTP (multi-token prediction), segun la mencion de pesos MTP en el checkpoint.
- Tabla Engram exacta en BF16 para memoria o recuperacion, segun el nombre y la especificacion del checkpoint.
- Capacidades de codigo, matematicas y tool calling: no disponible en la informacion proporcionada.
- Idiomas y capacidades multilingues: no disponible.

## Casos de uso
- Inferencia de modelos MoE de 35B en GPU de 24 GB: el checkpoint ocupa 22,03 GiB en GPU, por lo que cabe en una RTX 4090 de 24 GB o en una L40S de 48 GB, con la tabla Engram en host (38,15 GiB de RAM).
- Despliegue de modelo multimodal en entornos con 48-64 GB de RAM de host: permite procesar entradas texto-imagen sin depender de un servidor de gama H100.
- Evaluacion de calidad de cuantizacion: la comparacion con BF16 (KL de 0,02061, top-1 del 95,86 %) sirve como referencia en estudios de compresion trellis frente a otras cuantizaciones.
- Prototipado de agentes o generacion asistida con 3B parametros activos: el coste por token es bajo al activar solo 3B de los 35B, adecuado para experimentos con MTP.
- Investigacion en formatos FITQ 2.0: el checkpoint se puede validar con Morrowmake/fitq v2.0.1 para reproducir la evaluacion o generar variantes de bpw.
- Servicio de atencion al cliente con contexto multimodal: no se conoce la longitud de contexto, por lo que este uso queda condicionado a confirmar ese dato; el formato image-text-to-text sirve para capturas o documentos.
- Inferencia en V100, T4 o Ampere mediante los forks de CUDAXceed (VoltaXceed, TuringXceed, AmpereXceed): util para granjas de GPU existentes, aunque el soporte nativo FITQ 2.0 esta planificado para v1.1.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion es la fidelidad frente al BF16:

| Metrica | Valor |
|---|---|
| Tokens evaluados | 94.347 |
| KL medio | 0,02061 |
| KL macro por dominio | 0,01984 |
| Acuerdo top-1 | 95,86 % |
| Acuerdo top-5 | 99,92 % |
| Tasa de inversion en alta confianza | 0,015 % |
| Variacion de perplejidad relativa | -0,14 % (2,3911 -> 2,3877) |

## Requisitos de hardware
- VRAM: 22,03 GiB (23,66 GB) de pesos GPU en el tier de 5,00 bpw; 21,11 GiB para texto, 0,32 GiB para vision fq6 y 0,61 GiB para MTP fq6.
- RAM del host: 48-64 GB recomendados; la tabla Engram BF16 sin perdida ocupa 38,15 GiB.
- Disco: 60,21 GiB en total para el repositorio y los pesos descomprimidos.
- GPU: orientado a 24-32 GB o mas de VRAM. Cabe en RTX 4090 (24 GB), RTX 6000 Ada (48 GB), L40S (48 GB) y A100/H100. No cabe en GPU consumer de 8-16 GB.
- Despliegue: FITQ 2.0 nativo en CUDAXceed v1.1 (pendiente) y sus forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Verificacion y evaluacion: Morrowmake/fitq v2.0.1, disponible ya.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | Referencia de fidelidad: KL 0,02061; PPL 2,3911 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FITQ2-5.0bpw | 35B (28,09B en metadatos) | no disponible | PPL 2,3877 (-0,14 %) | Apache-2.0 | Hugging Face, requiere CUDAXceed v1.1 para inferencia nativa |
| Otras cuantizaciones del base (GGUF, AWQ) | 35B | no disponible | no disponible | Apache-2.0 (heredada) | no disponible |

No se dispone de datos sobre otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo base es un MoE multimodal con 3B parametros activos; su capacidad puede ser inferior a la de un denso de 35B.
- La cuantizacion introduce una perdida minima pero no nula: KL de 0,02061 y tasa de inversion en alta confianza del 0,015 %.
- El soporte de inferencia nativo FITQ 2.0 en CUDAXceed y sus forks no esta disponible hasta v1.1; hoy solo hay herramientas de verificacion (Morrowmake/fitq v2.0.1).
- Requiere 48-64 GB de RAM de host por la tabla Engram BF16, lo que limita el despliegue en equipos de escritorio.
- Longitud de contexto e idiomas no disponibles; no se puede garantizar el uso en conversaciones largas ni multilingues.
- La licencia Apache-2.0 permite uso comercial, pero el ecosistema CUDAXceed y los forks son de terceros y su mantenimiento no esta garantizado.
- Repositorio recien creado, con 0 descargas y 0 likes; no hay validacion comunitaria.
- Discrepancia entre los 35B del nombre y los 28,09B de los metadatos del Hub: hay que confirmar la arquitectura real antes de planificar hardware.
- Riesgo de alucinacion: no disponible; es un modelo base sin datos de alineacion publicados.
- Sesgos conocidos: no disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/Qwen4-35B-A3B-FITQ2-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Herramienta FITQ: https://github.com/Morrowmake/fitq
- Forks de arquitectura: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Simulador de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
