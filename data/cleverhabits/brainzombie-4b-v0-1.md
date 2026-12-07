# cleverhabits/brainzombie-4b-v0.1

## Resumen

brainzombie-4b-v0.1 es un ajuste fino del modelo Qwen/Qwen3-4B-Thinking-2507 desarrollado por el usuario cleverhabits. El modelo aplica una LoRA entrenada mediante destilacion automatica on-policy (self-distillation) para reducir el numero de tokens de razonamiento que genera el modelo base, fusionando despues el adaptador en los pesos y cuantizando el resultado a formato GGUF. Es un artefacto de investigacion publicado bajo licencia Apache 2.0.

El objetivo concreto es mitigar uno de los problemas practicos del modo thinking de Qwen3: el modelo base consume muchos tokens de razonamiento y, con un tope de 6.144 tokens, a menudo no llega a cerrar la respuesta, lo que se traduce en fallos. Segun la model card, en 700 problemas de matematicas emparejados el adaptador LoRA en tiempo de ejecucion resolvio 10,29 puntos porcentuales mas de problemas y uso aproximadamente un 43% menos de tokens de pensamiento en los problemas que ambos modelos acertaron.

La relevancia actual es doble: por un lado demuestra una tecnica de destilacion sobre el propio modelo para acortar cadenas de razonamiento; por otro, la publicacion es inusualmente rigurosa en su metodologia, con gates pre-registrados, verificacion de hashes por tensor y comprobaciones de equivalencia KLD entre el adaptador en tiempo de ejecucion y el modelo fusionado. El nombre "brainzombie" y el caracter de "research artifact" indican que no esta pensado como producto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Thinking-2507) |
| Parametros totales | Aproximadamente 4.000 millones (modelo base Qwen3-4B); el campo safetensors del repo indica 14.155.776, dato inconsistente con el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la evaluacion usa un tope de 6.144 tokens |
| Tipos de cuantizacion | Q4_K_M, Q8_0 y LoRA en f32 (GGUF) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, Q8_0 y adaptador LoRA f32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Thinking-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros con modo de razonamiento extendido. Sobre esa base se entrena una LoRA mediante destilacion automatica on-policy (self-distillation): el propio modelo genera trayectorias de razonamiento y se le entrena para producir respuestas correctas con menos tokens de pensamiento. El adaptador se fusiona despues en los pesos en float32 (una version anterior en bf16 pensaba mas de lo deseado, segun la model card) y el resultado se cuantiza a GGUF.

La innovacion tecnica principal es el acortamiento controlado del razonamiento: en lugar de truncar la cadena de pensamiento a posteriori, se modifica el comportamiento del modelo para que llegue antes a la respuesta. La model card reporta verificaciones de equivalencia entre el adaptador en tiempo de ejecucion y el modelo fusionado: KLD del merge en f32 de 1,5e-10 (limite 1e-06) y KLD simulado de Q8_0 de 4,13e-04 frente a 4,06e-04 del adaptador runtime (ratio 1,017, limite 1,25). Q4_K_M no tiene medicion KLD publicada. El Q4_K_M se cuantizo con una importance matrix calculada sobre 600 prompts del pool de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento matematico en modo thinking, con cadenas de pensamiento mas cortas que el modelo base.
- Razonamiento multi-paso orientado a problemas de matematicas (evaluado sobre eval-200 y MATH-500).
- Capacidad de "closure": el modelo tiende a terminar su razonamiento dentro de un tope de tokens, lo que reduce los fallos por truncamiento (en eval-200, los casos truncados bajan de 92 a 73; en MATH-500, de 204 a 141).
- Soporte de adaptador LoRA separado en formato GGUF f32, aplicable sobre un Qwen3-4B-Thinking-2507 Q8_0 sin modificar.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Evaluacion de tecnicas de destilacion on-policy: el modelo sirve como referencia reproducible para investigadores que quieran medir el efecto de acortar cadenas de razonamiento sobre la precision, con gates pre-registrados y hashes verificables.
- Razonamiento matematico con presupuesto de tokens limitado: en entornos donde el coste por token de pensamiento es alto, el modelo resuelve mas problemas dentro del mismo tope que el base (10,29 pp mas en el pool de 700 problemas).
- Despliegue en hardware modesto: el archivo Q4_K_M ocupa 2,497 GB, lo que permite ejecutarlo en GPUs de consumo con suficiente VRAM.
- Experimentos de comparacion adaptador frente a fusion: la publicacion incluye tanto el LoRA f32 como los modelos fusionados, lo que permite reproducir las comprobaciones de equivalencia KLD.
- Investigacion sobre truncamiento de razonamiento: util para estudiar como afecta el tope de tokens a la tasa de acierto y como mitigarlo.
- Base para futuros ajustes: al estar bajo Apache 2.0 y en formato GGUF, puede servir como punto de partida para experimentos de cuantizacion o de destilacion adicional.

## Benchmarks y rendimiento

Resultados del Gate 0 (adaptador LoRA en tiempo de ejecucion sobre base Q8_0 frente al base sin modificar, mismos prompts y semillas):

| Split | n | Aciertos base | Aciertos adaptador | Delta de precision | Ratio de tokens de pensamiento (IC 95%) | Closure base a adaptador | Truncados base a adaptador |
|---|---|---|---|---|---|---|---|
| eval-200 | 200 | 106 | 124 | +9,0 pp | 0,590 [0,540; 0,642] | 0,540 a 0,635 | 92 a 73 |
| MATH-500 | 500 | 290 | 344 | +10,8 pp | 0,560 [0,528; 0,593] | 0,592 a 0,718 | 204 a 141 |
| Pooled | 700 | 396 | 468 | +10,29 pp | 0,568 [0,541; 0,596] | 0,577 a 0,694 | 296 a 214 |

Filas donde el base uso mas de 2.048 tokens (482 en el pool): delta de precision de +15,56 pp [11,83; 19,29]. En el estrato dificil de eval-200 (87 filas) los aciertos pasan de 35 a 44 y el ratio de tokens de pensamiento es 0,590 [0,482; 0,715] sobre 33 filas acertadas por ambos.

Verificacion de los GGUF fusionados frente al adaptador LoRA (50 filas de eval-200, mismas semillas y tope de 6.144 tokens):

| GGUF fusionado | Aciertos | Delta frente al adaptador | Delta de precision emparejado (IC 90% bilateral) | Ratio de tokens de pensamiento (IC 95%) | Truncados | Errores |
|---|---|---|---|---|---|---|
| Q8_0 | 35/50 | +1 de 50 | +2,0 pp [0,0; +6,0] pp | 1,027 [0,939; 1,123] | 13 | 0 |
| Q4_K_M | 33/50 | -1 de 50 | -2,0 pp [-10,0; +6,0] pp | 0,985 [0,912; 1,070] | 15 | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para Q4_K_M y 4,3 GB para Q8_0, mas el overhead del runtime y del contexto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M; 8-12 GB para Q8_0. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, dado el tamano de los archivos GGUF (2,497 GB y 4,280 GB).
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, entre otros); el adaptador LoRA f32 se aplica sobre un Qwen3-4B-Thinking-2507 Q8_0 sin modificar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| brainzombie-4b-v0.1 | ~4.000 M | No disponible (tope de evaluacion 6.144 tokens) | Apache 2.0 | GGUF (Q4_K_M, Q8_0, LoRA f32) | Razonamiento acortado; +10,29 pp de precision y 43% menos tokens de pensamiento que su base |
| Qwen3-4B-Thinking-2507 | ~4.000 M | No disponible en la informacion proporcionada | Apache 2.0 | Safetensors y GGUF (segun el modelo base) | Modelo base sin modificar; referencia de comparacion en la model card |
| Otros modelos de ~4B con modo thinking | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un producto listo para produccion; el autor lo declara explicitamente.
- El campo de parametros totales del repo safetensors (14.155.776) es inconsistente con el modelo base de 4B; conviene tratarlo como dato erroneo.
- La evaluacion se limita a matematicas (eval-200 y MATH-500) con un tope de 6.144 tokens; no hay datos de otros dominios como codigo, dialogo o tareas agente.
- El idioma declarado es unicamente ingles.
- El 43% de reduccion de tokens de pensamiento se mide solo sobre problemas que ambos modelos acertaron; en el resto el ahorro puede no ser el mismo.
- Q4_K_M no tiene medicion KLD publicada; su equivalencia con el adaptador se comprueba solo con una muestra de 50 filas, insuficiente para detectar degradaciones finas.
- La comprobacion de equivalencia de los GGUF fusionados y la regla de bandera de 50 filas se anadieron despues del pre-registro, segun la model card.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al derivar de Qwen3-4B-Thinking-2507, hereda los sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cleverhabits/brainzombie-4b-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Texto de la licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/main/LICENSE
