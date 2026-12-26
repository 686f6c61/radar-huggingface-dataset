# karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ

## Resumen

BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ es una distribucion GGUF cuantizada en formato hibrido NVFP4 + VTQ del modelo Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664. Derivado del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (a su vez construido sobre el QAT oficial de Meta, meta-models/Muse-Glimmer-1.5-30B-NVFP4), el modelo combina una ablacion de rechazos (uncensored/abliterated) con una cuantizacion de 4 bits optimizada para GPUs Blackwell de consumo con 16 GB de VRAM.

El paquete incluye tres ficheros GGUF: el modelo principal (12,50 GiB, con atencion, LM head y embeddings en NVFP4 bit-exacto y las capas FFN en VTQ_T3P5 de 3,85 bpw efectivos), un drafter especulativo DFlash-2 NVFP4 de 5 capas (1,65 GiB) y una variante compacta VTQ_T3 del drafter (1,24 GiB) orientada a Windows WDDM. El objetivo declarado es encajar el modelo de 30B completo mas el drafter y la cache KV INT8 dentro de VRAM (13,94 GiB a 4K de contexto) en tarjetas como la RTX 5060 Ti 16GB o la RTX 5080 16GB, sin derrame a CPU ni PCIe.

Su relevancia radica en que es una de las pocas recetas publicadas que combina cuantizacion NVFP4 nativa de Tensor Cores, cuantizacion vectorial calibrada offline (VTQ) y decodificacion especulativa optimizada para el limite real de ~14,0-14,5 GiB de VRAM utilizable bajo Windows WDDM, con soporte declarado de vision (encoder de 50 capas) y de multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con encoder de vision (50L); tagged como `blackwellxceed-dense` |
| Parametros totales | 30B nominales segun el nombre del modelo; 2.772.159.780 en metadatos del Hub (posible recuento parcial) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 100K con la variante SWA de drafter recomendada (DFlash-2 de 5 capas con ventana fija cap=2600 y 50,8 MiB de KV fijo); el valor exacto del modelo principal no esta disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (atencion, LM head, embeddings y drafter), VTQ_T3P5 (FFN), VTQ_T3 (drafter compacto), cache KV INT8 |
| Idiomas soportados | Ingles (en), coreano (ko), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (repo de 18,3 GB; fichero principal de 12,50 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Muse-Glimmer-1.5-30B en su version QAT oficial de Meta (meta-models/Muse-Glimmer-1.5-30B-NVFP4), con 52 capas de atencion, un encoder de vision de 50 capas y un modulo drafter DFlash-2 de 5 capas. La cuantizacion se aplica en capas: atencion (`o_proj`), LM head y embeddings se copian en NVFP4 bit-exacto desde la release QAT y desde la cuantizacion restringida por proyeccion `v` de melkorvp, mientras que las capas FFN se cuantizan con VTQ_T3P5 (vector/lattice, sin calibracion), con un SQNR medio de 18,93 dB y 3,85 bpw efectivos.

La modificacion uncensored proviene de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que edita unicamente las 104 matrices `self_attn.o_proj` y `mlp.down_proj`, reduciendo la tasa de rechazos de 99/100 a 5/100 en esfuerzos de razonamiento `low` y `xhigh`. El resto de tensores (`q/k/v/gate_proj`, `mlp.gate/up_proj`, `embed_tokens`, `lm_head`, encoder de vision y normalizaciones) permanecen identicos byte a byte a la release oficial de Meta, segun la model card. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO/RL, datos que no figuran en la informacion proporcionada. Como innovaciones tecnicas destacables, el autor menciona la decodificacion especulativa con DFlash-2, la cuantizacion VTQ 1.0 libre de calibracion y la verificacion en espacio de pesos (residuo `down_proj` de 10,41% local / 10,95% global frente a un ruido de Hadamard de 11,3%, sin sesgo direccional de rechazo).

## Capacidades

- Generacion de texto en ingles, coreano y multilingue general.
- Razonamiento en niveles de esfuerzo (`low` y `xhigh` documentados en la ablacion upstream).
- Capacidades de vision: encoder de 50 capas heredado del modelo original, sin modificaciones.
- Modo "uncensored": la edicion de 104 matrices reduce drásticamente los rechazos (de 99/100 a 5/100 segun la evaluacion reportada).
- Decodificacion especulativa nativa mediante DFlash-2 (drafter de 5 capas), con hasta 100K de contexto en la variante SWA.
- Soporte de cache KV INT8 y cuantizacion NVFP4 para ejecucion nativa en Tensor Cores Blackwell (`sm_120a`).
- Ejecucion 100% en VRAM en configuraciones de 16 GB con Windows WDDM segun el autor.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes o modo thinking con etiquetas think.

## Casos de uso

- Inferencia local en escritorio con GPU de 16 GB: la combinacion de 12,50 GiB de modelo, drafter y cache KV INT8 (13,94 GiB totales a 4K) permite ejecutar un modelo de 30B en RTX 5060 Ti 16GB o RTX 5080 16GB bajo Windows sin derrame a CPU, escenario habitual en estaciones de trabajo personales.
- Aplicaciones de investigacion sobre alineacion y censura: la ablacion selectiva de 104 matrices permite estudiar taxas de rechazo y sesgos direccionales con un modelo de 30B que conserva el rendimiento MMLU reportado (87,7% sin cambios).
- Procesamiento de imagenes y documentos en ingles y coreano: el encoder de vision de 50 capas, identico al original, sirve para tareas de VQA o extraccion de informacion en entornos donde no se puede usar un modelo de mayor tamano.
- Asistencia multilingue en ingles y coreano: el modelo cubre ambos idiomas con contexto largo (hasta 100K en la variante SWA), util para resumenes de documentos extensos o conversaciones multi-turno.
- Desarrollo y benchmarking de cuantizacion NVFP4/VTQ: el repo sirve como referencia reproducible (ficheros y receta abiertos, Apache 2.0) para investigar cuantizacion vectorial y decodificacion especulativa en hardware Blackwell de consumo.
- Evaluacion de drafter y decodificacion especulativa: la disponibilidad de dos drafters (NVFP4 bit-exacto y VTQ_T3 SWA) permite comparar reutilizacion de aceptacion, memoria fija de KV y comportamiento con ventana limitada.
- Despliegue en entornos con licencia permisiva: Apache 2.0 e identificacion completa de la cadena de derivacion facilitan la integracion en productos comerciales o de investigacion abierta.
- Pruebas de robustez frente a rechazos y sesgos: util en pipelines de evaluacion de seguridad que necesitan un contrapunto "uncensored" con arquitectura y pesos base conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la informacion disponible. Los unicos datos numericos proporcionados en la model card son:

| Metrica | Valor |
|---|---|
| Tasa de rechazo (upstream, antes) | 99/100 (efortos `low` y `xhigh`) |
| Tasa de rechazo (upstream, despues) | 5/100 |
| MMLU (upstream, antes y despues) | 87,7% -> 87,7% (sin cambios) |
| Deriva inofensiva (KL) | 0,017 |
| VTQ mean SQNR | 18,93 dB |
| Residuo `down_proj` (local / global) | 10,41% / 10,95% |
| Constraint NVFP4 `v`-projection (media) | 1,00% (rango 0,65%-1,87%) |
| VRAM total a 4K | 13,94 GiB |
| VRAM fijo KV del drafter SWA | 50,8 MiB |

No se proporcionan resultados de MMLU-Hard, HumanEval, GSM8K, MMLU en cuantizacion, latencias ni throughput.

## Requisitos de hardware

- VRAM estimada: 11,78 GiB para el fichero principal; ~1,55 GiB para el drafter NVFP4 o ~1,42 GiB para el drafter VTQ_T3 SWA; 13,94 GiB totales a 4K de contexto con la configuracion recomendada.
- GPU recomendadas: RTX 5060 Ti 16GB y RTX 5080 16GB (objetivo principal, `sm_120a`); tambien compatibles segun la documentacion del ecosistema CUDAXceed: RTX PRO 6000, DGX Spark (`sm_120a/121a`) y, mediante puente NVFP4 -> FP8 QMMA, GPUs Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, `sm_89`).
- Cabe en GPU de consumo: si, en tarjetas Blackwell de 16 GB; no en GPUs de 12 GB o menos con esta configuracion (13,94 GiB totales, con ~14,0-14,5 GiB utiles en Windows WDDM).
- Opciones de despliegue: los motores declarados por el autor son BlackwellXceed-Dense (findamentado), CUDAXceed (hub unificado), BlackwellXceed, AdaXceed-Dense y AdaXceed; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card menciona "native Tensor-Core speed" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ | 30B nominales (dense) | Hasta 100K (SWA drafter) | NVFP4 + VTQ_T3P5/T3, GGUF | Apache 2.0 | MMLU 87,7% (heredado, sin cambios tras ablacion); sin benchmarks completos | Hugging Face, 4.109 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B nominales (dense) | No disponible | No cuantizado (base) | Apache 2.0 | MMLU 87,7%; rechazos 5/100 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B nominales (dense) | No disponible | NVFP4 oficial QAT | Segun la licencia de Meta (no detallada) | Referencia base | Hugging Face |
| melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4 | 30B nominales (dense) | No disponible | NVFP4 con constraint `v` | No disponible | No disponible | Hugging Face |

La comparativa se limita a la familia Muse-Glimmer, ya que la informacion proporcionada no describe modelos alternativos de otras familias (por ejemplo, Llama o Qwen) con los que comparar de forma fiable.

## Limitaciones y advertencias

- Sesgos conocidos: la cuantizacion VTQ_T3P5 introduce ruido isotropico de Hadamard con SQNR de 18,93 dB en las capas FFN; aunque el autor reporta ausencia de sesgo direccional de rechazo, la cuantizacion degrada potencialmente tareas sensibles a precision.
- Riesgo de alucinacion: las modificaciones "uncensored/abliterated" aumentan la propension a generar contenido no filtrado y potencialmente erroneo o danino; sin evaluacion de seguridad independiente documentada.
- La ablacion de 104 matrices puede alterar la calidad en dominios alejados del set de evaluacion de rechazos; el autor solo reporta KL de 0,017 frente al modelo base no modificado.
- Limitaciones de contexto e idioma: el contexto maximo de 100K depende del modo SWA del drafter VTQ_T3; el contexto exacto del modelo principal no se especifica en la informacion disponible. Idiomas documentados: ingles, coreano y multilingue generico; no hay garantias para otros idiomas.
- Restricciones de licencia: Apache 2.0 para esta distribucion, pero los modelos base de Meta y OpenUncensored pueden tener condiciones propias no detalladas en la informacion proporcionada; conviene verificarlas antes de uso comercial.
- Hardware restringido: la configuracion recomendada exige GPUs Blackwell (`sm_120a`) con al menos 16 GB de VRAM; en Ada Lovelace requiere el puente NVFP4 -> FP8 QMMA de AdaXceed, con implicaciones de rendimiento no cuantificadas.
- Dependencia de motores propietarios del autor: la ejecucion nativa depende de CUDAXceed y sus forks (repositorios personales de wjsghk7664), no de ecosistemas estandar como llama.cpp o vLLM, lo que limita portabilidad, mantenimiento y auditoria.
- Metadatos discordantes: el ID indica 30B pero los metadatos del Hub indican 2.772.159.780 parametros; conviene tratar el tamano como no confirmado y verificar localmente.
- Inestabilidad de la model card: incluye contenido multilingue y enlaces promocionales; no se dispone de resultados de benchmarks reproducibles ni comparacion con modelos externos.
- Soporte de tool calling, agentes y thinking no documentado; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/karwin7664/BX-Muse-Glimmer-1.5-30B-Uncensored-Win16G-NVFP4-VTQ
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Base NVFP4 uncensored: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Release QAT oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del autor: https://x.com/CudaXceed
- README en coreano: archivo README.ko.md dentro del repositorio de Hugging Face
