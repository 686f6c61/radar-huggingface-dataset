# Honkware/Hy4.1-flash-exl3-2.0bpw

## Resumen

Hy4.1-flash-exl3-2.0bpw es una cuantización EXL3 a 2,0 bits por peso (2,13 bpw efectivos) del modelo multimodal tencent/Hy4.1-flash, realizada por Honkware con la herramienta pack-llama y destinada al motor de inferencia ExLlamaV3. El modelo base es una arquitectura MoE de 155B de parámetros con un módulo Engram de 63,5B y una torre de visión ViT, lo que lo sitúa en la categoría de modelos imagen-texto de gran escala.

La relevancia de esta versión radica en la compresión extrema: reduce el peso en disco a 60,9 GB y el consumo de VRAM a unos 38,5 GiB, manteniendo texto y visión operativos en ExLlamaV3 1.7.5 estándar. Para ello se omite la cabeza MTP DFly2-LC (no soportada aún por el motor) y la tabla Engram cuantizada (K=2) se mantiene residente en CPU, de modo que ExLlamaV3 la transmite desde la memoria del sistema.

El coste de esta compresión es medible: frente a BF16, la perplejidad en wiki2 aumenta un 14,53 % (8,99 frente a 7,85 de referencia) y la divergencia KL es de 0,2872. Es, por tanto, una opción orientada a maximizar la cobertura de hardware a costa de una degradación apreciable de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con modulo Engram y torre de vision ViT; cuantizacion EXL3 (mul1) |
| Parametros totales | 21.797.084.237 segun metadatos del Hub; la model card del cuantizador describe el modelo base como 155B MoE + 63,5B Engram + ViT |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,0 bpw (2,13 bpw efectivos), head bits 5, torre de vision a 6 bits, tablas Engram K=2 residentes en CPU |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash combina una arquitectura Mixture of Experts de 155B de parametros con un modulo Engram de 63,5B y una torre de vision ViT, lo que le permite procesar entradas de imagen y texto. La cuantizacion se ha generado con pack-llama usando asignacion de bits sensible a la sensibilidad de cada capa y un pulido posterior a la cuantizacion (`--effort max --polish ridge --out-scales auto`). El formato resultante es EXL3 con modo mul1 y 5 bits para las cabezas.

Un detalle tecnico relevante es que el config.json se construyo con `dfly_num_hidden_layers: 0`, lo que elimina la cabeza MTP DFly2-LC del modelo base porque ExLlamaV3 1.7.5 todavia no la soporta. Esto permite cargar texto y vision de forma directa en versiones estandar del motor. La tabla Engram cuantizada (K=2) no reside en GPU: ExLlamaV3 la transmite desde la RAM del sistema, por lo que la VRAM indicada (38,5 GiB) no la incluye. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Comprension de imagenes y texto combinados mediante la torre de vision ViT cuantizada a 6 bits.
- Razonamiento y generacion de codigo: capacidades propias del modelo base, no verificadas en esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Carga mediante TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python de ExLlamaV3.

## Casos de uso

- Servidor local compatible con OpenAI: desplegando el modelo con TabbyAPI se obtiene un endpoint HTTP que sustituye a clientes OpenAI sin cambios de codigo, util para entornos con requisitos de privacidad y presupuesto de VRAM limitado a unos 40 GiB.
- Analisis de documentos con imagenes: la combinacion de torre ViT y modelo de lenguaje permite extraer informacion de capturas, formularios o diagramas en flujos de oficina, siempre que se acepte la perdida de calidad de la cuantizacion a 2 bpw.
- Asistente conversacional multimodal en estacion de trabajo: con una GPU de 48 GB (A6000, L40S) o dos GPU consumer de 24 GB, el modelo cabe en 38,5 GiB de VRAM y ofrece chat con imagenes integrado en text-generation-webui.
- Prototipado de pipelines de vision-lenguaje: la API Python de ExLlamaV3 permite embeber el modelo en scripts de investigacion para evaluar tareas de captioning o VQA antes de invertir en hardware mayor.
- Evaluacion comparativa de cuantizaciones: al existir variantes de 2,0, 3,0, 3,5 y 4,0 bpw del mismo modelo, este checkpoint sirve para medir el impacto de la compresion en tareas concretas antes de elegir una variante de mayor calidad.
- Inferencia en entornos con RAM abundante y VRAM ajustada: la tabla Engram residente en CPU aprovecha memoria del sistema, lo que permite ejecutar un modelo de escala 155B en configuraciones donde no cabria en VRAM completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye metricas de calidad de cuantizacion medidas con qbench frente a BF16:

| Build | Huella | KL wiki2 | PPL wiki2 (delta) | KL self-gen | PPL self-gen (delta) |
|---|---|---|---|---|---|
| 2,0 bpw H5 (este) | 60,9 GB / 38,5 GiB VRAM | 0,2872 | 8,99 (+14,53 %) | 0,1545 | 1,99 (+15,62 %) |
| 3,0 bpw H6 | 88,1 GB / 56,4 GiB VRAM | 0,1066 | 8,35 (+6,38 %) | 0,0440 | 1,79 (+4,05 %) |
| 3,5 bpw H6 | 105,8 GB / 65,6 GiB VRAM | 0,0587 | 8,04 (+2,38 %) | 0,0231 | 1,75 (+2,05 %) |
| 4,0 bpw H6 | 115,5 GB / 74,6 GiB VRAM | 0,0399 | 7,84 (-0,19 %) | 0,0140 | 1,70 (-1,19 %) |

Referencias BF16: PPL wiki2 de 7,85 (32x2048, plantilla) y PPL self-gen de 1,72.

## Requisitos de hardware

- VRAM estimada: 38,5 GiB para el modelo en GPU, sin contar la tabla Engram cuantizada (K=2), que reside en CPU y se transmite desde la RAM del sistema.
- Almacenamiento: 60,9 GB para el repositorio completo.
- GPU recomendadas: A6000, L40S, RTX A6000 Ada o A100 40GB/80GB por capacidad de VRAM; tambien posible en configuraciones multi-GPU con dos RTX 4090 o RTX 5090 de 24 GB.
- GPU consumer: no cabe en una unica GPU consumer de 24 GB; requiere al menos dos.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.5), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-exl3-2.0bpw | 155B MoE + 63,5B Engram + ViT (segun model card) | no disponible | PPL wiki2 8,99 (+14,53 %) | other | Hugging Face, formato EXL3 |
| Hy4.1-flash-exl3-3.0bpw | mismo modelo base | no disponible | PPL wiki2 8,35 (+6,38 %) | other | Hugging Face, formato EXL3 |
| Hy4.1-flash-exl3-4.0bpw | mismo modelo base | no disponible | PPL wiki2 7,84 (-0,19 %) | other | Hugging Face, formato EXL3 |
| tencent/Hy4.1-flash (BF16) | mismo modelo base | no disponible | referencia (PPL 7,85) | other | Hugging Face |

No se dispone de datos de modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2,0 bpw degrada la perplejidad un 14,53 % en wiki2 y un 15,62 % en self-gen respecto a BF16; la divergencia KL de 0,2872 es alta y puede afectar a tareas sensibles a la precision.
- La cabeza MTP DFly2-LC del modelo base se ha eliminado (dfly_num_hidden_layers: 0), por lo que no se dispone de decodificacion especulativa nativa.
- La tabla Engram cuantizada (K=2) se transmite desde la RAM del sistema; el rendimiento dependera del ancho de banda de la memoria del host.
- Requiere ExLlamaV3 >= 1.7.5; no funciona con otros motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI).
- Licencia "other": no se detallan los terminos de uso comercial en la informacion disponible; es necesario consultar la licencia del modelo base tencent/Hy4.1-flash antes de un despliegue en produccion.
- No se han publicado datos sobre sesgos, idiomas soportados, riesgo de alucinacion ni longitud de contexto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria inexistente.
- La discrepancia entre los parametros de metadatos del Hub (21,8B) y la descripcion de la model card (155B MoE + 63,5B Engram) debe verificarse antes de planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Hy4.1-flash-exl3-2.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Variante 3.0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.0bpw
- Variante 3.5 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-3.5bpw
- Variante 4.0 bpw: https://huggingface.co/Honkware/Hy4.1-flash-exl3-4.0bpw
- Coleccion de variantes: https://huggingface.co/collections/Honkware/hy41-flash-exl3-6b2d1b14c9173d0a8bf9cc8d
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
