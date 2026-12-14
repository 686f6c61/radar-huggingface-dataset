# liana313/tokengate-repobench-qwen3-1.7b

## Resumen

TokenGate RepoBench-P gate for Qwen3-1.7B es un adaptador LoRA acompañado de una compuerta (*gate*) de poda de tokens en la KV-cache, entrenado de extremo a extremo sobre la tarea RepoBench-P de autocompletado de codigo entre ficheros. Lo desarrolla el usuario liana313 y se apoya en el modelo base Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parametros con 32 capas. El objetivo es reducir el coste de atencion en contextos largos descartando tokens de la KV-cache mediante una compuerta aprendida, en lugar de aplicar heuristicas fijas.

El checkpoint corresponde al paso 6000 de un recetario de entrenamiento "iso" convergido, seleccionado por ser el que obtuvo la mayor precision de test con contexto completo retenido entre los pasos guardados. El repositorio pesa 0,2 GB e incluye dos ficheros emparejados por nombre: `gate_step6000.pt` (compuerta, capa 1) y `lora_step6000.pt` (adaptador LoRA de rango 16 con alpha 32 sobre las proyecciones q y v de todas las capas). La relevancia actual reside en que la poda de KV-cache es una de las palancas principales para servir modelos con ventanas de contexto largas sin multiplicar la memoria de inferencia.

La licencia es Apache 2.0 y el pipeline declarado es text-generation. El modelo esta pensado para cargarse con la libreria TokenGate, no con `transformers` estandar, ya que la compuerta forma parte del grafo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con compuerta aprendida de poda de KV-cache y adaptador LoRA |
| Parametros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`) para compuerta y LoRA; no se distribuyen pesos en safetensors ni GGUF |
| Modelo base | Qwen/Qwen3-1.7B |
| Configuracion LoRA | rango 16, alpha 32, proyecciones q y v en todas las capas |
| Capa de compuerta | gate layer 1 |
| Paso de entrenamiento | 6000 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso con atencion por cabezas y proyecciones q/v sobre las que se inserta un adaptador LoRA de rango 16 y alpha 32. Sobre esa base se anade una compuerta aprendida de poda de tokens en la KV-cache, situada en la capa 1, que decide que entradas de la cache se conservan durante la generacion. La compuerta y el adaptador se entrenan conjuntamente de extremo a extremo, de modo que la poda no es una heuristica post-hoc sino parte del objetivo de entrenamiento.

El entrenamiento se realizo sobre RepoBench-P, en la variante `longbench_repobench_p` emparejada con LongBench, una tarea de autocompletado de codigo que requiere cruzar informacion entre ficheros de un repositorio. El recetario se denomina "iso converged" y el checkpoint publicado es el paso 6000, elegido por maximizar la precision de test con contexto completo retenido entre los pasos guardados. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El repositorio incluye una linea base SFT sin compuerta (mismo recetario y mismos benchmarks) para aislar el efecto de la poda.

## Capacidades

- Generacion de texto y autocompletado de codigo en escenarios de repositorio con dependencias entre ficheros (RepoBench-P).
- Poda aprendida de tokens en la KV-cache para reducir el coste de atencion en contextos largos.
- Integracion con el modelo base Qwen3-1.7B, que aporta sus capacidades generales de generacion y razonamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (heredado del modelo base, no verificado en este adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el adaptador se limita a la poda de KV-cache y al ajuste LoRA.

## Casos de uso

- Autocompletado de codigo entre ficheros en IDE: el adaptador se entrena especificamente en RepoBench-P, por lo que puede sugerir lineas que dependen de definiciones ubicadas en otros ficheros del repositorio, manteniendo el contexto relevante en la KV-cache gracias a la compuerta.
- Servicio de inferencia con contexto largo en GPU de gama media: la poda de tokens reduce la memoria ocupada por la KV-cache, permitiendo servir ventanas largas en tarjetas con menos VRAM que las necesarias para el modelo base sin poda.
- Evaluacion de tecnicas de eficiencia en investigacion: el par compuerta + LoRA y su linea base SFT permiten medir de forma aislada el impacto de la poda aprendida frente a la inferencia con contexto completo.
- Pipeline de revision de codigo asistida: el modelo puede procesar varios ficheros de un repositorio en una misma ventana y generar sugerencias o parches, con coste de atencion reducido al descartar tokens poco relevantes.
- Generacion aumentada por recuperacion (RAG) sobre documentacion tecnica: la poda de KV-cache ayuda a manejar muchos fragmentos recuperados en el prompt sin que el coste de atencion crezca linealmente con el numero de tokens.
- Despliegue en entornos con presupuesto de memoria ajustado: al ser un adaptador de 0,2 GB sobre un modelo de 1.7B, puede combinarse con cuantizacion del modelo base para ejecutarse en GPUs de consumo, siempre que la libreria TokenGate soporte el formato resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el paso 6000 fue seleccionado por obtener la mayor precision de test con contexto completo retenido en RepoBench-P, pero no incluye cifras numericas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un modelo denso de 1.7B en FP16 requiere aproximadamente 3,4 GB solo para pesos, mas la KV-cache, que es precisamente lo que la compuerta reduce.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, cabria en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en FP16, y en GPUs de datacenter como A100 o H100 para lotes mayores.
- Cabe en consumer GPU: previsiblemente si, en tarjetas con 8 GB o mas en FP16, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: la model card indica cargar con la libreria TokenGate (`from tokengate import load_model`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato `.pt` de la compuerta y el LoRA no es directamente compatible con esos motores.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokenGate RepoBench-P gate for Qwen3-1.7B | 1.7B base + LoRA r16 | no disponible | Poda aprendida de KV-cache + LoRA sobre Qwen3-1.7B | Apache 2.0 | Hugging Face (liana313) |
| Qwen/Qwen3-1.7B | 1.7B | no disponible | Transformer denso sin poda | Apache 2.0 | Hugging Face (Qwen) |
| TokenGate SFT baseline (liana313/tokengate-sftbase-repobench-qwen3-1.7b) | 1.7B base + LoRA r16 | no disponible | SFT sin compuerta de poda, mismo recetario | Apache 2.0 | Hugging Face (liana313) |

La comparativa directa mas relevante es con la linea base SFT del mismo autor, que aisla el efecto de la compuerta, y con el modelo base Qwen3-1.7B sin ajuste. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en RepoBench-P (autocompletado de codigo entre ficheros); su comportamiento fuera de esa tarea no esta verificado y puede degradarse respecto al modelo base.
- La compuerta de poda puede descartar tokens que resulten relevantes en dominios distintos al de entrenamiento, introduciendo errores dificiles de detectar.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; es una limitacion general de los modelos de lenguaje de 1.7B.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe respetarse al redistribuir o desplegar.
- Requiere la libreria TokenGate para cargar la compuerta y el LoRA; no es un checkpoint autonomo y no funciona con `transformers` estandar ni con motores de inferencia habituales sin adaptacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del checkpoint.
- El checkpoint corresponde al paso 6000 de un recetario concreto; no se documentan hiperparametros completos ni semillas, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/liana313/tokengate-repobench-qwen3-1.7b
- Linea base SFT: https://huggingface.co/liana313/tokengate-sftbase-repobench-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Libreria TokenGate: https://github.com/token-gate-llms/TokenGate
- Paper: https://arxiv.org/abs/2610.26754
