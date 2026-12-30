# lzc0525/K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223

## Resumen

K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223 es un punto de control derivado de Qwen/Qwen3-1.7B publicado por el usuario lzc0525 el 23 de diciembre de 2026. Forma parte de una familia de siete variantes (Base, LoRA, LA, SFT, SFT+LA, LWM y SFT+LWM) con las que el autor compara el efecto de distintos esquemas de ajuste —supervisado (SFT), LoRA, atención lineal (LA) y un mecanismo propio denominado LWM— sobre tareas de respuesta a preguntas en inglés.

El modelo de esta ficha corresponde a la variante SFT+LWM según la nomenclatura del identificador: un checkpoint completo tras una época de SFT sobre ejemplos de cadena de pensamiento de HotpotQA a una tasa de aprendizaje de 3e-6, con el módulo LWM añadido usando tasas de aprendizaje de 1e-4 para todos los módulos. Está etiquetado con el pipeline question-answering y soporta dos modos de evaluación: con párrafos (HotpotQA, MuSiQue, 2WikiMultiHopQA) y sin contexto (NQ, TriviaQA, PopQA, SimpleQA).

Es relevante como experimento reproducible de ingeniería comparativa: ofrece tablas de exact match y F1 de tokens frente a los otros seis modelos de la familia, lo que permite aislar la contribución de cada componente sobre el mismo backbone. Es un modelo de 1.700 millones de parámetros con licencia no declarada y cero descargas en el momento de la consulta, por lo que debe tratarse como material de investigación más que como artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B con módulo LWM (linear attention) añadido; denominada «lwm» y «linear-attention» en las etiquetas |
| Parametros totales | no disponible (el modelo base Qwen3-1.7B tiene 1.700 millones; no se declara el incremento por el módulo LWM) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el identificador menciona S2048, que sugiere ventana de 2.048 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta «language: en») |
| Licencia | no disponible |
| Formato de pesos | safetensors (etiqueta del repositorio); el checkpoint de esta variante se carga con `final.pt` y `config.json` |
| Tamaño del repositorio | 160,5 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Etiquetas | question-answering, lwm, linear-attention, sft, lora, region:us |

## Arquitectura y entrenamiento

Sobre el backbone Qwen3-1.7B se aplica primero un ajuste supervisado (SFT) durante una época con ejemplos de cadena de pensamiento de HotpotQA a una tasa de aprendizaje de 3e-6, y después se incorpora el componente LWM con tasas de aprendizaje de 1e-4 para todos los módulos. Las instrucciones de carga indican que se debe cargar `final.pt` junto a `config.json` con la variante SFT congelada; la variante LWM pura emplea el mismo procedimiento con el modelo Base congelado y una tasa de lectura de 3e-4. La familia incluye además una variante LA que aplica atención lineal sobre el modelo Base congelado en las capas 4, 8, 12, 16, 20 y 24, y una variante LoRA fusionada cuyo adaptador se guardó en el paso 1.412.

El entrenamiento y la evaluación se concentran en respuesta a preguntas. Las seis variantes adaptadas se entrenaron con ejemplos de cadena de pensamiento de HotpotQA y la tasa de aprendizaje del SFT + LWM se seleccionó ponderando la media de F1 sobre los conjuntos de desarrollo de HotpotQA (7.405 ejemplos), MuSiQue-Ans (2.417) y 2WikiMultiHopQA (12.576). En el modo sin contexto, cada modelo recibe la pregunta más una instrucción compartida para explicar su razonamiento y dar una respuesta final corta. No se especifica el número de tokens de entrenamiento totales ni la composición completa del dataset, y no se documenta el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas extractiva y generativa: exact match y F1 de tokens como métricas principales en HotpotQA, MuSiQue-Ans y 2WikiMultiHopQA.
- Respuesta a preguntas sin contexto (closed-book) sobre NQ, TriviaQA, PopQA y SimpleQA.
- Razonamiento en varios saltos dentro de un mismo ejemplo, ya que el ajuste SFT se realizó con cadenas de pensamiento de HotpotQA.
- Producción de explicación del razonamiento más respuesta final corta bajo una instrucción compartida.
- Capacidad multilingüe: no documentada; la model card declara únicamente inglés.
- Tool calling, function calling y modo agente: no disponibles en la información proporcionada.
- Visión, audio y decodificación especulativa: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación comparativa de técnicas de ajuste: el repositorio ofrece las mismas métricas para siete configuraciones sobre el mismo backbone, lo que permite medir el impacto aislado de SFT, LoRA, atención lineal y LWM sin confundir variables. Es adecuado para experimentos de ablación reproducibles.
- Respuesta a preguntas multi-salto sobre documentos: con Musa-Ans, HotpotQA y 2WikiMultiHopQA alcanza F1 de 49,22, 76,29 y 66,31 respectivamente, suficiente para prototipos de búsqueda aumentada con párrafos previos al modelo.
- Estudio de cadenas de pensamiento en modelos pequeños: al entrenarse con ejemplos de razonamiento de HotpotQA, sirve para analizar cuánto puede ganar un modelo de 1.700 millones con datos de razonamiento explícito frente a LoRA directo.
- Investigación sobre atención lineal en ventanas cortas: la variante LA atiende las capas 4, 8, 12, 16, 20 y 24 del backbone congelado, de modo que el reprodutor puede estudiar el compromiso entre coste de atención y exactitud en tareas de QA.
- Punto de partida para fine-tuning adicional: al ser un checkpoint completo con safetensors y licencia no declarada, puede usarse como base experimental, siempre que se aclare el régimen legal antes de cualquier uso comercial.
- Validación de metodologías de evaluación: las tablas incluyen casos seleccionados de los 5.000 ejemplos y advierten de sesgos de selección, por lo que resultan útiles para estudiar cómo el muestreo de casos altera la conclusión entre modelos.

## Benchmarks y rendimiento

Resultados del modelo SFT + LWM (exact match / F1 de tokens, en porcentaje) comparados con las otras variantes de la misma familia. La negrita indica el mejor resultado y el subrayado el segundo mejor, según la model card.

Respuesta a preguntas con párrafos:

| Modelo | HotpotQA | MuSiQue | 2WikiMultiHopQA |
|---|---:|---:|---:|
| Base | 15,41 / 36,18 | 6,62 / 18,89 | 14,92 / 35,73 |
| LoRA | 61,04 / 74,94 | 37,53 / 46,96 | 51,26 / 60,58 |
| LA | 57,04 / 70,92 | 29,87 / 39,79 | 51,99 / 60,71 |
| SFT | 62,08 / 75,86 | 38,64 / 48,76 | 55,03 / 64,50 |
| SFT + LA | 61,92 / 75,79 | 38,27 / 48,72 | 55,61 / 65,00 |
| LWM | 62,00 / 75,89 | 36,41 / 46,48 | 57,17 / 66,40 |
| SFT + LWM | 62,50 / 76,29 | 39,18 / 49,22 | 56,89 / 66,31 |

Respuesta a preguntas sin contexto (closed-book):

| Modelo | NQ | TriviaQA | PopQA | SimpleQA |
|---|---:|---:|---:|---:|
| Base | 1,52 / 8,91 | 12,87 / 24,00 | 1,48 / 8,76 | 0,99 / 5,88 |
| LoRA | 10,64 / 17,38 | 24,26 / 31,50 | 11,77 / 15,51 | 1,53 / 6,57 |
| LA | 4,52 / 8,52 | 13,46 / 20,51 | 7,35 / 10,47 | 0,90 / 4,97 |
| SFT | 10,61 / 17,46 | 25,24 / 32,17 | 12,34 / 16,14 | 1,48 / 6,55 |
| SFT + LA | 9,92 / 16,40 | 24,26 / 31,28 | 11,68 / 15,51 | 1,50 / 6,49 |
| LWM | 7,98 / 13,45 | 20,83 / 27,71 | 9,93 / 13,82 | 1,36 / 6,34 |
| SFT + LWM | 10,36 / 16,96 | 25,13 / 31,70 | 11,62 / 15,33 | 1,57 / 6,62 |

La model card advierte de dos salvedades metodológicas: los resultados de 2WikiMultiHopQA usan las cadenas de referencia disponibles porque el fichero de alias no estaba accesible, y SimpleQA emplea las mismas métricas de cadena que el resto de benchmarks, por lo que no es directamente comparable con la precisión oficial basada en juez.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3,4 GB de pesos para un modelo de 1.700 millones de parámetros, más memoria para el contexto y la caché KV; el autor no publica mediciones.
- Cuantización: no se documentan formatos GGUF, AWQ ni GPTQ en el repositorio, de modo que no es posible confirmar una ruta de cuantización oficial.
- GPU recomendadas: no indicadas. Por tamaño, el modelo cabe en tarjetas de consumo con 8-16 GB (por ejemplo RTX 4070 o RTX 4090) en fp16, aunque no se ofrece validación empírica.
- Opciones de despliegue: la card solo documenta la carga manual de `final.pt` con `config.json` y el módulo correspondiente congelado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos convertidos a GGUF limita el uso directo de llama.cpp y Ollama.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 160,5 GB, lo que exige espacio en disco considerable aunque el modelo sea de 1.700 millones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mejor F1 en HotpotQA | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SFT + LWM (este) | 1.700 M aproximados | no disponible | 76,29 | no disponible | 0 descargas, 1 like |
| LWM | 1.700 M aproximados | no disponible | 75,89 | no disponible | mismo repositorio familiar |
| SFT | 1.700 M aproximados | no disponible | 75,86 | no disponible | mismo repositorio familiar |
| LoRA | 1.700 M aproximados | no disponible | 74,94 | no disponible | mismo repositorio familiar |
| Base (Qwen3-1.7B) | 1.700 M | no disponible | 36,18 | no disponible en esta card | modelo base público |

La model card únicamente compara las siete variantes entre sí; no se han publicado comparaciones frente a otros modelos de 1.700 millones ajenos a esta familia, por lo que no hay datos de referencia externos.

## Limitaciones y advertencias

- Licencia no declarada: sin una licencia explícita, el uso comercial, redistribución y modificación del checkpoint queda en un vacío legal que debe aclararse antes de cualquier despliegue.
- Los datos de evaluación son exclusivamente en inglés y la card no documenta capacidades multilingües.
- Riesgo de alucinación: en modo sin contexto, los resultados de NQ (10,36 EM), PopQA (11,62 EM) y SimpleQA (1,57 EM) son muy bajos, de modo que el modelo responde con confianza a preguntas de conocimiento cerrado que no puede sostener.
- Sesgo de selección en los casos de estudio de 5.000 ejemplos: los casos de TriviaQA y PopQA incluyen todos los IDs donde SFT + LWM acertó y SFT falló, y el resto son muestras aleatorias, por lo que favorecen a SFT + LWM; en los conjuntos completos SFT obtiene puntuaciones superiores en ambas métricas y ambos conjuntos.
- El fichero de alias de 2WikiMultiHopQA no estaba disponible, por lo que las puntuaciones en ese benchmark se calcularon contra las cadenas de referencia disponibles y no son directamente comparables con la práctica habitual.
- Los resultados de SimpleQA no son comparables con la precisión oficial basada en juez, al usar las mismas métricas de cadena que el resto de benchmarks.
- El número de parámetros totales del checkpoint con el módulo LWM añadido no está declarado, y tampoco se declara la longitud de contexto efectiva; el sufijo «S2048» del identificador es indicativo pero no está confirmado.
- El repositorio ocupa 160,5 GB para un modelo de 1.700 millones, un tamaño anómalo que sugiere la inclusión de múltiples checkpoints y evaluaciones auxiliares; conviene revisar los ficheros antes de descargar.
- No se documenta ningún procedimiento de alineación (RLHF, DPO) ni evaluación de seguridad, por lo que no hay garantías sobre el comportamiento en dominios sensibles.
- Cero descargas y un único like en el momento de la consulta: es un artefacto de investigación sin validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lzc0525/K13-QA-ValueNorm-S2048-E3-SFT-LR3e-6-E1-Wright-20261223
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de baselines: https://huggingface.co/lzc0525/LWM-QA-Baselines
- Casos de estudio (5.000 ejemplos): https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/cases_5k/README.md
- Puntuaciones completas en CSV: https://huggingface.co/lzc0525/LWM-QA-Baselines/resolve/main/evaluation/scores.csv
- Respuestas alineadas: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/README.md
- Manifiesto: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/manifest.json
- Resultados de HotpotQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/hotpotqa/README.md
- Resultados de MuSiQue: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/musique/README.md
- Resultados de 2WikiMultiHopQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/2wikimultihopqa/README.md
- Resultados de NQ: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/nq/README.md
- Resultados de TriviaQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/triviaqa/README.md
- Resultados de PopQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/popqa/README.md
- Resultados de SimpleQA: https://huggingface.co/lzc0525/LWM-QA-Baselines/blob/main/evaluation/simpleqa/README.md
- Pesos de la variante Base: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/baseline/base/model
- Pesos de la variante LoRA: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/baseline/lora/model
- Pesos de la variante LA: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/baseline/la/model
- Pesos de la variante SFT: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/baseline/sft/model
- Pesos de la variante SFT + LA: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/lwm_old/campaign_history/qa-s512-e3-runpod-20261225/train/sft_la
- Pesos de la variante LWM: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/lwm_delta/lwm/model
- Pesos de la variante SFT + LWM: https://huggingface.co/lzc0525/LWM-QA-Baselines/tree/main/lwm_delta/lwm_sft/model
