# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ es un bundle GGUF de cuantizacion hibrida NVFP4 + VTQ publicado por el usuario karwin7664, derivado de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (a su vez basado en la version QAT NVFP4 oficial de Meta). Su objetivo es empaquetar un modelo de lenguaje de 30B con vision, sin censura (abliterated), de forma que quepa integramente en la VRAM de GPUs consumer Blackwell de 16 GB, como la RTX 5060 Ti 16GB o la RTX 5080, incluso bajo Windows con WDDM.

El bundle incorpora ademas un drafter DFlash-2 en NVFP4 y cache KV en INT8, con un consumo total declarado de 13,94 GiB a 4K de contexto y sin derrame a CPU o PCIe. Requiere los kernels especificos sm_120a y los motores de inferencia de la familia CUDAXceed / BlackwellXceed-Dense, desarrollados por el mismo autor, por lo que no es compatible con runtimes GGUF genericos sin adaptacion.

La relevancia practica del paquete es la combinacion de tres piezas poco habituales: un modelo de 30B con vision, una cuantizacion de 4 bits nativa de tensor cores Blackwell y un esquema de decodificacion especulativa, todo dentro de 16 GB. El proyecto lleva unas 6.000 descargas y licencia Apache 2.0, aunque no constan benchmarks propios publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense transformer con encoder de vision (50 capas), segun la model card; familia BlackwellXceed-Dense (bxd) |
| Parametros totales | 30B nominales (el nombre indica 30B; los metadatos del Hub cifran los pesos en 2.772.159.780 parametros, dato no coincidente con el nombre) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (hay mediciones de VRAM a 4K de contexto, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | Hibrida NVFP4 + VTQ 1.0 (GGUF v3), cache KV en INT8 |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 18,3 GB) |

## Arquitectura y entrenamiento

La model card describe un transformer denso con un encoder de vision de 50 capas, derivado de la release oficial QAT NVFP4 de Meta (meta-models/Muse-Glimmer-1.5-30B-NVFP4). Sobre esa base, el autor de OpenUncensored aplico una ablacion quirurgica en espacio de pesos que modifica unicamente 104 matrices `self_attn.o_proj` y `mlp.down_proj`; segun sus datos, las negativas pasan de 99/100 a 5/100 tanto con esfuerzo de razonamiento bajo como xhigh, con MMLU sin cambios (87,7% a 87,7%) y una deriva en KL de 0,017. El resto de tensores (`q/k/v/gate_proj`, `mlp.gate/up_proj`, `embed_tokens`, `lm_head`, el encoder de vision de 50 capas y las normalizaciones) permanece identico byte a byte a la release oficial, lo que preserva la compatibilidad del drafter DFlash-2 y del encoder de vision.

La cuantizacion final combina NVFP4, formato de punto flotante de 4 bits pensado para tensor cores Blackwell, con VTQ 1.0, un cuantizador vectorial de rejilla para GGUF que no requiere calibracion. El autor indica una verificacion posterior a la conversion de la atencion `o_proj` NVFP4 (52 capas) con resultado bit-exacto al 100%. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; proceden de las releases upstream, cuya informacion no se incluye en los datos disponibles. La decodificacion especulativa se realiza mediante el drafter DFlash-2 en NVFP4.

## Capacidades

- Generacion de texto en ingles, coreano y contextos multilingues.
- Capacidad de vision mediante un encoder de 50 capas, preservado intacto respecto a la release oficial.
- Modo de razonamiento con esfuerzo configurable (low y xhigh mencionados en la model card).
- Decodificacion especulativa con el drafter DFlash-2 en NVFP4, orientada a reducir latencia.
- Comportamiento sin censura (abliterated) por modulacion en matrices de atencion y MLP.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidad de audio: no disponible.

## Casos de uso

- Asistente de razonamiento local en PC con RTX 5060 Ti o RTX 5080 de 16 GB: el paquete cabe en VRAM bajo Windows WDDM (13,94 GiB a 4K) sin derrame a CPU, lo que permite ejecutar un modelo de 30B en escritorio de consumo con latencia de tensor cores Blackwell.
- Analisis de documentos con imagenes en local: el encoder de vision de 50 capas se mantiene identico a la release oficial, de modo que OCR, extraccion de tablas y descripcion de capturas pueden ejecutarse sin salida de datos a la nube.
- Generacion de texto y codigo con trazas de razonamiento: el modo xhigh permite tareas que requieren cadenas de pensamiento largas, mientras que low reduce el coste en consultas simples; requiere ajuste de esfuerzo por aplicacion.
- Prototipado de investigacion sobre modelos sin censura: el esquema de modificacion de 104 matrices es reproducible y verificable tensor a tensor frente a la release QAT, lo que facilita estudiar el efecto de la ablacion con arneses reproducibles (con MMLU y KL documentados).
- Desarrollo y evaluacion de decodificacion especulativa: el bundle incluye el drafter DFlash-2 NVFP4 y es un caso de estudio de convivencia de un modelo base de 30B y un drafter en 16 GB junto a cache KV INT8.
- Inferencia cuantizada en servidores Blackwell (B200, RTX PRO 6000, DGX Spark) con los forks BlackwellXceed-Dense o BlackwellXceed: permite validar el mismo checkpoint en hardware de datacenter con kernels sm_100a, sm_103a y sm_121a.
- Demo o nucleo de aplicaciones de chat interactivo: la combinacion texto y vision en local, sin censura y con razonamiento configurable, encaja en prototipos de asistencia conversacional en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de evaluacion proporcionada por el autor upstream es MMLU 87,7%, sin cambios antes y despues de la ablacion; no se ofrecen tablas comparativas propias del bundle ni cifras de latencia o tokens por segundo.

## Requisitos de hardware

- VRAM estimada: 13,94 GiB totales a 4K de contexto, incluyendo modelo de 30B, drafter DFlash-2 NVFP4 y cache KV INT8, con 0% de derrame a CPU y PCIe segun la model card; rango disponible en Windows WDDM de 14,0 a 14,5 GiB.
- GPUs objetivo principales: RTX 5060 Ti 16GB y RTX 5080 16GB (Blackwell, sm_120a) con Windows WDDM.
- GPUs compatibles por fork: RTX 40, L40S y RTX 6000 Ada (AdaXceed-Dense, puente NVFP4 a FP8); H100, H200 y GH200 (HopperXceed-Dense, W4A8-FP8 WGMMA); B200, B300 Ultra, RTX PRO 6000 y DGX Spark (BlackwellXceed-Dense y BlackwellXceed, sm_100a a sm_121a).
- Consumo en GPUs consumer: si cabe, en GPUs de 16 GB o mas de esa arquitectura; no es compatible de forma nativa con GPUs que no sean Blackwell o que no se ejecuten mediante los forks con puente a FP8.
- Motores de despliegue: CUDAXceed o los forks denominados Xceed (BlackwellXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI; el formato GGUF v3 con cuantizacion hibrida NVFP4 + VTQ no es el formato estandar GGUF de llama.cpp.
- Latencia y throughput: no disponibles cifras absolutas; el drafter especulativo DFlash-2 apunta a reducir la latencia, pero no se publican mediciones.
- Requisitos adicionales: el kernel compilado debe incluir sm_120a; se recomienda CUDAXceed v1.1.0 segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion y formato | Licencia | Compatibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | 30B nominales (metadatos del Hub: 2,772 mil millones) | No disponible | NVFP4 + VTQ, GGUF hibrido | apache-2.0 | CUDAXceed / forks Blackwell | No disponible |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B nominales | No disponible | Peso sin cuantizar, safetensors (no confirmado) | No indicada | Runtimes estandar que carguen el formato original | MMLU 87,7% (segun model card) |
| melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B nominales | No disponible | NVFP4 | No indicada | Motores con soporte NVFP4 cuantizado | No disponible |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B nominales | No disponible | NVFP4 (QAT oficial) | No indicada | Motores con soporte NVFP4 cuantizado | No disponible |

No se dispone de datos publicados que permitan comparar frente a otros modelos de un tamano similar; la informacion disponible solo cubre la cadena de derivacion propia del modelo.

## Limitaciones y advertencias

- El checkpoint esta modificado para eliminar negativas (abliterated): el propio autor describe una reduccion de negativas de 99/100 a 5/100 en esfuerzo bajo y xhigh. Es un modelo sin censura, con el riesgo asociado de generar contenido peligroso o inapropiado en produccion sin filtros adicionales.
- Riesgo de alucinacion: inherente a un modelo de lenguaje de 30B; no hay evaluaciones propias del bundle.
- Discrepancia de datos: los metadatos del Hub cifran los pesos en 2.772.159.780 parametros mientras el nombre y la model card indican 30B; conviene verificar la carga real antes de dimensionar infraestructura.
- Compatibilidad restringida: requiere kernels sm_120a (o los forks con puente a FP8 para Ada y Hopper) y el ecosistema de motores CUDAXceed/BlackwellXceed-Dense; no se confirma compatibilidad con llama.cpp, Ollama, vLLM ni TGI, ni soporte nativo en Apple Silicon o CPU.
- Idioma: la model card vincula espanol como no listado explicitamente; se declaran ingles, coreano y multilingue, sin garantias de calidad en castellano.
- Ventana de contexto: no se publica longitud maxima; las mediciones de VRAM solo cubren 4K, por lo que contextos mayores pueden exceder el presupuesto de 16 GB y provocar derrame a CPU o fallos bajo WDDM.
- Licencia: apache-2.0 para el paquete segun los metadatos, pero se desconocen las licencias de los modelos base (OpenUncensored, melkorvp y meta-models) y si imponen condiciones adicionales; debe verificarse antes de un uso comercial.
- Cadena de custodia y confianza: el modelo base y el cuantizador proceden de usuarios independientes; los datos de verificacion bit-exacta son afirmaciones del autor, no comprobaciones externas.
- Autenticidad y vigencia: la fecha de creacion y actualizacion es diciembre de 2026, coherente con la fecha actual; las menciones a "Meta" y "sm_120a" deben tratarse como declaraciones del autor hasta verificacion independiente.
- Dependencia de un ecosistema en desarrollo activo: la model card referencia CUDAXceed v1.1.0 y varios forks con estatus "primary" o "compatible"; actualizaciones del motor pueden alterar el comportamiento del bundle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Version NVFP4 con ablacion: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Release QAT oficial NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Repositorio BlackwellXceed (fork MoE): https://github.com/wjsghk7664/BlackwellXceed
- Simulador de configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla de despliegue en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FBX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- Plantilla en RunPod: https://runpod.io?ref=f5b5tjov
- Plantilla y comprobacion de hardware: https://github.com/wjsghk7664/cudaxceed-cloud
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- README en coreano: README.ko.md (en el repositorio del modelo)
