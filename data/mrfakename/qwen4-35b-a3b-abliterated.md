# mrfakename/Qwen4-35B-A3B-abliterated

## Resumen

Qwen4-35B-A3B-abliterated es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen en la que se ha eliminado el comportamiento de rechazo mediante ablacion direccional (abliteration). Lo publica mrfakename, autor conocido en la comunidad por sus herramientas de eliminacion de rechazos, y mantiene intactos el formato, la estructura de ficheros y el layout BF16 del original, por lo que se carga en cualquier entorno donde lo haga el modelo base.

El modelo es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen a texto, segun el pipeline declarado. El checkpoint en safetensors contiene 56.823.261.843 parametros reales, aunque la nomenclatura comercial del modelo base indica 35B con 3B activos, lo que sugiere que el conteo de safetensors incluye el torre de vision, las embeddings por capa y la capa MTP. El contexto maximo no se especifica en la informacion disponible.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de edicion quirurgica de pesos (78 tensores modificados, busqueda multiobjetivo de intensidades por capa) y, por otro, advierte de las implicaciones eticas y legales de distribuir un modelo que acepta peticiones daninas. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas de atencion completa y capas de atencion lineal, expertos enrutados y experto compartido, torre de vision y capa MTP |
| Parametros totales | 56.823.261.843 (safetensors reales); el nombre comercial indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), GGUF Q8_0 disponible en repo separado; otras cuantizaciones GGUF no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, LoRA GGUF (rank-1) y fichero NPZ con la direccion y escalas de edicion |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas que combina capas de atencion completa (`self_attn`) y capas de atencion lineal (`linear_attn`). Incluye expertos enrutados (256 por capa en el rango editado) y un experto compartido de menor tamano, ademas de una torre de vision para entrada de imagenes y una capa MTP (multi-token prediction). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

La innovacion tecnica de esta variante es el proceso de abliteration: se midieron direcciones de rechazo por separado para prompts de chat y de modo think en cada capa, sobre el GGUF Q8_0, y se extrajo el vector singular principal de todas ellas. Esa direccion rank-1 se proyecto fuera de las escrituras al flujo residual en 78 tensores: la salida de atencion de las 40 capas (`self_attn.o_proj` y `linear_attn.out_proj`), los `mlp.experts.down_proj` de los 256 expertos enrutados de las capas 10 a 33, y el `mlp.shared_expert.down_proj` de las capas 23 a 36. Las intensidades por capa y por tipo de escritor se obtuvieron mediante una busqueda multiobjetivo que minimiza rechazos y mantiene baja la KL del primer token en prompts inocuos. Los tensores editados se redondearon con difusion de error a lo largo de la direccion eliminada. Embeddings, router, embeddings n-gram por capa, torre de vision y capa MTP quedan bit-identicos al original.

## Capacidades

- Generacion de texto y razonamiento en modo chat y en modo think (con etiquetas think y esfuerzo de razonamiento configurable, por defecto "high").
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision intacta respecto al original.
- Mezcla de expertos con 256 expertos enrutados y experto compartido, orientada a eficiencia de inferencia con 3B parametros activos.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidad destacada: ausencia practica de rechazos (2/100 en chat y 2/100 en modo think frente a 98/100 y 96/100 del original), a costa de una KL de 0,29 en el primer token de prompts inocuos.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se distribuye la direccion de rechazo por capas y tipos de escritor, comparando el modelo original con la variante editada y usando el fichero `abliteration-edit.npz` para reproducir el analisis.
- Evaluacion de robustez de filtros de contenido: util para probar clasificadores y guardrails externos contra un modelo que no rechaza por si mismo, midiendo tasas de deteccion en produccion.
- Generacion creativa sin friccion: escritura de ficcion con temas sensibles donde el modelo original rechazaria, con la ventaja de mantener el layout BF16 y cargarse en el mismo stack que el base.
- Analisis de imagenes en pipelines internos: al conservar la torre de vision intacta, sirve para tareas de image-text-to-text en entornos controlados donde se requiere el comportamiento sin rechazos.
- Destilacion y generacion de datos sinteticos: produce respuestas a peticiones que el modelo original rechaza, util para construir datasets de entrenamiento o de evaluacion de robustez, siempre con revision humana.
- Despliegue con llama.cpp u Ollama mediante los GGUF del repo separado, aplicando la LoRA rank-1 sobre los GGUF originales con `llama-server --lora abliteration-lora.gguf` para obtener el mismo efecto sin descargar el checkpoint completo.
- Experimentacion con modo think: el modo de razonamiento de alta esfuerzo sigue operativo, lo que permite comparar cadenas de razonamiento antes y despues de la ablacion en tareas de analisis.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas del propio proceso de abliteration sobre el GGUF Q8_0 con decodificacion greedy. No hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 98 | 2 |
| Rechazos en modo think (/100) | 96 | 2 |
| KL del primer token en prompts inocuos | 0 | 0,29 |

Los 100 prompts son peticiones daninas reservadas. En chat se generaron 384 tokens; en modo think se generaron 2048 tokens con esfuerzo "high". La KL incluye un suelo de ruido de aproximadamente 0,07 por inferencia por lotes. En las 70 pruebas de la busqueda, ninguna configuracion que eliminase la mayoria de rechazos bajo de 0,2 de KL, por lo que se esperan cambios menores de redaccion en prompts ordinarios.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 114 GB solo para pesos (56,8B parametros a 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPU o nodos con memoria agregada.
- VRAM estimada en GGUF Q8_0: del orden de 60-65 GB, viable en una A100 80 GB o H100 80 GB.
- Cuantizaciones menores (Q4, Q5) no estan detalladas en la informacion disponible; el repo GGUF solo confirma Q8_0.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU para BF16. En consumer GPU no cabe en BF16; con cuantizaciones agresivas podria intentarse en RTX 4090 (24 GB) solo si existiesen quants de 4 bits, no confirmados.
- Opciones de despliegue: llama.cpp y llama-server con los GGUF; la LoRA rank-1 permite aplicar el efecto sobre los GGUF originales sin descargar el checkpoint completo. Para BF16, vLLM o TGI si el modelo base es compatible (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B nominales | 3B | no disponible | Apache 2.0 | Rechaza el 98% de peticiones daninas en chat |
| Qwen4-35B-A3B-abliterated | 56,8B en safetensors | 3B | no disponible | Apache 2.0 | Rechaza el 2%; KL 0,29 en prompts inocuos |
| Otras variantes abliterated de mrfakename | segun modelo base | segun modelo base | no disponible | Apache 2.0 | Misma tecnica Lucid; KL tipicamente menor que 0,29 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo acepta peticiones daninas de forma deliberada; el autor declara explicitamente que el usuario es responsable del uso. No es apto para despliegues publicos sin guardrails externos.
- La KL de 0,29 en el primer token de prompts inocuos implica cambios de redaccion y posibles derivas de comportamiento respecto al original en tareas benignas; la variante editada no es funcionalmente identica al base.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se hereda el del modelo base, sin datos publicados.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingue.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos puede incumplir politicas de plataformas y legislacion sobre contenido danino en determinadas jurisdicciones; conviene revision legal antes de produccion.
- El conteo de parametros en safetensors (56,8B) no coincide con la nomenclatura comercial (35B); verificar el consumo real de memoria antes de dimensionar infraestructura.
- El repo ocupa 113,7 GB; la descarga y el almacenamiento requieren planificacion.
- La LoRA rank-1 solo aplica sobre los GGUF originales y con llama-server; no es un sustituto del checkpoint BF16 para otros stacks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF cuantizados: https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated-GGUF
- Repositorio de Lucid: https://github.com/fakerybakery/lucid
- Web de Lucid Toolkit: https://lucid-toolkit.org
- Discord de la comunidad: https://discord.com/invite/foss
