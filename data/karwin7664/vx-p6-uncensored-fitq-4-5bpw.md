# karwin7664/VX-P6-Uncensored-FITQ-4.5bpw

## Resumen

VX-P6-Uncensored-FITQ-4.5bpw es una cuantizacion GGUF de tipo FITQ-128 (Hadamard-trellis, sin calibracion) del modelo Qwen3.8-Flash-Next-Uncensored, un modelo MoE de 176.943.899.520 parametros totales derivado de la arquitectura qwen4exp de Qwen. La publica el usuario karwin7664 bajo el ecosistema CUDAXceed/VoltaXceed, un conjunto de motores de inferencia personalizados orientados a GPUs NVIDIA Volta (V100) y otras arquitecturas. El modelo conserva el pipeline de text-generation del modelo base, con un vocabulario declarado en en, ko y zh, y una variante "uncensored" que elimina parte de las restricciones de rechazo del modelo original.

Su relevancia radica en tres factores: primero, el modelo base es un MoE de gran escala con capacidades esperadas de razonamiento y codigo; segundo, la cuantizacion FITQ-128 reduce el peso a 4,62 bpw con una fidelidad declarada de KL_mean = 0.00569 frente a Q8_0; y tercero, el autor suministra un drafter MTP (`mtp.vxd`) para decodificacion especulativa, lo que permite ejecutar un modelo de este tamano en conjuntos de 5 a 6 V100 de 16 GB o 3 V100 de 32 GB (80-96 GB de VRAM). La ficha se basa en la informacion publicada en la model card y en los metadatos del Hub.

**Advertencia importante:** el modelo utiliza tipos de tensor GGUF propietarios (`FITQ_T2..FITQ_T5`, ids 58..63) que solo decodifica VoltaXceed; no funciona con `llama.cpp` estandar. Para ese caso, el autor ofrece una variante compatible (`VX-P6-Uncensored-T4-IQ4XS-IQ4NL`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4exp), segun tags del modelo base Qwen/Qwen3.8-Flash-Next; detalles de capas no disponibles |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128: FITQ_T4 (gate/up), FITQ_T5 (down), Q8_0 sin perdidas en proyecciones densas, BF16 en router; PLE en IQ4_NL; 4,62 bpw efectivos |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (license_name: qwen-community-1.0, license: other) |
| Formato de pesos | GGUF con tipos de tensor propietarios FITQ_T2..FITQ_T5 (ids 58..63) |

Datos adicionales de los metadatos del Hub: tamano del repositorio 103,4 GB; descargas 1465; tags relevantes: gguf, fitq, fitq-128, quantized, uncensored, moe, qwen4exp, speculative-decoding, mtp, volta, v100, endpoints_compatible, conversational.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es, segun los tags del propio repositorio (moe, qwen4exp), una arquitectura de mezcla de expertos de la familia Qwen. Los metadatos del Hub indican 176.943.899.520 parametros totales, pero no se publica el numero de parametros activos por token, el numero de expertos, el numero de capas ni la longitud de contexto. Tampoco se describe en la model card el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Lo que si se indica es que procede de una version "uncensored" del modelo base, elaborada por orcarouter, y de su correspondiente GGUF de mradermacher; el autor de esta ficha no detalla el procedimiento empleado para la variante uncensored.

La innovacion tecnica principal de esta publicacion es la cuantizacion FITQ-128 "calibration-free", que el autor describe como Hadamard-trellis y sin uso de dataset de calibracion ni imatrix. La receta concreta es: FITQ_T4 en las proyecciones gate y up, FITQ_T5 en las proyecciones down, Q8_0 sin perdidas en las proyecciones densas restantes y BF16 en el router, con un SQNR declarado de 22,24 / 27,95 dB. La fidelidad frente a la referencia Q8_0 en 307 posiciones se reporta como KL_mean = 0,00569, KL_med = 0,00008 y argmax = 301/307 (98,0%). Ademas, el repo incluye un drafter universal `mtp.vxd` (1,89 GB) para decodificacion especulativa, y admite drafters auxiliares 4+1 del mismo autor (`vx-p6-ko-dmtp` y `vx-p6-ko-dflash2-gen3`) mediante el soporte Q8_0 de embedding y head de VoltaXceed.

## Capacidades

- Generacion de texto conversacional en ingles, coreano y chino (los tres idiomas declarados).
- Razonamiento y generacion de codigo: capacidades esperables de un MoE de 176.000 millones de parametros de la familia Qwen, aunque no se documentan resultados que las cuantifiquen.
- Modo "uncensored": el modelo base es la variante de orcarouter, por lo que se espera una reduccion de los rechazos del modelo original en consultas delicadas.
- Decodificacion especulativa: soporte integrado via `mtp.vxd` (drafter universal incluido) y drafters 4+1 opcionales, pensado para acelerar la generacion en VoltaXceed.
- Compatible con endpoints: el repo lleva el tag `endpoints_compatible`.
- Tool calling / function calling: no disponible en la informacion publicada.
- Capacidades multimodales (vision, audio): no disponibles; la pipeline es text-generation.
- Agentes y razonamiento multi-paso: no disponible en la informacion publicada.

## Casos de uso

- **Ejecucion de un MoE de gran escala en flotas V100**: el caso de uso principal del repo es servir el modelo en 5 V100 de 16 GB o 3 V100 de 32 GB (80-96 GB de VRAM) con VoltaXceed; la cuantizacion de 4,62 bpw y el drafter `mtp.vxd` estan disenados para hacer rentable hardware Volta ya amortizado. El autor reporta 93,87 tok/s con lote concurrente de 8 y PP-5, 0 misses, aunque la frase queda truncada en la informacion disponible.
- **Generacion de texto en ingles, coreano y chino**: el modelo declara esos tres idiomas y el drafter adicional `vx-p6-ko-dmtp` esta orientado al coreano, lo que sugiere un uso previsto de servicio multilingue en esas tres lenguas con una infrestructura comun.
- **Asistentes conversacionales sin rechazos excesivos**: el modelo base "uncensored" es adecuado para asistencia en dominios donde el modelo original rechaza peticiones legitimas (seguridad ofensiva autorizada, ficcion sensible, etc.), siempre teniendo en cuenta las limitaciones de la licencia comunitaria.
- **Integracion en endpoints compatibles**: el tag `endpoints_compatible` indica que puede desplegarse tras un servidor de inferencia con API compatible con el formato del Hub, util para entornos internos que ya hablan ese protocolo.
- **Investigacion en cuantizacion**: el repositorio expone una receta reproducible (FITQ_T4/T5, Q8_0 denso, BF16 router, zero-imatrix) y metricas KL frente a Q8_0, lo que lo convierte en material de referencia para investigar cuantizaciones trellis sin calibracion y su impacto en MoE.
- **Benchmarking de decodificacion especulativa en Volta**: el repo incluye el drafter `mtp.vxd` y referencias a dos drafters ko adicionales; es un banco de pruebas para medir la mejora de throughput de la decodificacion especulativa en V100.
- **Prototipos en entornos con VRAM limitada y gran concentracion de modelo**: la separacion de 72,66 GB de shards GPU y 28,80 GB de PLE en RAM (IQ4_NL) permite ejecutar el modelo usando memoria del sistema para una parte de los expertos, algo util en estaciones con poca VRAM agregada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos publicados son metricas de fidelidad de cuantizacion y de throughput, recogidos aqui tal como aparecen en la model card.

| Metrica | Valor |
|---|---|
| KL_mean frente a Q8_0 | 0,00569 |
| KL_med frente a Q8_0 | 0,00008 |
| Argmax coincidente | 301/307 (98,0%) |
| SQNR (FITQ_T4 / FITQ_T5) | 22,24 / 27,95 dB |
| Throughput (5x V100-16GB, PP-5, R=8, 0 misses) | 93,87 tok/s (dato truncado en la informacion disponible) |
| Tarea benchmark (MMLU, HumanEval, GSM8K...) | no disponible |

## Requisitos de hardware

- **VRAM para inferencia**: 80-96 GB en GPU segun el autor, repartidos en 72,66 GB de shards de nucleo (4,62 bpw) a los que se suman 28,80 GB de PLE en RAM del sistema (IQ4_NL). Configuraciones validadas: 5x V100-16GB, 6x V100-16GB, 3x V100-32GB.
- **GPU objetivo**: prioridad Volta (V100 con `sm_70`, Titan V) con VoltaXceed; tambien soportado por los forks CUDAXceed para Ampere (`sm_80/86`), Turing (`sm_75`), Hopper (`sm_90a`), Ada (`sm_89`) y Blackwell (`sm_100a/103a` portable y `sm_120a/121a` nativa), siempre que se disponga de la VRAM indicada.
- **Cabida en consumer GPU**: no cabe completa en una GPU consumer; en RTX 4090 (24 GB) solo seria viable en configuracion multi-GPU muy fragmentada y fuera de las configuraciones validadas por el autor. El autor no menciona pruebas en consumer.
- **Opciones de despliegue**: VoltaXceed (obligatorio para los tipos FITQ_T2..FITQ_T5), CUDAXceed como hub unificado y forks por arquitectura. No compatible con `llama.cpp` upstream; para ese caso existe la variante `VX-P6-Uncensored-T4-IQ4XS-IQ4NL` del mismo autor.
- **Latencia y throughput**: 93,87 tok/s con R=8 y PP-5 en 5x V100-16GB (dato principal unico disponible; el valor puede estar truncado). La decodificacion especulativa via `mtp.vxd` esta pensada para mejorar ese throughput.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.5bpw | 176.943.899.520 | no disponible | solo fidelidad de cuantizacion (KL_mean 0,00569) y 93,87 tok/s en 5x V100-16GB | qwen-community-1.0 | GGUF con tipos FITQ propietarios, solo VoltaXceed/CUDAXceed |
| karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | no disponible | no disponible | GGUF compatible con `llama.cpp` |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base de esta cuantizacion) |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen community | Hugging Face (modelo origen) |

No se dispone de datos de parametros activos, contexto ni benchmarks de ninguno de los comparadores en la informacion proporcionada; la comparativa se limita a lo declarado en los metadatos.

## Limitaciones y advertencias

- **Solo VoltaXceed/CUDAXceed**: los tipos de tensor FITQ_T2..FITQ_T5 son propietarios; `llama.cpp` upstream no los decodifica. Un usuario que intente cargar este repo con herramientas estandar no podra ejecutarlo.
- **Requisito de hardware inusual**: 80-96 GB de VRAM y una receta multi-GPU (PP-5, R=8) que asume V100; no es un modelo de escritorio ni de un solo acelerador consumer.
- **Modelo "uncensored"**: se deriva de una variante sin censura de orcarouter; es esperable una mayor tendencia a responder a peticiones sensibles. El operador debe aplicar sus propios filtros o politicas de uso si el despliegue lo requiere.
- **Tokens de contexto no documentados**: la model card no publica la longitud de contexto, por lo que no se puede garantizar su adecuacion a tareas de contexto largo.
- **Idiomas limitados**: solo se declaran en, ko y zh; no se garantiza calidad en castellano ni en otras lenguas.
- **Licencia comunitaria**: `qwen-community-1.0` (license: other) puede imponer restricciones de uso comercial o de distribucion; hay que revisar el fichero LICENSE antes de desplegar en produccion.
- **Datos de calidad de tareas ausentes**: no hay MMLU, HumanEval ni GSM8K publicados; las metricas KL frente a Q8_0 son sobre 307 posiciones, una muestra pequena que no sustituye a una evaluacion de tareas.
- **Riesgo de alucinacion**: no evaluado ni documentado.
- **Dato de throughput truncado**: la cifra 93,87 tok/s aparece sin cierre completo en la informacion disponible; debe tomarse con cautela hasta verificarla en la model card original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter ko MTP: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter ko DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Paper asociado: no disponible
