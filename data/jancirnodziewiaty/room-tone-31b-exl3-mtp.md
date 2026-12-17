# jancirnodziewiaty/Room-Tone-31B-exl3-mtp

## Resumen

Room-Tone-31B-exl3-mtp es una cuantizacion en formato exl3 del modelo base ReadyArt/Room-Tone-31B, publicada por el usuario jancirnodziewiaty. El repositorio incluye dos variantes de pesos cuantizados (4.0 y 2.5 bits por peso) junto con un drafter MTP (multi-token prediction) en un subdirectorio aparte, pensado para acelerar la decodificacion especulativa mediante exllamav3. El modelo base tiene 31.000 millones de parametros y la cuantizacion busca reducir el espacio en disco y la VRAM necesaria para inferencia local.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 31B en tarjetas graficas de consumo (24 GB para la variante 4bpw y 16 GB para la 2.5bpw) manteniendo contextos de aproximadamente 131.000 tokens con decodificacion especulativa activada. El drafter MTP proviene de google/gemma-4-31B-it-assistant y se comparte entre las cuantizaciones de la serie basadas en Gemma, sin ajuste especifico por finetune.

No se dispone de informacion sobre la licencia del modelo base, los idiomas soportados ni el pipeline de la tarea en la informacion proporcionada. El repositorio ocupa 32,9 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma, segun el drafter asociado; no confirmada en la model card) |
| Parametros totales | 31B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | ~131.000 tokens con MTP drafting activado |
| Tipos de cuantizacion | exl3: 4.0 bits por peso (scale mul 1) y 2.5 bits por peso (scale mul 1.25); drafter MTP en exl3 a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | no disponible (hereda la del modelo base ReadyArt/Room-Tone-31B) |
| Formato de pesos | exl3 (safetensors cuantizados en shards con indice) |

Variantes incluidas en el repositorio:

| Variante | Formato | Tamano | Notas |
|---|---|---|---|
| exl3-4bpw/ | exl3 4.0 bpw (scale mul 1) | 17,7 GiB (19,0 GB decimales) | pesos del modelo, tres shards mas indice |
| exl3-2.5bpw/ | exl3 2.5 bpw (scale mul 1.25) | 12,6 GiB (13,5 GB decimales) | pesos del modelo, dos shards mas indice |
| mtp-b4/ | exl3 MTP drafter, cabeza de 4 capas | 0,31 GiB | drafter para decodificacion especulativa |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base. El drafter MTP asociado proviene de google/gemma-4-31B-it-assistant, lo que sugiere que el modelo base deriva de la familia Gemma, aunque esta relacion no se confirma explicitamente. El drafter es una cabeza de 4 capas convertida a exl3 y compartida entre las cuantizaciones de la serie, sin ajuste por finetune.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es el uso de decodificacion especulativa mediante MTP (multi-token prediction) junto con el motor de inferencia exllamav3, que permite mantener contextos largos (~131k) con requisitos de VRAM reducidos gracias a la cuantizacion exl3.

## Capacidades

- Generacion de texto autoregresiva con el modelo base cuantizado.
- Decodificacion especulativa acelerada mediante el drafter MTP incluido en mtp-b4/.
- Contexto largo de aproximadamente 131.000 tokens con MTP drafting activado.
- Capacidades derivadas del modelo base ReadyArt/Room-Tone-31B: no detalladas en la informacion disponible.
- Soporte de tool calling, agentes, vision o audio: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en tarjetas de 24 GB: la variante 4bpw (17,7 GiB) cabe en una GPU de 24 GB o repartida en un total de 24 GB de VRAM, permitiendo ejecutar un modelo de 31B con contexto de ~131k y decodificacion especulativa.
- Despliegue en tarjetas de 16 GB: la variante 2.5bpw (12,6 GiB) cabe en una GPU de 16 GB con MTP drafting y contexto de ~131k, adecuada para estaciones de trabajo con VRAM limitada.
- Procesamiento de documentos largos: el contexto de ~131k tokens permite analizar contratos, informes o articulos extensos en una sola pasada sin trocear el texto.
- Generacion asistida con baja latencia: el drafter MTP acelera la generacion de tokens al predecir varios tokens por paso, util en aplicaciones interactivas donde la latencia percibida importa.
- Experimentacion e investigacion en cuantizacion: el repositorio sirve como referencia para comparar el impacto de 4.0 frente a 2.5 bpw en calidad y rendimiento sobre un mismo modelo base.
- Integracion en pipelines de inferencia con exllamav3: el modelo se carga directamente desde la carpeta de cuantizacion con el drafter adjunto, lo que facilita su uso en entornos que ya emplean exllamav3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,7 GiB para la variante 4bpw y 12,6 GiB para la 2.5bpw, mas 0,31 GiB del drafter MTP; la model card indica que la 4bpw cabe en 24 GB y la 2.5bpw en 16 GB con MTP drafting a ~131k de contexto.
- GPU recomendadas: no se especifican modelos concretos; por VRAM, la 4bpw encaja en tarjetas de 24 GB (por ejemplo, RTX 3090, RTX 4090 o reparto entre varias GPU con 24 GB totales) y la 2.5bpw en tarjetas de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (variante 4bpw) y de 16 GB (variante 2.5bpw).
- Opciones de despliegue: exllamav3 es el unico motor indicado en la model card; requiere cargar el modelo desde la carpeta de cuantizacion y adjuntar el drafter de mtp-b4/.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas. Como referencia estructural, las dos variantes de cuantizacion del propio repositorio se comparan entre si en la tabla de especificaciones (4.0 bpw frente a 2.5 bpw).

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Room-Tone-31B-exl3-mtp (4bpw) | 31B | ~131k con MTP | exl3 | no disponible |
| Room-Tone-31B-exl3-mtp (2.5bpw) | 31B | ~131k con MTP | exl3 | no disponible |
| ReadyArt/Room-Tone-31B (base) | 31B | no disponible | safetensors | no disponible |

## Limitaciones y advertencias

- La licencia no esta indicada en el repositorio; los pesos heredan la licencia del modelo base ReadyArt/Room-Tone-31B, que no se detalla en la informacion disponible. Antes de un uso comercial es necesario verificar la licencia del modelo base.
- La cuantizacion a 2.5 bpw puede degradar la calidad de generacion respecto a 4.0 bpw y al modelo base sin cuantizar; no se aportan evaluaciones que cuantifiquen esa perdida.
- El repositorio depende exclusivamente de exllamav3 como motor de inferencia; no se indica compatibilidad con llama.cpp, vLLM, Ollama u otros.
- El drafter MTP se comparte entre cuantizaciones de la serie y no esta ajustado especificamente para este finetune, lo que puede limitar la tasa de aceptacion de tokens especulativos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto mas alla del dato de ~131k con MTP.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni resultados de benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jancirnodziewiaty/Room-Tone-31B-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Room-Tone-31B
- Drafter MTP de origen: https://huggingface.co/google/gemma-4-31B-it-assistant
- Motor de inferencia exllamav3: https://github.com/turboderp-org/exllamav3
