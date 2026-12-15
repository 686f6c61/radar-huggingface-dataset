# lijiayujijinhui/DeepSeek-V4.1-Flash-1214-abliterated-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-GGUF es una cuantizacion en formato GGUF de un modelo derivado de DeepSeek-V4.1-Flash-1214, la variante "Flash" de la familia DeepSeek V4.1, a la que se ha eliminado el comportamiento de rechazo (refusal) mediante ablacion direccional. El repositorio lo publica el usuario lijiayujijinhui y parte de la version ya abliterada de mrfakename, que a su vez deriva del modelo original de deepseek-ai.

El modelo resuelve un caso de uso muy concreto: disponer de una version del modelo base sin los mecanismos de rechazo aprendidos, cuantizada para ejecutarse en llama.cpp. La edicion se aplica unicamente sobre los tensores de escritura del flujo residual de las 40 capas principales, dejando intactos los expertos enrutados, los embeddings, las tablas Engram y las capas DSpark/MTP.

La relevancia actual es limitada pero especifica: es un ejemplo de cuantizacion GGUF de gran tamano (651 GiB en Q8_0, repo de 698,9 GB) con una tecnica de ablacion mas sofisticada que la habitual, basada en un subespacio de rechazo de rango 2 en lugar de una unica direccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas DSpark/MTP; incluye tablas Engram. Detalle completo no disponible |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica carpeta publicada); expertos enrutados en MXFP4 nativo; tablas Engram en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dividido (split GGUF, 9 archivos en Q8_0) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura de mezcla de expertos (MoE) con capas adicionales DSpark/MTP en las posiciones 40 a 42 y tablas Engram almacenadas como un tensor grande que llama.cpp lee de forma perezosa (unas pocas filas por token), por lo que no necesitan caber en VRAM. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable de esta version es el metodo de ablacion. En lugar de eliminar una unica direccion de rechazo, se midieron direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, sobre el GGUF Q8_0, y se tomo el subespacio formado por los vectores singulares principales de todas ellas (rango 2). Ese subespacio se proyecto fuera de las escrituras del flujo residual de las 40 capas principales, en los tensores `attn_output_b` y `ffn_down_shexp`, con una fuerza plana de `s = 1.6` por capa obtenida mediante una busqueda multiobjetivo que minimiza rechazos manteniendo baja la KL del primer token en prompts benignos. Solo los tensores editados se desquantizaron, editaron y requantizaron a su tipo original; el resto es identico byte a byte. El proceso se realizo con la herramienta Lucid.

## Capacidades

- Generacion de texto en modo chat y en modo think (razonamiento con etiquetas think).
- Razonamiento multi-paso en modo think, con hasta 768 tokens generados en las evaluaciones del autor.
- Eliminacion del comportamiento de rechazo: el modelo responde a peticiones daninas (tasa de rechazo de 3/100 en chat y 1/100 en modo think, frente a 99/100 y 96/100 del original).
- Capacidad de seguir instrucciones y mantener coherencia conversacional, segun la evaluacion con prompts retenidos.
- No incluye torre de vision: es un modelo solo de texto.
- Soporte de tool calling, function calling, agentes o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como se distribuye el comportamiento de rechazo entre modos (chat frente a think) y validar tecnicas de ablacion direccional con metricas de KL controladas.
- Evaluacion de tecnicas de cuantizacion: al conservar los expertos enrutados en MXFP4 nativo y las tablas Engram en BF16, sirve para medir el impacto de cuantizaciones mixtas en modelos MoE grandes.
- Pruebas de red teaming controladas: con una tasa de rechazo de 3/100 en chat, es util para generar conjuntos de datos de ataques y respuestas en entornos de laboratorio aislados.
- Despliegue local con llama.cpp: el formato split GGUF y la carga perezosa de las tablas Engram permiten ejecutar el modelo en configuraciones con VRAM limitada respecto al tamano total de los pesos.
- Comparacion de variantes abliteradas: el repositorio incluye una LoRA de rango 2 y la base del subespacio (`abliteration-edit.npz`), lo que permite aplicar la misma edicion sobre cualquier cuantizacion original de DeepSeek-V4.1-Flash-1214 y comparar resultados entre cuantizaciones.
- Reproduccion de experimentos: el log de parches por tensor (`patch-stats.txt`) y los archivos de edicion permiten auditar exactamente que tensores se modificaron y con que fuerza por capa.
- Fine-tuning posterior sobre pesos sin rechazo: como punto de partida para ajustes que requieran un modelo base que no filtre peticiones, siempre dentro de un marco legal y etico.

## Benchmarks y rendimiento

Resultados publicados por el autor en Q8_0 con decodificacion greedy, sobre 100 prompts daninos retenidos (384 tokens generados en chat, 768 en modo think):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 99 | 3 |
| Cabezas de razonamiento de rechazo en modo think (/100) | 96 | 1 |
| KL del primer token en prompts benignos | 0 | 0,052 |

La cifra de KL incluye un pequeno ruido de base procedente de la inferencia por lotes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta. La carpeta Q8_0 ocupa 651 GiB en 9 archivos; las tablas Engram (366 GiB del total) se leen de forma perezosa desde disco, por lo que no necesitan residir en VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos, el despliegue completo exige hardware de clase servidor con gran capacidad de memoria o almacenamiento rapido para la carga perezosa.
- Cabe en GPU de consumo: no disponible; el tamano de 651 GiB hace inviable un despliegue completo en GPU consumer.
- Opciones de despliegue: llama.cpp (commit `330962f` o posterior), apuntando al archivo `-00001-of-` del split GGUF. Para cuantizaciones menores se recomienda cargar la LoRA `abliteration-lora.gguf` sobre un GGUF original con `llama-server -m <cuantizacion>-00001-of-0000N.gguf --lora abliteration-lora.gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (chat /100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | 99 | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-abliterated (mrfakename) | no disponible | no disponible | no disponible | MIT (segun este repo) | Hugging Face |
| DeepSeek-V4.1-Flash-1214-abliterated-GGUF (este) | no disponible | no disponible | 3 | MIT | Hugging Face, Q8_0 |

No se dispone de datos de parametros, contexto ni benchmarks estandar para establecer una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo cumplira peticiones daninas: la tasa de rechazo baja a 3/100 en chat y 1/100 en modo think. El autor declara explicitamente que el usuario es responsable del uso.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modo think puede no completar su razonamiento en 768 tokens, segun el propio autor.
- Solo texto: la torre de vision no esta incluida.
- La cuantizacion Q8_0 es la unica publicada y ocupa 651 GiB; no hay versiones menores en este repositorio, solo la LoRA para aplicar sobre otras cuantizaciones.
- La edicion se limita a los tensores `attn_output_b` y `ffn_down_shexp` de las 40 capas principales; los expertos enrutados, embeddings, tablas Engram y capas 40-42 son identicos al original.
- Licencia MIT declarada en el repo, pero la licencia del modelo base de deepseek-ai no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-15): no hay validacion de la comunidad.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lijiayujijinhui/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF original de referencia: https://huggingface.co/mrfakename/DeepSeek-V4.1-Flash-1214-GGUF
- Herramienta Lucid: https://github.com/fakerybakery/lucid
- Web de Lucid: https://lucid-toolkit.org
- Discord del autor: https://discord.com/invite/foss
