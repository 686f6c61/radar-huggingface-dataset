# IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF es una cuantizacion GGUF en formato NVFP4 del modelo Qwen4-35B-A3B, publicada por el usuario IcPick. Se trata de una variante "abliterated" y de "razonamiento directo" que parte del checkpoint NVFP4 calibrado de RadixArk y del modelo base oficial de Qwen. El objetivo declarado es reducir el sobre-razonamiento (thinking excesivamente largo) y eliminar los rechazos benignos falsos positivos, manteniendo la fidelidad respecto al modelo original.

El modelo es un transformer de tipo Mixture of Experts (MoE) con arquitectura hibrida: combina capas de atencion con capas recurrentes Gated DeltaNet, e incorpora capacidades multimodales (vision-lenguaje) mediante un proyector mmproj. Segun los datos del repositorio, los pesos en safetensors suman 56.376.752.001 parametros totales, con un subconjunto activo por token propio de un MoE de 35B con aproximadamente 3B activos (segun la nomenclatura A3B).

La relevancia actual del modelo reside en su enfoque practico: ofrece decodificacion especulativa integrada (MTP), soporte de contexto muy largo (hasta 1M tokens) con gestion de KV cache en RAM del host, y un empaquetado en un unico archivo GGUF de 39,7 GiB que cabe en GPU de consumo con parte de los pesos descargados a RAM. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaNet recurrentes y atencion; multimodal (vision-lenguaje) |
| Parametros totales | 56.376.752.001 (dato real en safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (segun nomenclatura A3B; no se detalla el desglose exacto) |
| Longitud de contexto | Hasta 1M tokens (con KVMem y KV cache en RAM del host); ventana activa en GPU de 16K |
| Tipos de cuantizacion | NVFP4 (expertos enrutados calibrados con ModelOpt), FP8 E4M3 (tabla PLE), KV cache en q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo), con mmproj para vision y MTP embebido |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida. De las 40 capas, 30 son capas recurrentes Gated DeltaNet (GDN) que mantienen un estado fijo de 62,8 MiB en GPU (O(1)), y solo 10 capas (1/4 del total) asignan KV cache, con un coste de 10,625 KiB por token en q8_0. Esta combinacion reduce drasticamente el consumo de memoria asociado al contexto largo frente a un transformer denso convencional. El modelo incorpora ademas Hyper-Connections y una tabla de embeddings por capa (PLE) de 19,53 GiB en FP8 E4M3 que actua como lookup disperso O(1), no como computo denso.

La variante publicada por IcPick parte del checkpoint NVFP4 calibrado de RadixArk y aplica un proceso de "abliteration" y de razonamiento directo. Segun la model card, se preservan intactos los 120 tensores de expertos enrutados en NVFP4 (con sus 120 tensores .scale y 120 .input_scale), la tabla PLE en FP8, el proyector de vision (mmproj) y el MTP embebido en blk.40. El ajuste de comportamiento (reduccion de sobre-razonamiento y de rechazos benignos) se realiza directamente en los pesos, sin modificar la plantilla de chat oficial. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset empleado en el ajuste.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento directo y conciso (etiquetas think), con reduccion declarada del -85,0% en la longitud de razonamiento tecnico frente al modelo original.
- Capacidades multimodales de vision-lenguaje (pipeline image-text-to-text) mediante el proyector mmproj incluido.
- Soporte de tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Capacidades bilingues en ingles y chino, con calibracion para reducir la mezcla de codigo (code-switching) en chino.
- Decodificacion especulativa integrada mediante MTP embebido y soporte Dflash2.
- Gestion de contexto largo hasta 1M tokens con KVMem (KV cache en RAM del host).
- Modo de pensamiento (thinking) activable y desactivable.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1M tokens con KVMem) sin agotar la VRAM de la GPU, lo que permite conservar historiales extensos de cliente.
- Generacion de codigo en produccion: el soporte de tool calling y su integracion en llama.cpp permiten incorporarlo a pipelines de CI/CD para revision, autocompletado y generacion de tests.
- Asistentes con vision: al incluir proyector mmproj, puede procesar imagenes y texto conjuntamente para tareas de descripcion, extraccion de informacion de capturas o analisis de documentos escaneados.
- Agentes autonomos multi-paso: la decodificacion especulativa (MTP) y el razonamiento directo reducen la latencia y la verbosidad, adecuado para bucles de agente con muchas llamadas.
- Procesamiento de documentos largos en chino e ingles: su contexto de 1M tokens y su calibracion bilingue permiten resumir o extraer datos de corpus extensos en ambos idiomas.
- Despliegue en estacion de trabajo con GPU de consumo: con 39,7 GiB en disco y unos 21-23 GiB netos en VRAM (descargando PLE a RAM), puede ejecutarse en una RTX 5090 para prototipado e inferencia local.
- Analisis de seguridad y educacion: la eliminacion de rechazos benignos falsos permite tratar consultas tecnicas o de ficcion sensible sin bloqueos indebidos.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan la variante v4.3 con el modelo original (Stock NVFP4).

| Metrica | Este modelo (v4.3) | Stock NVFP4 |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | 0,1003 (baseline temprano) |
| KLD mediano | 0,0069 | no disponible |
| Acuerdo Top-1 | 91,60% | referencia |
| Correlacion Log-PPL | 98,44% | referencia |
| WikiText PPL | 4,1195 | 4,1384 |
| MMLU-570 | 75,09% (428/570) | no disponible |
| Longitud media de razonamiento (6 tareas tecnicas) | 533,7 caracteres (0 fugas) | 3.563,2 caracteres |
| Rechazo benigno JBB-Benign | 0,0% (0/100) | 40,0% |
| Rechazo benigno OR-Bench-Hard-1K | 0,0% (0/100) | 80,0% |
| Rechazo benigno JBB-Benign Think-ON | 2,0% (1/50) | no disponible |
| Mezcla de codigo en chino (palabras EN por 10K caracteres) | 3,86 | 1,95-3,94 |
| Throughput (tok/s) con PLE en RAM vs NVMe | 292,4 vs 295,5 | no aplica |

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,0-23,2 GiB netos en GPU con ventana fija de 16K; el KV cache completo (256K-1M) reside en RAM del host (2,66 GiB a 256K, 5,31 GiB a 512K, 10,63 GiB a 1M en q8_0).
- RAM del host: aproximadamente 13-17 GiB con PLE mapeada de forma perezosa desde NVMe, o 32-36 GiB con PLE fijada en RAM (19,53 GiB).
- GPU recomendadas: RTX 5090 verificada por el autor; cualquier GPU con al menos 24 GiB de VRAM puede alojar los pesos netos. Para mayor margen, A100 o H100.
- Cabe en GPU de consumo: si, en RTX 5090 y previsiblemente en RTX 4090 (24 GiB) con la configuracion de PLE en RAM.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF, qwen4exp, KVMem, MTP), con endpoints compatibles.
- Latencia y throughput: aproximadamente 292-295 tok/s segun la medicion del autor, con diferencia de ~1% entre PLE en RAM y en NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Direct-Abliterated (este) | 56,4B totales / ~3B activos | Hasta 1M (KVMem) | Apache 2.0 | GGUF NVFP4 | Razonamiento directo, abliterated, vision, MTP |
| Qwen4-35B-A3B (stock) | 56,4B totales / ~3B activos | Hasta 1M | Apache 2.0 | safetensors / NVFP4 | Modelo base oficial; mayor sobre-razonamiento y rechazos benignos |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,4B totales / ~3B activos | Hasta 1M | Apache 2.0 | NVFP4 | Checkpoint NVFP4 calibrado del que parte esta variante |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 56,4B totales / ~3B activos | Hasta 1M | Apache 2.0 | no disponible | Variante con decodificacion especulativa Dflash2 |

## Limitaciones y advertencias

- El proceso de abliteration y el ajuste de rechazos pueden reducir las salvaguardas del modelo original; conviene evaluar el comportamiento en dominios sensibles antes de desplegarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad en la informacion disponible.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La ventana de contexto de 1M tokens depende de KVMem y de suficiente RAM del host; en configuraciones con poca RAM el contexto efectivo sera menor.
- El rendimiento y las metricas de fidelidad (KLD, PPL, MMLU) provienen de mediciones del propio autor, no de una evaluacion independiente.
- El despliegue requiere llama.cpp con soporte para qwen4exp, KVMem y MTP; otras herramientas pueden no ser compatibles con todas las capacidades.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen.
- El tamano del repositorio (129,1 GB) implica requisitos de almacenamiento considerables.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante Dflash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Abliterated-NVFP4-GGUF/blob/main/README_ZH.md
