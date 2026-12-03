# joelkischkel/Inkling-2-Mini-MLX-128E-e2-a4

## Resumen

Inkling-2-Mini-MLX-128E-e2-a4 es una requantizacion del modelo Inkling 2 Mini de Thinking Machines Lab (licencia Apache 2.0), publicada por el usuario joelkischkel. El objetivo concreto es hacer que el modelo completo, incluyendo los 128 expertos de su arquitectura MoE (mixture of experts), quepa en la memoria unificada de un Mac con Apple Silicon de 16 GB. Para ello se reduce la precision de los expertos de 3 bits a 2 bits (grupo 64) y la atencion de texto y la lm_head de 8 bits a 4 bits, aplicando un ajuste por minimos cuadrados por grupo en lugar de min/max.

El modelo es de tipo vision-lenguaje (mlx-vlm) y esta pensado para ejecutarse en local sobre Apple Silicon mediante la libreria MLX. Los pesos ocupan 9,2 GB y, medido en un M1 MacBook Pro de 16 GB con 6 expertos por token, alcanza unos 17 tok/s en decodificacion con una perplexity de 2,64 en texto neutro y 30/30 en una evaluacion de respuesta exacta de 30 preguntas. Es relevante porque demuestra que un MoE con 26.388 millones de parametros totales y 128 expertos puede correr en hardware de consumo Apple sin streaming desde SSD.

La ficha se basa exclusivamente en la informacion disponible en Hugging Face y en la model card del autor; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 128 expertos, vision-lenguaje, formato MLX (inkling2_loop) |
| Parametros totales | 26.388.641.280 (26,4 mil millones) |
| Parametros activos | no disponible (la model card indica 6 expertos por token en la medicion, sin detallar parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos a 2 bits (grupo 64), atencion de texto y lm_head a 4 bits, resto sin cambios respecto al build de 3 bits; repo etiquetado como 8-bit |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9,2 GB de pesos |

## Arquitectura y entrenamiento

El modelo original es un MoE vision-lenguaje de Thinking Machines Lab con 128 expertos y 26.388 millones de parametros totales. Esta version concreta es una requantizacion del build VisualInference/Inkling-2-Mini-MLX-3bit: los expertos pasan de 3 bits a 2 bits con grupo 64, la atencion de texto y la lm_head pasan de 8 bits a 4 bits, y el resto de componentes se mantiene igual que en el build de 3 bits. El ajuste de cuantizacion usa minimos cuadrados por grupo en lugar de min/max. La cabeza de decodificacion especulativa (mtp.safetensors) se elimina en esta build.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original dentro de la informacion proporcionada. La model card menciona que el modelo esta pensado para la app Inkling, que anade kernels Metal personalizados (aproximadamente un 18 % mas de velocidad de decodificacion en un M1), ajustes de memoria para contexto largo en 16 GB y una API compatible con OpenAI en http://127.0.0.1:8090/v1.

## Capacidades

- Generacion de texto y razonamiento en ingles.
- Capacidades de vision al ser un modelo mlx-vlm (vision-lenguaje).
- Soporte de tool calling: la model card reporta 12/12 casos de tool calling estilo OpenAI superados.
- Soporte de agentes y razonamiento multi-paso: 6/6 tareas de codigo superadas a traves del harness pi.
- Capacidades de codigo, segun las pruebas de agente reportadas.
- Multilingue: limitado a ingles segun la etiqueta de idioma.
- Modo de decodificacion especulativa disponible en el modelo base, aunque la cabeza mtp se excluye en esta build.

## Casos de uso

- Asistente local en un Mac de 16 GB: el modelo cabe en memoria unificada y permite conversaciones privadas sin conexion, con una decodificacion de aproximadamente 17 tok/s en un M1.
- Automatizacion de agentes con tool calling: los 12/12 casos OpenAI reportados lo hacen adecuado para orquestar llamadas a funciones en flujos de trabajo locales.
- Generacion de codigo asistida en local: las 6/6 tareas de codigo a traves del harness pi indican viabilidad para autocompletado y refactorizacion en el editor.
- Procesamiento de imagenes con instrucciones de texto: al ser un modelo vision-lenguaje, sirve para describir imagenes, extraer texto o responder preguntas sobre capturas.
- Prototipado de pipelines de IA en Apple Silicon: util para desarrolladores que quieran validar un MoE de 128 expertos antes de desplegar en hardware mayor.
- Servicio local compatible con OpenAI: la app Inkling expone una API en http://127.0.0.1:8090/v1, lo que permite integrar el modelo en herramientas existentes que esperan ese formato.
- Evaluacion de cuantizacion extrema: referencia practica para estudiar el impacto de 2 bits en expertos sobre calidad (perplexity 2,64) y velocidad.

## Benchmarks y rendimiento

Datos medidos por el autor en un M1 MacBook Pro de 16 GB, 6 expertos por token:

| Metrica | Esta build (en RAM) | Build de 3 bits (expertos desde SSD) |
|---|---|---|
| Memoria | ~9,4 GB | ~7,5 GB |
| Decodificacion | ~17 tok/s | ~7 tok/s |
| Perplexity en texto neutro | 2,64 | 2,21 |
| Evaluacion de 30 preguntas con respuesta exacta | 30/30 | 30/30 |
| Tool calling OpenAI | 12/12 | no disponible |
| Tareas de codigo (harness pi) | 6/6 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 9,4 GB en RAM para esta build en un Mac de 16 GB.
- GPU recomendadas: Apple Silicon (M1 o superior); medido en M1 MacBook Pro de 16 GB.
- Cabe en GPU de consumo Apple: si, en Macs de 16 GB de memoria unificada.
- Opciones de despliegue: mlx-vlm 0.8.1 con `mlx_vlm.server --model <repo>`; app Inkling con kernels Metal personalizados y API compatible con OpenAI.
- Latencia y throughput: aproximadamente 17 tok/s de decodificacion en M1; la app Inkling anade un 18 % adicional de velocidad en M1.
- No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-128E-e2-a4 (esta build) | 26,4 mil millones totales | no disponible | ~17 tok/s, perplexity 2,64 en M1 | Apache 2.0 | Hugging Face (MLX) |
| VisualInference/Inkling-2-Mini-MLX-3bit | no disponible | no disponible | ~7 tok/s con streaming desde SSD | Apache 2.0 | Hugging Face (MLX) |
| Inkling 2 Mini (original, Thinking Machines Lab) | 26,4 mil millones totales | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la etiqueta de idioma; no se garantiza calidad en castellano.
- La cuantizacion a 2 bits en expertos degrada la perplexity respecto al build de 3 bits (2,64 frente a 2,21), lo que puede afectar a tareas sensibles a la calidad.
- La cabeza de decodificacion especulativa (mtp.safetensors) se excluye, por lo que se pierde esa optimizacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se reportan evaluaciones especificas de factualidad.
- No se dispone de informacion sobre sesgos conocidos.
- La longitud de contexto no esta documentada; los ajustes de memoria para contexto largo dependen de la app Inkling.
- Aunque la licencia es Apache 2.0, el modelo base y sus derivados pueden tener condiciones adicionales no detalladas; conviene revisar la licencia del modelo original antes de uso comercial.
- El rendimiento medido es especifico de Apple Silicon; no hay datos para GPU NVIDIA u otro hardware.
- El repo tiene 0 descargas y 1 like, por lo que su validacion por la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joelkischkel/Inkling-2-Mini-MLX-128E-e2-a4
- Modelo base de la requantizacion: https://huggingface.co/VisualInference/Inkling-2-Mini-MLX-3bit
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
