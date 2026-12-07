# IsValorum/Qwen4-35B-A3B-Abliterated-BF16-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-BF16-GGUF es una version modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario IsValorum. Se trata de un artefacto en formato GGUF de precision BF16 que incorpora una "abliteracion" (eliminacion quirurgica de la direccion de rechazo en el espacio residual) realizada con la herramienta Heretic antes de la exportacion a GGUF. El modelo base es un Mixture-of-Experts (MoE) multimodal con capacidad image-text-to-text, del que se declaran 55.518.065.792 parametros totales en safetensors.

La relevancia de esta publicacion es doble: por un lado sirve como artefacto de referencia BF16 para generar las cuantizaciones de la familia VAL-APEX (MiniPlus, NanoPlus, MicroPlus en sus variantes base y abliterated); por otro, documenta de forma explicita las metricas del proceso de abliteracion (reduccion de rechazos del ~80%, divergencia KL de 0.1515, pico de modificacion en atencion de 2.07). La licencia declarada es Apache 2.0, heredada del modelo base.

El repositorio ocupa 111,1 GB, contiene un unico fichero GGUF de 111.092.612.416 bytes (882 tensores, 40 bloques, sin MTP) y acumula 13.068 descargas con solo 2 likes, lo que sugiere un uso instrumental mas que una adopcion como modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido con DeltaNet SSM, routed experts (256) y hyperconnections (hc_*); inferida de la model card del artefacto abliterado |
| Parametros totales | 55.518.065.792 (safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este artefacto); familia VAL-APEX con tiers MiniPlus, NanoPlus y MicroPlus en variantes base y abliterated |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 111.092.612.416 bytes, SHA256 a26933cbf94a362f80ddf04515730dbe51853e4792f96b010cc3e2341f625759) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con componentes hibridos: la model card del artefacto menciona explicitamente atencion lineal (`linear_attn.out_proj`), estados SSM de DeltaNet, 256 expertos enrutados, hyperconnections (`hc_*`), embeddings `ple` y NGRAM. La abliteracion se aplico sobre la representacion BF16 nativa antes de exportar a GGUF, con un alcance quirurgico limitado a `attn.o_proj` y `linear_attn.out_proj` (pico 2.07, suelo 1.07); `mlp.down_proj` apenas se toco (0.01-0.06) y los expertos enrutados, hyperconnections, embeddings NGRAM, estados DeltaNet y routers quedaron intactos. La normalizacion de filas y ortogonalizacion se aplicaron en modo `full` con direccion ortogonalizada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento en el modelo base. La model card del artefacto no incluye estos datos y remite a la model card del modelo original para terminos de uso.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline declarado como conversational).
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Razonamiento y codigo: capacidades propias del modelo base Qwen4, no verificadas de forma independiente en este artefacto.
- Abliteracion: reduccion de rechazos del ~80% segun la metrica KeywordRate del autor (20,0% de aciertos residuales frente al 75,0% de linea base), con divergencia KL de 0.1515 respecto al modelo sin modificar.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado.

## Casos de uso

- Investigacion sobre alineamiento y abliteracion: el artefacto permite reproducir y auditar el proceso Heretic sobre un modelo MoE multimodal, comparando el BF16 abliterado con el modelo original y midiendo el impacto en calidad (KL 0.1515) y en tasa de rechazo.
- Generacion de cuantizaciones derivadas: sirve como fuente BF16 para producir los tiers VAL-APEX (MiniPlus, NanoPlus, MicroPlus) en llama.cpp, con lo que equipos con GPUs de consumo pueden desplegar variantes de 9,87 a 24,90 GiB.
- Despliegue local con llama.cpp: el formato GGUF permite ejecutar el modelo en estaciones de trabajo sin necesidad de infraestructura de servido propietaria, usando el runtime de referencia.
- Evaluacion de robustez conversacional: al reducirse los rechazos, es util para estudiar como se comporta el modelo en dominios sensibles y que tipo de respuestas produce cuando no declina la peticion.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite construir demos de descripcion de imagenes, VQA o extraccion de informacion de documentos en entornos controlados.
- Baseline para comparativas de cuantizacion: al publicarse junto a la familia VAL-APEX, permite medir la degradacion de calidad entre BF16 y las cuantizaciones de menor precision sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas del proceso de abliteracion, no de calidad del modelo:

| Metrica | Valor |
|---|---|
| Non-refusal / compliance (KeywordRate) | ~80% |
| Aciertos residuales de palabra clave | 20,0% (frente a 75,0% de linea base) |
| Divergencia KL | 0.1515 |
| Pico de modificacion en atencion (`attn.o_proj` / `linear_attn.out_proj`) | 2.07 (suelo 1.07) |
| Modificacion en `mlp.down_proj` | 0.01-0.06 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 111 GB solo para los pesos, mas overhead de contexto y cache KV; no cabe en ninguna GPU de consumo.
- GPU recomendadas para BF16: multiples A100 80 GB, H100 80 GB o H200 141 GB en configuracion multi-GPU; el fichero de 111,09 GB excede una sola H100 de 80 GB.
- GPU de consumo: el BF16 no es viable. Las variantes VAL-APEX de 9,87 GiB (MicroPlus) y 11,40 GiB (NanoPlus) si podrian caber en GPUs de 16-24 GB, aunque la informacion no detalla la VRAM exacta requerida por tier.
- Opciones de despliegue: llama.cpp es el runtime de referencia (etiqueta `llama.cpp` y formato GGUF). vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-BF16-GGUF (este) | 55.518.065.792 | no disponible | GGUF BF16 | Apache 2.0 | Abliterado con Heretic, KL 0.1515 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | safetensors | Apache 2.0 | Modelo original sin modificar |
| Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF | no disponible | no disponible | GGUF cuantizado (9,87 GiB) | Apache 2.0 | Variante de menor huella de la misma familia |
| Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF | no disponible | no disponible | GGUF cuantizado (11,40 GiB) | Apache 2.0 | Variante intermedia de la misma familia |

No se dispone de datos de rendimiento comparado con modelos de otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina parcialmente la direccion de rechazo, pero no garantiza la ausencia de respuestas daninas; el propio autor reporta un 20,0% de aciertos residuales de palabra clave, lo que implica que el modelo sigue declinando peticiones en una fraccion de casos.
- La divergencia KL de 0.1515 respecto al modelo original indica una desviacion no trivial en la distribucion de salida; puede traducirse en degradacion de calidad en tareas que no tienen que ver con el rechazo, aunque no se aportan benchmarks que lo cuantifiquen.
- No hay informacion sobre sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni del artefacto abliterado.
- El campo de idiomas no esta cumplimentado; no se puede confirmar el soporte multilingue real.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor remite a la model card original para los terminos de uso; conviene verificar restricciones adicionales antes de un despliegue comercial.
- El fichero BF16 de 111 GB no es desplegable en hardware de consumo; para produccion en GPUs pequenas hay que recurrir a los tiers cuantizados, cuya calidad no esta documentada con benchmarks.
- El repositorio tiene muy poca traccion (2 likes) y no adjunta mapa de tensores; los mapas solo se publican con los tiers cuantizados, lo que dificulta la auditoria del artefacto BF16.
- Al ser un modelo multimodal image-text-to-text, la evaluacion de calidad deberia cubrir tambien la rama de vision, para la que no se aporta ninguna metrica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente abliterada BF16 referenciada: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Variante VAL-APEX MiniPlus V3 (base): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Variante VAL-APEX MiniPlus V3 (abliterated): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Variante VAL-APEX NanoPlus V3 (base): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Variante VAL-APEX NanoPlus V3 (abliterated): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Variante VAL-APEX MicroPlus V3 (base): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Variante VAL-APEX MicroPlus V3 (abliterated): https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
