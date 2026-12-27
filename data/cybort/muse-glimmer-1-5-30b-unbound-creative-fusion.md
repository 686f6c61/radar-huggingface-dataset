# cybort/Muse-Glimmer-1.5-30B-Unbound-Creative-Fusion

## Resumen

Muse-Glimmer-1.5-30B-Unbound-Creative-Fusion es un modelo de lenguaje de 30 000 millones de parametros resultante de una fusion con `mergekit` mediante `task_arithmetic` de tres derivados de la familia Muse-Glimmer-1.5-30B. Lo publica el usuario cybort en Hugging Face con pesos en formato GGUF y soporte multimodal (torre de vision y proyector) adicional al decodificador de texto.

El modelo esta orientado a escritura creativa y roleplay sin censura, con capacidad multilingue heredada de sus predecesores (ingles, chino y japones). Su relevancia actual reside en que empaqueta en un unico conjunto de archivos GGUF una fusion calibrada para fluidez de prosa y adherencia a instrucciones en contextos largos, manteniendo intacta la modalidad de vision.

Se distribuye en cuantizaciones Q4_K_M (16 GB, recomendada), Q8_0 (28 GB) y f16 dividida en tres shards (52 GB), con un archivo `mmproj` de 3,6 GB para vision. La licencia no aparece indicada en la información disponible, lo que obliga a cautela antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con torre de vision y proyector multimodal (familia Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (segun denominacion del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como limite oficial; el ejemplo de uso emplea `-c 16384` |
| Tipos de cuantizacion | F16 (shards), Q8_0, Q4_K_M, mmproj f16 |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); fusion generada en bfloat16 antes de convertir |

## Arquitectura y entrenamiento

El modelo no es un entrenamiento de base sino una fusion de pesos del tipo `task_arithmetic` realizada con mergekit. La receta parte de los pesos de tres derivados de Muse-Glimmer-1.5-30B: Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 (ancla), Amuse-Glummer-30B-v1-heretic y DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x. El modulo `text_decoder` se compone como `anchor + 0,35 · (Amuse − anchor) + 0,20 · (Dystopia − anchor)`, con `normalize: false` y sin esparsificacion. Los componentes `text_head`, `vision_tower` y `vision_projector` se heredan del ancla sin modificar (passthrough).

La fusion se realiza en `bfloat16` y se convierte a GGUF con llama.cpp `b13710` (build para Metal). El autor indica validacion a nivel de token frente a los tres progenitores y sondas adversariales en en/zh/ja sin inversiones de rechazo, pero no se publican datos sobre el dataset de entrenamiento original, numero de tokens, ni procesos de RLHF/DPO heredados. Existe soporte opcional de decodificacion especulativa mediante un drafter de la comunidad (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`); el propio autor señala que la verificacion de identidad de salida con esta cuantizacion aun no habia concluido en el momento de la publicacion.

## Capacidades

- Generacion de texto y narrativa creativa multilingue en ingles, chino y japones.
- Capacidad de vision a traves del proyector multimodal (`--mmproj`), lo que permite razonamiento sobre imagenes.
- Escritura creativa y roleplay orientados a menor censura (herencia del linaje "unbound"/"uncensored").
- Adherencia a instrucciones y longitud de respuesta potenciada por el vector de tarea de Dystopia-2.
- Fluidog de prosa aportada por el vector de Amuse-Glummer.
- Uso via llama.cpp (`llama-server`), con soporte `--jinja` para plantillas de chat.
- Decodificacion especulativa opcional con drafter de la comunidad para acelerar la inferencia.
- Soporte multimodal condicional: el modo texto no requiere cargar el proyector.

## Casos de uso

- Escritura creativa y ficcion interactiva: el modelo fue disenado explicitamente para prosa sin restricciones, por lo que es adecuado para generacion de relatos y novelas donde se requiere continuidad narrativa y menos rechazos de contenido.
- Roleplay conversacional: el linaje "unbound/heretic" reduce negativas en personajes ficticios, adecuado para chats de rol persistentes con contexto de 16k tokens.
- Localizacion creativa entre ingles, chino y japones: la herencia multilingue permite traducir o adaptar material narrativo manteniendo estilo.
- Asistencia multimodal basica sobre imagenes: mediante `--mmproj`, se puede usar para descripcion o extraccion de informacion de imagenes en un flujo local.
- Prototipado artistico offline: al caber en GPU de consumo con Q4_K_M (16 GB), sirve para experimentacion sin coste de API.
- Investigacion sobre fusion de modelos: la receta de mergekit documentada lo convierte en caso de estudio reproducible para comparar `task_arithmetic` frente a otros metodos.
- Generacion de guiones y dialogos en produccion de videojuegos independientes: latencia aceptable con GGUF y capacidad de plantillas de chat via `--jinja`.
- Pruebas de robustez y red teaming: util como baseline para medir refusals tras fusiones.

## Benchmarks y rendimiento

El autor declara que la bateria de evaluacion esta preparada pero los resultados no se habian publicado. La tabla en la model card presenta valores "TBD".

| Benchmark | Ajuste | Resultado |
|---|---|---|
| WikiText-2 perplexity (en) | ctx 4096 | TBD |
| Perplexity corpus ZH (ChnSentiCorp) | ctx 4096 | TBD |
| MMLU | 5-shot, 57 materias, muestra | TBD |
| GSM8K | 8-shot CoT, muestra | TBD |

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la validacion token-level frente a los progenitores se realizo pero no ofrece cifras.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~16 GB (recomendada), Q8_0 ~28 GB, F16 ~52 GB. El proyector `mmproj` añade ~3,6 GB si se usa vision.
- GPU recomendadas: A100 40 GB o H100 para F16 completa; RTX 4090 (24 GB) o equivalentes para Q8_0; RTX 3090/4080/4070 Ti (16 GB o mas) para Q4_K_M.
- Cabe en GPU de consumo: sí, en Q4_K_M con tarjetas de 16 GB o mas (p. ej. RTX 4080/RX 7900).
- Despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (con GGUF importado), cualquier runtime GGUF compatible. No se menciona soporte oficial en vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponible; el autor menciona decodificacion especulativa opcional con drafter de la comunidad para acelerar, sin cifras medidas.
- Ejemplo de arranque (mas de 99 capas offload a GPU, contexto 16k): `llama-server -m ...-Q4_K_M.gguf --mmproj ...-mmproj-f16.gguf --jinja -ngl 99 -c 16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-Creative-Fusion | 30B | no disponible (uso ejemplo 16k) | en/zh/ja | no disponible | GGUF en HF |
| SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 | 30B | no disponible | no disponible | no disponible | HF (progenitor ancla) |
| coder3101/Amuse-Glummer-30B-v1-heretic | 30B | no disponible | no disponible | no disponible | HF (progenitor) |
| DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x | 30B | no disponible | no disponible | no disponible | HF (progenitor) |

Los tres comparables son los progenitores directos de la fusión. No se dispone de benchmarks para establecer una comparacion de rendimiento entre ellos.

## Limitaciones y advertencias

- Licencia no especificada: no hay autorizacion explicita para uso comercial; conviene contactar al autor antes de desplegar en producto.
- Al ser una fusion de tres modelos con marcas "uncensored/heretic", es esperable una tasa baja de rechazo incluso ante solicitudes sensibles, con implicaciones legales y de seguridad.
- Riesgo de alucinacion propio de modelos de 30B sin evaluaciones publicadas de MMLU/GSM8K.
- Contexto no documentado oficialmente; el ejemplo de uso emplea 16k, pero no se confirma longitud maxima de entrenamiento.
- Solo se garantiza multilingue en en/zh/ja; no se soporta espanol de forma oficial.
- Vision condicionada a cargar `mmproj`; sin el proyector, las capacidades visuales no estan disponibles.
- La decodificacion especulativa con el drafter comunitario no habia verificado identidad de salida en greedy al publicarse, con lo que el comportamiento reproducido frente a la cuantizacion puede variar en velocidad, no en muestreo.
- Desgaste esperable de "quirk" tipico de fusiones: comportamiento inconsistente entre idiomas y estilos, segun el propio autor.
- Descargas 0 y 1 like en el momento de la publicacion: proyecto muy nuevo, sin validacion comunitaria.
- Etiquetas think: la model card no menciona etiquetas de razonamiento en la descripcion disponible; no se garantiza modo thinking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cybort/Muse-Glimmer-1.5-30B-Unbound-Creative-Fusion
- Progenitor ancla: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16
- Progenitor Amuse-Glummer: https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Progenitor Dystopia-2: https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x
- Drafter especulativo de la comunidad: https://huggingface.co/fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP
- Herramienta de fusion: https://github.com/arcee-ai/mergekit
