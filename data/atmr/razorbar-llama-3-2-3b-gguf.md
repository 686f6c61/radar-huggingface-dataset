# atmr/razorbar-llama-3.2-3b-GGUF

## Resumen

RazorBar es un ajuste fino de Llama-3.2-3B-Instruct desarrollado por el usuario atmr, distribuido como un archivo GGUF cuantizado en Q4_K_M. El modelo parte de la base instructiva de Meta (3.212.749.888 parametros) y se ha especializado mediante una combinacion de SFT y aprendizaje por refuerzo con GRPO para generar respuestas en pareados rimados AABB con un tono cinico, anticorporativo y de comedia de roast. La recompensa del entrenamiento por RL se basa en la fonetica del diccionario de pronunciacion CMU (cmudict), lo que fuerza la rima real y no solo la coincidencia de sufijos ortograficos.

El interes tecnico del modelo es acotado pero representativo: demuestra como aplicar GRPO con recompensas programaticas verificables (rima fonetica) sobre un modelo pequeno de 3B, y como empaquetar el resultado en un GGUF listo para consumir en LM Studio, Ollama o PocketPal AI. No es un modelo de proposito general ni compite en benchmarks de razonamiento o codigo; su valor esta en el control estilistico estricto y en servir de ejemplo de RL aplicado a una tarea creativa con restricciones duras.

La ficha se basa en la informacion disponible en la model card y en los metadatos de Hugging Face. Muchos datos (idiomas, benchmarks, pipeline) no estan publicados por el autor y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-3.2), ajustado con SFT + GRPO (LoRA) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048-4096 recomendado en la model card (contexto nativo de Llama-3.2-3B: no confirmado en la informacion) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible (hereda el multilingue de Llama-3.2-3B-Instruct; no declarado) |
| Licencia | llama3.2 |
| Formato de pesos | GGUF (`razorbar-llama-3.2-3b-q4_k_m.gguf`, 2.019.377.312 bytes) |

## Arquitectura y entrenamiento

La base es Llama-3.2-3B-Instruct, un transformer decoder-only de Meta con 3.212.749.888 parametros. Sobre esa base, el autor aplico un adaptador LoRA (publicado aparte en `atmr/razorbar-llama-3.2-3b-rhyme-lora`) entrenado en dos fases: primero SFT y despues aprendizaje por refuerzo con GRPO usando la libreria `trl==1.19.0`. La innovacion principal esta en la funcion de recompensa: en lugar de un modelo de recompensa aprendido, se usa una recompensa programatica basada en el diccionario de pronunciacion CMU (`pronouncing` / `cmudict`) para verificar la rima fonetica de los pareados AABB. Esto convierte una tarea creativa en un problema de optimizacion verificable, que es exactamente el escenario donde GRPO funciona bien.

El dataset de entrenamiento, el numero de tokens vistos y la composicion exacta no estan publicados en la informacion disponible. Tampoco se detalla si hubo DPO adicional ni el tamano del conjunto de prompts usado en la fase de RL. El resultado se exporto a GGUF Q4_K_M con un unico archivo de 2.019.377.312 bytes y SHA256 `251c924858d848753583bcdc14580db214266a73261ce5deaef9222c70addf99`.

## Capacidades

- Generacion de texto conversacional en pareados rimados AABB, con tono cinico y de comedia de roast.
- Control estilistico estricto: el system prompt fuerza 4 a 8 lineas rimadas y prohibe prosa, introducciones y avisos de IA.
- Rima fonetica verificada durante el entrenamiento mediante cmudict, no solo rima ortografica.
- Respuesta directa a la pregunta del usuario dentro del formato rimado (el prompt pide "answering every prompt directly").
- Capacidades heredadas de Llama-3.2-3B-Instruct (razonamiento basico, codigo, matematicas) presentes pero subordinadas al estilo impuesto por el ajuste.
- Soporte de tool calling / function calling: no disponible de forma fiable tras el ajuste; no se documenta.
- Soporte de agentes y razonamiento multi-paso: no disponible; el formato de salida rimado lo hace poco adecuado.
- Capacidades multilingues: no declaradas; el ajuste se ha hecho presumiblemente en ingles, por lo que el comportamiento en castellano no esta garantizado.

## Casos de uso

- Generacion de contenido de comedia y roast: el modelo produce pareados rimados AABB con tono cinico, adecuado para guiones de stand-up, sketches o contenido satirico de formato corto donde la rima es un requisito duro.
- Bots de entretenimiento en redes sociales: respuestas rimadas y mordaces a comentarios de usuarios, con temperatura 0.8 y top-p 0.92 recomendados por el autor para mantener variedad sin romper la rima.
- Sátira corporativa y parodia de buzzwords: el system prompt esta disenado para ridiculizar jerga corporativa y cliches, lo que permite generar piezas de critica humoristica de forma automatizada.
- Demostracion educativa de GRPO con recompensas verificables: sirve como caso de estudio reproducible de como definir una funcion de recompensa programatica (rima fonetica con cmudict) y optimizar un modelo pequeno con `trl`.
- Prototipado en local con Ollama o LM Studio: el GGUF Q4_K_M de 1.88 GiB cabe en portatiles y moviles (PocketPal AI), lo que permite experimentar con el modelo sin GPU dedicada.
- Pruebas de control estilistico en pipelines de generacion: util para evaluar hasta que punto un ajuste por RL impone restricciones duras de formato (AABB, 4-8 lineas) sobre un modelo base de 3B.
- Generacion de coplas o rimas personalizadas para eventos: con un prompt que incluya el tema y el destinatario, el modelo produce pareados adaptados, siempre dentro del tono cinico configurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni evaluaciones de calidad de rima (por ejemplo, tasa de cumplimiento AABB o precision fonetica) mas alla de la descripcion cualitativa del entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB con el GGUF Q4_K_M de 1.88 GiB, mas overhead de contexto (2048-4096 tokens recomendados).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090). En A100/H100 funciona sin problema pero es sobredimensionado para un modelo de 3B.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas y en CPU via llama.cpp.
- Opciones de despliegue: Ollama (el autor incluye un Modelfile y un quickstart `ollama create` / `ollama run`), LM Studio, PocketPal AI, llama.cpp. vLLM y TGI son posibles pero no se documentan para este GGUF.
- Latencia y throughput: no disponibles. En CPU moderna se espera generacion interactiva para un modelo de 3B en Q4_K_M; en GPU consumer la generacion es practicamente instantanea, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RazorBar Llama-3.2-3B (este) | 3.212.749.888 | 2048-4096 recomendado | Rima AABB cinica via GRPO | llama3.2 | GGUF Q4_K_M en HF |
| Llama-3.2-3B-Instruct | 3.212.749.888 | no disponible en esta ficha | Instrucciones generales | llama3.2 | safetensors y GGUF en HF |
| Modelos de escritura creativa de 3B (genericos) | ~3B | variable | Prosa creativa | variable | variable |

La comparacion cuantitativa con alternativas no esta disponible: no hay benchmarks publicados para RazorBar ni se han identificado en la informacion modelos de 3B con un ajuste equivalente de rima fonetica por RL. La comparacion mas directa es con su modelo base, Llama-3.2-3B-Instruct, del que hereda arquitectura y licencia pero del que se diferencia por el adaptador LoRA y la recompensa de rima.

## Limitaciones y advertencias

- El modelo esta disenado para un unico estilo: fuera del formato de pareados AABB cinicos su utilidad es marginal y puede degradar tareas generales del modelo base.
- Riesgo de alucinacion alto en contenido factual: la recompensa optimiza rima y tono, no veracidad. No debe usarse para consultas informativas.
- El tono es deliberadamente agresivo y anticorporativo; puede producir contenido ofensivo o inapropiado en contextos profesionales o con audiencias sensibles.
- Idiomas no declarados: el ajuste parece orientado al ingles y el comportamiento en castellano no esta garantizado ni evaluado.
- Contexto recomendado corto (2048-4096 tokens); no es adecuado para conversaciones de contexto largo.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con las restricciones habituales de Meta (incluida la clausula de nomenclatura y las limitaciones de uso). Verificar los terminos antes de desplegar en produccion.
- Al ser un GGUF Q4_K_M, hay perdida de precision respecto al adaptador LoRA original en safetensors; no se publican comparativas de calidad entre ambos.
- Sin datos de benchmarks ni evaluacion independiente: no hay evidencia publica de la tasa de cumplimiento real de la rima ni de la calidad del ajuste.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/atmr/razorbar-llama-3.2-3b-GGUF
- Adaptador LoRA: https://huggingface.co/atmr/razorbar-llama-3.2-3b-rhyme-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Libreria TRL (GRPO): https://github.com/huggingface/trl
- Diccionario CMU pronouncing: https://pypi.org/project/pronouncing/
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- PocketPal AI: https://pocketpal.ai
