# karwin7664/VX-Qwen3-32B-Uncensored-VTQ

## Resumen

VX-Qwen3-32B-Uncensored-VTQ es un paquete de pesos GGUF cuantizados con el formato propietario VTQ (voltaxceed-dense, "vxd"), derivado directamente de roslein/Qwen3-32B-abliterated, una version "abliterated" (sin los mecanismos de rechazo habituales) del modelo denso Qwen3-32B de 32 000 millones de parametros. Lo publica el usuario karwin7664 y esta pensado para ejecutarse mediante los motores CUDAXceed/VoltaXceed-Dense, una familia de forks de inferencia orientados a GPUs NVIDIA desde Volta (sm_70) hasta Blackwell (sm_121a).

El paquete se distribuye como tres artefactos GGUF principales: una cuantizacion mixta VTQ_T3 (12,46 GiB) orientada a V100 de 16 GB, una VTQ_T4 uniforme a ~4,13 bits por peso (15,74 GiB) y un drafter DFlash de 5 capas y bloque 16 (1,23 GiB) para decodificacion especulativa. El repositorio ocupa 31,9 GB en total e incluye checksums SHA256.

Su relevancia radica en que combina tres factores poco habituales: cuantizacion de muy baja precision calibrada sin datos de calibracion, decodificacion especulativa empaquetada junto al modelo y una version sin censura del backbone Qwen3-32B, todo con licencia Apache 2.0. Con 3 696 descargas y 0 likes en el momento de la consulta, es un artefacto de nicho pero activo, actualizado por ultima vez el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-32B) cuantizado en formato VTQ sobre GGUF; libreria `voltaxceed-dense` |
| Parametros totales | 32B segun el nombre del modelo base; recuento no verificado (el autor advierte de no inferir tamano de pesos a partir de el) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ_T3 (FFN T3 + atencion T3P5 + head T4, 12,46 GiB); VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB, 15,74 GiB); VTQ_T4 para el drafter DFlash (1,23 GiB) |
| Idiomas soportados | No disponibles en metadatos; la model card menciona generacion coherente en ingles y coreano (EN + KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion vector/lattice VTQ 1.0, GGUF v3) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-32B denso en el que la modificacion principal es la "abliteration" aplicada por roslein: una tecnica de edicion de pesos que elimina las direcciones de activacion asociadas al rechazo de peticiones, con el objetivo de reducir la censura del comportamiento del modelo. Sobre esa base, el autor ha aplicado cuantizacion VTQ 1.0, descrita como "calibration-free" (sin conjunto de calibracion) y basada en cuantizacion vectorial/de retícula sobre GGUF v3. No se dispone de informacion sobre datos de entrenamiento originales de Qwen3-32B en la model card (numero de tokens, composicion, RLHF/DPO); solo se indica que el modelo hereda las caracteristicas del backbone Qwen3-32B.

La innovacion tecnica destacable del paquete es el emparejamiento con decodificacion especulativa: incluye un drafter AICP-Labs/qwen3-32b-dflash-en-zh (5 capas, bloque 16) y un modelo companion Qwen/Qwen3-0.6B, ambos empaquetados, para acelerar la generacion. El autor afirma haber verificado en hardware GPU fisico la generacion coherente en ingles y coreano y la correcta verificacion lossless de la decodificacion especulativa, con checksums publicados en SHA256SUMS.txt.

## Capacidades

- Generacion de texto autoregresivo en un modelo denso de 32B; hereda las capacidades generales de Qwen3-32B (razonamiento, codigo y matematicas, segun la familia Qwen3), aunque la model card no las detalla.
- Comportamiento "uncensored": reduccion de rechazos por abliteration, orientado a usos donde el modelo base filtra respuestas.
- Decodificacion especulativa integrada con drafter DFlash y companion Qwen3-0.6B, orientada a aumentar throughput con verificacion lossless.
- Ejecucion en GPUs NVIDIA de arquitecturas sm_61 a sm_121a mediante los motores del ecosistema CUDAXceed/VoltaXceed.
- Generacion coherente verificada en ingles y coreano segun el autor.
- Soporte de tool calling, agentes, thinking mode, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en V100 de 16 GB: el artefacto VTQ_T3 (12,46 GiB) cabe completo en VRAM en una unica V100 16GB, lo que permite desplegar un modelo de 32B en hardware de datacenter de generacion anterior.
- Servicio en RTX 3090 o V100 32GB: el artefacto VTQ_T4 (15,74 GiB) permite carga completa en VRAM con margen para cache KV, con calidad superior a T3 (SQNR 22,3 dB), adecuado para uso interactivo.
- Generacion de texto con decodificacion especulativa: al incluir el drafter DFlash y el companion Qwen3-0.6B, el paquete habilita despliegues con verificacion especulativa para reducir la latencia por token en produccion.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el efecto de la edicion de pesos en el rechazo y la utilidad, comparando contra el Qwen3-32B original en condiciones controladas.
- Evaluacion de cuantizacion de baja precision: los dos niveles VTQ (T3 y T4) permiten comparar compromisos entre tamano (12,46 vs 15,74 GiB) y calidad (SQNR 22,3 dB en T4) sobre un mismo backbone.
- Procesamiento de contenido en ingles y coreano: segun la verificacion del autor, es util para aplicaciones bilingues EN/KO en entornos donde se requiera ejecucion local sin API externa.
- Entornos de despliegue en cloud GPU: la model card ofrece plantillas de despliegue 1-click en Vast.ai y RunPod, utiles para pruebas rapidas en GPUs Volta/Ampere/Ada/Hopper/Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una metrica de cuantizacion: SQNR de 22,3 dB para el artefacto VTQ_T4 (~4,13 bits por peso). No hay datos de MMLU, HumanEval, GSM8K ni de velocidad (tokens/s) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: 12,46 GiB para `qwen3_32b_uncensored_vtq_t3.gguf`; 15,74 GiB para `qwen3_32b_uncensored_vtq_t4.gguf`; 1,23 GiB adicionales para el drafter `qwen3_32b_dflash_vtq_t4.gguf`; el companion Qwen3-0.6B tiene un tamano no disponible en la model card.
- GPUs recomendadas segun el autor: V100 16GB (T3, carga completa en VRAM con DFlash/companion) y V100 32GB o RTX 3090 24GB (T4, carga completa con DFlash).
- Compatibilidad por arquitectura CUDA: V100/Titan V (sm_70, fork VoltaXceed-Dense), Turing como T4 o 2080 Ti (sm_75, TuringXceed-Dense), Ampere A100/RTX 30 (sm_80/86), Ada RTX 40/L40S (sm_89), Hopper H100/H200/GH200 (sm_90a) y Blackwell B200/RTX 50 (sm_100a/103a/120a/121a).
- Cabe en GPU de consumo: RTX 3090 24GB puede cargar el T4 completo (15,74 GiB) con margen; GPUs consumer de 16 GB solo caben si se usa T3, con margen reducido para cache KV y activaciones.
- Opciones de despliegue: motores CUDAXceed (hub unificado y forks por arquitectura) y `voltaxceed-dense`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el uso de decodificacion especulativa (5L B=16 DFlash) se orienta a reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen3-32B-Uncensored-VTQ | 32B denso (no verificado) | No disponible | SQNR 22,3 dB en VTQ_T4; sin benchmarks | Apache 2.0 | Hugging Face (karwin7664) |
| roslein/Qwen3-32B-abliterated (base) | 32B denso | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-32B (original) | 32B denso | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-0.6B (companion) | 0,6B | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad. El drafter AICP-Labs/qwen3-32b-dflash-en-zh y el modelo base son las alternativas mas directamente relacionadas.

## Limitaciones y advertencias

- La abliteration reduce los mecanismos de rechazo: el modelo puede generar contenido que el Qwen3-32B original filtraria, con implicaciones legales y de seguridad para uso en produccion.
- Riesgo de alucinacion: al ser una edicion de pesos de un modelo denso de 32B sin datos de evaluacion publicados, no hay garantia de fidelidad en tareas factuales; la ausencia de benchmarks impide cuantificar el deterioro.
- El recuento de 32B no esta verificado por el autor, que advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el; los requisitos de VRAM deben validarse experimentalmente.
- Longitud de contexto no disponible: no se puede asumir la ventana de Qwen3-32B sin verificar la configuracion del GGUF.
- Idiomas oficialmente no declarados en los metadatos; la verificacion del autor solo cubre ingles y coreano.
- Dependencia fuerte del ecosistema CUDAXceed/VoltaXceed: no se documenta compatibilidad con motores estandar como llama.cpp u Ollama, lo que limita la portabilidad.
- La cuantizacion calibracion-free a ~4,13 bpw puede degradar la calidad frente al modelo en precision completa; el unico dato objetivo es un SQNR de 22,3 dB, insuficiente para garantizar calidad en tareas de razonamiento o codigo.
- La licencia Apache 2.0 del repo no aclara necesariamente los derechos sobre el modelo base y el modelo abliterated; conviene verificar las licencias de roslein/Qwen3-32B-abliterated y de Qwen3-32B antes de uso comercial.
- La model card contiene enlaces promocionales y de patrocinio (Vast.ai, RunPod, sponsors) que deben tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen3-32B-Uncensored-VTQ
- Modelo base: https://huggingface.co/roslein/Qwen3-32B-abliterated
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Companion: https://huggingface.co/Qwen/Qwen3-0.6B
- Motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Herramienta de cuantizacion VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud GPU: https://github.com/wjsghk7664/cudaxceed-cloud
- Perfil en X: https://x.com/CudaXceed
