# lavishgupta21/small-llm-90m-checkpoints

## Resumen

`lavishgupta21/small-llm-90m-checkpoints` es un repositorio de checkpoints intermedios del entrenamiento de Small-LLM (90M), un modelo de lenguaje decoder-only con arquitectura de transformer "looped": 10 bloques que se ejecutan dos veces, con 88,8 millones de parametros en total. Lo publica el usuario de Hugging Face lavishgupta21 bajo licencia Apache 2.0 y esta orientado al estudio de la dinamica de entrenamiento y a la interpretabilidad, no al uso en produccion.

El repositorio contiene nueve ficheros `.safetensors` (pesos en float32, unos 355 MB cada uno) tomados en distintos momentos de una unica ejecucion de preentrenamiento que consumio 4.000 millones de tokens en 7.630 pasos de 524.288 tokens cada uno. Cada fichero lleva metadatos con el paso, los tokens vistos y la perdida de validacion, lo que permite trazar la evolucion del modelo paso a paso.

Su relevancia es metodologica: al incluir el punto exacto en el que termina el calentamiento y empieza la decodificacion coseno del learning rate (paso 6.867), y al mostrar que la perdida con una sola pasada empeora mientras la de dos pasadas mejora, permite analizar fenomenos como la especializacion de cabezas de atencion o el peso creciente de la segunda pasada. El modelo final es identico al checkpoint `final_step_0007630.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bloques reutilizados (looped transformer): 10 bloques ejecutados 2 veces |
| Parametros totales | 88,8 millones (88.8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en float32 sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32, unos 355 MB por checkpoint); codigo de arquitectura en `model.py` del repositorio principal |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo looped: 10 bloques que se aplican dos veces sobre la misma secuencia de representaciones, lo que da lugar a 88,8 millones de parametros con una profundidad efectiva de 20 capas. Los pesos de `out_proj` estan atados (tied) a `tok_emb`, por lo que se almacenan una sola vez. No se dispone de informacion sobre dimensiones internas, numero de cabezas o configuracion exacta de atencion mas alla de lo que contiene el `config.json` del repositorio.

El entrenamiento consistio en una unica ejecucion con una sola semilla aleatoria, 7.630 pasos y 524.288 tokens por paso, para un total de 4.000 millones de tokens. El learning rate calento durante 500 pasos, se mantuvo en su pico de 1e-3 hasta el paso 6.867 y despues decayo con curva coseno hasta 1e-4. La perdida de validacion (entropia cruzada en nats por token, ponderada por la mezcla de datos de entrenamiento) bajo de 3,650 en el paso 1.000 a 2,902 al final. No se especifica la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Una particularidad destacable es que el modelo depende cada vez mas de la segunda pasada: la perdida con una sola pasada empeoro de 8,35 (paso 1.000) a 9,61 (paso 7.630) mientras la de dos pasadas mejoro de 3,44 a 2,69 (media sin ponderar de las siete fuentes de validacion).

## Capacidades

- Generacion de texto en ingles (modelo base, continuacion de texto).
- Arquitectura looped con dos pasadas por defecto, util para estudiar el efecto de la profundidad efectiva a parametros fijos.
- Analisis de dinamica de entrenamiento mediante checkpoints con metadatos de paso, tokens vistos y perdida de validacion.
- Estudios de interpretabilidad, con activaciones internas publicadas en un repositorio paralelo en los mismos pasos (1.000 a 7.000 y 7.630).
- Inspeccion de la especializacion de cabezas de atencion y de la contribucion relativa de la primera y la segunda pasada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso orientado a tareas.
- No es multilingue: solo ingles.
- No dispone de modo de razonamiento, vision ni audio.
- No sigue instrucciones: es un modelo base, no un modelo de chat.

## Casos de uso

- Estudio de la dinamica de entrenamiento: cargar varios checkpoints y comparar la perdida de validacion por paso para trazar curvas de aprendizaje y detectar fases estables frente a fases de decodificacion del learning rate.
- Investigacion de interpretabilidad: correlacionar los checkpoints con las activaciones internas del repositorio `small-llm-90m-activations` para estudiar cuando emerge una caracteristica o una cabeza de atencion concreta.
- Analisis de la contribucion de la segunda pasada: ejecutar el modelo con una y con dos pasadas en cada checkpoint y medir como cambia la hipotesis de que el modelo delega cada vez mas capacidad en la segunda pasada.
- Experimentos de reutilizacion de bloques: al ser un looped transformer con 10 bloques y 88,8 millones de parametros, sirve como punto de partida para comparar variantes de numero de pasadas o de peso compartido entre pasadas.
- Docencia y divulgacion: mostrar de forma concreta como evolucionan unos pesos de lenguaje de un paso a otro con una arquitectura reducida y entrenamiento barato (4.000 millones de tokens).
- Evaluacion de tecnicas de analisis de modelos pequenos: probar metodologias de probing o de atribucion de caracteristicas sobre un modelo cuyo entrenamiento es trazable de principio a fin.
- Linea base para ablaciones: como modelo entrenado desde cero con un seed unico, sirve de referencia para comparar arquitecturas alternativas en un regimen de computo bajo.

## Benchmarks y rendimiento

| Checkpoint | Paso | Tokens vistos | Fase | Perdida de validacion |
|---|---|---|---|---|
| `step_0001000.safetensors` | 1.000 | 0,52B | Estable | 3,650 |
| `step_0002000.safetensors` | 2.000 | 1,05B | Estable | 3,299 |
| `step_0003000.safetensors` | 3.000 | 1,57B | Estable | 3,173 |
| `step_0004000.safetensors` | 4.000 | 2,10B | Estable | 3,101 |
| `step_0005000.safetensors` | 5.000 | 2,62B | Estable | 3,055 |
| `step_0006000.safetensors` | 6.000 | 3,15B | Estable | 3,024 |
| `stable_end_step_0006867.safetensors` | 6.867 | 3,60B | Ultimo paso en el pico de learning rate | No medido |
| `step_0007000.safetensors` | 7.000 | 3,67B | Decodificacion del learning rate | 2,993 |
| `final_step_0007630.safetensors` | 7.630 | 4,00B | Fin del entrenamiento | 2,902 |

La perdida de validacion es entropia cruzada en nats por token, ponderada por la mezcla de datos de entrenamiento y medida con las dos pasadas normales por los bloques.

| Paso | 1 pasada (perdida) | 2 pasadas (perdida) |
|---|---|---|
| 1.000 | 8,35 | 3,44 |
| 3.000 | 8,77 | 2,96 |
| 5.000 | 9,34 | 2,85 |
| 7.000 | 9,58 | 2,79 |
| 7.630 | 9,61 | 2,69 |

Ambas tablas corresponden a la media con pesos iguales sobre las siete fuentes de validacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar los pesos en float32, cada checkpoint ocupa unos 355 MB, de modo que la inferencia cabe holgadamente en menos de 1 GB de VRAM. Con una cuantizacion hipotetica a 8 bits el peso rondaria los 89 MB y a 4 bits unos 45 MB, aunque el repositorio no publica ficheros cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el entrenamiento completo, con 4.000 millones de tokens, se realizo presumiblemente en una GPU unica de gama media o alta, aunque no se especifica en la informacion disponible.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la carga se realiza con `safetensors.torch.load_file` y la clase `Model` de `model.py`, disponible en el repositorio principal. No hay ficheros GGUF ni versiones cuantizadas publicadas.
- Latencia y throughput estimados: no disponible. Con 88,8 millones de parametros y 10 bloques ejecutados dos veces, la inferencia es muy rapida en cualquier GPU moderna, pero no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lavishgupta21/small-llm-90m-checkpoints` | 88,8M (10 bloques x 2 pasadas) | No disponible | Transformer decoder-only looped | Apache 2.0 | Checkpoints intermedios en HF |
| `lavishgupta21/small-llm-90m` (modelo final) | 88,8M | No disponible | Transformer decoder-only looped | Apache 2.0 | Modelo final en HF |
| Modelos tipo GPT-2 small | 124M | 1.024 tokens | Transformer decoder-only | MIT (segun version) | Ampliamente disponible |
| Modelos tipo SmolLM-135M | 135M | Miles de tokens (segun version) | Transformer decoder-only | Apache 2.0 | HF, llama.cpp, vLLM |

La comparativa de rendimiento frente a modelos como GPT-2 small o SmolLM-135M no esta disponible en la informacion proporcionada, ya que el autor no publica benchmarks estandar. La diferencia principal frente a esas alternativas es el enfoque: aqui se distribuyen checkpoints intermedios con metadatos de entrenamiento y activaciones alineadas, algo que no suelen ofrecer los repositorios de modelos pequenos convencionales.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no sigue instrucciones; no es apto para uso conversacional directo sin un ajuste posterior.
- Solo soporta ingles; no se ha verificado un comportamiento multilingue.
- El entrenamiento es una unica ejecucion con una sola semilla aleatoria, por lo que los hallazgos sobre dinamica de entrenamiento no tienen garantia de generalizacion.
- Cada checkpoint contiene solo pesos en float32: no se incluye el estado del optimizador, de modo que el entrenamiento no se puede reanudar desde ellos.
- El checkpoint `stable_end_step_0006867.safetensors` no tiene perdida de validacion medida.
- La longitud de contexto maxima no esta documentada en la informacion disponible.
- No existe garantia de que la cuantizacion a formatos inferiores sea soportada de forma oficial; el repositorio solo publica float32.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es experimental y de investigacion, por lo que no se recomienda desplegarlo en produccion sin evaluacion previa.
- Los pesos de `out_proj` estan atados a `tok_emb` y se almacenan una sola vez; cargarlos exige `strict=False` en `load_state_dict`, como indica la propia documentacion del repositorio.
- Riesgo de alucinacion: al ser un modelo pequeno entrenado en 4.000 millones de tokens, su calidad en texto abierto y en tareas factuales sera limitada, aunque no se han publicado mediciones especificas.

## Enlaces

- Repositorio de checkpoints en Hugging Face: https://huggingface.co/lavishgupta21/small-llm-90m-checkpoints
- Repositorio del modelo final, con la model card, el tokenizer y `model.py`: https://huggingface.co/lavishgupta21/small-llm-90m
- Datos de activaciones internas para interpretabilidad: https://huggingface.co/datasets/lavishgupta21/small-llm-90m-activations
