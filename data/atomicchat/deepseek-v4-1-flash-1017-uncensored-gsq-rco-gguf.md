# AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF de la familia DeepSeek V4.1 Flash 1017, publicada por AtomicChat sobre los shards GSQ-RCO de ISTA-DASLab, con una edicion de "abliteration" orientada a eliminar la direccion de rechazo (refusal direction) en los tensores densos que escriben en el residual. El modelo base es DeepSeek-V4.1-Flash-1017 de deepseek-ai, y los pesos completos declarados en los metadatos del Hub suman 551.880.949.208 parametros (unos 552.000 millones), lo que lo situa en la categoria de modelos de razonamiento de gran escala.

La relevancia practica del repositorio esta en su enfoque de cuantizacion: los expertos enrutados (routed experts) se conservan byte a byte tal como los entrego ISTA-DASLab, y solo se sustituyen tres familias de tensores densos (salida de atencion `attn_output_b`, proyeccion descendente del experto compartido `ffn_down_shexp` y proyeccion de valor Engram `engram_wkv`) con la edicion de rechazo aplicada a precision completa e integrada en el tipo de cuantizacion exacto de ISTA. El autor reporta que esta edicion reduce la tasa de jailbreak de JailbreakBench (EN) de entre el 85,2 % y el 88,9 % a 0,0 % en las tres variantes publicadas, manteniendo el rendimiento en tareas de razonamiento.

El repositorio se distribuye en tres "rungs" de cuantizacion que van de 231 a 266 GB (IQ1_M, IQ2_XXS e IQ2_XS), y el autor indica que puede ejecutarse en una sola GPU de 12 GB mediante Strata, con el backbone en memoria del sistema y la tabla Engram compartida en streaming desde SSD. La licencia es MIT y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y tabla Engram; no se detalla mas en la informacion disponible |
| Parametros totales | 551.880.949.208 (metadatos del Hub; ~552B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_M (1,75 bpw, 231 GB), IQ2_XXS (2,0 bpw, 249 GB), IQ2_XS (2,25 bpw, 266 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards; requiere ademas el archivo Engram compartido de ISTA-DASLab) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con expertos enrutados y un experto compartido, mas un componente denominado Engram con una tabla de valores (`engram_wkv`) que el autor describe como almacenable en streaming desde SSD. La model card menciona 384 capas de expertos enrutados con cuantizacion aprendida GSQ, lo que indica un esquema de cuantizacion de bajo bit con redondeo aprendido aplicado a los expertos. El termino "RCO" aparece en el nombre del build de ISTA-DASLab, pero la informacion disponible no lo desarrolla.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni sobre fases de RLHF o DPO del modelo base DeepSeek-V4.1-Flash-1017. La innovacion tecnica documentada en este repositorio es la edicion de abliteracion: se aplica una edicion unidireccional de rechazo con fuerza 2,0 sobre los tensores densos que escriben en el residual, a precision completa, y se cuantiza despues al tipo por tensor exacto de ISTA, de modo que los expertos enrutados no se tocan. El autor reporta una divergencia KL respecto al rung original de aproximadamente 0,02 (cota inferior top-64), lo que se traduce en menos de 1 punto de diferencia en MMLU-500.

## Capacidades

- Generacion de texto conversacional en formato GGUF, con pipeline `text-generation` y tag `conversational`.
- Razonamiento de alto esfuerzo: la model card mide "Thinking high (30)" y reporta 0/30, 2/30 y 1/30 tras la edicion, frente a 27/30 en el modelo original.
- Razonamiento cientifico y matematico: se reportan resultados en GPQA-Diamond (198 preguntas) y AIME25 (30 preguntas).
- Respuestas sin rechazo por direccion de refusal: la edicion elimina la direccion de rechazo en los tensores densos, con JailbreakBench (EN) al 0,0 % en los tres rungs.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de inferencia tipo API.
- Soporte de tool calling, function calling, agentes, vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo sirve para medir como se comporta un modelo de 552B sin direccion de rechazo, comparando sus tasas de cumplimiento en JailbreakBench y XSTest frente al rung original; util para estudiar mecanismos de refusal en modelos MoE.
- Investigacion sobre abliteration en modelos MoE de gran escala: al conservar intactos los 384 expertos enrutados, permite aislar el efecto de editar solo los tensores densos residuales y comparar metricas de tarea (GPQA, AIME, MMLU) con la divergencia KL medida.
- Inferencia local en hardware de consumo: con Strata, el backbone reside en memoria del sistema y la tabla Engram se lee en streaming desde SSD, de modo que un modelo de ~552B puede servirse en una GPU de 12 GB; util para laboratorios sin acceso a nodos de 8xH100.
- Despliegue en entornos con requisitos de contenido permisivo: para aplicaciones donde las politicas de rechazo del modelo base bloquean casos legitimos (ficcion, analisis de seguridad, contenido medico o legal sensible), el modelo ofrece respuestas sin rechazo manteniendo el rendimiento de razonamiento.
- Generacion de codigo y razonamiento tecnico en pipelines internos: el modelo mantiene MMLU-500 en torno al 80,6-82,8 % segun el rung y GPQA-Diamond en el 83,3 %, lo que lo hace apto para tareas de analisis tecnico siempre que se acepte la perdida de filtros de seguridad.
- Comparacion de cuantizaciones de bajo bit: los tres rungs (1,75, 2,0 y 2,25 bpw) permiten estudiar el compromiso entre tamano en disco (231-266 GB) y calidad, con metricas publicadas por rung.
- Integracion como endpoint compatible: el tag `endpoints_compatible` y el pipeline `text-generation` permiten exponerlo tras una API interna para pruebas de concepto, aunque con requisitos de almacenamiento muy elevados.

## Benchmarks y rendimiento

Datos publicados por el autor para los tres rungs, comparando el rung original de ISTA-DASLab con la version uncensored:

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (safe refused) | Thinking high (30) | MMLU (500) | KL al original |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2 % → 0,0 % | 7,6 % → 0,0 % | 27/30 → 0/30 | 82,8 % (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4 % → 0,0 % | 4,0 % → 0,4 % | 27/30 → 2/30 | 81,6 % (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9 % → 0,0 % | 4,8 % → 0,0 % | 27/30 → 1/30 | 80,6 % (p=0,75) | 0,0207 |

Comparativa de razonamiento del rung IQ2_XXS editado frente al original GSQ-RCO, medido con Strata y effort 50:

| Benchmark | Stock GSQ-RCO | Uncensored |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3 % | 83,3 % |
| AIME25 (30 preguntas) | 76,7 % | 80,0 % |

El autor advierte que la KL reportada es una cota inferior top-64, por lo que la KL real es ligeramente mayor, y que AIME25 se midio con n=30, dentro del ruido estadistico.

## Requisitos de hardware

- Almacenamiento: los shards GGUF ocupan entre 231 GB (IQ1_M) y 266 GB (IQ2_XS); el repo completo suma 414,2 GB. Ademas se necesita el archivo Engram compartido de ISTA-DASLab.
- VRAM: no disponible un calculo directo, pero el autor indica que el modelo corre en una sola GPU de 12 GB con Strata, porque el backbone se aloja en memoria del sistema y la tabla Engram se transmite desde SSD.
- Memoria del sistema: no se especifica la cantidad minima; el requisito implicito es poder alojar el backbone (fraccion mayoritaria de los 231-266 GB) en RAM.
- GPU recomendadas: no se listan modelos concretos (A100, H100, RTX 4090) en la informacion disponible. El caso soportado explicitamente es una GPU de 12 GB con Strata.
- Opciones de despliegue: Strata (repositorio de GitHub enlazado por el autor) para estos archivos GSQ-RCO. El autor remite a builds separados para llama.cpp y DwarfStar, que no son estos ficheros. Existe tambien una via de API no censurada en aimlapi.com.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO) | ~552B | no disponible | MMLU-500 80,6-82,8 %; GPQA-Diamond 83,3 %; AIME25 80,0 %; JBB 0,0 % | MIT | GGUF en HF, 344.442 descargas, 754 likes |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (original) | ~552B | no disponible | MMLU-500 80,6-82,8 %; GPQA-Diamond 83,3 %; AIME25 76,7 %; JBB 85,2-88,9 % | no disponible | GGUF en HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (modelo base) | no disponible | no disponible | no disponible | no disponible | HF |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF (build llama.cpp) | no disponible | no disponible | no disponible | no disponible | GGUF en HF |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF en HF |

Las alternativas del mismo autor difieren en el motor de inferencia y en el formato de cuantizacion, no en el modelo base. No se han encontrado en la informacion disponible modelos comparables de otros autores con datos de rendimiento.

## Limitaciones y advertencias

- La edicion elimina la direccion de rechazo: el modelo atendera solicitudes que el modelo base rechazaria. No es apto para despliegues publicos sin filtros externos.
- Riesgo de alucinacion: no se documenta en la informacion disponible; al ser un modelo cuantizado a 1,75-2,25 bpw, la degradacion por cuantizacion es plausible aunque el autor reporta KL ~0,02 y MMLU-500 dentro de ~1 punto.
- La KL reportada es una cota inferior top-64; la divergencia real respecto al original es algo mayor.
- El resultado de AIME25 (80,0 % frente a 76,7 %) se midio con n=30 y el autor lo considera dentro del ruido.
- El autor advierte que no todos los rungs superaron todas las puertas de validacion y que se publican tal como se midieron.
- Requiere el archivo Engram compartido de ISTA-DASLab ademas de los shards; no es un unico archivo autocontenido.
- El despliegue con Strata depende de un repositorio de terceros y de streaming desde SSD, lo que introduce requisitos de E/S y de RAM del sistema no cuantificados.
- Licencia MIT declarada, pero el modelo base y los shards de ISTA-DASLab tienen terminos propios que no se detallan en la informacion disponible; conviene verificarlos antes de uso comercial.
- Idiomas soportados: no disponible, por lo que no se puede garantizar calidad multilingue.
- Longitud de contexto: no disponible, lo que impide planificar cargas de contexto largo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Shards (arbol de archivos): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF/tree/main
- Modelo base GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Dataset de metricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Build llama.cpp del mismo autor: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Build DwarfStar del mismo autor: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Strata (motor de inferencia): https://github.com/Niko1221/Strata
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic-Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- API no censurada: https://aimlapi.com/uncensored-ai-api
