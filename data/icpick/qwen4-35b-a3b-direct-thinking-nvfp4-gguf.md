# IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF es una cuantizacion GGUF en un unico archivo del modelo MoE multimodal Qwen4-35B-A3B, publicada por el usuario IcPick el 6 de diciembre de 2026. El modelo base, desarrollado por Qwen (Alibaba), emplea una arquitectura de mezcla de expertos con 35 000 millones de parametros totales y 3 000 millones activos por token, junto con una ventana de contexto declarada de 1 millon de tokens y capacidad de vision-lenguaje.

La variante "Direct-Thinking" modifica los pesos para acortar las cadenas de razonamiento (etiquetas think) y reducir los rechazos falsos ante peticiones benignas en ingles y chino, manteniendo la plantilla de chat original, el proyector de vision (mmproj) y el modulo MTP embebido. La cuantizacion combina expertos enrutados en NVFP4 (formato de NVIDIA ModelOpt), capas densas y MTP en Q8_0 y la tabla PLE (per-layer token embedding) en F8_E4M3, lo que reduce el archivo a 39,67 GiB y el uso de VRAM en GPU a unos 21-23,2 GiB mediante offload a RAM del host.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con contexto de hasta 1M, vision y tool calling en hardware de consumo de gama alta (RTX 4090/5090) o en una unica GPU de datacenter, con soporte de decodificacion especulativa DFlash2 y KVMem en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal vision-lenguaje, con MTP embebido y soporte de decodificacion especulativa DFlash2 |
| Parametros totales | 35B nominales (56.376.752.001 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | 1M tokens (soporte de 256K-1M con KVMem en RAM del host) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (capas densas y MTP), F8_E4M3 (tabla PLE), F32 (escalas), F16; GGUF de 39,67 GiB (~4,93 bpw en GPU) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico), con mmproj BF16 para vision y draft model DFlash2 en Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token. La cuantizacion de IcPick sigue la especificacion oficial de NVIDIA ModelOpt NVFP4: solo los 120 tensores de expertos MoE enrutados (bloques 0-39, 32,212B parametros) se almacenan en NVFP4 (4,50 bpw), mientras que las capas densas y MTP sensibles se convierten de BF16 a Q8_0 (8,50 bpw) o se mantienen en F32. La tabla PLE (`per_layer_token_embd`, 20,480B parametros, 19,07 GiB) se conserva en F8_E4M3 y se descarga a RAM del host o a NVMe mediante mmap bajo demanda.

El ajuste "Direct-Thinking" modifica los pesos para reducir la longitud media de las cadenas de razonamiento (etiquetas think) de 3.563,2 a 533,7 caracteres (-85,0%) en una suite de estres tecnico de 6 tareas, sin fugas de etiquetas, y para eliminar rechazos falsos en peticiones benignas (0,0% en JBB-Benign y OR-Bench-Hard-1K). La deriva frente al modelo NVFP4 original es de KLD 0,0674 y PPL 4,1195 (frente a 4,1384 del stock), con Top-1 del 91,60%. No se dispone de datos sobre el dataset de entrenamiento original, el numero de tokens ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking directo y conciso (etiquetas think acortadas).
- Capacidad multimodal de vision-lenguaje (pipeline image-text-to-text) mediante el proyector mmproj BF16.
- Soporte de tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingues limitadas a ingles y chino.
- Contexto largo de hasta 1M tokens con KVMem en RAM del host.
- Decodificacion especulativa mediante DFlash2 (draft model Q8_0) y MTP embebido (blk.40).
- Modo no-thinking y thinking-on configurables.
- Reduccion de rechazos falsos en peticiones benignas (0,0% en JBB-Benign y OR-Bench-Hard-1K).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens gracias a KVMem en RAM del host, manteniendo el historial completo de la sesion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores con razonamiento acotado (533,7 caracteres medios de thinking).
- Analisis de documentos e imagenes: al ser un modelo vision-lenguaje, puede procesar capturas, diagramas o documentos escaneados junto con texto, util en extraccion de informacion y resumen de informes.
- Agentes autonomos multi-paso: con soporte de function calling y contexto largo, puede orquestar tareas que requieran varias llamadas a herramientas y mantener estado entre pasos.
- Asistencia tecnica en chino e ingles: el modelo mantiene fidelidad en chino (3,86 palabras en ingles por cada 10K caracteres chinos) con min_p=0.05, adecuado para soporte bilingue.
- Despliegue en hardware de consumo: con 21-23,2 GiB de VRAM neta, cabe en una RTX 4090 (24 GB) o RTX 5090, permitiendo inferencia local de un MoE de 35B con vision y contexto extendido.
- Generacion de ficcion y contenido creativo en chino: los ajustes reducen rechazos falsos y mantienen fidelidad linguistica en prompts de ficcion.

## Benchmarks y rendimiento

| Metrica | Direct-Thinking NVFP4 | Stock NVFP4 |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | referencia |
| Top-1 | 91,60% | referencia |
| WikiText PPL | 4,1195 | 4,1384 |
| MMLU-570 | 75,09% | 78,60% |
| Longitud media de thinking (suite 6 tareas) | 533,7 caracteres | 3.563,2 caracteres |
| Longitud media de thinking (JBB-Benign Thinking-ON) | 1.102 caracteres | 1.813 caracteres |
| Rechazo falso benigno JBB-Benign | 0,0% (0/100) | 40,0% |
| Rechazo falso benigno OR-Bench-Hard-1K | 0,0% (0/100) | 80,0% |
| Rechazo falso benigno JBB-Benign Thinking-ON | 2,0% (1/50) | no disponible |
| Rechazo falso en chino (no-thinking / thinking-on) | 0/20 / 1/20 | 17/20 / 15/20 |
| Throughput (PLE en RAM vs NVMe) | 295,5 vs 292,4 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 21,0-23,2 GiB netos en GPU con PLE descargado a RAM del host y DFlash2 o sin especulacion; hasta 24,3-27 GiB con MTP embebido y vision.
- RAM del host: 10,63 GiB para KVMem (contexto 1M con KV q8_0), mas 13-17 GiB para PLE perezoso o 31-35 GiB para PLE fijado en memoria.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 para uso en consumo; A100, H100 o L40S para despliegue en datacenter con mayor margen.
- Cabe en GPU de consumo: si, en RTX 4090/5090 con PLE en RAM del host; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp (llama-server.exe, llama-kvmem-server.exe), LM Studio 0.4.30+2 con KVMem, con scripts de lanzamiento .bat incluidos para Windows.
- Latencia y throughput estimados: 295,5 tok/s con PLE en RAM y 292,4 tok/s con mmap desde NVMe (diferencia de ~1%); no se proporcionan datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF | 35B (3B activos) | 1M | Apache 2.0 | Hugging Face (GGUF) | Vision, tool calling, thinking acortado, 21-23 GiB VRAM |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1M | Apache 2.0 | Hugging Face | Modelo original sin ajuste direct-thinking ni cuantizacion NVFP4 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | 1M | Apache 2.0 | Hugging Face | Base NVFP4 de la que deriva esta cuantizacion |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B (3B activos) | 1M | Apache 2.0 | Hugging Face | Variante con draft model DFlash2 |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; el ajuste "abliterated" y "uncensored" puede reducir las salvaguardas del modelo original.
- Riesgo de alucinacion: no se proporcionan metricas de fidelidad factual; el acortamiento de las cadenas de razonamiento (-85%) puede reducir la profundidad del pensamiento en tareas complejas.
- Limitaciones de contexto o idioma: solo soporta ingles y chino; el contexto de 1M requiere 10,63 GiB de KVMem en RAM del host, lo que puede limitar despliegues con poca memoria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ajuste "abliterated/uncensored" puede implicar responsabilidades legales o de contenido en produccion.
- Caveats para produccion: el rendimiento en MMLU cae de 78,60% a 75,09% frente al stock; el modelo requiere llama.cpp o LM Studio con soporte NVFP4 y KVMem; el PLE de 19,07 GiB debe residir en RAM o NVMe, no en GPU.
- El modelo base es de diciembre de 2026 y la cuantizacion tiene solo 2 likes y 7.965 descargas, por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Base DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
