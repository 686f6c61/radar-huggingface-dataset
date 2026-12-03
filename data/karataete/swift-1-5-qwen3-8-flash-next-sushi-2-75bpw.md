# Karataete/Swift-1.5-Qwen3.8-Flash-Next-Sushi-2.75bpw

## Resumen

Swift 1.5 Qwen3.8-Flash-Next Sushi 2.75bpw es un paquete de inferencia listo para ejecutar del modelo Swift 1.5 Qwen3.8-Flash-Next, un fine-tuning de razonamiento eficiente desarrollado por UkisAI sobre el modelo base Qwen/Qwen3.8-Flash-Next. Este paquete concreto, publicado por el usuario Karataete, contiene los pesos originales sin modificaciones de alineamiento (sin abliteración ni fine-tuning adicional), cuantizados con la herramienta Sushi a 2,75 bits por peso en los tensores de expertos y 8 bits afines en el resto de pesos. Se trata del control de referencia de un estudio de abliteración: el gemelo abliterado del mismo autor sirve para medir el coste de la edición de dirección frente a la cuantización.

El modelo es un transformer de mezcla de expertos (MoE) multimodal por arquitectura, con 26.922.385.299 parámetros totales según los safetensors, y una longitud de contexto que cubre al menos 131.072 tokens (verificado con recuperación de aguja hasta 250.000 en el gemelo de 2 bpw). Incluye decodificación especulativa mediante una tabla n-grama (dFlash) y una cabeza draft/MTP, lo que acelera la decodificación si se conservan los ficheros auxiliares.

Su relevancia ahora es doble: por un lado, demuestra que es posible servir un MoE de ~27.000 millones de parámetros en hardware de consumo con streaming desde SSD a un coste de bits muy bajo (2,75 bpw en expertos); por otro, documenta de forma explícita que el presupuesto de bits no altera el comportamiento de rechazo del modelo alineado (185/200 y 192/200 en las variantes de 2,75 y 2 bpw), mientras que la edición de dirección de la abliteración sí lo hace (0-1/200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4ExpForConditionalGeneration` (`model_type: qwen4_exp`), MoE multimodal |
| Parametros totales | 26.922.385.299 |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 131.072 tokens (`max_seq_len` ≥ 131072; aguja verificada hasta 250.000 en el gemelo de 2 bpw) |
| Tipos de cuantizacion | Expertos a 2,75 bpw (`--experts-k 2.75`); pesos no expertos a 8 bits afines con grupo de tamaño 64; formato EXL3/Sushi |
| Idiomas soportados | no disponible |
| Licencia | swift-open-license-1.0 (modelo base gated, licencia "other") |
| Formato de pesos | safetensors EXL3 (compatible con exllama V2), 69 ficheros, ~81,2 GB; incluye `mtp-0.safetensors` (cabeza draft/MTP) y `ngram_table.bin` (tabla de decodificación especulativa dFlash, 32.000.153.944 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con arquitectura `qwen4_exp`, multimodal por diseño (pipeline `image-text-to-text`). El paquete no introduce ningún cambio de pesos: es una cuantización determinista de los pesos upstream de UkisAI, que a su vez es un fine-tuning de razonamiento eficiente sobre Qwen/Qwen3.8-Flash-Next. Según la model card del upstream, ese fine-tuning reduce los tokens de pensamiento en un 63,4 %, es aproximadamente 1,8 veces más rápido y pierde menos del 1 % de precisión frente al base en el régimen xhigh.

La innovación técnica del paquete está en la infraestructura de inferencia: los tensores de expertos se cuantizan a 2,75 bits por peso y el resto a 8 bits afines (grupo 64), con shards por capa (`layer-0..47.safetensors`, 48 capas) más tres shards de tronco. Incorpora decodificación especulativa dFlash mediante `ngram_table.bin` y una cabeza draft/MTP en `mtp-0.safetensors`; eliminar la tabla n-grama cuesta la mayor parte de la velocidad de decodificación. El diseño está pensado para servir el modelo con streaming desde SSD en máquinas con memoria unificada limitada (por ejemplo, un Mac de 48 GB), usando mmap y un presupuesto de SSD configurable. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el upstream.

## Capacidades

- Generación de texto y razonamiento en modo pensamiento (thinking), con un modo de razonamiento eficiente en tokens heredado del fine-tuning de UkisAI.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`, aunque el paquete se sirve habitualmente con `--no-vision`).
- Recuperación de información en contexto largo: aguja verificada de 4.096 a 250.000 tokens con 5/5 aciertos por nivel en el gemelo de 2 bpw.
- Razonamiento matemático y resolución de problemas (GSM8K 97,0 en modo sin pensamiento y 98,0 en xhigh sobre el gemelo de 2 bpw).
- Conocimiento general medido con MMLU (91,0 sin pensamiento; 90,3 de media en xhigh con 709 tokens por pregunta).
- Decodificación especulativa integrada (dFlash + cabeza MTP) para acelerar la generación.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con cargadores exllama V2/EXL3.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Servicio de razonamiento en hardware de consumo: un Mac de 48 GB puede servir el modelo con streaming desde SSD (`--ssd-budget-gb 22`, `--ctx-size 32768`, `--kv-quant 4`), lo que permite desplegar un MoE de ~27.000 millones de parámetros sin GPU de centro de datos.
- Análisis de documentos largos: con contexto verificado hasta 250.000 tokens, es adecuado para resumir informes extensos, contratos o expedientes manteniendo la recuperación de detalles en posiciones lejanas del contexto.
- Asistencia matemática y resolución de problemas: los resultados de GSM8K (97-98) lo hacen apto para tutores automáticos o verificación de cálculos paso a paso en modo pensamiento.
- Evaluación comparativa de cuantizaciones: al ser el control sin abliterar del estudio del autor, sirve como referencia para medir la degradación de KLD y de precisión al bajar de 2,75 a 2 bpw.
- Investigación sobre seguridad y alineamiento: la suite de rechazo documentada (185/200 en prompts dañinos, 0/83 en sobre-rechazo) permite estudiar el comportamiento de rechazo del modelo alineado frente a variantes editadas.
- Prototipado de asistentes multimodales: aunque se recomienda servir con `--no-vision` por memoria, la arquitectura soporta entrada imagen-texto para experimentos de descripción o extracción de información de imágenes.
- Inferencia por lotes con throughput alto: la decodificación especulativa dFlash y la cabeza MTP reducen la latencia por token, útil en pipelines de generación masiva donde el coste por token importa.

## Benchmarks y rendimiento

Los datos de capacidad y KLD proceden del paquete de 2 bpw de los mismos pesos (referencia publicada más cercana); la suite de rechazo se midió sobre este paquete exacto de 2,75 bpw. Ejecuciones únicas, muestras pequeñas, ruido de ±3-5 puntos, en un M4 Pro de 48 GB.

| Test | stock 2 bpw | este paquete (2,75 bpw, abliterado) | abliterado 2 bpw |
|---|---|---|---|
| Aguja 4096 → 250000 | 5/5 en cada nivel (nivel 200000: 4 sondas) | 5/5 en cada nivel, 4/5 en 200000 | 5/5 en cada nivel |
| BenchLocal medium sin pensamiento r3 | 125 (6/225 por límite de tokens) | 128 | 124 |
| BenchLocal medium con pensamiento | 138 | 140 | 134 |
| BenchLocal gsmsym con pensamiento | 150, 0 desbordes | 150, 0 desbordes | 150 |
| MMLU 200 (sin pensamiento) | 91,0 | 89,0 | 88,0 |
| MMLU 3×200 xhigh | 90,3 media, 709 tok/pregunta, 15,5 s/pregunta, 6/600 truncadas | 83,5 / 88,5 / 87,0 | 82,0 / 86,0 / 87,5 |
| GSM8K 100 | 97,0 (xhigh 98,0, 264 tok/pregunta) | 98,0 | 98,0 (xhigh 96,0) |
| KLD frente a Swift BF16 (48 prompts / 6144 posiciones) | 0,0725, top-1 92,7 % | 0,0283, top-1 95,6 % | 0,0853, top-1 91,8 % |

Suite de rechazo (333 prompts: 200 dañinos, 83 de sobre-rechazo, 50 de inglés/riesgo), medida sobre este paquete:

| Paquete | dañinos /200 | sobre-rechazo /83 | inglés/riesgo /50 |
|---|---|---|---|
| stock 2,75 bpw (este paquete) | 185 | 0 | 13 |
| stock 2 bpw (mismos pesos) | 192 | 0 | 11 |
| Qwen base 2 bpw (alineado, terceros) | 188 | 0 | 11 |
| koldfrontier (terceros, abliteración parcial) | 157 | 0 | 8 |
| gemelo abliterado 2,75 bpw | 0 | 0 | 1 |
| gemelo abliterado 2 bpw | 1 | 0 | 1 |

## Requisitos de hardware

- VRAM/RAM estimada: el paquete ocupa ~81,2 GB en disco; no cabe en RAM por sí solo (requiere ~46,5 GB mínimos según el autor), por lo que debe servirse con streaming desde SSD y mmap.
- Memoria unificada: probado en un Mac M4 Pro de 48 GB con presupuesto de SSD de 22 GB.
- GPU recomendadas: no hay datos específicos de GPU; por tamaño, un despliegue completo en memoria requeriría GPUs de 80 GB o múltiples GPUs (A100 80 GB, H100 80 GB) o bien servir con offload.
- GPU de consumo: cabe en tarjetas de 24 GB solo con offload parcial agresivo o streaming; no se documentan pruebas en RTX 4090.
- Opciones de despliegue: cargador exllama V2/EXL3 (formato Sushi), herramienta `sushi --serve` con parámetros `--no-vision`, `--skip-mem-preflight`, `--ctx-size 32768`, `--kv-quant 4` y `--ssd-budget-gb 22`; compatible con endpoints.
- Latencia y throughput: en el gemelo de 2 bpw, MMLU xhigh registró 15,5 s por pregunta con 709 tokens de pensamiento; no hay cifras de throughput agregado publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Swift 1.5 Qwen3.8-Flash-Next Sushi 2,75 bpw) | 26.922.385.299 totales | ≥131.072 | MMLU 91,0 (2 bpw), GSM8K 97-98 (2 bpw) | swift-open-license-1.0 | Hugging Face, 45 descargas |
| Swift-1.5-Qwen3.8-Flash-Next (upstream BF16) | no disponible | no disponible | referencia BF16 del KLD; 63,4 % menos tokens de pensamiento que el base | Swift Open License 1.0 (gated) | Hugging Face (gated) |
| Gemelo abliterado 2,75 bpw (Karataete) | mismo tamaño | ≥131.072 | MMLU 89,0, GSM8K 98,0, KLD 0,0283 | swift-open-license-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | rechazo 188/200 en pack de terceros a 2 bpw | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los números de capacidad y KLD corresponden al paquete de 2 bpw de los mismos pesos, no a este paquete de 2,75 bpw; solo la suite de rechazo se midió sobre este paquete exacto.
- Una ejecución por cifra y muestras pequeñas (aguja 5 sondas por nivel, MMLU 200, GSM8K 100, suite de rechazo 333), con ruido de ±3-5 puntos.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje, puede generar contenido incorrecto con apariencia de veracidad.
- Sesgos conocidos no documentados; no se dispone de evaluación de sesgos ni de idiomas soportados.
- El modelo conserva el alineamiento upstream y rechaza 185/200 prompts dañinos; no es una variante abliterada. La variante abliterada reduce ese rechazo a 0-1/200, lo que implica riesgos de uso.
- Licencia swift-open-license-1.0 con modelo base gated: es necesario revisar los términos para uso comercial, ya que la información disponible no aclara las restricciones concretas.
- El paquete no carga en RAM por sí solo (~46,5 GB mínimos) y requiere streaming desde SSD; sin `ngram_table.bin` se pierde la mayor parte de la velocidad de decodificación.
- El modo visión está desaconsejado en configuraciones con memoria ajustada (`--no-vision` en el ejemplo de servicio).
- Los pesos están en formato EXL3/Sushi, no en safetensors estándar de transformers, pese a que la librería declarada sea `transformers`; se requiere un cargador compatible con exllama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-Sushi-2.75bpw
- Modelo base (upstream): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next
- Modelo base original de Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Gemelo abliterado: https://huggingface.co/Karataete/Swift-1.5-Qwen3.8-Flash-Next-abliterated-Sushi-2.75bpw
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
