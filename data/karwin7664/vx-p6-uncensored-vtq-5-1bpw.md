# karwin7664/VX-P6-Uncensored-VTQ-5.1bpw

## Resumen
VX-P6-Uncensored-VTQ-5.1bpw es una cuantizacion GGUF v3 realizada con el metodo VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen3.8-Flash-Next de Qwen. La publica el usuario karwin7664 dentro del ecosistema VoltaXceed/CUDAXceed, orientado a ejecutar modelos MoE en GPUs NVIDIA Volta (Tesla V100 y Titan V, arquitectura sm_70).

El modelo resuelve un problema concreto: la inferencia eficiente de un MoE de gran tamano (176.943.899.520 parametros totales en 48 capas) sobre hardware Volta, mediante bloques GGUF de 128 elementos directamente alineados con las instrucciones HMMA mma.sync.aligned.m8n8k4, sin necesidad de calibracion (zero-imatrix) y con decodificacion especulativa integrada mediante un drafter mtp.vxd de 1,89 GB.

Es relevante porque demuestra una ruta de cuantizacion calibracion-free a 5,26 bits por peso (82,73 GB en shards de GPU + 28,80 GB de PLE en RAM) que hace viable un modelo de casi 177.000 millones de parametros en configuraciones de 96 GB de VRAM (6x V100-16GB o 3x V100-32GB), algo que con cuantizaciones convencionales resulta mucho mas costoso en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4exp (48 capas), transformer con router BF16 y proyecciones densas Q8_0 |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 (VTQ_T5 en gate/up y down de expertos MoE enrutados), Q8_0 lossless en proyecciones densas, BF16 en router, IQ4_NL en PLE residente en RAM |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-license-1.0 (otra) |
| Formato de pesos | GGUF v3 con tipos nativos VTQ_T2..VTQ_T5 (ids 64..69), shards de 82,73 GB + PLE de 28,80 GB + mtp.vxd de 1,89 GB |

## Arquitectura y entrenamiento
El modelo base es Qwen3.8-Flash-Next (arquitectura qwen4exp, 48 capas) en su variante Uncensored publicada por orcarouter. Esta build concreta aplica una receta VTQ 1.0 calibracion-free: los expertos MoE enrutados usan VTQ_T5 tanto en las proyecciones gate/up como en down, con un SQNR declarado de 28,37 / 28,37 dB; las proyecciones densas se mantienen en Q8_0 sin perdida y el router en BF16.

La innovacion tecnica principal es el diseno Direct-HMMA para sm_70: los bloques GGUF de 128 elementos se reorganizan en tiempo de carga mediante memcpy O(1) en super-tiles Quadpair [M=8 x K=128] compatibles con mma.sync.aligned.m8n8k4, eliminando staging en memoria compartida (0 B de SMEM), barreras de warp, IMUL de 32 bits y planos residuales xsum (residuo central exacto 0.0f en Direct-HMMA 0x6000). Ademas, incorpora un drafter universal mtp.vxd para decodificacion especulativa con vocabulario de borrador de 64K (qwen38fn_vocab64k_ids.txt y qwen38fn_popularity.txt), y es compatible con drafters auxiliares "4+1" (karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3).

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base uso RLHF o DPO. La naturaleza "Uncensored" proviene de la variante de orcarouter, pero no se detallan los metodos de ajuste empleados.

## Capacidades
- Generacion de texto conversacional multi-turno (pipeline_tag: text-generation, conversational).
- Razonamiento y generacion de codigo y matematicas: la model card no detalla capacidades especificas mas alla de las etiquetas, que incluyen MoE y decodificacion especulativa con MTP.
- Soporte multilingue limitado a ingles, coreano y chino (en, ko, zh).
- Decodificacion especulativa nativa mediante mtp.vxd y drafters auxiliares 4+1, como mecanismo de aceleracion de inferencia.
- Modo sin censura (uncensored): ausencia de capas de rechazo en el ajuste, segun la model card.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se declaran capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso
- Inferencia de un MoE de 177.000 millones de parametros en clústeres Volta heredados: la arquitectura Direct-HMMA sm_70 permite ejecutar el modelo en 6x V100-16GB o 3x V100-32GB (96 GB de VRAM) con el PLE en 28,80 GB de RAM, evitando migrar a Ampere o Hopper.
- Generacion conversacional en ingles, coreano y chino: el modelo esta orientado a casos de uso text-generation y conversacional, con decodificacion especulativa que reduce la latencia por token cuando se usa junto a mtp.vxd.
- Experimentacion con modelos sin censura: la variante Uncensored de orcarouter permite investigar comportamiento del modelo sin capas de rechazo, util en estudios de seguridad y alineamiento.
- Benchmarks comparativos de cuantizacion: con SQNR declarado de 28,37 dB y receta calibracion-free, es un caso practico para evaluar la degradacion de calidad a 5,26 bpw frente a cuantizaciones calibradas.
- Investigacion sobre decodificacion especulativa con MTP: el drafter mtp.vxd y los drafters auxiliares 4+1 permiten medir ganancias de throughput en arquitecturas MoE.
- Desarrollo y validacion del toolchain VTQ/CUDAXceed: el repositorio incluye el cuantizador VTQ 1.0 y los motores de inferencia CUDAXceed, por lo que el modelo sirve como artefacto de prueba de la cadena completa.
- Aplicaciones con restricciones de memoria: el diseno de PLE residente en RAM + shards de GPU permite evaluar esquemas de offload de embeddings y routers en entornos con VRAM justa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente publica metricas de cuantizacion: SQNR de 28,37 / 28,37 dB para gate/up y down en expertos MoE, 82,73 GB de shards GPU a 5,26 bpw, 28,80 GB de PLE IQ4_NL en RAM y 1,89 GB del drafter mtp.vxd. No hay mediciones de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware
- VRAM recomendada: 96 GB en configuracion "near-lossless flagship" (6x V100-16GB o 3x V100-32GB), sin contar los 28,80 GB de PLE que residen en RAM del sistema.
- Memoria RAM: al menos 28,80 GB adicionales para el PLE en IQ4_NL y los archivos del drafter y vocabularios.
- GPU soportadas: Volta sm_70 como objetivo primario (V100, Titan V); por compatibilidad, Turing sm_75, Ampere sm_80/86, Ada sm_89, Hopper sm_90a y Blackwell sm_100a/103a/120a/121a mediante los forks de CUDAXceed.
- No cabe en GPUs de consumo: el peso en GPU es de 82,73 GB, por lo que no es ejecutable en RTX 4090 (24 GB) ni en tarjetas de 48 GB sin un esquema de offload adicional no detallado.
- Motores de despliegue: CUDAXceed como hub unificado y VoltaXceed como fork primario nativo. Requiere soporte de tipos GGUF nativos VTQ_T2..VTQ_T5 (ids 64..69); no se confirma compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Decodificacion especulativa: usar mtp.vxd o los drafters auxiliares (karwin7664/vx-p6-ko-dmtp, karwin7664/vx-p6-ko-dflash2-gen3) a traves de la ruta Q8_0 de embedding/head en VoltaXceed.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-VTQ-5.1bpw (este) | 176.943.899.520 totales | no disponible | VTQ 1.0 5,26 bpw + IQ4_NL PLE | qwen-community-license-1.0 | HF, 1485 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | pesos completos (no cuantizado) | no disponible | HF |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | pesos completos / formato sin detallar | no disponible | HF |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | GGUF estandar (tipos no VTQ) | no disponible | HF |

La diferencia clave frente a las otras tres referencias es el formato VTQ 1.0 y la optimizacion para sm_70: las builds de mradermacher no usan los tipos VTQ nativos de GGUF v3, por lo que no aprovechan la ruta Direct-HMMA.

## Limitaciones y advertencias
- Sesgos conocidos: no se documenta ningun analisis de sesgo; al tratarse de una version sin censura, la probabilidad de respuestas inapropiadas o sesgadas aumenta.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; los modelos sin ajuste de seguridad no tienen controles de rechazo que filtren afirmaciones no verificadas.
- Idiomas limitados a en, ko y zh: no hay soporte declarado para castellano, y el rendimiento en otros idiomas no esta medido.
- Restricciones de licencia: qwen-community-license-1.0 (etiqueta "other"); es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- Dependencia de un motor no estandar: el modelo requiere CUDAXceed o sus forks, con soporte para los tipos GGUF VTQ_T2..VTQ_T5 (ids 64..69); otros motores como llama.cpp, Ollama o vLLM no han sido validados.
- Hardware especifico: el diseno Direct-HMMA esta optimizado para sm_70; en otras arquitecturas se ejecutara en modo compatible o portable, con rendimiento no documentado.
- Memoria: requiere 82,73 GB en GPU mas 28,80 GB de RAM, lo que limita el despliegue a equipos de servidor.
- Sin datos de contexto: no se especifica la longitud maxima de contexto, lo que impide planificarla en aplicaciones de contexto largo.
- Licencia del modelo base y de la variante Uncensored no documentada de forma independiente en los metadatos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-VTQ-5.1bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantizacion GGUF alternativa: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Repositorio TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Repositorio AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Repositorio AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Repositorio HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Repositorio BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador VTQ: https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
