# gyaniultimate1729/chess-coach-qwen35-9b-v2-gguf

## Resumen

Chess Coach Qwen3.5-9B v2 es un ajuste fino (LoRA fusionado en BF16 y posteriormente cuantizado a GGUF `Q4_K_M`) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario gyaniultimate1729. Su proposito es ofrecer entrenamiento de ajedrez con base verificable (grounded) en cinco modos de interaccion: Commentator, Coach, Teacher, Analyst y Hint, dentro de la aplicacion Chess Coach Studio. El modelo combina un enfoque neuro-simbolico: el modelo de lenguaje genera el comentario y el analisis, mientras que un verificador determinista basado en `python-chess` y Stockfish 19 comprueba la evidencia del tablero.

El ajuste se realizo sobre 1.100 ejemplos de ajedrez verificados contra tablero y disjuntos por partida (200 ejemplos tacticos en JSON y 180x5 ejemplos estrategicos balanceados entre los cinco modos). La cuantizacion `Q4_K_M` ocupa 5,29 GiB y el autor reporta una latencia mediana de 1,22 s por jugada (p95 de 1,75 s) en una GPU RTX 4070 Laptop de 8 GB, lo que lo hace desplegable en hardware de consumo mediante Ollama.

Su relevancia radica en que aborda un problema concreto de los modelos generalistas en ajedrez: la alta tasa de alucinacion sobre posiciones y jugadas legales. Segun los datos del autor, el ajuste reduce las alucinaciones criticas de 60/100 (modelo base) a 15/100, y con el verificador del Studio hasta 1/100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido (texto) derivado de `Qwen3_5ForCausalLM`; ajuste LoRA sobre 248 capas lineales de texto |
| Parametros totales | 9B (modelo base Qwen3.5-9B); parametros entrenables del LoRA: 43,3M |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_K_M` (5,29 GiB); el autor menciona fusion previa a BF16 |
| Idiomas soportados | No disponible en la model card (etiqueta de idiomas vacia en Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); compatible con Ollama |
| Modelo base | Qwen/Qwen3.5-9B (commit `c2022362`) |
| Tamano del archivo | 5,29 GiB (`Q4_K_M`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-9B (`c202236235762e1c871ad0ccb60c8ee5ba337b9a`), un transformer causal de texto de tipo `Qwen3_5ForCausalLM`. El ajuste se hizo con LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a las 248 capas lineales hibridas de texto, lo que supone 43,3 millones de parametros entrenables. Se uso una tasa de aprendizaje de 8e-5 con schedule coseno, acumulacion de gradiente de 16, semilla 42 y perdida restringida a los tokens del asistente (`logits_to_keep`).

El conjunto de entrenamiento contiene 1.100 ejemplos unicos de partidas y posiciones (SHA-256 `9dbc4f3a...`), repartidos en 200 ejemplos tacticos en JSON y 180x5 ejemplos estrategicos balanceados entre los modos Commentator, Coach, Teacher, Analyst y Hint. La seleccion de checkpoint se realizo con una validacion dual ponderada (0,7 x NLL estrategico + 0,3 x NLL tactico), que eligio la epoca 1 (strategic_dev 2,2653; tactical_dev 0,7673; combinado 1,8159). No se menciona uso de RLHF ni DPO. Tras el ajuste, el modelo se fusiono a BF16 en RAM de CPU y se convirtio a GGUF con `convert_hf_to_gguf.py`, seguido de `llama-quantize Q4_K_M`.

La innovacion tecnica destacable es el diseno neuro-simbolico: el modelo genera el texto de coaching y el sistema externo (verificador `python-chess` y Stockfish 19) valida la evidencia del tablero, lo que reduce las alucinaciones criticas en produccion.

## Capacidades

- Generacion de texto especializada en ajedrez: comentario de partidas, explicacion de ideas estrategicas, analisis de posiciones y pistas (hints).
- Cinco modos de interaccion diferenciados: Commentator, Coach, Teacher, Analyst y Hint.
- Generacion de JSON tactico verificado contra tablero (formato `board-evidence-1`).
- Razonamiento multi-paso sobre posiciones y variantes de ajedrez.
- Integracion con herramientas externas (Stockfish 19 y `python-chess`) a traves de la aplicacion Chess Coach Studio, no de forma nativa.
- Capacidad de evitar fugas de solucion en el modo Hint (0/20 fugas reportadas).
- Soporte de etiquetas think del modelo base, aunque las evaluaciones del autor se realizaron con `think=False`.
- Capacidades multilingues: no disponible.
- Tool calling / function calling nativo: no disponible.
- Vision o audio: no disponible (checkpoint de texto).

## Casos de uso

- Entrenamiento interactivo de jugadores amateur: el modelo explica en modo Teacher y Coach las ideas estrategicas y tacticas de una posicion, con validacion del tablero mediante `python-chess`, lo que evita recomendaciones de jugadas ilegales.
- Comentario automatico de partidas (PGN Cinema Replay): genera narracion en modo Commentator para cada jugada de una partida, aprovechando la latencia de 1,22 s por jugada en GPU de consumo.
- Analisis de posiciones con MultiPV: en modo Analyst, el modelo interpreta las lineas principales de Stockfish y las resume en lenguaje natural para jugadores intermedios.
- Generacion de pistas en ejercicios de tactica: el modo Hint produce pistas sin revelar la solucion (0/20 fugas en la evaluacion del autor), adecuado para plataformas de ejercicios.
- Formacion en clubes y academias: despliegue local con Ollama en portatiles con GPU de 8 GB, sin coste de API y con datos de alumnos que no salen del equipo.
- Evaluacion automatizada de posiciones en pipelines JSON: el modelo devuelve JSON tactico valido (21/21 en el conjunto `dev21`), utilizable como capa de explicacion sobre un motor de ajedrez en una aplicacion web.
- Asistente de estudio de aperturas: en modo Coach, el modelo puede comentar ideas de apertura a partir de posiciones dadas, siempre que el sistema aporte la evidencia del tablero.

## Benchmarks y rendimiento

Evaluacion del autor sobre 100 prompts estrategicos congelados y disjuntos por partida (20 por modo, 50 blancas / 50 negras, temperatura 0, semilla 29, `think=False`, una sola pasada sin asistencia):

| Metrica | Base Qwen3.5-9B | v1 | v2 | v2 + verificador del Studio |
|---|---:|---:|---:|---:|
| Aprobados / 100 | 26 | 13 | 80 | 94 (efectivo) |
| Puntuacion media de rubrica (/5) | 2,72 | 2,03 | 4,56 | No disponible |
| Alucinaciones criticas | 60/100 | 72/100 | 15/100 | 1/100 (14/15 detectadas) |
| Fugas de solucion en Hint | 0/20 | 1/20 | 0/20 | 0/20 |
| Aprobados por modo (Analyst/Hint/Teacher/Coach/Commentator) | 1/12/5/1/7 | 2/3/1/4/3 | 17/15/17/15/16 | No disponible |
| Latencia mediana (RTX 4070 8 GB) | 4,12 s | 1,45 s | 1,22 s (p95 1,75 s) | ~1,22 s |

Conjunto tactico no visto `dev21` (JSON `board-evidence-1`): base 2/21 (9,5%), v1 15/21 (71,4%), v2 11/21 (52,4%, con 21/21 JSON valido).

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,3 GiB para los pesos `Q4_K_M`, mas la memoria de contexto y el runtime de llama.cpp/Ollama; en la practica cabe en GPUs de 8 GB.
- GPU recomendadas: el autor reporta funcionamiento en una RTX 4070 Laptop de 8 GB con latencia mediana de 1,22 s por jugada. No se han publicado datos para A100, H100 u otras GPUs.
- GPU de consumo: si, cabe en GPUs de 8 GB o superiores con la cuantizacion `Q4_K_M`.
- Opciones de despliegue: Ollama (via `ollama pull hf.co/gyaniultimate1729/chess-coach-qwen35-9b-v2-gguf:Q4_K_M` o `ollama create` con `Modelfile.v2.ollama`), llama.cpp y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: latencia mediana de 1,22 s por jugada y p95 de 1,75 s en RTX 4070 Laptop de 8 GB; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chess Coach Qwen3.5-9B v2 | 9B | No disponible | 80/100 (94/100 con verificador); 15/100 alucinaciones criticas | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen3.5-9B (base) | 9B | No disponible | 26/100; 60/100 alucinaciones criticas | Apache 2.0 (segun el modelo base) | Hugging Face |
| Chess Coach Qwen3.5-9B v1 | 9B | No disponible | 13/100; 72/100 alucinaciones criticas | Apache 2.0 | No disponible en la informacion |
| Modelos generalistas de 7B-9B | 7B-9B | Variable | No disponible para la tarea de coaching de ajedrez | Variable | Variable |

La comparativa con modelos generalistas de la misma categoria no esta disponible en la informacion proporcionada; la unica comparacion publicada por el autor es frente al modelo base y a la version v1 del propio ajuste.

## Limitaciones y advertencias

- El conjunto de entrenamiento es pequeno (1.100 ejemplos) y muy especifico del dominio de ajedrez; el modelo no esta pensado para tareas generales.
- Aunque las alucinaciones criticas bajan a 15/100 en modo raw, siguen existiendo; en produccion es recomendable usar el verificador `python-chess`/Stockfish del Studio para alcanzar el 1/100 reportado.
- En el conjunto tactico `dev21`, el rendimiento de v2 (52,4%) es inferior al de v1 (71,4%), lo que sugiere una regresion en tareas tacticas concretas.
- La evaluacion se realizo con `think=False`; no hay datos publicados del comportamiento con las etiquetas think activadas.
- No se especifican los idiomas soportados; la model card esta en ingles y no hay evidencia de calidad en castellano.
- La longitud de contexto no esta documentada, lo que limita el diseno de aplicaciones con partidas largas o historiales extensos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y los componentes externos (Stockfish, con licencia GPL) deben revisarse por separado si se redistribuyen.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay validacion independiente de los resultados del autor.
- Riesgo de sesgo hacia el estilo de juego y las posiciones presentes en los 1.100 ejemplos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyaniultimate1729/chess-coach-qwen35-9b-v2-gguf
- Repositorio Chess Coach Studio: https://github.com/Gyaniultimate/chess-coach-studio
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Descarga directa con Ollama: `ollama pull hf.co/gyaniultimate1729/chess-coach-qwen35-9b-v2-gguf:Q4_K_M`
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo (los resultados devueltos corresponden a paginas de estado de Chess.com y no guardan relacion con el modelo).
