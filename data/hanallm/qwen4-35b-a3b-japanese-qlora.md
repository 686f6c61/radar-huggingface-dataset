# HanaLLM/Qwen4-35B-A3B-Japanese-QLoRA

## Resumen

Qwen4-35B-A3B-Japanese-QLoRA v0.2 es un adaptador LoRA (entrenado con QLoRA) desarrollado por HanaLLM que se aplica sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE). Su objetivo concreto es doble: mejorar la naturalidad del japones generado por el modelo base y reducir la mezcla de idiomas (language mixing), es decir, la aparicion de palabras en chino o ingles dentro de respuestas en japones. El adaptador no modifica el modelo base completo, sino que se carga como capa adicional sobre el, lo que reduce drasticamente los requisitos de almacenamiento y permite distribuir el ajuste en un fichero de apenas 0,2 GB.

El adaptador se ha entrenado unicamente sobre los pesos de atencion mediante QLoRA con rango 16 y alpha 32. Los datos de entrenamiento consisten en respuestas del modelo base que fueron corregidas estilisticamente por Gemma 4 31B IT, manteniendo el contenido pero puliendo la expresion en japones. Segun la model card, esto reduce la proporcion de respuestas en japones con palabras de otros idiomas del 21,4 % al 7,3 %, manteniendo e incluso mejorando ligeramente la tasa de acierto en un conjunto de 215 preguntas (del 97,2 % al 98,1 %).

Es relevante para desarrolladores que despliegan Qwen4-35B-A3B en productos orientados al mercado japones y necesitan respuestas mas naturales sin reentrenar el modelo completo. Se distribuye en dos formatos: adaptador PEFT para transformers y un fichero GGUF F16 de 40 MB para su uso con llama.cpp mediante el flag `--lora`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer MoE Qwen4-35B-A3B; solo se entrenan pesos de atencion |
| Parametros totales | 20.152.320 (parametros del adaptador, segun safetensors); el modelo base tiene 35B totales |
| Parametros activos | no disponible (el modelo base es MoE A3B, aproximadamente 3B activos por token, segun nomenclatura) |
| Longitud de contexto | no disponible para el adaptador; el ejemplo de llama.cpp usa `-c 32768` |
| Tipos de cuantizacion | Adaptador en safetensors (BF16/F16) y GGUF F16; el modelo base admite cuantizaciones tipo UD-Q4_K_M de Unsloth |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (F16, para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado exclusivamente a las matrices de atencion del modelo base Qwen4-35B-A3B, que es un transformer con arquitectura de mezcla de expertos. El entrenamiento se realizo con QLoRA, es decir, con el modelo base cuantizado en baja precision durante el ajuste para reducir el consumo de memoria. No se ajustan las capas MLP ni los expertos, lo que limita el alcance del cambio a la forma en que el modelo atiende y combina informacion, no a su conocimiento factual.

Los datos de entrenamiento no son un corpus japones independiente, sino respuestas generadas por el propio modelo base que fueron revisadas y reescritas por Gemma 4 31B IT. Segun la model card, Gemma solo corrige la formulacion, no el contenido, de modo que el adaptador aprende estilo y seleccion lexica en japones mas que nueva informacion. La evaluacion se realizo sobre un conjunto propio de 273 preguntas, con pensamiento activado (etiquetas think), cinco semillas y el GGUF fusionado en UD-Q4_K_M. La prueba de naturalidad se hizo con 30 preguntas, una semilla y un unico evaluador humano, con resultado de 26 victorias, 1 derrota y 3 empates frente al modelo base. No se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en japones con menor incidencia de palabras en chino o ingles que el modelo base.
- Razonamiento y respuesta a preguntas en japones, con modo de pensamiento (etiquetas think) heredado del modelo base.
- Conversacion multi-turno en japones e ingles.
- Generacion de codigo y matematicas heredada del modelo base Qwen4-35B-A3B (no evaluada especificamente en el adaptador).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en el adaptador).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no verificadas en el adaptador).
- Capacidades multilingues limitadas a japones e ingles segun los metadatos; el adaptador esta disenado para reforzar el japones.

## Casos de uso

- Atencion al cliente en japones: el adaptador reduce la mezcla de idiomas en respuestas conversacionales, lo que evita que un usuario japones reciba terminos en chino o ingles inesperados en un chat de soporte. Se desplegaria sobre el modelo base con llama.cpp y `--lora`.
- Generacion de contenido editorial en japones: para redaccion de articulos, descripciones de producto o correos, donde la naturalidad estilistica es prioritaria y el contenido lo aporta el modelo base.
- Asistentes virtuales para el mercado japones: integrado en un backend con transformers y PEFT, o en llama.cpp para entornos con recursos limitados, manteniendo el contexto de conversacion de hasta 32 768 tokens en el ejemplo documentado.
- Traduccion y localizacion asistida: como capa de pulido sobre el modelo base para que las salidas en japones sean mas idiomaticas antes de una revision humana.
- Sistemas de documentacion tecnica en japones: generacion de explicaciones y resumenes donde la terminologia debe mantenerse coherente y sin injertos de otros idiomas.
- Prototipado rapido en equipos con GPU de consumo: al ser un adaptador de 0,2 GB sobre un GGUF cuantizado, permite experimentar con japones de calidad sin servir el modelo completo en BF16 (que requiere mas de 100 GiB de memoria segun la model card).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre un conjunto propio de 273 preguntas (215 para tasa de acierto), pensamiento activado, cinco semillas, GGUF UD-Q4_K_M fusionado:

| Metrica | Base | v0.2 |
|---|---|---|
| Respuestas en japones con palabras de otros idiomas | 21,4 % | 7,3 % |
| Tasa de acierto (215 preguntas) | 97,2 % | 98,1 % |
| Naturalidad del japones (30 preguntas, 1 evaluador) | — | 26 victorias, 1 derrota, 3 empates |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,2 GB (safetensors) o 40 MB (GGUF F16); el coste real lo determina el modelo base.
- Carga en BF16 con transformers: la model card indica que se necesitan mas de 100 GiB de memoria, por lo que requiere multiples GPU de gran capacidad (A100 80 GB, H100 80 GB) o configuraciones con offload.
- Despliegue recomendado en llama.cpp con el GGUF del modelo base cuantizado (por ejemplo, UD-Q4_K_M de Unsloth) y `--lora`; el autor solo verifico ejecucion en CPU con llama.cpp b12973 y b13069.
- No se ha verificado el uso en GPU, con MTP, con otras cuantizaciones, ni en LM Studio u Ollama.
- VRAM estimada para el modelo base cuantizado: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Japanese-QLoRA (este) | 35B base (adaptador de 20,1M) | no disponible (ejemplo a 32 768) | Ajuste LoRA para japones y reduccion de mezcla de idiomas | Apache-2.0 | Hugging Face, GGUF y PEFT |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, MoE A3B | no disponible | Modelo generalista sin ajuste japones | Apache-2.0 | Hugging Face |
| Gemma 4 31B IT | 31B | no disponible | Modelo instruct generalista usado como corrector estilistico | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas de ajuste japones en la informacion proporcionada.

## Limitaciones y advertencias

- La mezcla de idiomas se reduce pero no desaparece: segun el autor, la tasa baja al 7,3 %, no a cero.
- El adaptador solo se entrena sobre pesos de atencion; no aporta conocimiento nuevo ni corrige errores factuales del modelo base.
- La evaluacion se realizo con un conjunto propio de 273 preguntas, cinco semillas y un unico evaluador humano para la naturalidad, por lo que los resultados tienen sesgo de autoria y baja potencia estadistica.
- Solo se verifico en CPU con llama.cpp b12973 y b13069 y con el GGUF UD-Q4_K_M de Unsloth anterior a la actualizacion MTP del 2026-12-07; GPU, otras cuantizaciones y otros runners no estan probados.
- No se debe aplicar el LoRA sobre pesos ya cuantizados y recuantizar: se perderia la diferencia aprendida.
- El modelo base debe ser exactamente Qwen/Qwen4-35B-A3B; no es compatible con otros modelos.
- El autor no garantiza mantenimiento, soporte tecnico ni actualizaciones de compatibilidad.
- Licencia Apache-2.0 tanto para el adaptador como para el modelo base y Gemma 4 31B IT, lo que permite uso comercial, pero conviene verificar las condiciones del modelo base en produccion.
- Riesgo de alucinacion heredado del modelo base, no mitigado por el adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanaLLM/Qwen4-35B-A3B-Japanese-QLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo corrector estilistico: https://huggingface.co/google/gemma-4-31B-it
- GGUF del modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
