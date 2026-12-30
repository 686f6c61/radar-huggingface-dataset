# frankmorales2020/deepseek-v4.1-flash-1214-gov-mask-ud-iq1_s-gguf

## Resumen

El repositorio `frankmorales2020/deepseek-v4.1-flash-1214-gov-mask-ud-iq1_s-gguf` empaqueta el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (un mixture-of-experts de 763 000 millones de parametros segun la model card del autor) junto a un checkpoint de aprendizaje continuo denominado gov_mask. El entrenamiento congela por completo el modelo base y aprende tres tareas consecutivas de clasificacion de noticias (AG News) mediante pequenos adaptadores insertados en los cuatro ultimos bloques del decodificador, con congelacion selectiva de unidades para evitar el olvido catastrofico.

La relevancia del trabajo es metodologica: demuestra que es posible encadenar tareas sobre un MoE de escala 763B manteniendo exactamente la precision de las tareas anteriores (olvido medido de 0,00 en las tres semillas evaluadas) usando una sola NVIDIA A100 de 80 GB. Todo el proceso se realizo con el modelo base cuantizado en UD-IQ1_S y 32 de las 40 capas en RAM del host.

El resultado se distribuye como un GGUF en cinco particiones de 233,0 GB totales, donde la primera particion anade 19 tensores `govmask.*` al shard de metadatos del modelo base. El checkpoint solo es utilizable con hooks personalizados, no con runtimes GGUF genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts (segun la model card del autor); el checkpoint anade adaptadores con LayerNorm sin parametros afines y compuertas GELU sobre los bloques 36, 37, 38 y 39 de 40 |
| Parametros totales | 763 000 millones segun la model card del autor (alcance no verificado; el recuento de parametros del hub no es concluyente) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (textos de entrenamiento truncados a 96 tokens) |
| Tipos de cuantizacion | UD-IQ1_S para los pesos base; adaptadores y cabezas en F16; mascaras en I8 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF en 5 particiones (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts de 763B parametros con 40 bloques de decodificador. Sobre el, el autor inserta cuatro adaptadores (uno por bloque, en los bloques 36 a 39) con 128 unidades cada uno y la formula `y = x + up(GELU(down(LayerNorm(x))) * mask)`, donde el LayerNorm no tiene parametros afines. Cada tarea dispone ademas de su propia cabeza de clasificacion binaria de 2 x 5120 parametros que lee el estado oculto final del ultimo token real tras un LayerNorm sin parametros. El entrenamiento por tarea sigue cuatro fases: fase 1 con todas las unidades libres entrenables y seguimiento de la utilidad CBP; asignacion a la tarea de una fraccion igual de las unidades libres de mayor utilidad, reinicializando el resto; fase 2 entrenando las unidades conservadas con las de tareas anteriores activas pero congeladas; y congelacion final de unidades y cabeza. Los gradientes solo fluyen por los cuatro ultimos bloques.

El entrenamiento se hizo sobre AG News (`fancyzhx/ag_news`) con tres tareas binarias: A (World vs Sports), B (Business vs Sci/Tech) y C (World vs Sci/Tech). Por clase se usaron 250 textos de entrenamiento y 100 de validacion extraidos del split de entrenamiento, y 500 textos de test del split de test, con particion fija `RandomState(0)` y truncado a 96 tokens. Se empleo Adam con tasa de aprendizaje 1e-3, tamano de lote 16, hasta 3 epocas en fase 1 y 2 en fase 2, con parada temprana sobre validacion (paciencia 2) y sin perdida JEPA. Las unidades asignadas por capa a las tareas A, B y C fueron 42, 43 y 43 respectivamente. El checkpoint publicado corresponde a la semilla 125, la de mejor precision de validacion. El hardware de entrenamiento fue una A100 de 80 GB en Colab, con el modelo base cargado mediante Unsloth desde `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` (UD-IQ1_S) y 32 de las 40 capas en RAM del host: el uso de VRAM se mantuvo en 33,7 GiB (pico de 39,0 GiB) y cada semilla tardo entre 2 y 2,5 horas.

## Capacidades

- Clasificacion binaria de noticias en tres tareas especializadas: World vs Sports, Business vs Sci/Tech y World vs Sci/Tech.
- Aprendizaje continuo con olvido nulo verificado: las tareas A y B conservaron exactamente la misma precision de test despues de aprender tareas posteriores, con un hash de sus unidades comprobado tras cada tarea.
- Capacidad generativa heredada del modelo base DeepSeek-V4.1-Flash-1214 (no evaluada en esta ficha ni en los resultados publicados).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Requiere identidad de tarea en tiempo de test: el modelo no enruta automaticamente entre las tres cabezas.

## Casos de uso

- Clasificacion de titulares de noticias en produccion: el checkpoint resuelve tres tareas binarias de AG News con una precision media de 92,12 % tras la ultima tarea, suficiente para enrutado de contenidos en un agregador o feed.
- Investigacion en aprendizaje continuo: sirve como referencia reproducible de gov_mask a escala 763B, con codigo en notebook y paper en Zenodo para comparar tecnicas anti-olvido sobre MoE grandes.
- Validacion de metodos de congelacion selectiva: las mascaras `govmask.task_masks` (3 x 4 x 128) permiten auditar que unidades usa cada tarea y verificar que las tareas previas no se modifican.
- Auditoria de drift de modelos: el metadata `govmask.results_json` incluye la matriz de precision de cada semilla, util para pipelines de certificacion de modelos donde se exige olvido medible.
- Base para adaptadores adicionales: sobre el mismo modelo base congelado se pueden entrenar nuevas tareas binarias con el mismo esquema de cuatro fases y compartir presupuesto de unidades (128 por adaptador).
- Demostracion de entrenamiento de bajo presupuesto: el procedimiento completo cabe en una A100 de 80 GB con 32 de 40 capas en RAM, lo que lo hace replicable en equipos academicos con una sola GPU.

## Benchmarks y rendimiento

Resultados de precision de test (%) en AG News, con identidad de tarea dada en test, tres semillas:

| Semilla | Tarea A | Tarea B | Tarea C (ultima) | ACC | FGT | Drift | Certificado |
|---|---|---|---|---|---|---|---|
| 123 | 97,1 | 84,5 | 93,9 | 91,83 | 0,00 | 0,0000 | si |
| 124 | 96,5 | 86,5 | 93,1 | 92,03 | 0,00 | 0,0000 | si |
| 125 | 96,6 | 87,8 | 93,1 | 92,50 | 0,00 | 0,0000 | si |
| Media ± desviacion | | | 93,37 ± 0,46 | 92,12 ± 0,34 | 0,00 ± 0,00 | | 3 de 3 |

ACC es la precision media de las tres tareas tras aprender la ultima; FGT es la media, sobre A y B, de la mejor precision previa menos la precision final; Drift es el mayor cambio de precision de una tarea anterior tras aprender las posteriores. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor informa de 33,7 GiB de uso (pico 39,0 GiB) durante el entrenamiento, no durante la inferencia.
- GPU recomendadas: A100 de 80 GB para el flujo de entrenamiento documentado; el checkpoint se ejecuta siempre sobre el modelo base cuantizado UD-IQ1_S, por lo que la VRAM de inferencia depende de como se distribuyan las capas del base.
- Encaje en GPU de consumo: no disponible. El repo pesa 233,0 GB y no cabe integro en ninguna GPU de consumo.
- Opciones de despliegue: runtimes GGUF genericos como llama.cpp, Ollama o vLLM no pueden aplicar el checkpoint porque carecen de hooks gov_mask y pueden rechazar los 19 tensores extra. El flujo documentado es cargar el base con Unsloth (`unsloth/DeepSeek-V4.1-Flash-1214-GGUF`, UD-IQ1_S), leer los tensores `govmask.*` del shard 1 y registrar un forward hook tras los bloques de decodificador 36 a 39 con la mascara de tarea correspondiente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-v4.1-flash-1214-gov-mask-ud-iq1_s (este repo) | 763B segun modelo base | No disponible | 92,12 % ACC, FGT 0,00 en AG News | No disponible | GGUF en 5 particiones, 589 descargas, 0 likes |
| `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` (UD-IQ1_S) | 763B segun modelo base | No disponible | No disponible | No disponible | GGUF en el hub de Unsloth |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` (base) | 763B segun modelo base | No disponible | No disponible | No disponible | modelo base original |

No se dispone de benchmarks comparables de otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los 19 tensores `govmask.*` estan alojados en el primer shard; los runtimes GGUF estandar pueden rechazar el archivo o ignorarlos, lo que ademas dejaria inutil el checkpoint.
- El checkpoint exige identidad de tarea en tiempo de test: no hay enrutado automatico entre A, B y C.
- Los adaptadores cubren solo tres tareas binarias de berths de longitud máxima de 96 tokens en ingles (AG News); no se ha evaluado generalizacion fuera de ese dominio.
- El modelo base no fue entrenado ni modificado; los resultados publicados no evaluan las capacidades generativas, multilingues o de razonamiento del base.
- El alcance de los 763B parametros proviene de la model card del autor y no esta verificado; el recuento oficial de parametros del hub no esta disponible.
- No se informa de licencia ni de idiomas soportados en la informacion proporcionada; antes de uso comercial es necesario verificar la licencia del modelo base.
- Sesgos, riesgo de alucinacion y errores de calibracion: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/deepseek-v4.1-flash-1214-gov-mask-ud-iq1_s-gguf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF base de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Notebook de entrenamiento: https://github.com/frank-morales2020/AST/blob/main/gov_mak_deepseek_v4p1_flash_1214.ipynb
- Paper (Zenodo): https://zenodo.org/records/25700438
- Articulo (Medium): https://medium.com/ai-simplified-in-plain-english/zero-forgetting-continual-learning-at-763b-scale-running-gov-mask-on-deepseek-v4-1-flash-1214-21bef1e9634a
