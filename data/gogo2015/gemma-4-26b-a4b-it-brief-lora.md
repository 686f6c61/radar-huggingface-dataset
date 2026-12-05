# Gogo2015/gemma-4-26B-A4B-it-brief-lora

## Resumen

`Gogo2015/gemma-4-26B-A4B-it-brief-lora` es un adaptador LoRA de tipo SFT sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26 mil millones de parametros totales y 4 mil millones activos por token. Lo desarrolla el usuario Gogo2015 como participacion en la competicion White Circle Halo, en la pista `ft-gemma`, y su objetivo es concreto: reducir drasticamente el numero de tokens que el modelo genera al resolver problemas de razonamiento, manteniendo una precision aceptable.

El adaptador no cambia la arquitectura ni anade capacidades nuevas; modifica el estilo de respuesta para que el modelo llegue a la solucion con aproximadamente un tercio de los tokens que emplea el modelo base sin instrucciones de sistema. Segun la model card, en 480 problemas retenidos de seis familias no vistas durante el entrenamiento, el adaptador obtiene un `budget_avg_acc` de 0,726 frente a 0,434 del modelo base sin prompt de sistema, con una media de 175 tokens frente a 524.

Es relevante para quienes despliegan modelos de razonamiento en produccion y necesitan controlar el coste por token: el adaptador ofrece un comportamiento "terse" aprendido, sin depender de un system prompt, y con una penalizacion de precision declarada de 2,4 puntos porcentuales. La licencia del adaptador es Apache 2.0, aunque el modelo base conserva su propia licencia de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) sobre `google/gemma-4-26B-A4B-it` + adaptador LoRA |
| Parametros totales | 26 mil millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | 4 mil millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (adaptador); el modelo base conserva su licencia propia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el repositorio no incluye tokenizer |
| Libreria | peft |
| Tamano del repositorio | 0.0 GB (adaptador de pesos ligeros) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer MoE con 26B de parametros totales y 4B activos. El ajuste es un LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion `q_proj`, `k_proj`, `v_proj` y `o_proj`. No se modifica ningun otro componente del modelo base ni se anaden modulos nuevos.

El entrenamiento uso SFT con la herramienta Halo 1.3.0 sobre 979 filas, cada una compuesta por un problema y una respuesta corta y correcta muestreada del propio modelo base, sin system prompt en ninguna fila. Se realizaron tres epocas, 177 pasos, learning rate 1e-4 con schedule coseno, semilla 0, en una sola GPU H100 durante 187 segundos. El dataset y las respuestas muestreadas estan publicados en `Gogo2015/brief-shortest-correct`. La configuracion exacta esta en `brief/configs/v2-gemma4-26b-a4b-lora.yaml`. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso en modo "thinking off", que es el regimen para el que fue entrenado y evaluado.
- Resolucion de problemas matematicos y de logica con respuestas notablemente mas cortas que el modelo base.
- Respuesta concisa sin necesidad de system prompt: el comportamiento terse esta incorporado en los pesos del adaptador.
- Funciona con el tokenizer y la plantilla de chat del modelo base; el repositorio del adaptador no incluye tokenizer a proposito.
- Capacidades heredadas del modelo base (codigo, tool calling, multilingue) no estan evaluadas ni documentadas para este adaptador.
- No esta entrenado para modo thinking; con thinking activo sigue razonando, aproximadamente la mitad de tiempo que el base, pero sin garantias.

## Casos de uso

- Atencion al cliente automatizada con coste controlado: el adaptador genera respuestas cortas de forma nativa, lo que reduce el gasto en tokens por conversacion en despliegues de alto volumen donde la concision importa mas que el razonamiento extendido.
- Clasificacion y extraccion de respuestas en pipelines batch: para tareas donde la salida esperada es breve (etiquetas, importes, fechas), el adaptador evita la verbosidad del base y acelera el procesamiento.
- Razonamiento matematico en produccion con presupuesto de tokens: en problemas tipo GSM8K, la model card reporta precision dentro del ruido del base con un tercio menos de tokens, adecuado para calculadoras o asistentes financieros.
- Evaluacion comparativa de estrategias de concision: util como referencia para medir el efecto de un system prompt terse frente a un ajuste fino real sobre el mismo modelo base.
- Despliegue en entornos con latencia estricta: al reducir la longitud media de salida de 524 a 175 tokens en la evaluacion, disminuye el tiempo de generacion en tareas de razonamiento.
- Investigacion sobre alineacion de estilo: sirve para estudiar como un SFT pequeno (979 filas) modifica el comportamiento de un MoE grande sin degradar en exceso la precision.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 480 problemas retenidos de seis familias no vistas, thinking off, sin system prompt, temperatura 1.0, top_p 0.95, top_k 64, tres semillas. `budget_avg_acc` promedia la precision dentro de B tokens generados para B = 64, 128, 256, 512, 1.024 y 2.048.

| Modelo | System prompt | budget_avg_acc | Correctos en 2.048 | Tokens medios |
|---|---|---|---|---|
| base | ninguno | 0,434 | 0,992 | 524 |
| base | "Be brief. ..." | 0,615 | 0,983 | 263 |
| base | terse | 0,696 | 0,942 | 174 |
| este adaptador | ninguno | 0,726 | 0,968 | 175 |

En 500 preguntas de GSM8K y 500 de MMLU, la tasa de acierto del adaptador esta dentro del ruido de la del modelo base, con un tercio y un cuarto menos de tokens respectivamente. El adaptador es 2,4 puntos menos preciso que el base sin prompt en los problemas retenidos, diferencia que el autor declara fuera del ruido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende del modelo base de 26B en bf16, que requiere aproximadamente 52 GB solo para pesos, mas cache KV.
- GPU recomendadas: el entrenamiento se hizo en una H100. Para inferencia en bf16 se necesita una GPU de 80 GB (A100, H100) o varias GPUs con sharding.
- GPU de consumo: no cabe en bf16 en tarjetas de 24 GB; requeriria cuantizacion del modelo base (no documentada por el autor) y no hay datos publicados de calidad tras cuantizar.
- Despliegue: el ejemplo oficial usa `transformers` + `peft` con `device_map="auto"`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI con este adaptador.
- Latencia y throughput: no disponibles; el autor solo reporta la duracion del entrenamiento (187 segundos en una H100).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Presion de tokens | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este adaptador (sobre gemma-4-26B-A4B-it) | 26B totales / 4B activos + LoRA r16 | no disponible | 175 tokens medios, 0,726 budget_avg_acc | apache-2.0 (adaptador) | Hugging Face, PEFT |
| gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | 524 tokens medios, 0,434 budget_avg_acc | licencia del modelo base | Hugging Face |
| gemma-4-26B-A4B-it + system prompt terse | 26B totales / 4B activos | no disponible | 174 tokens medios, 0,696 budget_avg_acc | licencia del modelo base | Hugging Face |

La comparativa se limita al modelo base y a la variante con prompt, que son los unicos datos publicados por el autor. No hay comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Penalizacion de precision: 2,4 puntos porcentuales menos que el modelo base sin prompt en los problemas retenidos; la mitad de sus fallos se concentran en el nivel de dificultad mas alto.
- En preguntas cortas y familiares, un system prompt terse sobre el modelo base produce respuestas aun mas cortas que este adaptador.
- Entrenado y evaluado solo en ingles, solo texto y con thinking off; su comportamiento fuera de ese regimen no esta garantizado.
- Con thinking activo sigue razonando durante aproximadamente la mitad de tiempo que el base, pero no fue entrenado para ello.
- El repositorio no incluye tokenizer a proposito: debe usarse el tokenizer y la plantilla de chat del modelo base. La plantilla modificada usada en entrenamiento no debe emplearse en inferencia.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible; hereda el del modelo base.
- Sesgos: no documentados en la model card; cabe esperar los del modelo base.
- Licencia: el adaptador es Apache 2.0, pero el uso comercial esta condicionado por la licencia del modelo base `google/gemma-4-26B-A4B-it`, que debe verificarse por separado.
- Repositorio de 0.0 GB y sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Gogo2015/gemma-4-26B-A4B-it-brief-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Gogo2015/brief-shortest-correct
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Herramienta Halo: https://github.com/whitecircle/halo
