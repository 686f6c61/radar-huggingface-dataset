# HumanjavaEnterprises/Ergo-upstream-GGUF

## Resumen

Ergo es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Amazon FMR (Amazon Frontier Model Research), con 1,1 billones de parametros totales y aproximadamente 55.000 millones de parametros activos por token. La entrada que nos ocupa, `HumanjavaEnterprises/Ergo-upstream-GGUF`, no es el modelo original sino una cuantizacion comunitaria del checkpoint BF16 oficial de Amazon, publicada bajo la licencia open weights de Amazon. El trabajo de cuantizacion lo firma HumanjavaEnterprises y su objetivo es claro: hacer que un modelo de escala trillonaria sea ejecutable en hardware de workstation real, en concreto una unica GPU de 96 GB mas memoria RAM del sistema.

La relevancia de esta ficha esta en el metodo. Los expertos enrutados se cuantizan a aproximadamente 1,9 bits por peso mediante una importance matrix calculada especificamente sobre este modelo y que cubre los 256 expertos de cada capa MoE, mientras que el resto de tensores se mantienen en Q8_0. El resultado es un GGUF de unos 265 GiB que corre sobre llama.cpp upstream sin parches, con velocidades documentadas de 7,4 tok/s en una tarjeta de 96 GB, 16,87 tok/s activando la cache de expertos y 20,98 tok/s con dos tarjetas. Es, por tanto, un caso practico de inferencia de un MoE de 1,1T en precision efectiva muy baja pero con evaluaciones de calidad publicadas (perplejidad, GSM8K, MMLU).

Conviene subrayar que el autor declara explicitamente lo que no ha verificado: la fidelidad frente a BF16 en todas las tareas y el comportamiento en contextos largos mas alla de 8k. Esta ficha refleja esa informacion tal cual, sin extrapolaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); 64 capas inferidas del patron de offload `blk.0` a `blk.63` |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones por token |
| Longitud de contexto | 32.768 tokens en los comandos de referencia; soporta contextos mayores segun el autor, pero solo se ha medido a 8k |
| Tipos de cuantizacion | IQ2_XXS para los expertos enrutados (aprox. 1,9 bits por peso) con importance matrix; Q8_0 para el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weights-license (categoria `other`) |
| Formato de pesos | GGUF (7 shards: `Ergo-IQ2_XXS-onecard-00001-of-00007.gguf` y siguientes); repo de 286,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 1,1 billones de parametros con 55.000 millones activos, distribuido en 64 capas segun los patrones de offload que aparecen en los comandos de ejemplo (capas 0 a 63). Cada capa MoE contiene 256 expertos enrutados, dato que la model card menciona al describir la cobertura de la importance matrix. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO; la model card de esta cuantizacion no los detalla y la del modelo base no se ha proporcionado.

La innovacion tecnica de esta publicacion no esta en la arquitectura sino en el proceso de cuantizacion. Se calcula una importance matrix sobre el propio modelo para ponderar la cuantizacion de los 256 expertos de cada capa, lo que permite bajar los expertos a aproximadamente 1,9 bits por peso manteniendo el resto de tensores en Q8_0. El build es reproducible: el repositorio GitHub del autor incluye la receta y las herramientas para repetirlo sobre cualquier checkpoint de Ergo. El modelo conserva el template de chat original de Amazon, que define un formato de tool calling delimitado por etiquetas ctrl3 y ctrl4, interpretable por el parser `--jinja` de llama.cpp, incluida la llamada paralela. Tambien conserva el modo de razonamiento, que puede desactivarse con `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto conversacional multi-turno, con el mismo comportamiento de respuesta y rechazo que el modelo base, ya que no hay fine-tuning ni edicion de conducta.
- Razonamiento explicito activable o desactivable mediante el parametro `enable_thinking` del template de chat.
- Tool calling y function calling integrados en el template de Ergo (formato de etiquetas ctrl3/ctrl4), con soporte de llamadas paralelas a traves del parser de llama.cpp. El autor advierte que no se han probado en este build.
- Razonamiento matematico y resolucion de problemas: GSM8K al 96,4% con razonamiento desactivado.
- Conocimiento general y respuesta a preguntas de opcion multiple: MMLU al 82,6% con razonamiento desactivado.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible; la model card solo declara `text-generation`.

## Casos de uso

- Despliegue de un modelo frontera en una workstation de un solo servidor: con una GPU de 96 GB y 256 GB de RAM se ejecuta el modelo completo, sin poda, a 7,4 tok/s, lo que permite ofrecer un asistente de alta calidad en entornos con requisitos de soberania del dato y sin dependencia de API externas.
- Razonamiento matematico por lotes: con GSM8K al 96,4% en modo sin razonamiento y decodificacion voraz, es adecuado para pipelines offline de resolucion de problemas verificables donde el throughput importa mas que la latencia interactiva.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye la receta completa y las herramientas de build, de modo que un equipo de investigacion puede reproducir la cuantizacion sobre otros checkpoints de Ergo y medir la degradacion con las mismas pruebas (perplejidad, GSM8K, MMLU, tasa de rechazo).
- Servicio conversacional con cache de expertos: activando `--moe-cache-mib` se alcanzan 16,87 tok/s con los mismos pesos, suficiente para un chat de baja concurrencia (`-np 1`) con contexto de 32k, por ejemplo un asistente interno de documentacion tecnica.
- Despliegue en dos GPU de 96 GB: repartiendo las capas 1 a 30 entre ambas tarjetas y sumando la cache de expertos se llega a 20,98 tok/s, lo que hace viable un endpoint de generacion para un equipo pequeno con latencia aceptable.
- Integracion en herramientas basadas en llama.cpp: al correr sobre llama.cpp upstream, el modelo se puede cargar desde cualquier interfaz compatible (servidor OpenAI-like de `llama-server`, clientes con `endpoints_compatible`), lo que facilita incorporarlo a un stack existente sin adaptadores propietarios.
- Experimentacion con tool calling en agentes: el template define un formato de llamada a herramientas con soporte de llamadas paralelas; aunque el autor no lo ha validado en este build, sirve como banco de pruebas para agentes multi-paso sobre un modelo de gran escala.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion. Todas las pruebas con razonamiento desactivado y decodificacion voraz, salvo donde se indique.

| Evaluacion | Resultado |
|---|---|
| Perplejidad wikitext-2 (contexto 512, 150 fragmentos) | 3,2526 ± 0,0311 |
| GSM8K (250 problemas) | 241/250 = 96,4% |
| MMLU (500 preguntas, muestra con semilla) | 413/500 = 82,6% |
| Tasa de rechazo (20 casos) | 19/20 |
| GSM8K con cache de expertos, una tarjeta | 241/250 (identico) |
| MMLU con cache de expertos, una tarjeta | 412/500 (McNemar exacto p = 1,0 frente a 413) |
| GSM8K con dos tarjetas y cache | 243/250 |
| MMLU con dos tarjetas y cache | 414/500 |

Rendimiento de decodificacion medido en una RTX PRO 6000 Blackwell Max-Q de 96 GB con un Xeon w5-3525 de 16 nucleos y 256 GB de DDR5:

| Configuracion | Tokens por segundo |
|---|---|
| Una tarjeta, expertos de capas 1-15 en GPU | 7,4 (media ponderada por tokens en las evaluaciones); 6-7 en chats cortos |
| Una tarjeta con cache de expertos (`--moe-cache-mib 24000`) | 16,87 (mediana); 10,6 sin `--moe-cache-cpu-share 0.7` |
| Dos tarjetas con cache y reparto de capas 1-30 | 20,98 (mediana) |
| Dos tarjetas sin cache, capas 1-38 repartidas | 12,1 |
| Con mmap en lugar de `-lm none` | aprox. 1,5 |

No hay una linea base en precision completa medida localmente: los originales BF16 (2,2 TB) y MXFP4 (583 GiB) no caben en la maquina de pruebas, segun el autor.

## Requisitos de hardware

- VRAM: aproximadamente 88 GB en uso con el comando de una tarjeta y capas 1-15 en GPU; aproximadamente 85 GB con la cache de expertos; aproximadamente 82 + 84 GB con dos tarjetas.
- RAM del sistema: aproximadamente 180 GB con el comando base de una tarjeta; aproximadamente 215 GiB libres con la cache de expertos (los expertos deben estar en RAM fijada, `-lm none` es obligatorio); aproximadamente 130 GiB con la configuracion de dos tarjetas.
- GPU recomendadas: RTX PRO 6000 Blackwell Max-Q de 96 GB (probada); cualquier GPU con 96 GB o mas de VRAM. Con mas VRAM se pueden mover mas capas de expertos a la GPU (aproximadamente 3,8 GiB por capa) y la decodificacion acelera.
- GPU de consumo: no cabe en ninguna GPU de consumo actual; el modelo completo ocupa unos 265 GiB y requiere una tarjeta de 96 GB mas RAM masiva. No es viable en una RTX 4090 de 24 GB.
- Opciones de despliegue: llama.cpp upstream (`ee467158` o posterior) mediante `llama-server`; cualquier herramienta basada en llama.cpp puede cargarlo. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de tipo OpenAI.
- Notas de rendimiento: `-lm none` es imprescindible (con mmap la decodificacion cae a aproximadamente 1,5 tok/s); `--cache-ram 0` evita que la cache de prompts de llama-server crezca sobre la RAM reservada; `-np 1` porque el modelo no esta pensado para concurrencia en este hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo (esta cuantizacion GGUF) | 1,1 T | 55 B | 32k configurado; medido a 8k | amazon-ergo-open-weights-license | GGUF en Hugging Face; BF16 y MXFP4 en el repo de Amazon |
| Ergo BF16 (original) | 1,1 T | 55 B | no disponible | amazon-ergo-open-weights-license | safetensors, 2,2 TB |
| Ergo MXFP4 (original) | 1,1 T | 55 B | no disponible | amazon-ergo-open-weights-license | 583 GiB |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada, por lo que no se ofrece una comparacion de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: los expertos estan a aproximadamente 1,9 bits por peso y el autor reconoce que se espera cierta perdida frente a BF16. No existe una linea base local en precision completa, asi que la magnitud de esa perdida en tareas distintas de las evaluadas no esta cuantificada.
- Contexto largo no verificado: las mediciones se hicieron a 8k; el autor afirma que Ergo soporta contextos mayores pero no lo ha probado en este build.
- Tool calling no probado: aunque el template define el formato y llama.cpp lo parsea, el autor declara que las llamadas a herramientas no se han validado en esta cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad ni de calibracion para este build.
- Sesgos: no disponible; la model card no documenta sesgos conocidos.
- Idiomas: no disponible; no se especifica la cobertura linguistica.
- Licencia: `amazon-ergo-open-weights-license`, una licencia de pesos abiertos con condiciones propias. Antes de un uso comercial hay que revisar el archivo LICENSE.md del repositorio; no es una licencia permisiva estandar tipo Apache o MIT.
- Requisitos de infraestructura severos: sin una GPU de 96 GB y 180-215 GiB de RAM, el modelo no es desplegable. La configuracion con mmap degrada a aproximadamente 1,5 tok/s.
- Concurrencia limitada: los comandos de referencia usan `-np 1`; el rendimiento con multiples peticiones simultaneas no esta documentado.
- Este repositorio es una cuantizacion no oficial de un tercero, no una publicacion de Amazon; la responsabilidad sobre la fidelidad del build recae en el autor de la cuantizacion.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/HumanjavaEnterprises/Ergo-upstream-GGUF
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo Ergo de Amazon: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio de la receta de cuantizacion: https://github.com/HumanjavaEnterprises/ergo-upstream
- Instrucciones de build: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/build/README.md
- Resultados de evaluacion: https://github.com/HumanjavaEnterprises/ergo-upstream/blob/main/EVALS.md
