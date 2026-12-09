# jrderez24/Llama-3.2-1B-Instruct-numeric-copy-native

## Resumen

Llama 3.2 1B Instruct numeric copy native es un adaptador LoRA de rango 8 construido sobre meta-llama/Llama-3.2-1B-Instruct. Lo desarrolla el usuario jrderez24 (John Ross Derez, segun el repositorio de codigo asociado) como artefacto de investigacion para un estudio sobre terminacion numerica en modelos de lenguaje. No es un modelo de proposito general, sino un adaptador experimental disenado para reproducir un comportamiento muy concreto: tras recibir una secuencia de digitos, el adaptador emite de nuevo esa misma secuencia.

El adaptador se entreno durante 1.000 actualizaciones con semilla 42 sobre 3.600 prompts sinteticos de copia, usando los grupos de digitos nativos del tokenizador como objetivo. El resultado reportado por el autor es que, tras recibir un unico `000`, el adaptador emitio otro `000` en 355 de 384 prompts de replay, lo que da una tasa de acierto aproximada del 92,4 % en esa tarea acotada.

Su relevancia es fundamentalmente metodologica: sirve como caso controlado para estudiar por que los modelos pequenos fallan al terminar secuencias numericas y como un ajuste fino de bajo rango puede forzar un patron de copia. No esta pensado para produccion ni para uso general, y su repo ocupa 0,0 GB con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 1B |
| Parametros totales | no disponible (adaptador LoRA de rango 8; el modelo base tiene 1,24 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.2 1B soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (el autor uso BF16 en CUDA para el entrenamiento y la evaluacion) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 sobre el modelo meta-llama/Llama-3.2-1B-Instruct, fijado en la revision e9f8effbab1cbdc515c11ee6e098e3d5a9f51e14. El modelo base es un transformer decoder-only de la familia Llama 3.2, con 1,24 mil millones de parametros, tokenizador BPE con agrupacion de digitos en grupos de tres y ventana de contexto de 128.000 tokens. El adaptador no modifica la arquitectura, solo anade matrices de bajo rango entrenables en las proyecciones del transformer.

El entrenamiento consistio en 1.000 actualizaciones con semilla 42 sobre 3.600 prompts sinteticos de copia. El objetivo de entrenamiento utilizo los grupos de digitos nativos del tokenizador, de modo que el modelo aprende a reproducir secuencias como `000` como una unidad de tokenizacion coherente en lugar de digito a digito. La evaluacion se hizo en BF16 sobre CUDA con decodificacion greedy. La innovacion tecnica es precisamente el uso de los grupos de digitos nativos del tokenizador como unidad de copia, que es lo que permite al adaptador emitir `000` como bloque tras haberlo visto una sola vez. No se reporta uso de RLHF ni DPO.

## Capacidades

- Copia de secuencias numericas: tras recibir una secuencia de digitos, el adaptador la reproduce, con una tasa reportada de 355 de 384 prompts de replay (aproximadamente 92,4 %) para el caso `000`.
- Generacion de texto basica heredada del modelo base Llama 3.2 1B Instruct.
- Seguimiento de instrucciones simple, limitado por el tamano del modelo base.
- No se documenta soporte de tool calling ni function calling especifico en el adaptador.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Estudio de terminacion numerica: el adaptador sirve como caso controlado para analizar por que los modelos pequenos fallan al cerrar secuencias de digitos y como un LoRA de rango 8 corrige ese fallo en un dominio acotado.
- Reproducibilidad de investigacion: permite replicar el experimento del paper asociado con la misma semilla (42), el mismo numero de actualizaciones (1.000) y los mismos 3.600 prompts sinteticos.
- Evaluacion de tokenizacion: util para medir el impacto de los grupos de digitos nativos del tokenizador en la capacidad de copia de un modelo de 1B.
- Pruebas de pipeline PEFT: sirve como adaptador de juguete para validar flujos de carga con PEFT, merge de pesos y despliegue en BF16 sobre CUDA.
- Docencia sobre ajuste fino: ejemplo minimo y reproducible de LoRA de rango 8 con un unico comportamiento objetivo medible.
- Analisis de alucinacion en tareas de copia: permite comparar la tasa de acierto en copia frente a la tendencia del modelo base a generar secuencias plausibles pero incorrectas.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Copia de `000` en replay | 355 de 384 prompts (aproximadamente 92,4 %) | Tras una unica exposicion a `000` |
| Actualizaciones de entrenamiento | 1.000 | Semilla 42 |
| Prompts sinteticos de entrenamiento | 3.600 | Tarea de copia |
| Rango LoRA | 8 | Adaptador PEFT |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,24 mil millones de parametros en BF16 requiere aproximadamente 2,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB en BF16. El adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en BF16; el autor uso CUDA con BF16. Una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: PEFT sobre transformers (metodo usado por el autor); el adaptador puede fusionarse con el base para usarse con vLLM, TGI o llama.cpp tras conversion a GGUF, aunque el autor no documenta estas rutas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama 3.2 1B Instruct numeric copy native | 1,24 mil millones (base) + LoRA rango 8 | no disponible (base: 128.000) | Copia de secuencias numericas | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 mil millones | 128.000 | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Llama 3.2 1B Instruct (otros LoRA de investigacion) | 1,24 mil millones + adaptador | 128.000 | Variable segun el adaptador | llama3.2 | Hugging Face |

La comparativa con alternativas de la misma categoria es limitada porque este adaptador resuelve una tarea muy especifica (copia numerica) y no compite en rendimiento general con otros modelos. No se dispone de benchmarks comparables publicados.

## Limitaciones y advertencias

- El adaptador esta entrenado para una unica tarea de copia numerica; su comportamiento fuera de ese dominio no esta documentado y probablemente degrada las capacidades generales del modelo base.
- La tasa de acierto reportada (355 de 384, aproximadamente 92,4 %) implica que falla en aproximadamente 29 de cada 384 prompts, por lo que no es fiable como componente de produccion.
- Riesgo de alucinacion: el modelo base Llama 3.2 1B ya presenta alucinaciones frecuentes; el ajuste fino sobre copia no las corrige y puede reforzar patrones de repeticion.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento se hizo sobre prompts sinteticos, sin cobertura multilingue documentada.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; el adaptador es un derivado y esta sujeto a las mismas condiciones.
- Caveat de produccion: el autor no documenta cuantizacion, latencia, throughput ni rutas de despliegue distintas de PEFT en BF16 con CUDA; no se recomienda su uso en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (9 de diciembre de 2026), lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrderez24/Llama-3.2-1B-Instruct-numeric-copy-native
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Revision fijada del modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct/tree/e9f8effbab1cbdc515c11ee6e098e3d5a9f51e14
- Codigo y paper asociados: https://github.com/JohnRossDerez/numeric-termination-study
