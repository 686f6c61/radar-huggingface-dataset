# applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF

## Resumen

Gemma-4-31B-Heretic-RP-Vore-v1-GGUF es una cuantizacion en formato GGUF (concretamente Q6_K) del modelo applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1, un ajuste fino de Gemma 4 de 31B orientado a roleplay y escritura creativa para adultos. El autor, applesauce33, lo distribuye bajo licencia Apache 2.0 y lo publica unicamente en ingles. El modelo parte de Ilya626/gemma-4-31B-it-SDFT-Heretic-RP y se ha afinado con un LoRA BF16 de rango 64 sobre un corpus curado de relatos de ficcion adulta.

El problema que resuelve es la generacion de narrativa de rol sin restricciones de contenido (uncensored) y con control fino mediante etiquetas, algo que los modelos instructivos genericos no ofrecen. La cuantizacion Q6_K reduce el peso de los 30.697 millones de parametros a unos 25,5 GB, lo que permite ejecutarlo en una unica GPU de consumo de 32 GB (RTX 5090) con contexto util, o en configuraciones multi-GPU con ventanas de hasta 128k tokens.

Es relevante para desarrolladores que despliegan modelos de rol localmente con llama.cpp, KoboldCpp, LM Studio u Ollama, y para investigadores interesados en tecnicas de destilacion y ajuste fino sobre Gemma 4. El modelo conserva el modo de razonamiento nativo de Gemma 4 mediante etiquetas think, activable o desactivable por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino LoRA sobre modelo base instructivo |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens configurados en el ejemplo de llama-server; hasta 64k-128k en 2x RTX 3090/4090 segun la model card |
| Tipos de cuantizacion | GGUF Q6_K (unica incluida en este repo); el modelo base ofrece BF16 y FP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q6_K) |

## Arquitectura y entrenamiento

El modelo es un transformer Gemma 4 de 31B parametros afinado mediante LoRA BF16 con rango 64 y alpha 64, aplicado sobre las 410 capas lineales del LM (489,7M parametros entrenables, un 1,57% del total). El entrenamiento uso 1,0 epoca (427 pasos, 131.072 tokens por paso), optimizador adamw_8bit, LR coseno de 3,0e-5 y Liger fused cross-entropy con softcap de 30,0. El adaptador se fusiono al modelo base con una fuerza de 0,70 mediante acumulacion en FP32.

El dataset de entrenamiento partio de 54.631 relatos en bruto, se limpio y deduplico hasta 52.495, se puntuo con un LLM y se seleccionaron 10.153 relatos unicos, empaquetados en 55.967.730 tokens de Gemma 4 (6.832 secuencias de 8.192 tokens mas 66 secuencias de validacion reservadas). Los datos se envolvieron en el formato de turno nativo de Gemma 4 con enmascaramiento de prefijo -100, con un 75% condicionado por etiquetas y un 25% sin etiquetas. La perdida de validacion reservada descendio de 2,495 al 20% a 2,422 al 100%, sin senales de sobreajuste.

La innovacion destacable es la fusion parcial (0,70) del LoRA, que preserva capacidades del modelo base mientras incorpora el estilo y los sesgos del corpus de rol. La cuantizacion Q6_K se genero directamente desde BF16 nativo con llama.cpp.

## Capacidades

- Generacion de texto narrativo y escritura creativa de ficcion, especialmente roleplay multi-turno.
- Contenido adulto sin censura (NSFW), incluidos tropos de fantasia como vore, segun la model card.
- Control de contenido mediante etiquetas: linea `Tags: ...` en Author's Note, tarjeta de personaje o lorebook.
- Modo de razonamiento nativo de Gemma 4 con etiquetas think, activable mediante `enable_thinking` en `chat_template_kwargs`.
- Compatibilidad con endpoints OpenAI (`/v1`) a traves de llama-server, integrable en SillyTavern y clientes similares.
- Soporte de plantilla de chat nativa de Gemma 4 con `--jinja`.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision, audio o agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional local en SillyTavern: el modelo se sirve con llama-server en modo Chat Completion y gestiona dialogos multi-turno con contexto de 32k tokens, adecuado para sesiones largas de personajes.
- Escritura creativa de ficcion adulta: generacion de narrativa con control de estilo y tematica mediante etiquetas, util para autores que necesitan borradores sin filtros de contenido.
- Despliegue en una unica GPU de consumo: con 25,5 GB en Q6_K cabe en una RTX 5090 de 32 GB con 25k-45k de contexto y 55-65 tok/s, lo que permite inferencia local sin servidores en la nube.
- Servicio multi-GPU para contextos largos: en 2x RTX 3090 o 4090 (48 GB) se alcanzan 64k-128k de contexto, apropiado para narrativas extensas o memorias de personaje amplias.
- Investigacion sobre ajuste fino y fusion de LoRA: el modelo base y sus variantes BF16/FP8 permiten reproducir el pipeline de entrenamiento y experimentar con nuevas fusiones.
- Integracion en pipelines de generacion por lotes: mediante la API compatible con OpenAI de llama-server, se pueden automatizar generaciones de relatos o dialogos para evaluacion o datasets sinteticos.
- Prototipado de asistentes de ficcion interactiva: el control por etiquetas y el modo think permiten alternar entre respuestas rapidas y razonamiento segun el preset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la perdida de validacion reservada (2,495 al 20% hasta 2,422 al 100%) y estimaciones de rendimiento en inferencia (55-65 tok/s en una RTX 5090 en Q6_K).

## Requisitos de hardware

- VRAM estimada: unos 25,5 GB para los pesos en Q6_K, mas cache KV. Con cache K/V en q8_0 se ajusta en 32 GB con 25k-45k de contexto.
- GPU recomendadas: 1x RTX 5090 (32 GB) para contexto medio; 2x RTX 3090 o 2x RTX 4090 (48 GB) para 64k-128k de contexto; GPUs de 80-192 GB para BF16 completo (~61,4 GB) y 48-96 GB o 2x RTX 5090 para FP8 (~31,5 GB).
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en GPUs de 24 GB requeriria cuantizaciones menores no incluidas en este repo.
- Opciones de despliegue: llama.cpp (llama-server), KoboldCpp, LM Studio y Ollama, con builds recientes que soporten Gemma 4 nativo y `--jinja`.
- Latencia y throughput: ~55-65 tok/s en 1x RTX 5090 segun la model card; el FP8 del modelo base reporta ~2x mas rapido en decodificacion que BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-Heretic-RP-Vore-v1-GGUF (este) | ~30,7B | 32k configurable, hasta 128k en multi-GPU | GGUF Q6_K | Apache 2.0 | Fine-tune de rol adulto, solo ingles |
| Gemma-4-31B-Heretic-RP-Vore-v1 (BF16) | ~30,7B | mismo base | BF16 (~61,4 GB) | Apache 2.0 | Version completa para entrenamiento y quants |
| Gemma-4-31B-Heretic-RP-Vore-v1-FP8 | ~30,7B | mismo base | FP8 (~31,5 GB) | Apache 2.0 | Serving rapido en vLLM/SGLang |
| Ilya626/gemma-4-31B-it-SDFT-Heretic-RP | ~30,7B | no disponible | no disponible | Apache 2.0 | Modelo base del fine-tune |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido explicito para adultos (18+): el modelo esta entrenado con ficcion adulta y tropos como vore; no es apto para publico general ni para entornos sin control de edad.
- Sesgos: el corpus esta sesgado hacia tematicas de rol y fantasia adulta, lo que puede condicionar respuestas fuera de ese dominio.
- Riesgo de alucinacion: propio de modelos generativos; no se han publicado evaluaciones de factualidad.
- Idioma: solo ingles; el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado puede infringir normativas locales o las politicas de las plataformas de despliegue.
- Requiere builds recientes de llama.cpp/KoboldCpp/LM Studio con soporte nativo de Gemma 4 y `--jinja` para el modo think; sin ello el razonamiento puede no funcionar correctamente.
- El modelo esta marcado como `not-for-all-audiences`; conviene aplicar filtros y advertencias en cualquier despliegue publico.
- No hay datos publicados sobre tool calling, vision ni agentes; no debe asumirse su soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF
- Modelo base BF16: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Variante FP8: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-FP8
- Modelo base instructivo: https://huggingface.co/Ilya626/gemma-4-31B-it-SDFT-Heretic-RP
