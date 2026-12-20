# Lou184/Qwen4-35B-A3B-Uncensored-AD-Q5_K_M_basalt

## Resumen

Qwen4-35B-A3B-Uncensored-AD-Q5_K_M_basalt es un paquete preconstruido en formato `.basalt` para el motor Basalt-Ada, publicado por el usuario Lou184. Empaqueta una version "uncensored" del modelo Qwen4-35B-A3B (35.000 millones de parametros totales, arquitectura MoE con 3.000 millones activos segun la nomenclatura A3B) cuantizada en Q5_K_M, con una LoRA de reparacion ya fusionada en los pesos, el proyector de vision en BF16 y un drafter de decodificacion especulativa DFlash 2 embebido.

El objetivo del repositorio no es entrenar un modelo nuevo, sino ahorrar al usuario el trabajo de fusionar shards, exportar la LoRA, convertir los tensores de routing a BF16 y adjuntar el drafter. El paquete ocupa unos 43,65 GiB (46,9 GB) y esta pensado para ejecutarse en equipos con GPU de gama consumer y abundante RAM de sistema.

Su relevancia practica es acotada: es un artefacto de conveniencia para usuarios del ecosistema Basalt que quieran una variante sin filtros de contenido del modelo base, con vision y decodificacion especulativa listas para usar. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con capas densas, segun el modelo base Qwen4-35B-A3B; incluye per-layer embeddings (PLE / tabla N-gram) |
| Parametros totales | 35.000 millones (segun nomenclatura del modelo base; no se detalla en la model card) |
| Parametros activos | 3.000 millones (segun nomenclatura A3B; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (expertos MoE), Q8_0 convertido a BF16 en tensores de routing/hyper-connection, BF16 en proyector de vision y capas densas |
| Idiomas soportados | Ingles (tag `language: en` en la model card) |
| Licencia | Apache 2.0 (heredada del modelo base; el repo no anade licencia propia) |
| Formato de pesos | `.basalt` (contenedor de 15 secciones, 46.873.272.503 bytes); pesos derivados de GGUF |

Desglose del paquete por secciones:

| Seccion | Tamano | Notas |
|---|---:|---|
| `experts` | 22,617 GiB | Expertos MoE en AD-Q5_K_M |
| `gguf` | 17,620 GiB | Per-Layer Embeddings (PLE / tabla N-gram) |
| `dense` | 1,670 GiB | Capas densas, incluida la Repair-LoRA fusionada |
| `vision/mmproj` | 0,841 GiB | Proyector de vision BF16 |
| `hc8` | 0,339 GiB | Tensores de routing/HC convertidos a BF16 |
| DFlash 2 drafter | ~0,52 GiB | Seccion 15, `RadixArk/Qwen4-35B-A3B-Dflash2` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35.000 millones de parametros totales y 3.000 millones activos por token. El paquete incorpora ademas una tabla de Per-Layer Embeddings (PLE) de tipo N-gram (seccion `gguf`, 17,62 GiB), lo que sugiere un mecanismo de embeddings por capa adicional al backbone transformer. No se dispone de informacion detallada sobre el numero de capas, dimension de atencion, tipo de atencion ni datos de entrenamiento del modelo base en la informacion proporcionada.

Sobre esa base, el autor aplica una Repair-LoRA de 3,82 MB (`Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf`) fusionada permanentemente con `llama-export-lora` sobre los shards Q5_K_M de `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`. Los tensores de routing/hyper-connection se convierten de Q8_0 a BF16 con la opcion `--compat-bf16`, y se sustituye la capa MTP `blk.40` por un drafter DFlash 2 embebido como seccion 15 para decodificacion especulativa. No hay informacion sobre RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de texto en ingles, con la capacidad base de un modelo Qwen4 de 35B MoE.
- Razonamiento y generacion de codigo heredados del modelo base (sin datos especificos en la model card).
- Capacidad de vision: incluye proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf` embebido, lo que habilita entrada de imagenes.
- Decodificacion especulativa mediante drafter DFlash 2 embebido (`spec: 8` en la configuracion de ejemplo), orientada a acelerar la generacion.
- Variante "uncensored": la LoRA de reparacion elimina o reduce los filtros de rechazo del modelo original (comportamiento declarado por el autor, sin detalles tecnicos).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el tag `language: en`.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local con vision en equipos consumer: el paquete incluye el proyector `mmproj` en BF16, por lo que un usuario con una RTX 4080 SUPER de 16 GB y 64 GB de RAM puede ejecutar tareas de descripcion de imagenes y VQA sin montar el pipeline de conversion a mano.
- Generacion de texto acelerada con decodificacion especulativa: el drafter DFlash 2 embebido permite activar `drafter: "dflash2"` y `spec: 8` en `basalt_config.json` para reducir la latencia de decodificacion en prompts predecibles.
- Despliegue de un modelo sin filtros de contenido para investigacion: util en estudios sobre comportamiento de modelos, evaluacion de sesgos o generacion creativa sin rechazos, siempre que se asuma la responsabilidad legal del uso.
- Reproduccion de entornos Basalt-Ada: al ser un paquete con las 15 secciones ya montadas, sirve como referencia para validar conversiones GGUF a `.basalt` con `--compat-bf16` y adjuncion de drafters.
- Prototipado de asistentes conversacionales en ingles: el modelo base Qwen4-35B-A3B ofrece generacion de texto de calidad razonable con un coste de computo por token bajo (3B activos), adecuado para iteracion rapida en local.
- Evaluacion de cuantizacion Q5_K_M en MoE: el desglose de secciones (expertos en Q5_K_M, routing en BF16) permite medir el impacto de la cuantizacion en tareas concretas frente a pesos en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor aporta unicamente notas de uso diario en una RTX 4080 SUPER (16 GB VRAM) con 64 GB de RAM de sistema, `drafter: "dflash2"` y `spec: 8`, tras 134,4 horas de uptime del servidor:

| Metrica | Valor |
|---|---:|
| Peticiones servidas | 1.309 |
| Tokens generados | 805.960 |
| Velocidad media de decodificacion | 237,4 tok/s |
| Tokens de prompt procesados | 48.320.592 |
| Tokens de prompt reutilizados de cache | 43.788.569 (~90,6 %) |
| Velocidad media de lectura de prompt | 5.695 tok/s |

El propio autor advierte que no es un benchmark formal y que la velocidad varia con la predecibilidad del prompt, la longitud de contexto, el muestreo, la tasa de acierto de cache, la GPU y el ancho de banda de CPU/RAM.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa ~43,65 GiB (46,9 GB). En una GPU de 16 GB el autor indica que se necesitan 64 GB de RAM de sistema; con 32 GB "suele ser demasiado ajustado" una vez contabilizados el sistema operativo y la KV cache.
- GPU recomendadas: el autor reporta uso real en RTX 4080 SUPER (16 GB). No se proporcionan recomendaciones para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer: si, con offload a RAM de sistema; el ejemplo documentado es RTX 4080 SUPER + 64 GB RAM.
- Opciones de despliegue: motor Basalt-Ada (formato `.basalt`), con configuracion `basalt_config.json` (`"model"`, `"drafter": "dflash2"`, `"spec": 8`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete concreto, aunque los pesos de origen son GGUF.
- Latencia y throughput estimados: 237,4 tok/s de decodificacion y 5.695 tok/s de lectura de prompt en el entorno del autor (ver tabla de rendimiento). No hay datos de latencia por peticion.
- Espacio en disco: el autor indica que la construccion del paquete requiere temporalmente ~120 GB libres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-AD-Q5_K_M_basalt | 35B totales / 3B activos (MoE) | No disponible | `.basalt` | Apache 2.0 | Hugging Face (215 descargas) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | No disponible | No disponible | Apache 2.0 (segun repo derivado) | Hugging Face (modelo base oficial) |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos (MoE) | No disponible | GGUF | No disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter de decodificacion especulativa | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los repositorios citados en la model card, ya que no se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Al ser una variante "uncensored", es esperable que el modelo responda a solicitudes que el modelo base rechazaria, con los riesgos de contenido inapropiado que ello implica.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos de lenguaje de este tamano.
- Limitaciones de contexto o idioma: el tag de idioma es unicamente `en`; no se documenta la longitud de contexto soportada.
- Restricciones de licencia: el repositorio declara Apache 2.0 y remite a las licencias de los repositorios upstream (modelo base, cuantizacion y drafter). Conviene verificar las condiciones de cada uno antes de uso comercial.
- Caveat de produccion: el autor advierte que la construccion requiere ~120 GB de disco temporal y que en GPU de 16 GB se necesitan 64 GB de RAM de sistema; con 32 GB puede fallar por presion de memoria.
- Las metricas de velocidad son observaciones de uso diario, no un benchmark formal; no son extrapolables a otros entornos.
- El paquete depende del motor Basalt-Ada y de su configuracion (`basalt_config.json`); no es un GGUF directamente cargable en llama.cpp u Ollama sin conversion.
- El repositorio tiene 0 likes y 215 descargas, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lou184/Qwen4-35B-A3B-Uncensored-AD-Q5_K_M_basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion, mmproj y Repair-LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Drafter DFlash 2: `RadixArk/Qwen4-35B-A3B-Dflash2` (referenciado en la model card; no se proporciona URL completa)
