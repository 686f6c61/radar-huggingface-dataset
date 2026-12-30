# alphawolfdev/Sundance-26B-A4B-it-qat-GGUF

## Resumen

Sundance-26B-A4B-it-qat-GGUF es un ajuste fino de la serie Gemma 4 orientado a escritura creativa, narracion y roleplay, publicado por el usuario alphawolfdev en Hugging Face. Se construye sobre `alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2`, un modelo con cuantizacion consciente del entrenamiento (QAT) derivado de la arquitectura Gemma 4 de 26B. Los metadatos de pesos del Hub reflejan 25.233.142.046 parametros totales, un tamano consistente con la familia de 26B.

El modelo combina tres corpus literarios de 4.000 muestras cada uno (frontera estadounidense del siglo XIX en ingles y castellano, el *Irish Penny Journal* y literatura adulta) para dar una voz narrativa de epoca: dialogos desgastados, paisajes vividos y ritmo pausado. Conserva el razonamiento encadenado en etiquetas think, lo que le permite planificar motivaciones de personaje y mantener consistencia de escena antes de responder. Sus puntos fuertes son el roleplay historico, la ficcion de genero y la prosa bilingue ingles-castellano.

Es relevante ahora porque demuestra como un ajuste fino ligero sobre un modelo Gemma 4 QAT de 26B y 4B activos puede especializarse en voz creativa y liberar el filtrado de contenido, manteniendo un rendimiento alto en instrucciones (IFEval con 92,79% de precision estricta a nivel de prompt) y publicando versiones GGUF listas para consumo local en GPUs de 16 GB. El repositorio acumula 3.968 descargas y 7 likes desde el 15 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4, presuntamente transformer disperso tipo Mixture-of-Experts (etiqueta "A4B" del nombre) |
| Parametros totales | 25.233.142.046 (metadatos Hub) |
| Parametros activos | ~4B (segun la etiqueta "A4B" del nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 y Q4_0-Q8_0 (GGUF); pesos base QAT Q4_0 |
| Idiomas soportados | Ingles (en), castellano (es) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo 119,6 GB); variantes Q4_0 (~14,4 GB) y Q4_0-Q8_0 (~15,4 GB) |

## Arquitectura y entrenamiento

Sundance-26B-A4B-it-qat se situa sobre `gemma-4-26B-A4B-it-qat`, un modelo de la arquitectura Gemma 4 con cuantizacion consciente del entrenamiento (QAT) en Q4_0, lo que reduce la perdida de calidad al operar en 4 bits. Los 25.233 millones de parametros indicados en el Hub encajan con la familia 26B; no se detalla en la informacion disponible si se trata exactamente de un MoE y que capas estan dispersas, solo el sufijo "A4B" sugiere ~4B de parametros activos por token. El autor no publica datos sobre numero de tokens de preentrenamiento, composicion detallada del dataset ni si existio RLHF/DPO adicional.

El ajuste fino propio se apoya en tres colecciones de 4.000 muestras: Timberline (literatura de frontera del siglo XIX en ingles y castellano: carretas, territorios fronterizos, ranchos y campamentos mineros), Penny (Irish Penny Journal del XIX, con prosa de epoca, folclore y narracion victoriana) y Nifty (literatura adulta en ingles y castellano). La model card indica que conserva el razonamiento encadenado en etiquetas think y recomienda temperaturas altas (temp 1,0; top-p 0,95; min-p 0,05), penalizacion de repeticion suave (1,05 con ventana de 64) y DRY a 0 para no penalizar frases repetidas dentro del razonamiento. Para GPU de 16 GB propone `--n-cpu-moe 3` o `4` en `llama-server`/`llama.cpp` para liberar 1,2-1,6 GB de VRAM con perdida de velocidad minima. No hay datos sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto narrativo y prosa creativa en ingles y castellano, con voz periodica del siglo XIX.
- Roleplay basado en personajes, gestion de escenas multi-turno y coherencia de motivaciones.
- Razonamiento encadenado en etiquetas think antes de redactar la respuesta (el autor lo denomina CoT retenido).
- Ficcion de genero: misterio, gotico, aventura, romance, ficcion contemporanea o especulativa.
- Temas maduros y conflicto explicito (NSFW) sin rechazos por defecto.
- Fidelidad a instrucciones de formato (evaluado en IFEval con 95,20% de precision estricta a nivel de instruccion).
- Dialogo y narracion bilingues ingles-castellano a nivel de escena.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning fuera del propio CoT: no disponible.
- Capacidades de vision, audio u otras modalidades: no disponible.

## Casos de uso

- Roleplay de frontera y periodo historico: el modelo puede mantener conversaciones largas en un saloon, campamento minero o rancho, ajustando el vocabulario al contexto de epoca y gestionando la motivacion del personaje mediante razonamiento encadenado antes de responder.
- Escritura de ficcion de genero en produccion editorial: util para generar borradores de novelas, relatos de misterio o drama gotico con voz literaria consistente; admite escenas en ingles y castellano dentro del mismo manuscrito.
- Creacion de personajes con memoria narrativa: al conservar CoT, puede registrar detalles previos de la trama y evitar contradicciones al continuar una historia larga, lo que ayuda a mantener la continuidad en sagas o guiones por episodios.
- Simuladores conversacionales y juegos de rol de mesa: adecuado para motores narrativos locales que requieren contenido maduro sin filtros y se ejecutan en una GPU de consumo de 16 GB con la variante Q4_0 (~14,4 GB).
- Generacion de material periodico: cartas, diarios de viaje, articulos de prensa del siglo XIX y descripciones paisajisticas, aprovechando el corpus de *Irish Penny Journal* y la literatura de frontera en los datos de ajuste.
- Prototipado bilingue de ficcion interactiva: permite desarrollar demos en ingles y castellano con la misma pila, reduciendo coste de mantenimiento si el producto final va a operar en ambos idiomas.
- Escritura asistida en local con privacidad: pensado para autores o estudios que no puedan enviar manuscritos a API externas, con despliegue mediante `llama.cpp` o `llama-server` y cuantizacion Q4_0-Q8_0 (~15,4 GB) para mayor fidelidad en dialogos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-Level Strict Accuracy | 92,79% |
| IFEval | Prompt-Level Strict Accuracy (stderr) | 1,11% |
| IFEval | Instruction-Level Strict Accuracy | 95,20% |
| IFEval | Prompt-Level Loose Accuracy | 94,82% |
| IFEval | Prompt-Level Loose Accuracy (stderr) | 0,95% |
| IFEval | Instruction-Level Loose Accuracy | 96,64% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante `Q4_0.gguf` (~14,4 GB) cabe en GPUs de 16 GB; la variante `Q4_0-Q8_0.gguf` (~15,4 GB) tambien cabe en 16 GB pero deja menos margen.
- GPU recomendadas: RTX 4080 / RTX 4090, RTX 5080/5090, A100 y H100 pueden ejecutar el modelo con holgura; no se especifican requisitos para GPUs de 8 o 12 GB.
- Cabe en GPU de consumo: si, en RTX 4080, RTX 4090 y modelos equivalentes de 16 GB o mas; el autor sugiere `--n-cpu-moe 3` o `4` en `llama.cpp`/`llama-server` para descargar expertos a CPU y liberar 1,2-1,6 GB de VRAM.
- Opciones de despliegue: GGUF compatible con `llama.cpp`, `llama-server`, Ollama y forks como KoboldCpp o LM Studio; no se indican pesos para vLLM ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamanos del repositorio: 119,6 GB en total por alojar multiples cuantizaciones; almacenamiento local recomendado segun variante descargada (14-16 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-GGUF | 25,23B (≈4B activos, segun nombre) | no disponible | IFEval strict prompt 92,79% | no disponible | Hugging Face, GGUF |
| Gemma 4 26B A4B it-qat (base upstream) | ~26B (≈4B activos) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 (modelo base directo) | ~25,2B | no disponible | no disponible | no disponible | Hugging Face |
| Modelos de roleplay/ficcion comparables (p. ej., variantes uncensored de Llama 3.x 8B-70B) | 8B-70B | no disponible | no disponible | segun variante | Hugging Face |

Los datos de comparacion con ajustes alternativos de la misma categoria no se han publicado en la informacion disponible; las cifras de los modelos comparables solo reflejan lo que aparece en este conjunto de datos.

## Limitaciones y advertencias

- Sesgos derivados del corpus periodico (siglo XIX) y de literatura adulta: la voz y los roles pueden reproducir estereotipos historicos, coloniales o de genero si no se controlan con prompts.
- Riesgo de alucinacion en datos historicos, fechas, personajes reales o citas periodicas, agravado por el enfasis en ambientacion literaria.
- Idiomas limitados a ingles y castellano; no hay garantias de calidad en otras lenguas.
- Contenido NSFW y temas maduros: no apto para audiencias menores de 18 anos ni para despliegues publicos sin filtrado previo y politica de contenido.
- Licencia no especificada en el Hub: hay que revisar la licencia heredada de la familia Gemma 4 antes de cualquier uso comercial, porque el autor no la declara en esta ficha.
- Cuantizacion Q4_0 reduce precision respecto al modelo en punto flotante; para usos donde prima la fidelidad textual se recomienda la variante `Q4_0-Q8_0`.
- Benchmark unico (IFEval) y declarado por el autor, no verificado: no hay evaluaciones independientes de calidad narrativa ni de otros benchmarks generales.
- El CoT en etiquetas think puede aumentar la longitud de salida y el coste de tokens; hay que desactivar DRY para no penalizar repetidas dentro del razonamiento.
- El repo pesa 119,6 GB por los multiples ficheros GGUF; conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-GGUF
- Modelo completo: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Dataset de evaluacion: https://huggingface.co/datasets/alphawolfdev/Sundance-26B-A4B-it-qat-evals
- Informe de evaluacion completo: `evals/eval_results.md` (incluido en el repositorio)
