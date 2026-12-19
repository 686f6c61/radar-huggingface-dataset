# alphawolfdev/Sundance-26B-A4B-it-qat

## Resumen

Sundance-26B-A4B-it-qat es un ajuste fino de tipo instruct orientado a escritura creativa y roleplay, publicado por el usuario alphawolfdev sobre el modelo base `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`. El autor lo describe como un modelo de narracion y roleplay con afinidad por escenarios fronterizos del siglo XIX, entrenado a partir de tres colecciones literarias de 4.000 muestras cada una (Timberline, Penny y Nifty) y distribuido en ingles y espanol.

El nombre indica una arquitectura Gemma 4 de tipo MoE con 26.000 millones de parametros totales y 4.000 millones activos (A4B), cuantizado con QAT (quantization-aware training), aunque no se dispone de ficha tecnica oficial que confirme estos datos. El repositorio ocupa 206,5 GB y contiene pesos en safetensors; el autor publica ademas versiones GGUF Q4_0 de aproximadamente 14,4 GB y 15,4 GB para GPUs de 16 GB de VRAM.

Su relevancia radica en ser un ejemplo de ajuste fino especializado en prosa periodica y narrativa para adultos, con etiquetas think de razonamiento conservadas, soporte bilingue y publicacion de evaluacion IFEval junto con un dataset de evaluacion abierto. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4, presumiblemente transformer MoE (no confirmado en la informacion disponible) |
| Parametros totales | 26B segun el nombre del modelo; recuento no verificado |
| Parametros activos | 4B segun el nombre del modelo (A4B); no verificado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT en el modelo base; GGUF Q4_0 y Q4_0-Q8_0 publicados por el autor |
| Idiomas soportados | Ingles y espanol (en, es) |
| Licencia | no disponible |
| Formato de pesos | safetensors; GGUF en el repositorio derivado |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la referencia a la familia Gemma 4 y a la nomenclatura MoE del nombre. El modelo base es una variante QAT de `gemma-4-26B-A4B-it-qat` con ajuste "uncensored heretic", sobre la que se aplica un ajuste fino adicional.

El ajuste de Sundance combina tres conjuntos de 4.000 muestras: Timberline (literatura fronteriza del siglo XIX en ingles y espanol), Penny (prosa y folklore del Irish Penny Journal del siglo XIX) y Nifty (literatura para adultos en ingles y espanol). No se especifican el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que el modelo conserva la capacidad de razonamiento paso a paso mediante etiquetas think, util para planificar motivaciones de personajes y mantener consistencia narrativa.

## Capacidades

- Generacion de texto narrativo y prosa creativa, con especial afinidad por ambientaciones fronterizas e historicas del siglo XIX.
- Roleplay orientado a personajes, con mantenimiento de voz y consistencia de escena.
- Razonamiento paso a paso mediante etiquetas think antes de responder.
- Narracion bilingue en ingles y espanol, con dialogo y descripcion natural en ambos idiomas.
- Escritura de formatos periodicos: cartas, entradas de diario, descripciones y dialogos de epoca.
- Tematicas adultas y conflicto sin filtros rigidos, segun el autor.
- Adaptacion a otros generos narrativos: misterio, drama gotico, aventura, romance, ficcion contemporanea o especulativa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Capacidades de agentes multi-paso: no documentadas; el razonamiento interno con etiquetas think es la unica funcion relacionada descrita.

## Casos de uso

- Escritura asistida de ficcion historica: el modelo puede generar escenas, dialogos y descripciones ambientadas en el siglo XIX en ingles o espanol, aprovechando su ajuste sobre literatura fronteriza y prosa victoriana.
- Roleplay interactivo de personajes: adecuado para juegos de rol textuales o chatbots de personaje gracias a su capacidad de mantener voz y motivaciones mediante razonamiento previo con etiquetas think.
- Generacion de material narrativo para videojuegos: dialogos de PNJ, entradas de diario y textos de ambientacion para juegos con estetica del Oeste o historica.
- Creacion de contenido editorial de epoca: cartas, articulos de periodico ficticios y relatos por entregas con registro linguistico del siglo XIX.
- Prototipado de novelas o relatos largos: el autor recomienda usar el modelo con ventanas de contexto amplias y ajustes de muestreo concretos (temp 1.0, top-k 64, top-p 0.95, min-p 0.05, repeat-penalty 1.05) para reducir repeticiones en textos largos.
- Traduccion creativa y adaptacion bilingue: generacion de versiones en ingles y espanol de una misma escena manteniendo el tono de epoca.
- Investigacion sobre ajuste fino de modelos QAT: el repositorio incluye un dataset de evaluacion abierto (`alphawolfdev/Sundance-26B-A4B-it-qat-evals`) y un informe de evaluacion, util como referencia metodologica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-Level Strict Accuracy | 90,00 % |
| IFEval | Prompt-Level Strict Accuracy stderr | 6,88 % |
| IFEval | Instruction-Level Strict Accuracy | 93,33 % |
| IFEval | Prompt-Level Loose Accuracy | 85,00 % |
| IFEval | Prompt-Level Loose Accuracy stderr | 8,19 % |
| IFEval | Instruction-Level Loose Accuracy | 90,00 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica que la version GGUF Q4_0 (~14,4 GB) cabe en GPUs de 16 GB de VRAM; la variante Q4_0-Q8_0 ocupa ~15,4 GB.
- Para GPUs de 16 GB, el autor recomienda anadir `--n-cpu-moe 3` o `--n-cpu-moe 4` en `llama-server` o `llama.cpp` para liberar entre 1,2 y 1,6 GB de VRAM y permitir contextos largos y conversaciones multi-turno con perdida minima de velocidad.
- El repositorio completo en safetensors ocupa 206,5 GB, lo que implica despliegue en multiples GPUs de datacenter (A100, H100 u equivalentes) o cuantizacion previa.
- GPU recomendadas: no disponibles de forma explicita; la referencia del autor se limita a GPUs de 16 GB para las versiones GGUF.
- Opciones de despliegue: `llama.cpp` y `llama-server` documentados por el autor; vLLM, TGI u Ollama no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat | 26B totales / 4B activos (segun nombre, no verificado) | no disponible | IFEval strict 90 % (autor) | no disponible | Hugging Face, safetensors y GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta marcado como `not-for-all-audiences` y `nsfw`; el autor lo declara destinado a publico adulto (18+) y ficcion creativa, por lo que no es adecuado para despliegues sin filtrado previo.
- Fue ajustado parcialmente con literatura para adultos y fuentes "uncensored", lo que implica menor tendencia a rechazar peticiones y mayor riesgo de generar contenido inapropiado.
- No se declara licencia, por lo que el uso comercial queda sin marco legal claro en la informacion disponible.
- Los benchmarks IFEval son declarados por el autor y figuran como no verificados; no hay evaluaciones independientes.
- No hay datos sobre sesgos, tasas de alucinacion ni comportamiento fuera de los dominios narrativos.
- El ajuste esta orientado a narracion y roleplay; su rendimiento en tareas de codigo, matematicas o razonamiento tecnico no esta documentado.
- El contexto maximo no esta publicado, lo que dificulta planificar despliegues con conversaciones largas.
- El recuento de parametros del nombre no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo base es un ajuste "uncensored heretic" de terceros, lo que anade incertidumbre sobre el comportamiento y la trazabilidad de los datos de entrenamiento originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Version GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-A4B-it-qat-evals
- Modelo base: alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Informe de evaluacion y muestras: evals/eval_results.md (referenciado en la model card)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
