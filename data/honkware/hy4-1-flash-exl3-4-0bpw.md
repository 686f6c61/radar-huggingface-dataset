# Honkware/Hy4.1-flash-exl3-4.0bpw

## Resumen

Hy4.1-flash-exl3-4.0bpw es una cuantizacion EXL3 a 4,0 bits por peso (4,14 bpw efectivos) del modelo tencent/Hy4.1-flash, realizada por Honkware mediante la herramienta pack-llama. El modelo base es un MoE multimodal de 155.000 millones de parametros con un modulo Engram de 63.500 millones y una torre de vision ViT; el checkpoint cuantizado conserva un total de 41.156.975.693 parametros en disco (115,5 GB) y ocupa aproximadamente 74,6 GiB de VRAM en GPU, con la tabla Engram cuantizada residente en RAM del sistema.

La ficha es relevante para desarrolladores que quieran ejecutar un MoE multimodal grande en hardware local o en servidores con una o varias GPU de gama alta, usando el runtime ExLlamaV3 (1.7.5 o superior) y cargadores compatibles como TabbyAPI o text-generation-webui. La cuantizacion aplica asignacion de bits sensible a la sensibilidad y un pulido posterior a la cuantizacion, con cabezas y torre de vision a 6 bits.

El checkpoint se publica con licencia "other" (heredada del modelo base) y sin lista de idiomas declarada en los metadatos. Las etiquetas del Hub indican soporte de vision, image-text-to-text y conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer MoE + modulo Engram + torre de vision ViT); arquitectura del modelo base tencent/Hy4.1-flash |
| Parametros totales | 41.156.975.693 (checkpoint cuantizado en disco); modelo base: 155B MoE + 63,5B Engram + ViT |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (`mul1`), 4,0 bpw (4,14 bpw efectivos), cabezas a 6 bits, torre de vision a 6 bits, tablas Engram `K=4` (residentes en CPU) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE multimodal que combina una arquitectura de mezcla de expertos de 155.000 millones de parametros con un modulo Engram de 63.500 millones y una torre de vision ViT. La model card del checkpoint cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La cuantizacion se ha generado con pack-llama (`--effort max --polish ridge --out-scales auto`) sobre ExLlamaV3 1.7.5, empleando asignacion de bits sensible a la sensibilidad y un pulido posterior. El checkpoint se construyo con `dfly_num_hidden_layers: 0` en `config.json`, lo que omite la cabeza MTP DFly2-LC del modelo base porque ExLlamaV3 1.7.5 aun no la soporta; de este modo, texto y vision cargan directamente en versiones estandar de ExLlamaV3 >= 1.7.5. La tabla Engram cuantizada (`K=4`) permanece en RAM del sistema y ExLlamaV3 la transmite desde ahi, por lo que no se contabiliza en la VRAM indicada.

## Capacidades

- Generacion de texto conversacional en modo chat, segun el pipeline image-text-to-text y la etiqueta conversational.
- Procesamiento de imagenes y texto (image-text-to-text) mediante la torre de vision ViT incluida en el checkpoint.
- Razonamiento y generacion de codigo: no disponible en la informacion proporcionada (no hay datos especificos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declara lista de idiomas).
- Capacidades especiales: la cabeza MTP DFly2-LC del modelo base esta omitida en este checkpoint; no se documentan modos think, audio ni otras capacidades especiales.

## Casos de uso

- Asistente conversacional multimodal local: el checkpoint carga texto y vision en ExLlamaV3 y puede servir respuestas de chat sobre imagenes y texto mediante TabbyAPI como servidor HTTP compatible con OpenAI, lo que permite sustituir clientes OpenAI existentes sin cambiar el codigo de la aplicacion.
- Analisis de documentos con imagenes: al soportar image-text-to-text, puede emplearse para extraer informacion de capturas, diagramas o paginas escaneadas en flujos internos donde no se quiera enviar datos a una API externa.
- Despliegue en servidor con varias GPU: con 74,6 GiB de VRAM necesarios, encaja en configuraciones de dos o mas GPU de gama alta (por ejemplo, A100 80 GB o H100) y permite servir un MoE de 155B en infraestructura propia.
- Integracion en pipelines Python: la API directa de ExLlamaV3 permite incrustar el modelo en scripts de procesamiento por lotes de imagenes y texto, con la tabla Engram transmitida desde RAM del sistema.
- Evaluacion de cuantizaciones: el checkpoint publica metricas KL y PPL frente a BF16 (KL 0,0399 en wiki2 y 0,0140 en self-gen), lo que lo hace util como referencia para comparar variantes de 2,0, 3,0 y 3,5 bpw de la misma coleccion.
- Chat local con interfaz web: text-generation-webui con el loader ExLlamaV3 permite usar el modelo desde una UI local para pruebas de calidad y comparacion con otras cuantizaciones antes de llevarlo a produccion.
- Prototipado de aplicaciones de vision y lenguaje: la torre ViT a 6 bits conserva mas precision que el resto de pesos, lo que resulta adecuado para tareas donde la calidad de la comprension visual es critica.

## Benchmarks y rendimiento

La model card publica metricas de calidad de cuantizacion (KL y PPL frente a BF16) para las distintas variantes de la coleccion, no benchmarks de tareas como MMLU o HumanEval.

| Variante | Huella | VRAM | KL wiki2 | PPL wiki2 (delta) | KL self-gen | PPL self-gen (delta) |
|---|---|---|---|---|---|---|
| 2,0 bpw (H5) | 60,9 GB | 38,5 GiB | 0,2872 | 8,99 (+14,53 %) | 0,1545 | 1,99 (+15,62 %) |
| 3,0 bpw (H6) | 88,1 GB | 56,4 GiB | 0,1066 | 8,35 (+6,38 %) | 0,0440 | 1,79 (+4,05 %) |
| 3,5 bpw (H6) | 105,8 GB | 65,6 GiB | 0,0587 | 8,04 (+2,38 %) | 0,0231 | 1,75 (+2,05 %) |
| 4,0 bpw (H6) | 115,5 GB | 74,6 GiB | 0,0399 | 7,84 (-0,19 %) | 0,0140 | 1,70 (-1,19 %) |

Referencias BF16: PPL 7,85 en wiki2 (32x2048, plantilla aplicada) y PPL 1,72 en self-gen. Medido con `qbench`. La variante de 4,0 bpw es la de menor divergencia de la coleccion y queda ligeramente por debajo de la referencia en ambas metricas.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 74,6 GiB para el checkpoint de 4,0 bpw, sin contar la tabla Engram cuantizada (`K=4`), que reside en RAM del sistema y se transmite desde ahi.
- Alternativas de menor huella de la misma coleccion: 2,0 bpw con 38,5 GiB, 3,0 bpw con 56,4 GiB y 3,5 bpw con 65,6 GiB de VRAM.
- GPU recomendadas: configuraciones de dos o mas GPU de gama alta (A100 80 GB, H100) por el volumen de 74,6 GiB; no cabe en una RTX 4090 de 24 GB ni en GPU consumer de 48 GB.
- Opciones de despliegue: ExLlamaV3 >= 1.7.5 (API Python), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-exl3-4.0bpw (este) | 41,2B en disco; base 155B MoE + 63,5B Engram | no disponible | KL 0,0399 / PPL 7,84 (wiki2) | other | Hugging Face, ExLlamaV3 |
| Hy4.1-flash-exl3-3.5bpw | 105,8 GB en disco | no disponible | KL 0,0587 / PPL 8,04 (wiki2) | other | Hugging Face, ExLlamaV3 |
| Hy4.1-flash-exl3-3.0bpw | 88,1 GB en disco | no disponible | KL 0,1066 / PPL 8,35 (wiki2) | other | Hugging Face, ExLlamaV3 |
| Hy4.1-flash-exl3-2.0bpw | 60,9 GB en disco | no disponible | KL 0,2872 / PPL 8,99 (wiki2) | other | Hugging Face, ExLlamaV3 |

Comparacion con modelos de otras familias: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cabeza MTP DFly2-LC del modelo base esta omitida (`dfly_num_hidden_layers: 0`); no se puede usar decodificacion especulativa basada en esa cabeza con este checkpoint.
- Requiere ExLlamaV3 >= 1.7.5; versiones anteriores no cargaran el formato EXL3 de este build.
- La tabla Engram (`K=4`) se transmite desde RAM del sistema: el rendimiento dependera del ancho de banda de memoria del host y de la RAM disponible, no solo de la VRAM.
- Licencia "other" heredada del modelo base: es necesario revisar los terminos de tencent/Hy4.1-flash antes de cualquier uso comercial.
- No se declara lista de idiomas; el soporte multilingue no esta garantizado ni documentado en esta ficha.
- No hay datos de benchmarks de tareas (razonamiento, codigo, matematicas) para este checkpoint; las metricas publicadas solo miden fidelidad de cuantizacion.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser una cuantizacion a 4 bits, puede introducir degradaciones adicionales frente al BF16 en tareas sensibles.
- El checkpoint tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Hy4.1-flash-exl3-4.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/hy41-flash-exl3-6b2d1b14c9173d0a8bf9cc8d
- Variante 2,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-2.0bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.0bpw
- Variante 3,5 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.5bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
