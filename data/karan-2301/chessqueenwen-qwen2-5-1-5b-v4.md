# Karan-2301/ChessQueenwen-Qwen2.5-1.5B-v4

## Resumen

ChessQueenwen-Qwen2.5-1.5B-v4 es un adaptador LoRA (PEFT) entrenado con optimizacion de preferencias (DPO) sobre Qwen2.5-1.5B-Instruct, publicado por el usuario Karan-2301 en Hugging Face. Su tarea es acotada y concreta: dada una posicion de ajedrez en notacion FEN junto con la lista completa de movimientos legales en notacion UCI, el modelo devuelve un unico movimiento en UCI (por ejemplo `e2e4` o `e7e8q`).

El adaptador no es autocontenido: v4 es un delta que se aplica sobre el modelo v3 fusionado en el base. El flujo de carga correcto es base Qwen2.5-1.5B-Instruct, fusionar el adaptador v3-mixed, fusionar despues el adaptador v4. Aplicar v4 directamente sobre el modelo base produce jugadas pobres, segun advierte el autor.

La relevancia de esta pieza es de nicho: muestra un caso extremo de especializacion con LoRA de rango 16 (18,46 M parametros entrenables, el 1,18 % del modelo base) y DPO sobre un modelo de 1,56 B de parametros, con un adaptador de apenas ~74 MB. Es interesante como ejemplo reproducible de fine-tuning estrecho con TRL y Unsloth, mas que como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-1.5B-Instruct) con adaptador LoRA PEFT (rango 16, alpha 32, dropout 0,0) sobre q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj |
| Parametros totales | 1,56 B (modelo base Qwen2.5-1.5B-Instruct); 18.464.768 parametros entrenables en el adaptador (1,18 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5 (4-bit y 8-bit via bitsandbytes, GGUF via llama.cpp). El autor indica que v2 y v3 se entrenaron partiendo del base en 4-bit |
| Idiomas soportados | No disponibles (el entrenamiento es especifico de la tarea de ajedrez) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador LoRA en safetensors (`adapter_model.safetensors`, ~74 MB) con `chat_template.jinja` y tokenizer de Qwen2.5 incluidos; guardado con PEFT 0.22.0 |

## Arquitectura y entrenamiento

v4 es un adaptador LoRA guardado con PEFT 0.22.0 sobre el checkpoint fusionado de la familia v3. El entrenamiento usa DPO (Direct Preference Optimization) con `DPOTrainer` de TRL y Unsloth, partiendo de `v3_merged_fp16` (Qwen2.5-1.5B-Instruct con el adaptador v3-mixed ya fusionado). La configuracion LoRA es rango 16, alpha 32 y dropout 0,0 sobre los siete modulos de proyeccion de Qwen2 (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), lo que da 18.464.768 parametros entrenables.

A diferencia de v3, que se entrenó con SFT sobre un dataset mixto de ajedrez, v4 aplica optimizacion de preferencias por pares para reajustar la seleccion de jugadas sin cambiar la forma del adaptador. El formato de prompt es el de la tarea `CHESS_POSITION_TO_BEST_MOVE`, renderizado con la plantilla ChatML de Qwen2.5, que incluye una linea `FEN:` y otra con la lista de movimientos UCI legales separados por comas; la salida esperada es una unica cadena UCI. El tokenizer es el mismo que el de v3 y se incluye en el repositorio. El numero de tokens de entrenamiento, la composicion exacta del dataset y los hiperparametros de DPO (beta, epocas, tasa de aprendizaje) no estan documentados en la model card.

## Capacidades

- Sustitucion de movimiento en ajedrez: recibe FEN y lista de movimientos legales en UCI, y devuelve un movimiento UCI. Incluye jugadas de promocion de cinco caracteres (por ejemplo `e7e8q`).
- Salida restringida a formato de un solo token-ish: el ejemplo del autor usa `max_new_tokens=8` y decodificacion greedy, lo que demuestra que la intencion es una respuesta corta y verificable.
- Uso con `python-chess`: la integracion natural consiste en generar los movimientos legales desde un tablero y validar que la respuesta del modelo pertenezca a esa lista.
- Capacidad conversacional generica: heredada del base Qwen2.5-1.5B-Instruct, aunque el ajuste con DPO esta orientado exclusivamente a la tarea de ajedrez.
- Multilingue: no documentada de forma especifica para el adaptador.
- Tool calling, vision, audio, modo thinking o razonamiento multi-paso: no disponibles en la documentacion del adaptador.

## Casos de uso

- Motor de sugerencia de jugadas para partidas casuales: se construye el tablero con `python-chess`, se extraen los movimientos legales y se envian junto al FEN al modelo; la respuesta se filtra contra la lista legal, lo que convierte una clasificacion abierta en una seleccion cerrada y verificable.
- Analisis de posiciones en herramientas educativas de ajedrez: el modelo puede proponer una jugada para posiciones de ejercicios o puzzles, integrado en un backend de bajo coste dado el tamano de 1,5 B parametros.
- Filtrado previo en un pipeline de generacion de datos: usar v4 como anotador barato de candidatos de jugadas para descartar opciones claramente malas antes de pasar por un motor de ajedrez como Stockfish.
- Prototipado de agentes de ajedrez en entornos de investigacion: como politica de seleccion de movimiento en experimentos de RL o de evaluacion de modelos de lenguaje aplicados a juegos de mesa, con la ventaja de que la accion siempre se valida contra las jugadas legales.
- Clasificacion de calidad de jugadas en tutorias: tras comprobar la jugada sugerida frente a un motor, se puede usar la coincidencia como senal de que el modelo reconoce patrones tacticos en la posicion.
- Experimentos de investigacion sobre DPO en dominios estrechos: la comparativa v2 (SFT con puzzles) frente a v3 (SFT mixto) y v4 (DPO sobre v3) ofrece un punto de partida para estudiar como cambia el comportamiento de un 1,5 B con un adaptador de rango 16 y 74 MB.
- Despliegue en entornos con VRAM muy limitada: el modelo base cuantizado en 4-bit cabe en GPU consumer y el adaptador se fusiona en tiempo de carga, lo que permite servir la tarea de ajedrez en una sola tarjeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas (por ejemplo, porcentaje de coincidencia con Stockfish, tasa de jugadas legales en benchmarks propios ni comparativas cuantitativas con v3 o con el modelo base).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1,56 B parametros. En bf16/fp16 ocupa alrededor de 3,1 GB de pesos; en 4-bit, aproximadamente 1 GB. El adaptador v4 anade ~74 MB en disco y se fusiona en memoria al cargar, por lo que no incrementa de forma apreciable la huella final.
- GPU recomendadas: cabe con holgura en cualquier GPU consumer actual (RTX 3060 12 GB, RTX 4070, RTX 4090) incluso en bf16 con espacio para cache KV; en GPUs profesionales (A100, H100) es subutilizado, pero adecuado para servir en batch.
- Cabe en GPU consumer: si, tanto en fp16/bf16 (necesidad de ~3-4 GB) como en 4-bit (menos de 2 GB), lo que permite ejecutar en tarjetas con 4 GB o con CPU y memoria RAM suficiente.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor, obligatorio para fusionar v3 antes que v4), vLLM y TGI tras fusionar los adaptadores y exportar el checkpoint en safetensors, llama.cpp/Ollama tras convertir el modelo fusionado a GGUF. El ejemplo del autor usa generacion greedy con `max_new_tokens=8`.
- Latencia y throughput estimados: no disponibles. Con 1,5 B parametros y una generacion de 8 tokens, la latencia esperada es de decenas de milisegundos en GPU consumer moderna, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessQueenwen v4 (este) | 1,56 B + LoRA de 18,46 M entrenables | No disponible | Prediccion de jugada (FEN + legales -> UCI) via DPO | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| ChessQueenwen v3-mixed | 1,56 B + LoRA | No disponible | SFT mixto de ajedrez; base sobre la que se aplica v4 | Apache 2.0 | Hugging Face |
| ChessQueenwen v2-puzzles | 1,56 B + LoRA | No disponible | SFT sobre puzzles de Lichess | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,56 B | Contexto nativo largo de la familia Qwen2.5 (no verificado en la informacion proporcionada) | Asistente generalista | Apache 2.0 | Hugging Face |

No hay comparaciones cuantitativas publicadas frente a motores de ajedrez clasicos (Stockfish, Leela Chess Zero) ni frente a otros modelos de lenguaje especializados en ajedrez.

## Limitaciones y advertencias

- Dependencia estricta de v3: cargar v4 directamente sobre `Qwen/Qwen2.5-1.5B-Instruct` produce jugadas pobres. Es obligatorio fusionar primero v3-mixed y despues v4.
- Validacion de salida: el autor recomienda de forma explicita validar o restringir la respuesta a un movimiento legal, lo que implica que el modelo puede emitir cadenas UCI no validas o mal formadas.
- Especificidad de la tarea: el adaptador esta entrenado para un unico formato de prompt (`CHESS_POSITION_TO_BEST_MOVE` con FEN y lista de legales). Su comportamiento fuera de ese formato no esta documentado.
- Ambiguedad sobre la lista de movimientos legales: la prompt pide la lista completa de jugadas legales; omitirla o truncarla probablemente degrada la calidad, aunque no hay datos publicados al respecto.
- Riesgo de alucinacion en jugadas: al ser un modelo de lenguaje de 1,5 B sin motor de busqueda, no hay garantia de fuerza de juego comparable a un motor de ajedrez; debe tratarse como una politica heuristica, no como sustituto de Stockfish.
- Idiomas y sesgos: no hay informacion sobre sesgos ni sobre capacidades multilingues del adaptador; el entrenamiento se ha hecho con material de ajedrez, probablemente en su mayoria en notacion estandar y prompts en ingles.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de calidad ni mantiene el repositorio activamente (0 descargas y 0 likes en el momento de la ficha).
- Reproducibilidad: no se documentan el dataset, los hiperparametros de DPO ni semillas, por lo que la reproduccion exacta del entrenamiento no es posible con la informacion publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Karan-2301/ChessQueenwen-Qwen2.5-1.5B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Adaptador v3 requerido: https://huggingface.co/Karan-2301/ChessQueenwen-Qwen2.5-1.5B-v3-mixed
- Adaptador v2 (referencia de la familia): ChessQueenwen-Qwen2.5-1.5B-v2-puzzles (repositorio bajo la misma cuenta de Hugging Face del autor)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
