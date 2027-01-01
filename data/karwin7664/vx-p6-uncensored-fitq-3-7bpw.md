# karwin7664/VX-P6-Uncensored-FITQ-3.7bpw

## Resumen
VX-P6-Uncensored-FITQ-3.7bpw es una cuantizacion GGUF de 3,82 bits por peso (bpw) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, a su vez derivado de Qwen/Qwen3.8-Flash-Next. El modelo base tiene una arquitectura MoE (mezcla de expertos) con 176.943.899.520 parametros totales histericos y una ventana de contexto que no se ha especificado en la informacion disponible. La version cuantizada ha sido preparada por el autor de Hugging Face `karwin7664` mediante el metodo propietario FITQ-128 Hadamard-trellis, sin calibracion, para ejecutarse en GPUs NVIDIA Volta (V100).

La relevancia de esta ficha reside en que permite desplegar un modelo MoE de ~177.000 millones de parametros en entornos de 64-80 GB de VRAM (cuatro V100 de 16 GB o dos V100 de 32 GB) gracias a la cuantizacion a 3,82 bpw y a la separacion de los embeddings PLE en memoria RAM (28,80 GB en formato IQ4_NL). El repositorio ocupa 90,8 GB e incluye un drafter universal `mtp.vxd` de 1,89 GB para decodificacion especulativa.

La licencia es `qwen-community-1.0` (etiqueta `other`), los idiomas soportados son ingles, coreano y chino, y el motor de inferencia nativo es VoltaXceed (fork de CUDAXceed), ya que `llama.cpp` estandar no decodifica los tipos de tensor FITQ-128. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), tag `qwen4exp`, con drafter `mtp` para decodificacion especulativa |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ_T3P5 (FITQ-128 Hadamard-trellis, 3,82 bpw) para `gate`/`up`/`down`; capas densas en Q8_0 sin perdida; router en BF16 (SQNR 19,18 dB); PLE en IQ4_NL residente en RAM |
| Idiomas soportados | ingles (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-1.0 (`other`) |
| Formato de pesos | GGUF con tipos de tensor FITQ_T2..FITQ_T5 (ids 58..63) y `Bundled Drafter` `mtp.vxd`; no compatible con `llama.cpp` estandar |

## Arquitectura y entrenamiento
El modelo base, Qwen3.8-Flash-Next, es un transformer MoE etiquetado como `qwen4exp` en el Hub. La informacion disponible no detalla el numero de capas, el numero de expertos ni los datos de entrenamiento (tokens, composicion del corpus, RLHF o DPO). Si se indica que existe una variante "uncensored" en la cadena de derivacion (orcarouter/Qwen3.8-Flash-Next-Uncensored), pero no se especifica el procedimiento de eliminacion de restricciones.

La innovacion tecnica principal de esta version es la cuantizacion FITQ-128 Hadamard-trellis, descrita por el autor como "calibration-free (zero-imatrix)" y aplicada con receta FITQ_T3P5 sobre las matrices `gate`, `up` y `down` de los expertos. El weighted average queda en 3,82 bpw; las proyecciones densas y el router se mantienen en Q8_0 y BF16 respectivamente para preservar precision. Ademas, el repositorio incluye un drafter universal `mtp.vxd` (multi-token prediction) de 1,89 GB que permite decodificacion especulativa, y es compatible con drafters auxiliares `4+1` publicados por el mismo autor (`karwin7664/vx-p6-ko-dmtp` y `karwin7664/vx-p6-ko-dflash2-gen3`) mediante el soporte Q8_0 de embeddings y cabeza en VoltaXceed.

## Capacidades
- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento, codigo y matematicas: no se documenta explicitamente en la model card, por lo que no se puede confirmar un rendimiento concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: ingles, coreano y chino.
- Modo "uncensored": la variante base (orcarouter) suprime algunas restricciones de contenido, aunque no se detallan los criterios exactos.
- Decodificacion especulativa mediante drafter MTP incluido (`mtp.vxd`) y drafters auxiliares opcionales.
- Ejecucion nativa en GPUs NVIDIA Volta via VoltaXceed (y forks compatibles: AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed, CUDAXceed hub).
- Compatible con `endpoints_compatible` segun los tags del Hub.

## Casos de uso
- Despliegue de un MoE de ~177.000 millones de parametros en infraestructura Volta de 64-80 GB: usando 4x V100-16GB o 2x V100-32GB con VoltaXceed, se obtiene un modelo de gran tamano por debajo del umbral habitual de despliegue (que requeriria ~177 GB en bf16). Adecuado para entornos con hardware heredado pero amplio en VRAM.
- Atencion al cliente multilingue (en/ko/zh): el modelo soporta tres idiomas asiaticos y anglosajones; el PLE en RAM permite mantener el nucleo en VRAM y cargar los embeddings dinamicamente, reduciendo la presion sobre la memoria de video.
- Generacion de texto en produccion con decodificacion especulativa: el drafter `mtp.vxd` de 1,89 GB acelera la inferencia en tareas de generacion larga, donde la decodificacion especulativa suele aportar mejoras de throughput notables.
- Investigacion en tecnicas de cuantizacion: el metodo FITQ-128 Hadamard-trellis sin calibracion (zero-imatrix) sirve como referencia para estudiar cuantizacion post-entrenamiento en modelos MoE y su impacto en la calidad (SQNR de referencia: 19,18 dB en el router).
- Entornos de evaluacion comparativa de cuantizaciones: el repositorio ofrece una alternativa de 3,82 bpw frente al tier T4-IQ4XS-IQ4NL (compatible con `llama.cpp`), permitiendo comparar calidad y velocidad entre metodos.
- Despliegue en la nube con un solo clic en Vast.ai o RunPod (plantilla incluida en la model card) para experimentacion rapida con GPU Volta sin aprovisionamiento manual.
- Uso con drafters auxiliares especificos de coreano (`vx-p6-ko-dmtp`, `vx-p6-ko-dflash2-gen3`) para tareas de generacion en coreano con mayor velocidad de decodificacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 64-80 GB en total. La model card indica `4x V100-16GB` (carga completa), `2x V100-32GB` o `5x V100-16GB`. Los 60,08 GB de shards GPU se complementan con 28,80 GB de PLE en RAM (formato IQ4_NL).
- GPU recomendadas: NVIDIA Volta (V100, Titan V) como objetivo nativo del fork VoltaXceed; tambien compatibles con Ampere (A100, RTX 30), Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ada (RTX 40, L40S), Hopper (H100, H200, GH200) y Blackwell (B200, RTX 50, DGX Spark) via los forks correspondientes de CUDAXceed.
- Consumer GPU: no cabe de forma completa en GPUs de consumo (RTX 4090 con 24 GB no alcanza los 64 GB minimos); solo seria posible con descarga parcial a RAM/offload a traves de los forks de CUDAXceed, con la consiguiente penalizacion de latencia.
- Opciones de despliegue: VoltaXceed (`>= v0.1.8`, rama `feat/qfn-fitq-2p5-4p5`), CUDAXceed hub y forks (AmpereXceed, TuringXceed, HopperXceed, AdaXceed, BlackwellXceed). No compatible con `llama.cpp` estandar (no soporta tipos de tensor FITQ_T2..T5). Compatible con plantillas de nube Vast.ai y RunPod incluidas en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad de motor |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-3.7bpw (este) | ~177B MoE (total) | no disponible | GGUF FITQ-128 (3,82 bpw), 90,8 GB repo | qwen-community-1.0 | VoltaXceed / CUDAXceed (no `llama.cpp`) |
| karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | GGUF IQ4_XS / IQ4_NL | qwen-community-1.0 | `llama.cpp` estandar y CUDAXceed |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF (formato estandar) | qwen-community-1.0 | `llama.cpp` estandar |
| Qwen/Qwen3.8-Flash-Next (base) | ~177B MoE (heredado) | no disponible | safetensors (presumible) | qwen-community-1.0 | vLLM/TGI/servidores CUDA estandar |

Nota: los datos de contexto, parametros activos y rendimiento de los modelos comparables no se han publicado en la informacion disponible; la tabla se limita a datos confirmados en el Hub y la model card.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan. El modelo base es de Qwen (web/ingles/coreano/chino); la variante "uncensored" puede aumentar la probabilidad de contenido sesgado, toxico o inapropiado en produccion.
- Riesgo de alucinacion: no cuantificado. La cuantizacion a 3,82 bpw puede degradar la precision en tareas de razonamiento largo o generacion de codigo complejo en comparacion con el modelo en bf16, aunque el autor no aporta cifras.
- Limitaciones de contexto o idioma: solo se confirman ingles, coreano y chino (sin castellano declarado). La longitud de contexto no esta documentada, por lo que no se puede garantizar conversaciones multi-turno largas.
- Restricciones de licencia: licencia `qwen-community-1.0`, que impone condiciones comunitarias (consultar `LICENSE` del repositorio). No es una licencia permisiva tipo Apache 2.0; verificar el texto antes de uso comercial. Los tags del Hub indican `other`, coherente con la licencia comunitaria personalizada.
- Dependencia de motor propietario: FITQ_T2..FITQ_T5 (ids 58..63) solo se decodifican nativamente en VoltaXceed y forks de CUDAXceed. `llama.cpp` estandar fallara al cargar el modelo. Para entornos con `llama.cpp` hay que usar el tier T4-IQ4XS-IQ4NL.
- Requisitos de RAM: los PLE (28,80 GB en IQ4_NL) residen en RAM, ademas de los 60,08 GB de shards GPU. Es necesario contar con al menos ~90,8 GB entre VRAM y RAM (mas overhead del sistema y del drafter de 1,89 GB).
- Proyecto de autor unico (`karwin7664`) con 0 likes y ecosistema de forks (CUDAXceed, VoltaXceed, etc.) no auditado de forma independiente; no se han encontrado benchmarks de terceros que validen las cifras de SQNR ni el rendimiento real.
- El banner de la model card incluye enlaces de afiliado (Vast.ai, RunPod, sponsor). No afectan a la licencia ni a la funcionalidad, pero conviene tenerlos en cuenta al evaluar el origen del modelo.
- No hay informacion sobre tool calling, function calling ni modo de razonamiento explicito. No asumir estas capacidades en produccion sin validacion previa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura (orcarouter): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Variante GGUF de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con `llama.cpp`: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar MTP: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Resto de forks CUDAXceed: https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Vast.ai (plantilla con ID de modelo): https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-P6-Uncensored-FITQ-3.7bpw
- RunPod: https://runpod.io?ref=f5b5tjov
