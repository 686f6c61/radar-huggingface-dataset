# 0xBakeer/TandemLLM-Hy4.1-flash-EXL3-3.65

## Resumen

TandemLLM-Hy4.1-flash-EXL3-3.65 es una cuantizacion EXL3 de 3,65 bits por peso del modelo abierto Hy4.1-flash de Tencent, publicada por el usuario 0xBakeer y pensada para ejecutarse con ExLlamaV3. El pack integra en un unico repositorio de 114,67 GB el tronco LatentMoE de 220.000 millones de parametros (11.300 millones activos por token), cuatro tablas SSD Engram de 64.000 millones de parametros cada una, una torre de vision SigLIP2 de 27 capas y un drafter especulativo DFly2.1 de 5 capas.

El problema que resuelve es claro: el checkpoint BF16 original ocupa 440,53 GB y no cabe en hardware de un solo nodo, mientras que este pack reduce el peso a 114,67 GB manteniendo 1.968 de 1.968 tensores y con una divergencia KL media de 0,01626 frente al BF16 en turnos de asistente. El caso de uso objetivo declarado es servir el modelo en un unico NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) con TandemEngine.

Su relevancia es hoy doble: por un lado demuestra que la cuantizacion mezclada por capas y por tipo de proyeccion (3,5 bits en expertos enrutados, 6 bits en atencion, 8 bits en cabeza y proyecciones criticas) puede aplicarse a arquitecturas MoE hibridas con tablas de memoria externa sin colapsar la calidad; por otro, la publicacion se realizo el 31 de diciembre de 2026 y tiene un despliegue practico muy concreto con parches propios sobre exllamav3 1.6.7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LatentMoE hibrido con atencion de ventana deslizante, capas dispersas, tablas SSD Engram y torre de vision SigLIP2 |
| Parametros totales | 36.792.547.005 en metadatos del Hub; el pack declara 220.000 millones en el tronco LatentMoE mas cuatro tablas Engram de 64.000 millones cada una, 27 capas de vision SigLIP2 y un drafter DFly2.1 de 5 capas |
| Parametros activos | 11.300 millones por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 (exllamav3) con mezcla por tensor: 3,5 bits en expertos MoE enrutados (41 capas), 4 bits en `down_proj` de 6 capas, 6 bits en proyecciones de entrada de atencion y `o_proj` de ventana deslizante, 8 bits en `o_proj` de capas dispersas, `q_b_proj`, `kv_b_proj`, MLP denso de capa 0, expertos compartidos, `lm_head`, torre de vision y drafter, 5 bits en tablas Engram, BF16/FP32 en embeddings, normas y parametros de hyper-connection, FP16 en routers. Media: 3,65 bits por peso |
| Idiomas soportados | No disponible (el corpus de calibracion incluye conversaciones multilingues, pero la model card no lista idiomas) |
| Licencia | tencent-hy-license (`license: other`) |
| Formato de pesos | safetensors (10 shards EXL3 + 4 ficheros `engram.layers.{1,11,21,31}.safetensors`) |

Datos adicionales del pack: 23 ficheros, 114.666.176.602 bytes, `SHA256SUMS` con los hashes SHA-256 de los 23 ficheros core, revision del modelo base `0db36964` de `tencent/Hy4.1-flash`, convertido con `exllamav3` 1.6.7. Detalle por componente:

| Componente | Ficheros | Bytes | GB |
|---|---|---:|---:|
| Shards EXL3 (tronco, cabeza, DFly2.1, ViT) | `model-00001..00010-of-00010.safetensors` | 73.633.921.421 | 73,63 |
| Tablas Engram (`K=5`, `mul1`, `target="stored"`) | `engram.layers.{1,11,21,31}.safetensors` | 40.920.414.744 | 40,92 |
| Indice, config de cuantizacion, tokenizer, metadatos | 9 ficheros | 111.840.437 | 0,11 |
| Total verificado | 23 ficheros | 114.666.176.602 | 114,67 |

## Arquitectura y entrenamiento

El modelo base es un tronco LatentMoE de 220.000 millones de parametros con 11.300 millones activos por token, repartidos en 42 capas, de las cuales 41 son capas MoE con enrutado y una (la capa 0) tiene MLP denso. La atencion alterna atencion de ventana deslizante (30 capas) con capas dispersas (12 capas: 0, 1, 5, 9, 13, 17, 21, 25, 29, 33, 37 y 41) y emplea proyecciones con compresion (`q_a_proj`, `kv_a_proj_with_mqa`, `linear_gate`, `compressed_indexer.query_projection`), ademas de attention sinks y parametros de hyper-connection. A esto se anaden cuatro tablas SSD Engram de 64.000 millones de parametros (`K=5`, `mul1`, con `engram_fp8_embedding: false`), una torre de vision SigLIP2 de 27 capas y un drafter especulativo DFly2.1 de 5 capas con `block_size=8` y 7 tokens redactados por ronda con `fuse012` y correccion de logits de rango 128. El tokenizer usa la etiqueta de fin de turno `hy_end:opensource` con ID 120025.

La informacion disponible no detalla el corpus de preentrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base. Lo que si se documenta es el proceso de cuantizacion: la calibracion se hizo sobre un corpus multidisciplinar equilibrado de 360 filas de hasta 2.048 tokens (661.488 tokens activos, 387.534 de asistente, longitud media 1.837,5, fila mas corta 962) con conversaciones multilingues de un turno y multiturno, prosa cruda y con plantilla, trazas de razonamiento, codigo, llamadas a herramientas nativas multiturno y filas de control aleatorias, con hiperparametros `-mae 0.25 -mar 750000`. Todas las filas de calibracion pasaron comprobaciones de disjuncion con n-gramas de 16 tokens a stride 1 y shingles de 64 caracteres frente a los seis conjuntos de evaluacion retenidos. El objetivo era maximizar la cobertura de routers: de 20.992 expertos registrados en `quality/router_coverage.jsonl`, ninguno tuvo cero impactos y solo 46 (0,22 %) quedaron por debajo de 1.536 impactos, con minimo de 381 impactos y ESS minimo de 370,1.

## Capacidades

- Generacion de texto conversacional bazada en el tronco LatentMoE con 11.300 millones de parametros activos por token.
- Razonamiento multiturno y trazas de razonamiento, presentes en el corpus de calibracion y en las comprobaciones de fin de turno.
- Generacion de codigo: la prueba de humo (`quality/smoke.txt`) reporta salidas factuales y codigo Python limpio.
- Llamadas a herramientas y function calling nativo en conversaciones multiturno, segun el corpus de calibracion.
- Vision: torre SigLIP2 de 27 capas integrada en el mismo pack, con pesos a 6 bits.
- Multilingue: el corpus de calibracion incluye conversaciones multilingues, aunque no se especifican los idiomas.
- Decodificacion especulativa integrada: drafter DFly2.1 de 5 capas con `block_size=8` y 7 tokens redactados por ronda, sin necesidad de descargar un drafter aparte.
- Memoria externa Engram: cuatro tablas SSD de 64.000 millones de parametros con cuantizacion a 5 bits por valor.
- No se documenta modo de pensamiento explicito, soporte de audio ni capacidades de agentes autonomas mas alla del uso multiturno con herramientas.

## Casos de uso

- Servicio de inferencia en un unico DGX Spark: el pack completo de 114,67 GB cabe en los 128 GB de memoria unificada del GB10 y se sirve con el perfil `hy41-3.65` de TandemEngine, lo que permite desplegar un modelo de 220.000 millones de parametros en un solo nodo sin cluster.
- Atencion al cliente multidominio: el modelo fue calibrado con conversaciones multiturno en cinco dominios y la comprobacion de fin de turno predice `hy_end:opensource` con probabilidad 1,0000 en turnos cerrados, comportamiento clave para cerrar respuestas de forma fiable en produccion.
- Asistente de codigo en pipelines de CI/CD: la prueba de humo genera Python limpio y el modelo soporta llamadas a herramientas nativas multiturno, lo que permite integrarlo en flujos que invocan linters, tests o APIs de repositorio.
- Analisis de documentos con imagenes: la torre SigLIP2 de 27 capas va incluida en el mismo pack, de modo que la carga de un solo repositorio habilita entrada multimodal sin gestionar pesos de vision por separado.
- Generacion asistida con decodificacion especulativa de baja latencia: el drafter DFly2.1 embebido redacta 7 tokens por ronda con `block_size=8`, util en escenarios interactivos donde la latencia por token es critica y no se quiere mantener un modelo borrador adicional.
- Razonamiento de dominio sobre corpus largos: las cuatro tablas Engram (256.000 millones de parametros combinados en SSD) funcionan como memoria parametrizada recuperable, adecuadas para tareas con mucho conocimiento factual donde el contexto en ventana es insuficiente.
- Evaluacion comparativa frente a BF16: el pack incluye artefactos de verificacion (`quality/kld_bf16_vs_exl3_full.json`, `quality/audit.json`, `SHA256SUMS`) que permiten auditar la fidelidad de la cuantizacion frente al checkpoint original antes de adoptarla en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican datos de divergencia respecto al BF16 y perplejidad:

| Protocolo de evaluacion | Tokens puntuados | KL media | KL mediana | Concordancia top-1 con BF16 | Top-1 en colas (`BF16 NLL <= 1`) | PPL EXL3 (PPL BF16) |
|---|---:|---:|---:|---:|---:|---:|
| Turnos de asistente retenidos (5 dominios, mismo motor FP32) | 110.320 | 0,01626 | 0,00073 | 96,40 % | 98,62 % | 3,126 (3,112) |
| WikiText-2 con plantilla (`80 x 512`, turno de asistente, FP32) | 20.400 | 0,04047 | 0,00996 | 92,35 % | 97,04 % | 6,525 (6,414) |
| WikiText-2 crudo KLD-100 (`basalt-kld`, entre motores) | 25.500 | 0,20038 | 0,02500 | 86,64 % | 95,03 % | 34,844 (31,740) |

\* El tercer protocolo compara contra el volcado de referencia BF16 de `llama.cpp` en `jabbatheduck/basalt-kld` (`hy41flash-bf16-base.kld`), con perplejidad base verificada de 31,740, `add_bos=False`, error estandar de 0,00499 en la KL media y de 0,213 % en top-1. La model card se interrumpe en la frase que explica el comportamiento de exllamav3 con texto crudo sin plantilla.

Datos de verificacion adicionales:

| Comprobacion | Resultado |
|---|---|
| Auditoria estructural (`quality/audit.json`) | 1.968 / 1.968 tensores, 62.976 proyecciones de expertos, 784 / 784 marcadores `mul1`, 0 problemas |
| Fin de turno (`quality/eot.txt`) | `hy_end:opensource` (ID 120025) es top-1 con p = 1,0000 en turnos cerrados; `The` es top-1 con p = 0,9999 en turnos abiertos |
| Prueba de humo (`quality/smoke.txt`) | 51 modulos del tronco residentes en una GPU de 96 GB (66,9 GiB asignados), salidas factuales y Python limpio |
| Cobertura de routers (`quality/router_coverage.jsonl`) | 20.992 expertos, 0 con cero impactos, 0 caidos al Hessian compartido, 46 (0,22 %) por debajo de 1.536 impactos, minimo 381 impactos y ESS 370,1 |

## Requisitos de hardware

- VRAM para inferencia: el pack completo mide 114,67 GB en disco (73,63 GB de shards EXL3, 40,92 GB de tablas Engram, 0,11 GB de metadatos). En la prueba de humo, los 51 modulos del tronco se cargaron residentes en una unica GPU de 96 GB con 66,9 GiB asignados.
- GPU recomendadas: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada) es el objetivo declarado con TandemEngine y el perfil `hy41-3.65`; una GPU de 96 GB (por ejemplo H100 o A100 de 80 GB no alcanzan para el pack completo) sirve para el tronco en la prueba de humo; no se documentan otras configuraciones.
- GPU de consumo: no disponible. Los 114,67 GB de pesos implican que una RTX 4090 (24 GB) no puede alojar el pack completo; la model card no propone variante reducida ni descarga parcial.
- Opciones de despliegue: ExLlamaV3 1.6.7 con el parche `convert/exllamav3-1.6.7-hy4.1-flash.patch` que anade conversion de Hy4.1-flash y puntuacion sin cache; TandemEngine (`ops/use-profile.sh hy41-3.65`) sobre DGX Spark; TandemApp como guia de configuracion. ExLlamaV3 de serie no carga este pack.
- Latencia y throughput: no se publican cifras de throughput ni de latencia. El unico dato de aceleracion es el drafter DFly2.1 embebido con `block_size=8` y 7 tokens redactados por ronda, que reduce el numero de pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion evaluada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM-Hy4.1-flash-EXL3-3.65 | 36.792.547.005 en metadatos del Hub; 220.000 millones declarados en el tronco con 11.300 millones activos por token | No disponible | EXL3, 3,65 bits por peso, 114,67 GB | tencent-hy-license | Hugging Face, 0 descargas, 1 like |
| `tencent/Hy4.1-flash` (BF16, modelo base) | Mismo modelo, checkpoint BF16 de 440,53 GB | No disponible | BF16 sin cuantizar | tencent-hy-license | Hugging Face, revision `0db36964` |
| Otras cuantizaciones de Hy4.1-flash | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de alternativas de la misma categoria y tamano en la informacion proporcionada, por lo que la comparativa se limita al modelo base BF16 y su licencia. El modelo comparable mas cercano en objeto de comparacion es el volcado BF16 de referencia de `llama.cpp` publicado en `jabbatheduck/basalt-kld`, usado justamente para el protocolo de divergencia KL entre motores.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. El modelo hereda los sesgos del entrenamiento de `tencent/Hy4.1-flash`, que no se describe.
- Riesgo de alucinacion: no se publica evaluacion especifica; la unica evidencia es la prueba de humo, que reporta salidas factuales limpias en un numero no especificado de casos.
- Divergencia respecto al BF16: la KL media sube de 0,01626 en turnos de asistente a 0,20038 en WikiText-2 crudo sin plantilla, con concordancia top-1 del 86,64 % y perplejidad 34,844 frente a 31,740. El uso sobre texto crudo sin plantilla degrada mas que el uso conversacional.
- Idiomas: no se listan los idiomas soportados; el corpus de calibracion incluia conversaciones multilingues, pero no se especifica la cobertura ni el numero de idiomas.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada, lo que impide planificar escenarios de contexto largo mas alla de la calibracion de 2.048 tokens.
- Dependencia de parche: exllamav3 1.6.7 de serie no carga el pack. Hay que aplicar `convert/exllamav3-1.6.7-hy4.1-flash.patch` o usar TandemEngine; ambas vias anaden mantenimiento y riesgo de incompatibilidad con futuras versiones de la libreria.
- Licencia: `tencent-hy-license`, con `license: other`. No se detallan en la informacion las restricciones de uso comercial; deben revisarse en el fichero `LICENSE` antes de desplegar en produccion.
- Memoria de disco y de sistema: el pack ocupa 114,67 GB y solo cabe en configuraciones de memoria unificada o GPU de al menos 96 GB. No hay variante reducida publicada ni alternativa de descarga por componentes, ya que `engram.layers.{1,11,21,31}.safetensors` son necesarios para el tronco.
- Tamano real del paquete: los metadatos del Hub declaran 36.792.547.005 parametros, mientras que la model card declara 220.000 millones en el tronco LatentMoE mas 256.000 millones en tablas Engram. Conviene no planificar presupuestos de computo a partir del campo de parametros del Hub sin aclaración del autor.
- Madurez: el repositorio se creo el 31 de diciembre de 2026 con 0 descargas y 1 like, y la model card aparece truncada en el apartado de evaluacion. No hay historial de uso en produccion.
- Vision: la torre SigLIP2 se incluye a 27 capas, pero no se documenta ningun ejemplo de evaluacion multimodal ni el rango de resoluciones soportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-Hy4.1-flash-EXL3-3.65
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Motor TandemEngine: https://github.com/TandemLLM/TandemEngine
- Aplicacion TandemApp: https://github.com/TandemLLM/TandemApp
- Dataset de referencia BF16 (`basalt-kld`): https://huggingface.co/datasets/jabbatheduck/basalt-kld
- Libreria ExLlamaV3: no se incluye enlace en la informacion proporcionada
- Paper: no disponible
- Demo: no disponible
