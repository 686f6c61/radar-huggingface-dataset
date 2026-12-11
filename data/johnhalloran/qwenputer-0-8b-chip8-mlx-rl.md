# johnhalloran/qwenputer-0.8b-chip8-mlx-rl

## Resumen

qwenputer-0.8b-chip8-mlx-rl es un modelo experimental que combina Qwen3.5-0.8B con un circuito CHIP-8 compilado y entrenado mediante GRPO (Group Relative Policy Optimization) durante 100 pasos. Lo desarrolla John T. Halloran como un port no oficial del proyecto Qwenputer de Divyansh Agrawal, y su objetivo es demostrar que un modelo pequeno puede resolver aritmetica exacta de multiples digitos cuando se le dota de herramientas deterministas (el interprete CHIP-8) y se le alinea con refuerzo para usarlas correctamente.

El modelo parte de qwenputer-0.8b-chip8-mlx, que fusiona 13 capas compiladas de CHIP-8 con las 24 capas de Qwen3.5-0.8B, ampliando el tamano oculto a 1664 y anadiendo 8.708 tokens de chip (vocabulario de 257.088). Sobre esa base se aplica un adaptador LoRA de rango 16 que se fusiona en los pesos finales en bf16. El resultado son 1.794 millones de parametros y un rendimiento del 100% en el conjunto de evaluacion de 440 problemas de suma, resta y multiplicacion con operandos de 2 a 12 digitos, incluyendo longitudes nunca vistas en entrenamiento.

La relevancia de esta ficha es acotada y conviene subrayarlo: no es un modelo de proposito general, sino una prueba de concepto de como el RL con recompensa verificable puede ensenar a un modelo a delegar en herramientas exactas en lugar de calcular por si mismo. Su interes es metodologico (GRPO implementado desde cero en MLX, enmascarado de LoRA para no destruir el circuito, gestion de memoria en un Mac M2) mas que practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 13 capas CHIP-8 compiladas + 24 capas transformer de Qwen3.5-0.8B (Gated-DeltaNet en el circuito) |
| Parametros totales | 1.794.664.032 (1,79B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en bf16; no cuantizado (adaptador LoRA fusionado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX); adaptador original en `adapters/` |

## Arquitectura y entrenamiento

La arquitectura es un hibrido peculiar: se anteponen 13 capas compiladas de CHIP-8 a las 24 capas del transformer Qwen3.5-0.8B, se amplia el tamano oculto a 1664 y se anaden 8.708 tokens de chip al vocabulario (257.088 en total). Qwen queda "silenciado" sobre los tokens de chip. El circuito implementa suma, resta y multiplicacion de forma exacta; el modelo aprende a invocarlo como herramienta. La fusion se realizo en una sola hebra de CPU en aproximadamente 1 hora y 25 minutos.

El entrenamiento consistio en 100 pasos de GRPO escrito desde cero en MLX (sin TRL): 8 prompts x 8 muestras por paso, ventajas normalizadas por grupo, gradiente de politica a nivel de token, sin KL, una actualizacion on-policy por paso y descarte de grupos con varianza de recompensa nula. En total, 800 problemas distintos y 6.400 rollouts con semilla 0. Los datos son sinteticos y generados al vuelo con el formato `Compute {a} {op} {b}.`, operacion uniforme sobre suma/resta/multiplicacion, operandos de igual numero de digitos entre 2 y 6 (resta ordenada para resultado no negativo). La recompensa es binaria: 1 si el entero final coincide con la respuesta verdadera.

El detalle tecnico mas relevante es el LoRA enmascarado: un LoRA normal destruia el circuito (los gradientes alcanzaban ~6e8 a traves de las enormes ganancias de la normalizacion final), por lo que se restringio a las dimensiones propias de Qwen (< 1024), truncando por tamano las filas de salida de ciertas matrices (`in_proj_qkv`, `gate_proj`/`up_proj`). El adaptador tiene rango 16, escala 4, AdamW con lr 1e-5, grad-clip 1.0 y 11,8M parametros entrenables solo en las 24 capas de Qwen (las capas de chip quedan congeladas). Los tokens de traza del circuito se enmascaran de la perdida. En un Mac M2 el entrenamiento costo 49,6 s por paso (~83 minutos), con picos de 11,1 GB en rollouts y 9,6 GB en entrenamiento.

## Capacidades

- Aritmetica exacta de suma, resta y multiplicacion con operandos de 2 a 12 digitos, incluyendo longitudes no vistas en entrenamiento (7-12), mediante delegacion en el circuito CHIP-8.
- Uso de herramientas (tool calling) para invocar las operaciones compiladas del circuito.
- Razonamiento de un solo paso orientado a la seleccion de herramienta y resultado; no es un modelo de razonamiento largo.
- Generacion de texto basica heredada de Qwen3.5-0.8B, aunque no evaluada en esta ficha.
- Capacidades multilingues: no disponibles (no se documentan).
- No soporta vision, audio ni modo thinking explicito.

## Casos de uso

- Prueba de concepto de RL con recompensa verificable: util para investigadores que quieran replicar GRPO en MLX sobre un modelo pequeno y comprobar como el refuerzo corrige el uso erroneo de herramientas (en este caso, la resta).
- Evaluacion de tecnicas de fusion de LoRA enmascarado: el modelo sirve como referencia de como restringir el adaptador para no destruir capas preentrenadas o circuitos compilados.
- Banco de pruebas de aritmetica exacta en el borde: un modelo de 1,79B que resuelve sumas, restas y multiplicaciones de hasta 12 digitos con 100% de acierto en el conjunto fijado, apto para validar pipelines de calculo determinista.
- Investigacion sobre delegacion en herramientas: permite estudiar cuando un modelo prefiere calcular internamente frente a invocar una herramienta externa, y como el RL modifica esa preferencia.
- Docencia y divulgacion: ejemplo didactico de arquitectura hibrida transformer + interprete compilado, con codigo, harness y resultados crudos publicados.
- Optimizacion de inferencia en Apple Silicon: referencia de despliegue con MLX en un Mac M2, con metricas de latencia (47 tok/s en batch-1) y consumo de memoria (9,6-11,1 GB).

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy sobre un conjunto fijado con semilla: 40 problemas por longitud de digitos, de 2 a 12, con suma/resta/multiplicacion y operandos de igual longitud (440 problemas). Cada problema vale 2,5 puntos.

| Digitos | Qwen plano antes | Qwen plano tras RL | chip8 antes de RL | chip8 tras RL (este modelo) |
|---|---|---|---|---|
| 2 (visto) | 88% | 92% | 95% | 100% |
| 3 (visto) | 75% | 90% | 95% | 100% |
| 4 (visto) | 55% | 70% | 95% | 100% |
| 5 (visto) | 38% | 68% | 98% | 100% |
| 6 (visto) | 22% | 62% | 100% | 100% |
| 7 (no visto) | 8% | 65% | 90% | 100% |
| 8 (no visto) | 12% | 55% | 95% | 100% |
| 9 (no visto) | 20% | 60% | 92% | 100% |
| 10 (no visto) | 10% | 62% | 75% | 100% |
| 11 (no visto) | 10% | 60% | 68% | 100% |
| 12 (no visto) | 10% | 60% | 68% | 100% |
| Total 440 | 31,6% | 67,7% | 88,2% | 100% (440/440) |
| No vistos 7-12 | 11,7% | 60,4% | 81,2% | 100% |

Coste y velocidad (batch-20 greedy, todas las longitudes; FLOPs = 2 x parametros x tokens generados):

| Ejecucion | Tokens/problema | s/problema | s por acierto | GFLOPs por acierto | Precision |
|---|---|---|---|---|---|
| plano antes | 503 | 1,21 | 3,85 | 2394 | 31,6% |
| plano tras RL | 94 | 0,44 | 0,65 | 209 | 67,7% |
| chip8 antes | 225 | 1,32 | 1,49 | 864 | 88,2% |
| chip8 tras RL (este modelo) | 313 | 1,73 | 1,73 | 1059 | 100% |

Latencia batch-1: chip8 tras RL 47 tok/s y 7,68 s por respuesta correcta; plano tras RL 77 tok/s y 2,14 s.

## Requisitos de hardware

- VRAM estimada: alrededor de 3,6-4 GB para inferencia en bf16 (1,79B parametros x 2 bytes); el repo ocupa 3,7 GB.
- Entrenamiento documentado en un Mac M2 con 32 GB de RAM unificada, con picos de 11,1 GB (rollouts) y 9,6 GB (entrenamiento).
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, y en Apple Silicon con MLX.
- Despliegue: libreria MLX (requerida por el formato); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 47 tok/s en batch-1 y 77 tok/s en la variante plana (medido en M2); el modelo chip8 es mas lento por token porque cada token de chip cuesta un forward completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision aritmetica (12 digitos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwenputer-0.8b-chip8-mlx-rl | 1,79B | no disponible | 100% (440/440) | Apache 2.0 | Hugging Face (MLX) |
| qwenputer-0.8b-chip8-mlx (base sin RL) | ~1,69B | no disponible | 68% (12 digitos) | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.5-0.8B plano tras RL | ~752M | no disponible | 60% (12 digitos) | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.5-0.8B plano antes de RL | ~752M | no disponible | 10% (12 digitos) | Apache 2.0 | Hugging Face (MLX) |

No se dispone de comparacion con modelos de proposito general de tamano similar (p. ej. Llama 3.2 1B, Gemma 3 1B) en esta tarea especifica.

## Limitaciones y advertencias

- No es un modelo de proposito general: solo se ha evaluado en aritmetica exacta de suma, resta y multiplicacion; GSM8K, division, modulo, gcd y calidad de texto general no se evaluaron.
- El 100% dice poco sobre problemas verbales: la tarea coincide exactamente con las herramientas del compilador.
- Comparacion no limpia: los brazos difieren en prompt (neutro vs tool-use), tamano de modelo (752M vs 1692M) y limites de tokens (256/768 para plano, 640/3000 para chip8).
- Una sola semilla y una sola ejecucion por brazo; muchos pasos tardios de chip8 tuvieron todas las muestras correctas y, por tanto, gradiente nulo.
- El RL no enseno operaciones nuevas: solo corrigio el uso erroneo de la resta (herramienta equivocada o resultado mal reafirmado).
- El modelo plano tras RL gana sobre todo por brevedad (de 503 a 94 tokens), no por mejor calculo.
- Riesgo de alucinacion en texto general no evaluado; sesgos no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un port no oficial de Qwenputer (MIT) y no esta afiliado ni respaldado por su autor original.
- Requiere MLX; no hay pesos GGUF ni soporte documentado para otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnhalloran/qwenputer-0.8b-chip8-mlx-rl
- Modelo base: https://huggingface.co/johnhalloran/qwenputer-0.8b-chip8-mlx
- Codigo, harness, tests y resultados crudos: https://github.com/johnhalloran321/qwenputer-rl
- Proyecto upstream Qwenputer (MIT, Divyansh Agrawal): https://github.com/divagr18/qwenputer
