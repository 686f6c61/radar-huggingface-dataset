# fstory97/Qwen4-35B-A3B-Unleashed-GGUF

## Resumen

Qwen4-35B-A3B-Unleashed-GGUF es una distribucion en formato GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros nominales y 3.000 millones activos por token. La ha curado fstory97 bajo la marca Nextain (Naia) para ejecucion local de IA personal, y se distribuye con licencia Apache 2.0. El repositorio ocupa 36 GB e incluye cuantizaciones generadas con imatrix para llama.cpp.

La particularidad de esta version es que se presenta como "Unleashed" y "Heretic abliterated", es decir, una variante en la que se han eliminado (abliterated) las direcciones de rechazo del modelo base para reducir las negativas del modelo ante peticiones sensibles. Incluye ademas soporte para adaptadores LoRA de persona (`naia-lora`, `alpha-lora`) y se integra con NAIA Bridge mediante un adaptador compatible con la API de OpenAI.

Es relevante para desarrolladores que quieran desplegar un MoE de gran tamano en hardware de consumo: la model card documenta ~124 tok/s verificados en una GPU de 24 GB (RTX 3090/4090) con cuantizacion Q4_K_M, y una ruta de ejecucion en 16 GB de VRAM/RAM usando `mmap` y `lazy-mode` para transmitir la tabla de embeddings por capa (PLE, ~20.500 millones de parametros) desde SSD NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con Per-Layer Embedding (PLE) |
| Parametros totales | 55.518.065.792 (segun safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | 8.192 tokens en configuracion de ejemplo; 16.384 en la configuracion de 16 GB (valores de la model card, no limite maximo declarado) |
| Tipos de cuantizacion | Q4_K_M, IQ3_XXS (mencionadas); generadas con imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo como referencia del modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture of Experts: de los 35.000 millones de parametros nominales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. Una innovacion estructural destacable es la tabla de Per-Layer Embedding (PLE) de aproximadamente 20.500 millones de parametros, que en esta distribucion puede transmitirse bajo demanda desde SSD NVMe mediante `mmap` y `lazy-mode` de llama.cpp, permitiendo ejecutar el modelo en equipos con solo 16 GB de VRAM/RAM.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante "Unleashed" aplica una modificacion de tipo abliteration (eliminacion de direcciones de rechazo) sobre los pesos, y se ofrece con adaptadores LoRA de persona para modificar el estilo conversacional. La cuantizacion se ha realizado con imatrix, lo que suele mejorar la calidad de las cuantizaciones de baja precision respecto a metodos sin calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a instrucciones propias de un modelo de la familia Qwen.
- Ejecucion local en llama.cpp mediante `llama-server` con API compatible con OpenAI (`/v1`).
- Soporte de plantillas de chat con `--jinja`.
- Carga de adaptadores LoRA de persona (`naia-lora`, `alpha-lora`).
- Integracion con NAIA Bridge a traves del adaptador `local-openai`.
- Capacidad multilingue: no confirmada en la informacion disponible.
- Tool calling, agentes y vision: no documentados en la model card.

## Casos de uso

- Asistente personal local: el modelo se ejecuta en una RTX 3090/4090 con Q4_K_M a ~124 tok/s, suficiente para conversacion interactiva sin latencia perceptible y sin enviar datos a la nube.
- Despliegue en equipos con 16 GB: mediante `--load-mode mmap --lazy-mode on` y descarga de la tabla PLE desde NVMe, se puede servir el modelo en portatiles o estaciones con 16 GB de VRAM/RAM, ampliando el acceso a hardware modesto.
- Backend compatible con OpenAI: al exponer `http://127.0.0.1:11436/v1`, cualquier cliente que hable la API de OpenAI puede apuntar al servidor local, lo que facilita integrarlo en herramientas existentes sin cambios de codigo.
- Personajes y asistentes con personalidad: los LoRA `naia-lora` y `alpha-lora` permiten fijar un estilo de respuesta concreto para aplicaciones de rol, tutoria o acompanamiento.
- Experimentacion con modelos abliterated: util para investigadores que estudian el efecto de la eliminacion de direcciones de rechazo en el comportamiento del modelo.
- Prototipado de agentes conversacionales: con 8.192-16.384 tokens de contexto configurados, se pueden mantener sesiones largas con historial extenso en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento documentada es el throughput de ~124 tok/s en una GPU de 24 GB (RTX 3090/4090) con cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM estimada: ~24 GB para Q4_K_M en GPU completa (RTX 3090/4090); configuracion de 16 GB VRAM/RAM con IQ3_XXS y descarga de PLE desde SSD.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) verificadas; A100/H100 no documentadas pero compatibles por capacidad.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M; en 16 GB mediante `lazy-mode` y NVMe.
- Opciones de despliegue: llama.cpp (`llama-server`), con API compatible OpenAI; NAIA Bridge como cliente.
- Almacenamiento: SSD NVMe recomendado para el modo `lazy-mode` (tabla PLE de ~20.500 millones de parametros).
- Latencia y throughput: ~124 tok/s en RTX 3090/4090 con Q4_K_M (dato de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unleashed-GGUF | 55.518.065.792 (nominal 35B) | 3B | 8.192-16.384 configurados | Apache 2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | 3B | no disponible | Apache 2.0 | safetensors |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de direcciones de rechazo reduce las negativas de seguridad, lo que aumenta el riesgo de generar contenido danino, ofensivo o inseguro. No es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas concretas.
- Idiomas soportados no confirmados; el rendimiento en castellano no esta verificado.
- Contexto configurado en los ejemplos de 8.192-16.384 tokens; el limite maximo real del modelo base no se especifica.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion abliterated puede implicar obligaciones adicionales de responsabilidad sobre el contenido generado.
- La model card no documenta tool calling, vision ni capacidades de agente; no asumir su disponibilidad.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: poca validacion comunitaria.
- El nombre comercial (35B) no coincide con el recuento real de parametros (55.518.065.792); tenerlo en cuenta para el dimensionado de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/fstory97/Qwen4-35B-A3B-Unleashed-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
