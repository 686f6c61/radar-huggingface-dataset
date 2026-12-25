# karwin7664/VX-Hy4.1-flash-Shared

## Resumen

VX-Hy4.1-flash-Shared es un repositorio de archivos auxiliares (sidecars) en formato GGUF v3, publicados por karwin7664, que se derivan de tencent/Hy4.1-flash (revision 0db369642c550cab91645d0c4a6bc1739da2ac0c). No contiene los pesos del modelo principal, sino tres componentes compartidos entre las distintas variantes cuantizadas VX-Hy4.1-flash-VTQ-*: la tabla de memoria condicional Engram de 4 capas (63,36B parametros), el codificador visual SigLIP2 adaptado de 27 capas (0,47B) y el drafter de decodificacion especulativa DFly2.1 de 5 capas (0,85B).

El modelo base tencent/Hy4.1-flash es un modelo MoE con 220,26B parametros totales, 12B activos y una ventana de contexto de 1M tokens. La relevancia de este repositorio reside en evitar la duplicacion de unos 64,52 GiB de datos identicos en cada tier de cuantizacion (3,1bpw, 4,2bpw y 5,1bpw), lo que reduce de forma sustancial el almacenamiento y la descarga en despliegues orientados a GPU Volta (sm_70, V100).

El proyecto VoltaXceed, al que pertenece este repositorio, se centra en ejecutar modelos de gran tamano con cuantizacion VTQ (vtq-128) sobre hardware V100, lo que resulta relevante para entornos que no disponen de GPUs Ampere o Hopper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre modelo base tencent/Hy4.1-flash; sidecars GGUF con modulos Engram, ViT SigLIP2 y drafter DFly2.1 |
| Parametros totales | 63.360.615.936 en este repositorio (modelo base: 220,26B totales) |
| Parametros activos | 12B (del modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | Q8_0 (Engram y DFly2.1), BF16/F32 sin perdida (Vision); cuantizacion VTQ (vtq-128) en los repositorios core |
| Idiomas soportados | en, zh, ko, ja y multilingue |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF v3 (3 archivos: Hy4.1-flash-Engram-Q8_0.gguf, Hy4.1-flash-Vision-BF16.gguf, VX-Hy4.1-flash-DFly21-Q8_0.gguf) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenable, sino tres sidecars que acompanan al modelo base tencent/Hy4.1-flash (arquitectura MoE de 220,26B parametros totales y 12B activos). Los sidecars son los siguientes:

- Hy4.1-flash-Engram-Q8_0.gguf: tabla concatenada de memoria condicional Engram en 4 capas (L1, L11, L21, L31), cuantizada a Q8_0, con 63,361B parametros en un unico tensor de forma [96, 660006416]. SQNR global de 45,41 dB.
- Hy4.1-flash-Vision-BF16.gguf: codificador visual de 27 capas derivado de SigLIP2, con adaptador rmsnorm_mlp_adapter, almacenado en BF16/F32 sin perdida (441 tensores). Se aplica un recorte en v.position_embd.weight ([1:], 16.384 x 1.152) sin diferencia frente al original.
- VX-Hy4.1-flash-DFly21-Q8_0.gguf: drafter de decodificacion especulativa DFly2.1 de 5 capas, con fusion MTP fuse012, correccion de logits de rango 128 (out_proj y slot_scale) y confidence_head. 96 tensores (55 Q8_0 y 41 F32), SQNR medio 45,34 dB y minimo 43,86 dB.

La verificacion se realizo con un lector GGUF v3 en entorno limpio frente a los safetensors BF16 originales. Los archivos SHA-256 se registran en SHA256SUMS.txt y manifest.json. No se dispone de informacion sobre el dataset de entrenamiento, el proceso de RLHF/DPO ni las innovaciones de entrenamiento del modelo base en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento (heredados del modelo base tencent/Hy4.1-flash).
- Comprension de imagen y texto (pipeline image-text-to-text) mediante el codificador visual ViT SigLIP2 incluido.
- Decodificacion especulativa mediante el drafter DFly2.1, orientada a reducir la latencia de generacion.
- Memoria condicional Engram de 4 capas para recuperacion de contexto largo en el modelo base.
- Soporte multilingue: en, zh, ko, ja y multilingue.
- Compatibilidad con hardware Volta (sm_70, V100) dentro del ecosistema VoltaXceed.
- Capacidades de tool calling, agentes o modo thinking: no disponibles (no documentadas).

## Casos de uso

- Despliegue de VX-Hy4.1-flash en GPUs V100: los sidecars permiten completar cualquiera de los tiers VTQ (3,1bpw, 4,2bpw, 5,1bpw) sin descargar de nuevo 64,52 GiB de componentes identicos, lo que agiliza la puesta en marcha en clusters legacy con sm_70.
- Inferencia multimodal imagen-texto: el codificador visual BF16 permite procesar imagenes junto con texto en el pipeline image-text-to-text, senalizando uso en clasificacion de imagenes con instrucciones textuales.
- Servicios multilingues de atencion al cliente: el soporte de en, zh, ko y ja, combinado con la ventana de contexto de 1M tokens del modelo base, lo hace adecuado para conversaciones multi-turno de larga duracion.
- Aceleracion de generacion con decodificacion especulativa: el drafter DFly2.1 reduce el numero de pasos del modelo principal, util en aplicaciones interactivas donde la latencia es critica.
- Analisis de documentos extensos: la ventana de 1M tokens del modelo base permite procesar manuales o informes completos junto con imagenes incrustadas, gracias al codificador visual.
- Investigacion en cuantizacion y hardware Volta: el repositorio facilita la replicacion de configuraciones VTQ en V100 con metricas publicadas (SQNR) y verificacion de integridad (SHA-256).
- Pipelines de evaluacion multimodal: los sidecars permiten montar entornos de pruebas sobre el modelo base sin duplicar pesos entre tiers, util para comparar fidelidad de cuantizacion (16,172 dB en 3,1bpw frente a 28,367 dB en 5,1bpw).

## Benchmarks y rendimiento

La informacion disponible no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica de fidelidad | VX-Hy4.1-flash-Engram-Q8_0 | VX-Hy4.1-flash-Vision-BF16 | VX-Hy4.1-flash-DFly21-Q8_0 |
|---|---|---|---|
| SQNR global | 45,41 dB | sin perdida (BF16/F32) | 45,34 dB medio (min 43,86) |
| Verificacion de tensores | 1/1 validado, SQNR por capa 45,27-45,44 dB | 441/441 validados | 96/96 validados |

| Tier VTQ | Tamano core | SQNR MoE | Hardware recomendado |
|---|---:|---:|---|
| VX-Hy4.1-flash-VTQ-3.1bpw | 61,84 GiB (3,414 eff bpw) | 16,172 dB | 80 GiB+ (5 x V100-16GB o 3 x V100-32GB) + 64+ GiB RAM |
| VX-Hy4.1-flash-VTQ-4.2bpw | 79,13 GiB (4,369 eff bpw) | 22,312 dB | 96 GiB (6 x V100-16GB o 3 x V100-32GB) + 64+ GiB RAM |
| VX-Hy4.1-flash-VTQ-5.1bpw | 96,43 GiB (5,324 eff bpw) | 28,367 dB | 112-128 GiB (7-8 x V100-16GB o 4 x V100-32GB) + 64+ GiB RAM |

## Requisitos de hardware

- VRAM estimada: los sidecars de este repositorio ocupan 64,52 GiB (69,28 GB) en disco; la carga completa combina el tier core (61,84-96,43 GiB) y los sidecars.
- GPU recomendadas: V100-16GB (multiples tarjetas) o V100-32GB; el proyecto VoltaXceed esta orientado a sm_70.
- Encaje en GPU consumer: no esta documentado; los requisitos publicados (80-128 GiB de VRAM agregada) superan la capacidad de GPUs consumer individuales.
- Opciones de despliegue: VoltaXceed (referenciado en el repositorio); compatibilidad con llama.cpp, vLLM, Ollama o TGI no documentada.
- Memoria de host: 64+ GiB de RAM recomendados para la tabla Engram en todas las configuraciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas de verificacion |
|---|---:|---:|---|---|---|
| VX-Hy4.1-flash-Shared (este repositorio) | 63,36B en sidecars (base 220,26B) | 1M (base) | tencent-hy-license | Hugging Face, GGUF v3 | SQNR y SHA-256 verificados |
| VX-Hy4.1-flash-VTQ-3.1bpw / 4.2bpw / 5.1bpw | 220,26B (base) | 1M | tencent-hy-license | Hugging Face | Tiers core complementarios a este repositorio |
| tencent/Hy4.1-flash | 220,26B totales / 12B activos | 1M | tencent-hy-license | Hugging Face | Modelo base en safetensors BF16 |

No se identifican otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo completo: sin un tier core VX-Hy4.1-flash-VTQ-* no puede ejecutarse la inferencia.
- La licencia tencent-hy-license (Tencent Hy License, Version 1.0) establece restricciones de uso; deben revisarse los terminos antes de un despliegue comercial.
- La cuantizacion Q8_0 en Engram y DFly2.1 introduce perdida (SQNR 45,41 dB y 45,34 dB), lo que puede afectar a la fidelidad de la memoria condicional y de la decodificacion especulativa.
- La verificacion publicada procede de un unico lector GGUF v3 en entorno limpio; no consta validacion independiente de terceros.
- Riesgo de alucinacion y sesgos del modelo base: no disponibles en la informacion proporcionada.
- El soporte multilingue documentado se limita a en, zh, ko, ja y multilingue; el rendimiento en otros idiomas, incluido el espanol, no esta acreditado.
- No hay resultados de benchmarks estandar publicados para el modelo base en este repositorio.
- El repositorio tiene un unico autor (karwin7664) y cero descargas registradas en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/karwin7664/VX-Hy4.1-flash-Shared
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Proyecto VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Tier VTQ 3.1bpw: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-3.1bpw
- Tier VTQ 4.2bpw: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-4.2bpw
- Tier VTQ 5.1bpw: https://huggingface.co/karwin7664/VX-Hy4.1-flash-VTQ-5.1bpw
