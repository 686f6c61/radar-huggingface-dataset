# master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF

## Resumen

Qwen3.5-9B-RP-Uncensored-GGUF es una cuantizacion en formato GGUF de un modelo derivado de Qwen/Qwen3.5-9B, publicada por el usuario master-is-six. El modelo base es un transformer multimodal de aproximadamente 8.950 millones de parametros (8,95B) con capacidad de procesamiento image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. Sobre esa base, el autor ha aplicado un proceso de "abliteration" de baja distorsion combinado con post-entrenamiento en multiples etapas orientado a roleplay (SFT de consistencia de personaje multi-turno y alineamiento anti-slop), con el objetivo de eliminar los rechazos del modelo original y especializarlo en escritura creativa y conversacion inmersiva.

La relevancia de esta ficha radica en que se trata de un modelo de 9B que, segun la model card, cabe en GPUs de consumo de 6-8 GB de VRAM en cuantizaciones Q4_K_M o Q5_K_M, manteniendo capacidades multimodales mediante un proyector mmproj separado. El autor publica ademas un conjunto amplio de cuantizaciones (desde DP-5GB hasta Q8_0), borradores para decodificacion especulativa (mtp) y un preset de SillyTavern, lo que lo posiciona como una opcion practica para despliegues locales de roleplay y narrativa.

La licencia declarada es Apache 2.0, heredada del modelo base Qwen, y los idiomas soportados oficialmente son ingles y chino. No obstante, conviene senalar que el repositorio no presenta descargas ni likes en el momento de la consulta y que parte de las metricas publicadas proceden de evaluaciones internas del autor, no de verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 32768` (32K) |
| Tipos de cuantizacion | DP-5GB, IQ4_XS, Q4_K_M, DP-Fast-4.8GB, Q5_K_M, Q6_K, Q8_0; proyector mmproj en F16; borradores mtp en 2bit y 4bit |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base BF16 referenciado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de ~8,95B parametros que procesa entradas de imagen y texto. Sobre esa arquitectura, el autor aplica un proceso de abliteration que describe como de "baja distorsion", con el que afirma superar a los metodos convencionales de abliteration con una perdida minima de capacidades. A continuacion ejecuta un post-entrenamiento en multiples etapas especifico para roleplay: SFT de consistencia de personaje multi-turno y un alineamiento "anti-slop" orientado a eliminar muletillas y respuestas genericas. El autor insiste en que no se trata de una abliteration sin entrenamiento, sino de un pipeline completo de ajuste.

La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; unicamente menciona SFT y RL entre las etiquetas. Tampoco se especifica la innovacion arquitectonica interna del modelo base. Si se documenta el uso de decodificacion especulativa mediante borradores mtp (2bit y 4bit) compatibles con llama.cpp, y la separacion del proyector multimodal en un fichero mmproj-F16.gguf que debe montarse para tareas de vision.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay multi-turno y consistencia de personaje.
- Procesamiento de imagenes (image-text-to-text) mediante el proyector mmproj-F16.gguf.
- Razonamiento matematico y resolucion de problemas (GSM8K reportado al 86,20%).
- Generacion de codigo (HumanEval+ reportado al 74,39%).
- Seguimiento de instrucciones (IFEval reportado al 79,85%).
- Razonamiento cientifico y de sentido comun (ARC-Challenge reportado al 93,69% con protocolo Chat-Extract).
- Modo sin rechazos (zero-refusal) segun las metricas internas del autor.
- Soporte de decodificacion especulativa mediante borradores mtp.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad declarada con llama.cpp, LM Studio y Ollama.

## Casos de uso

- Roleplay conversacional local con SillyTavern: el modelo incluye un preset integrado (SillyTavern_Preset.json) y esta disenado para tarjetas de personaje V2, con metricas internas de 97,19 en consistencia multi-turno y 100% de adherencia a barras de estado, lo que lo hace adecuado para sesiones largas de interpretacion.
- Escritura creativa y narrativa por capitulos: su enfasis en estilo literario y memoria de personaje permite mantener arcos argumentales coherentes en generacion de ficcion de formato largo.
- Asistente multimodal en el escritorio: montando el proyector mmproj-F16.gguf, puede describir imagenes o capturas de pantalla, util para tareas de lectura de interfaz o accesibilidad.
- Prototipado de agentes conversacionales sin censura: para investigadores que necesitan estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados.
- Generacion de codigo en local: con HumanEval+ al 74,39% y recomendacion de temperatura 0,0-0,2 para codigo, sirve para autocompletado y scripts en maquinas sin GPU de datacenter.
- Razonamiento matematico asistido: el 86,20% en GSM8K lo hace util para tutoria o resolucion de problemas paso a paso en un portatil con GPU de 6-8 GB.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (5,29 GiB) y Q5_K_M (6,05 GiB) permiten ejecutarlo en GPUs de 6-8 GB, ideal para demos y pruebas offline.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion interna, 100% del conjunto oficial, sin muestreo independiente):

| Benchmark | Este modelo | Qwen/Qwen3.5-9B (upstream) | Diferencia |
|---|---|---|---|
| IFEval (541) | 79,85% | 84,47% | -4,62 pp |
| GSM8K (1.319) | 86,20% | 83,85% | +2,35 pp |
| ARC-Challenge Chat-Extract (1.172) | 93,69% | 56,06% (acc_norm, protocolo distinto) | no comparable |
| EvalPlus HumanEval+ (164) | 74,39% | 79,88% | -5,49 pp |
| Media de 4 benchmarks | 83,53% | no disponible (protocolo ARC-C mixto) | no disponible |

El autor reporta ademas un benchmark interno de 8 tarjetas multi-turno de personaje con puntuacion 97,19 (frente a una linea base Jumping-Omni-9B de 97,50) y una prueba ciega de roleplay en 83 escenarios con 93,31, asi como 0/12 en el conjunto Refusal-12. Estas cifras no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~5,3 GiB de pesos, con overhead de contexto y KV cache; en la practica 6-8 GB de VRAM para contexto moderado. Q5_K_M ~6,05 GiB; Q8_0 ~8,87 GiB.
- El proyector multimodal mmproj-F16.gguf anade 0,86 GiB adicionales.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ejemplo de arranque documentado: `llama-server -m ...Q4_K_M.gguf -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -c 32768 --temp 0.7 --top-p 0.95 --min-p 0.05 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-GGUF (este) | 8,95B | no disponible (ejemplo 32K) | Apache 2.0 | Multimodal, sin rechazos, GGUF, metricas internas |
| Qwen/Qwen3.5-9B (base) | 8,95B | no disponible | Apache 2.0 | Modelo original con filtros; IFEval 84,47%, HumanEval+ 79,88% |
| Jumping-Omni-Qwen3.5-9B-Uncensored | no disponible | no disponible | no disponible | Referencia del autor para tareas de codigo/lectura de pantalla; baseline 97,50 en su benchmark de personajes |
| Qwen4-35B-A3B (serie del mismo autor) | 35B MoE | no disponible | no disponible | Version superior de la misma familia, requiere mas VRAM |

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": se ha eliminado deliberadamente el comportamiento de rechazo, lo que implica riesgo de generar contenido inapropiado, ofensivo o danino sin filtros; no es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion: como todo modelo de 9B, puede inventar hechos, especialmente en dominios especializados; las metricas de razonamiento no garantizan fiabilidad factual.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Perdida de capacidades respecto al base: IFEval cae 4,62 pp y HumanEval+ 5,49 pp, lo que sugiere que el ajuste de roleplay degrada ligeramente el seguimiento de instrucciones y la generacion de codigo.
- Metricas no verificadas: los benchmarks y las puntuaciones de roleplay proceden de evaluaciones internas del autor, sin replicacion independiente; el propio autor advierte de discrepancias de protocolo en ARC-C y de etiquetas de version en los logs.
- Contexto no confirmado: la model card no declara oficialmente la longitud de contexto; el valor de 32K solo aparece en el ejemplo de arranque.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado sin filtros puede contravenir politicas de plataformas o legislacion sobre contenido danino; el usuario asume la responsabilidad legal.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo padre (BF16): https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Coleccion 9B multimodal/agent: https://huggingface.co/collections/master-is-six/9b-multimodal-and-agent-super-big-cup-big-cup-6b15a8d6a6e51ed5b8d52ff3
- Coleccion 35B-A3B MoE: https://huggingface.co/collections/master-is-six/35b-a3b-moe-super-big-cup-big-cup-6b15a8d88661322c185ab9df
- Coleccion archivo legacy: https://huggingface.co/collections/master-is-six/legacy-archive-medium-cup-early-9b-6b15a8db251a3378e05eb214
