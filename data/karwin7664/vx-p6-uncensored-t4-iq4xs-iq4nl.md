# karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL

## Resumen

VX-P6-Uncensored-T4-IQ4XS-IQ4NL es una cuantización GGUF de clase Q4 (4,36 bpw) del modelo Qwen3.8-Flash-Next-Uncensored, publicada por el usuario karwin7664 dentro de la familia de repositorios VoltaXceed. El modelo base es Qwen/Qwen3.8-Flash-Next, un modelo de arquitectura MoE con 176.943.899.520 parámetros totales según los metadatos del Hub, del que se ha eliminado el filtrado de contenido ("uncensored") y sobre el que se ha aplicado una cuantización mixta con tipos estándar `IQ4_XS` (gate/up) e `IQ4_NL` (down), calibrada con una imatrix de 300K tokens.

Resuelve el problema de ejecutar un modelo MoE de casi 177.000 millones de parámetros totales en GPUs de 80 GB de VRAM o en clústeres de V100 de 16 GB, segmentando los pesos en cinco shards de 70,64 GB (cuantización GPU) más 28,80 GB de embeddings PLE (`IQ4_NL`) residentes en RAM. Incluye además un drafter especulativo universal `mtp.vxd` (1,89 GB, una capa) para decodificación especulativa sin pérdida.

Su relevancia actual es doble: por un lado, es una de las pocas cuantizaciones Q4 de esta familia disponibles en GGUF estándar (compatible con llama.cpp y con los motores CUDAXceed/VoltaXceed de su autor); por otro, permite inferencia en hardware antiguo (Volta, sm_70) con rendimiento medido y verificado (hasta 183,22 tok/s con MTP en 5× V100-16GB). La licencia es qwen-community-1.0 con campo `license: other`, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer segun metadatos `qwen4exp`; detalle de arquitectura del base no disponible |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el repo cita prefill de 32K en benchmarks, sin especificar la ventana maxima oficial) |
| Tipos de cuantizacion | GGUF IQ4_XS (gate/up) e IQ4_NL (down); 4,36 bpw; PLE en IQ4_NL (28,80 GB, RAM) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (campo `license: other`, `license_link: LICENSE`) |
| Formato de pesos | GGUF (5 shards, 101,3 GB en repo), con adjunto `mtp.vxd` (1,89 GB) para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE del base Qwen/Qwen3.8-Flash-Next (etiquetado `qwen4exp`), con 176.943.899.520 parametros totales segun los metadatos del Hub; el numero de parametros activos por token no es dato disponible. La cuantizacion se ha realizado "desde cero" (100% freshly quantized) sobre orcarouter/Qwen3.8-Flash-Next-Uncensored, usando tipos GGUF estandar para mantener compatibilidad total con llama.cpp y con los motores CUDAXceed/VoltaXceed. La calibracion emplea una imatrix con 300K tokens del corpus "Uncensored".

El artefacto se descompone en cinco shards GPU que suman 70,64 GB y una parte PLE (`IQ4_NL`) de 28,80 GB que reside en RAM, lo que permite ejecutar el modelo completo en 80 GB de VRAM con 0 fallos de expertos. Ademas se publica un drafter de una capa `mtp.vxd` (huella `5a393b88a1ee86be`) para decodificacion especulativa MTP, con 0 discrepancias verificadas y un speedup declarado de 2,08-2,54x en decodificacion. No se dispone de informacion sobre los datos de entrenamiento del base original ni sobre si uso RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (`conversational`, `text-generation`).
- Razonamiento y generacion de codigo: etiquetado `endpoints_compatible` y base Qwen3.8-Flash-Next, sin benchmarks publicados en la informacion disponible.
- Capacidades de agentes y tool calling: no confirmadas explicitamente en la informacion proporcionada.
- Multilingue limitado a en, ko y zh; no se declara soporte de espanol.
- Modo "uncensored": el filtrado de rechazo del base se ha eliminado, lo que afecta a la generacion de contenido sensible.
- Decodificacion especulativa con MTP (`mtp.vxd`), sin perdida de calidad segun el autor.
- Ejecucion en Volta (V100/Titan V), Turing (T4, 2080 Ti, Quadro RTX), Ampere (A100), Ada (RTX 40, L40S) y Blackwell (B200, RTX 50) mediante los forks de CUDAXceed.

## Casos de uso

- Investigacion de evaluacion de modelos sin filtros: util para estudiar el comportamiento de modelos "uncensored" en tareas de seguridad, red teaming y analisis de sesgos, donde se necesita un modelo que no rechace prompts.
- Inferencia en clústeres legacy de V100: el modelo esta disenado para 5× V100-16GB (80 GB) con 0 fallos de expertos y rendimiento verificado de 183,22 tok/s con MTP; permite aprovechar GPU Volta en produccion sin migrar a Ampere o Ada.
- Servidor de chat en endpoint compatible: etiqueta `endpoints_compatible` y comando `vx serve` con `--stages auto`; puede levantarse como API HTTP (puerto 8080) para integracion en aplicaciones conversacionales.
- Generacion de texto en coreano y chino: el modelo declara en/ko/zh, por lo que es adecuado para pipelines multilingues en esos tres idiomas sin depender de traduccion intermedia.
- Monitorizacion y analisis de contenido sensible en back office: al no tener rechazos, puede clasificar o resumir material que otros modelos rechazan, con supervision humana.
- Prototipado de pipelines de generacion especulativa: el drafter `mtp.vxd` y los benchmarks de prefill permiten experimentar con MTP (2,08-2,54x de speedup) y automatizar la evaluacion de la tecnica.

## Benchmarks y rendimiento

El autor publica datos de inferencia (no de calidad) en `V100-SXM2-16GB @ 1,053 MHz`, conjunto `#120` de 12 prompts, 512t, KV en f16, `relax 0.30`, 0 discrepancias:

| Hardware y modo | Fallos VRAM | Sin MTP (tok/s) | Con `mtp.vxd` (tok/s) | Prefill 32K (`pf_hi`) |
|---|---|---|---|---|
| `4× V100-16GB NVLink` (64 GB, PP-4 RAM offload) | 35 MB/win | no disponible | 143,82 | 266,5 tok/s (ref UD-IQ4_XS) |
| `5× V100-16GB` (80 GB, `--stages auto`, PP-5) | 0 | 65,31 | 165,92 | 4.140,4 tok/s (7,92 s) |
| `5× V100-16GB` (80 GB, Hybrid 1+4) | 0 | 88,11 | 183,22 | no disponible (usar `--stages auto`) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 70,64 GB de shards en VRAM más 28,80 GB de PLE en RAM; tier objetivo de 80 GB (5× V100-16GB o 4× GPU de 32 GB = 128 GB segun el autor).
- GPU recomendadas: 5× V100 SXM2 16 GB con NVLink (entorno medido), GPUs de 80 GB o superiores; los repositorios de CUDAXceed cubren sm_61 a sm_121a.
- Cabe en GPU consumer: si, en configuraciones con 80 GB o mas de VRAM combinada; en una sola RTX 4090 (24 GB) no cabe sin offload agresivo (no disponible).
- Opciones de despliegue: VoltaXceed/CUDAXceed (`vx chat`, `vx serve`), compatibility con llama.cpp por el uso de tipos GGUF estandar; otros motores (vLLM, TGI, Ollama) no estan confirmados en la informacion disponible.
- Latencia y throughput: 183,22 tok/s con MTP en Hybrid 1+4 sobre 5× V100; 143,82 tok/s en 4× V100 con offload RAM; prefill 32K de 4.140,4 tok/s en PP-5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **VX-P6-Uncensored-T4-IQ4XS-IQ4NL** | 176,94B totales (MoE) | no disponible | 183,22 tok/s (5× V100, con MTP) | qwen-community-1.0 | GGUF, 5 shards |
| [VX-P6-Uncensored-NL3-XXS](https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS) | mismo base, 2,96 bpw | no disponible | 187,24 tok/s (3× V100), 272,70 tok/s (4×) | qwen-community-1.0 | GGUF, 48 GB VRAM |
| [VX-P6-NL3-XXS](https://huggingface.co/karwin7664/VX-P6-NL3-XXS) | mismo base, 2,96 bpw (base, sin uncensored) | no disponible | no disponible | qwen-community-1.0 | GGUF |
| Qwen/Qwen3.8-Flash-Next | 176,94B totales (MoE) | no disponible | no disponible | qwen-community-1.0 | pesos originales (formato no disponible) |

No hay modelos comparables de otros autores con datos suficientes en la informacion disponible.

## Limitaciones y advertencias

- El modelo es "uncensored": se ha eliminado el filtrado de rechazo, lo que aumenta el riesgo de generar contenido sensible o inapropiado y de alucinar sin aviso. Requiere supervision y politicas de uso en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el base multilingue solo cubre en, ko y zh.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad en la informacion disponible.
- Licencia `qwen-community-1.0` (campo `license: other`): no se confirma en la informacion disponible si permite uso comercial; revisar el archivo LICENSE antes de desplegar.
- El modelo requiere cuantizacion Q4 (4,36 bpw), que introduce perdida de calidad frente al base en f16/bf16 (no medida en la informacion disponible).
- La compatibilidad esta optimizada para los motores CUDAXceed/VoltaXceed; otros motores pueden no soportar el drafter `mtp.vxd` ni la descomposicion PLE en RAM.
- Contexto oficial no documentado; los benchmarks de prefill a 32K no implican que la ventana contractual sea esa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Versión uncensored de referencia: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Simulador de setup GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Familia compacta (48 GB): https://huggingface.co/karwin7664/VX-P6-NL3-XXS y https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Familia 64 GB: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
