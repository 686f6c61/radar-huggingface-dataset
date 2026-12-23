# alphawolfdev/Sundance-26B-A4B-it-qat-DPO

## Resumen

Sundance-26B-A4B-it-qat-DPO es un ajuste fino de tipo DPO (Direct Preference Optimization) publicado por el usuario alphawolfdev sobre el modelo base `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, que a su vez deriva de la familia Gemma 4 en su variante "26B-A4B-it-qat" (26.000 millones de parametros totales, 4.000 millones activos, instruction-tuned y cuantizado con QAT). El modelo esta especializado en escritura creativa y roleplay, con una afinidad declarada por ambientaciones fronterizas del siglo XIX, y soporta ingles y espanol.

El ajuste se realizo mezclando tres colecciones literarias de 4.000 muestras cada una: Timberline (literatura fronteriza del siglo XIX en ingles y espanol), Penny (el Irish Penny Journal del siglo XIX) y Nifty (literatura adulta en ambos idiomas). El resultado es un modelo orientado a narrativa periodica, dialogo de personaje y ficcion para adultos, con capacidad de razonamiento paso a paso ("etiquetas think") conservada del modelo base.

Su relevancia radica en que ofrece una alternativa especializada y sin filtros para generacion narrativa bilingue sobre una arquitectura MoE eficiente (solo 4.000 millones de parametros activos), publicada tambien en versiones GGUF Q4_0 y Q4_0-Q8_0 que caben en GPUs de 16 GB. El repositorio tiene 64 descargas y 3 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Gemma 4, segun la nomenclatura del modelo base) |
| Parametros totales | 26.000 millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 4.000 millones (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT Q4_0 en el modelo base; GGUF Q4_0 (~14,4 GB) y Q4_0-Q8_0 (~15,4 GB) en la version compacta |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo principal) y GGUF (version compacta) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) heredada de Gemma 4, con 26.000 millones de parametros totales y 4.000 millones activos por token, segun la nomenclatura del propio identificador. El modelo base incorpora cuantizacion consciente del entrenamiento (QAT) en Q4_0, lo que permite desplegar pesos de baja precision con perdida de calidad reducida. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion del dataset preentrenamiento ni los detalles del proceso de instruccion del modelo Gemma 4 original.

El ajuste especifico de Sundance combina tres conjuntos de 4.000 muestras: Timberline (literatura fronteriza del siglo XIX en ingles y espanol), Penny (textos del Irish Penny Journal del siglo XIX) y Nifty (literatura adulta en ingles y espanol). Sobre esta mezcla se aplico un ajuste DPO (segun el sufijo del identificador), orientado a alinear las preferencias de estilo narrativo y reducir rechazos rigidos en temas maduros. El modelo conserva la capacidad de razonamiento paso a paso del modelo base (etiquetas think), lo que le permite planificar motivaciones de personaje y mantener consistencia de escena antes de generar la respuesta.

## Capacidades

- Generacion de texto narrativo y ficcion creativa en ingles y espanol, con voz periodica del siglo XIX.
- Roleplay orientado a personaje, con dialogo, descripciones de escena y mantenimiento de consistencia narrativa.
- Razonamiento paso a paso mediante etiquetas think conservadas del modelo base.
- Escritura de generos diversos: misterio, drama gotico, aventura, romance, ficcion contemporanea y especulativa, ademas de la ambientacion fronteriza.
- Temas maduros y conflicto explicito sin rechazos rigidos (contenido para adultos, 18+).
- Soporte bilingue natural en escenas y dialogos en ingles y espanol.
- Capacidades de seguir instrucciones evaluadas con IFEval (ver seccion de benchmarks).
- No se declara soporte de tool calling, function calling, vision, audio ni agentes multi-paso.

## Casos de uso

- Roleplay narrativo interactivo: el modelo puede sostener conversaciones multi-turno con personajes consistentes, manteniendo voz y motivaciones gracias al razonamiento paso a paso conservado y a la mezcla de datos literarios periodicos.
- Escritura de ficcion historica del siglo XIX: adecuado para relatos, cartas, diarios y dialogos ambientados en la frontera, campamentos mineros, ranchos o salones, gracias a los 4.000 ejemplos de Timberline y Penny.
- Generacion de ficcion para adultos: la mezcla Nifty (4.000 muestras de literatura adulta) permite narrativa romantica y dramatica sin filtros, orientada a publicaciones 18+.
- Creacion de contenido bilingue ingles-espanol: util para autores que necesitan versiones o dialogos en ambos idiomas con registro periodico consistente.
- Prototipado de videojuegos narrativos o novelas visuales: el modelo puede generar dialogos de personaje y descripciones de escena para juegos de rol o aventuras conversacionales.
- Asistencia a guionistas y escritores: generacion de borradores de escenas, variantes de dialogo y descripciones atmosfericas con ajuste de temperatura y penalizaciones recomendadas por el autor.
- Evaluacion de tecnicas de ajuste DPO y QAT: por su publicacion abierta y sus versiones GGUF, sirve como referencia para estudiar el efecto de DPO sobre modelos MoE cuantizados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor (model-index) | Valor (tabla de la model card) |
|---|---|---|---|
| IFEval | Prompt-Level Strict Accuracy | 90,00 % | 87,50 % |
| IFEval | prompt_level_strict_acc_stderr | 6,88 | 5,30 % |
| IFEval | Instruction-Level Strict Accuracy | 93,33 % | 92,06 % |
| IFEval | Prompt-Level Loose Accuracy | 85,00 % | 85,00 % |
| IFEval | prompt_level_loose_acc_stderr | 8,19 | 5,72 % |
| IFEval | Instruction-Level Loose Accuracy | 90,00 % | 88,89 % |

Existen discrepancias entre los valores del model-index y los de la tabla de la model card; ambos se recogen tal cual. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la version GGUF Q4_0 ocupa ~14,4 GB y la Q4_0-Q8_0 ~15,4 GB, por lo que ambas caben en GPUs de 16 GB de VRAM con margen limitado.
- El autor recomienda, para GPUs de 16 GB, anadir `--n-cpu-moe 3` o `--n-cpu-moe 4` en `llama-server` / `llama.cpp` para liberar ~1,2-1,6 GB de VRAM y permitir contextos largos y conversaciones multi-turno con perdida de velocidad minima.
- GPU recomendadas: no se especifican modelos concretos; por tamano, encajan RTX 4080/4090 (16-24 GB) y GPUs de datacenter como A100 o H100 para el modelo completo en safetensors.
- Opciones de despliegue: `llama.cpp` y `llama-server` (mencionados por el autor para las versiones GGUF); vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.
- El repo principal en safetensors ocupa 51,6 GB, por lo que requiere hardware de mayor capacidad o cuantizacion adicional.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2` y la familia Gemma 4 original comparten arquitectura y tamano (26B totales / 4B activos), pero no se han facilitado cifras comparativas de rendimiento, contexto ni licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO | 26B totales / 4B activos (segun nombre) | no disponible | no disponible | Hugging Face (safetensors + GGUF) |
| Modelo base (gemma-4-26B-A4B-it-qat-...-heretic-v2) | 26B totales / 4B activos (segun nombre) | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contenido para adultos: el modelo se entreno parcialmente con literatura adulta y esta marcado como `not-for-all-audiences`; no es adecuado para menores ni para entornos sin moderacion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar hechos historicos o detalles de epoca; no hay evaluaciones de factualidad publicadas.
- Sesgos: la mezcla de datos (literatura fronteriza del siglo XIX, Irish Penny Journal, literatura adulta) puede introducir sesgos de epoca, culturales y de genero propios de las fuentes victorianas y del genero western.
- Idiomas: solo se declara soporte de ingles y espanol; el rendimiento en otros idiomas no esta evaluado.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar conversaciones largas.
- Licencia: no disponible; antes de uso comercial es imprescindible verificar los terminos del modelo base Gemma 4 y del repositorio.
- Benchmarks no verificados: los resultados de IFEval son declarados por el autor (`verified: false`) y presentan discrepancias entre el model-index y la tabla de la model card.
- Recuento de parametros sin verificar: el tamano de 26B/4B proviene del nombre del modelo, no de un recuento verificado.
- El modelo base incluye la etiqueta "uncensored" y "heretic", lo que implica ausencia de filtros de seguridad; en produccion requerira capas de moderacion propias.
- No se declara soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Version GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF
- Dataset de evaluacion: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-evals
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
