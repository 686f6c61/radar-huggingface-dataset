# alphawolfdev/Sundance-26B-A4B-it-qat-GGUF

## Resumen

Sundance-26B-A4B-it-qat-GGUF es un modelo de generacion de texto afinado para escritura creativa y roleplay, con especial inclinacion por ambientaciones fronterizas del siglo XIX. Lo publica el usuario alphawolfdev como version cuantizada en GGUF de su modelo base `gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, del que hereda la arquitectura y el ajuste. El modelo tiene 25.233.142.046 parametros totales y sigue un esquema de mezcla de expertos (MoE), a juzgar por la nomenclatura A4B y por la referencia del autor a `--n-cpu-moe` en llama.cpp.

La propuesta de valor es un narrador bilingue (ingles y espanol) con voz de epoca, pensado para ficcion historica, novelas por entregas y conversaciones de personaje. El autor lo construyo mezclando tres colecciones literarias de 4.000 muestras cada una: Timberline (literatura fronteriza del siglo XIX), Penny (Irish Penny Journal) y Nifty (literatura adulta). Conserva el razonamiento paso a paso (chain of thought) para planificar motivaciones y mantener coherencia narrativa.

Es relevante ahora porque el modelo se distribuye en GGUF listo para ejecutar en GPUs de 16 GB, con variantes Q4_0 (~14,4 GB) y Q4_0-Q8_0 (~15,4 GB), y porque el autor publica ajustes de muestreo y de descarga de expertos a CPU probados para ese tipo de hardware. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de la familia Gemma 4 (nomenclatura A4B); detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | No disponible (la nomenclatura A4B sugiere ~4 B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 y Q4_0-Q8_0 (GGUF); el modelo base se distribuye como q4_0 sin cuantizar |
| Idiomas soportados | Ingles y espanol |
| Licencia | No disponible |
| Formato de pesos | GGUF (safetensors en el modelo base no cuantizado) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF de `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, construido sobre `gemma-26B-A4B-it-qat`. La nomenclatura indica una arquitectura de mezcla de expertos con alrededor de 4.000 millones de parametros activos sobre un total de 25,2 B, y un ajuste tras cuantizacion (QAT) heredado del modelo base. No se han publicado detalles sobre la longitud de contexto, la composicion del preentrenamiento ni el proceso de alineacion (RLHF/DPO) del modelo original.

El ajuste especifico de Sundance se realizo sobre tres colecciones de 4.000 muestras cada una: Timberline (libros fronterizos del siglo XIX en ingles y espanol), Penny (Irish Penny Journal del siglo XIX) y Nifty (literatura adulta en ingles y espanol). El autor indica que el modelo conserva la cadena de pensamiento (chain of thought) para planificar motivaciones de personaje, seguir detalles de escena y mantener consistencia antes de responder. La cuantizacion Q4_0-Q8_0 mantiene a mayor precision las capas responsables de narracion y dialogo.

## Capacidades

- Generacion de texto narrativo y conversacional en ingles y espanol.
- Escritura creativa orientada a ficcion historica y ambientacion fronteriza del siglo XIX (salones, pueblos de frontera, campamentos mineros, ranchos).
- Roleplay de personaje con voz de epoca, dialogo caracterizado y ritmo narrativo pausado.
- Razonamiento paso a paso (chain of thought) para planificar tramas y mantener coherencia.
- Adaptacion a otros generos narrativos: misterio, drama gotico, aventura, romance y ficcion contemporanea o especulativa.
- Tematica adulta y conflicto explicito sin rechazos rigidos (contenido para mayores de 18 anos).
- Generacion de cartas, entradas de diario y descripciones con sabor de epoca.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso fuera del ambito narrativo: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Escritura de ficcion historica: el modelo genera escenas, dialogos y descripciones con vocabulario y ritmo del siglo XIX, aprovechando el ajuste sobre Timberline y Penny para producir prosa de epoca coherente en ingles o espanol.
- Roleplay de personaje en juegos de texto: permite mantener conversaciones multi-turno con personajes caracterizados (sheriffs, colonos, periodistas) gracias a la cadena de pensamiento que conserva el modelo para recordar motivaciones y detalles de escena.
- Generacion de contenido para novelas por entregas o seriales: el ajuste sobre el Irish Penny Journal facilita producir capitulos con estructura de folletin, giros y cliffhangers.
- Localizacion creativa ingles-espanol: el modelo puede reescribir escenas entre ambos idiomas manteniendo voz de personaje y registro historico, util para editoriales que publican en las dos lenguas.
- Asistente de narrativa interactiva para videojuegos: integrado via llama.cpp o llama-server, puede generar respuestas de NPC con contexto largo; el autor recomienda `--n-cpu-moe 3` o `4` en GPUs de 16 GB para dejar margen de VRAM en conversaciones largas.
- Contenido de ficcion para adultos: el ajuste sobre literatura adulta permite generar romance y drama maduro sin rechazos excesivos, orientado a plataformas de ficcion interactiva para mayores de 18 anos.
- Talleres de escritura y generacion de borradores: util para autores que necesitan borradores rapidos de escenas o dialogos con registro de epoca antes de reescribir.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-Level Strict Accuracy | 90,00 % |
| IFEval | Prompt-Level Strict Accuracy (stderr) | 6,88 % |
| IFEval | Instruction-Level Strict Accuracy | 93,33 % |
| IFEval | Prompt-Level Loose Accuracy | 85,00 % |
| IFEval | Prompt-Level Loose Accuracy (stderr) | 8,19 % |
| IFEval | Instruction-Level Loose Accuracy | 90,00 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~14,4 GB para `Sundance-26B-A4B-it-qat-Q4_0.gguf` y ~15,4 GB para `Sundance-26B-A4B-it-qat-Q4_0-Q8_0.gguf`.
- GPUs de 16 GB: el autor indica que la variante Q4_0 cabe comodamente y recomienda anadir `--n-cpu-moe 3` (o `4`) en `llama-server` / `llama.cpp` para dejar ~1,2-1,6 GB de VRAM libre para contextos largos y conversaciones multi-turno, con perdida de velocidad casi nula.
- GPUs de 24 GB o mas (RTX 3090, RTX 4090, A10, L4): permiten cargar el modelo completo en GPU sin descargar expertos a CPU.
- GPUs de centro de datos (A100 40/80 GB, H100): sobradas para el modelo; utiles para servir en produccion con vLLM si se dispone de pesos en safetensors.
- Opciones de despliegue: llama.cpp / llama-server (formato nativo GGUF), Ollama y cualquier runtime compatible con GGUF. vLLM y TGI requeririan el modelo base no cuantizado en safetensors.
- Latencia y throughput estimados: no disponibles. El repo ocupa 89,9 GB, lo que incluye las dos variantes GGUF y artefactos adicionales.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas en la informacion proporcionada. Como referencia estructural, el modelo comparte base con `gemma-26B-A4B-it-qat` (25,2 B de parametros, MoE) y con la variante sin cuantizar `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`. La comparativa con otros modelos de escritura creativa o roleplay no esta disponible.

## Limitaciones y advertencias

- Contenido para adultos: el modelo fue ajustado en parte con literatura adulta y no censurada; la model card lo declara para mayores de 18 anos y con la etiqueta `not-for-all-audiences`.
- Licencia no declarada: no se especifica la licencia de uso, lo que impide confirmar si el uso comercial esta permitido. Conviene consultar con el autor antes de desplegarlo en produccion.
- El modelo base es un ajuste "uncensored" y "heretic" de Gemma 4, lo que puede implicar una reduccion de las salvaguardas de seguridad del modelo original; no es adecuado para aplicaciones que requieran filtros de contenido estrictos.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual fuera de IFEval; en ficcion historica puede inventar detalles de epoca plausibles pero inexactos.
- Contexto: la longitud de contexto no esta publicada, aunque el autor menciona conversaciones multi-turno y contextos largos en GPUs de 16 GB.
- Idiomas: solo ingles y espanol; no hay soporte declarado para otras lenguas.
- Benchmarks no verificados: todos los resultados de IFEval son declaraciones del autor con `verified: false`.
- El modelo esta orientado a narracion y roleplay; su rendimiento en tareas tecnicas, matematicas o de codigo no esta documentado y no deberia asumirse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-GGUF
- Modelo completo: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Modelo base no cuantizado: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Dataset de evaluacion: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-A4B-it-qat-evals
- Informe de evaluacion y muestras: `evals/eval_results.md` dentro del repositorio
