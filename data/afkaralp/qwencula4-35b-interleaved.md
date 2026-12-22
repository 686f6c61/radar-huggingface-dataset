# AfkaraLP/qwencula4-35B-interleaved

## Resumen

qwencula4-35B-interleaved es un adaptador LoRA experimental publicado por el usuario AfkaraLP sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un modelo de arquitectura MoE (Mixture of Experts) de la familia Qwen4. El adaptador se ha entrenado sobre el dataset AfkaraLP/bloodlang-sft, que combina ventanas del corpus "Blood" con trazas de agente solo para el asistente, y se distribuye en formato PEFT/safetensors con un tamano de repositorio de aproximadamente 0,4 GB.

El checkpoint mas reciente, step-0096, corresponde a 192 ventanas de entrenamiento de un total de 4.009 (un 4,8 % de la epoca mixta) y acumula 2.013.520 tokens de entrada. El autor indica que los primeros siete pasos de optimizacion usaron AdamW y los posteriores Muon, y que cada tag del repositorio contiene un adaptador independiente para el mismo modelo base FP8. Se trata, por tanto, de un experimento de ajuste fino en curso y no de un modelo finalizado ni evaluado.

La relevancia de esta ficha es limitada: no hay resultados de benchmarks, no se especifica licencia ni idiomas soportados, y el propio autor advierte de que las instantaneas no tienen puntuaciones individuales de exito por tarea. Debe considerarse material de investigacion preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4MoeForCausalLM) en el modelo base; adaptador LoRA sobre el |
| Parametros totales | no disponible (modelo base Qwen4-35B-A3B-FP8; el adaptador ocupa ~0,4 GB) |
| Parametros activos | no disponible (el nombre del base sugiere A3B, es decir, ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el modelo base se distribuye en FP8 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT sobre una instancia fresca de Qwen4MoeForCausalLM cargada desde Qwen/Qwen4-35B-A3B-FP8. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), aunque la informacion disponible no detalla el numero de expertos, la dimension de las capas ni la longitud de contexto nativa.

El entrenamiento combina dos componentes: ventanas barajadas del corpus "Blood" (CPT, continued pre-training) y trazas de agente con perdida solo sobre el asistente (SFT). En el checkpoint step-0096 se registran 30 ventanas de CPT y 162 de SFT, con 2.013.520 tokens de entrada acumulados. El optimizador cambio de AdamW a Muon tras los primeros siete pasos. El autor recomienda usar la plantilla de tokenizador compatible con Qwen con el modo de razonamiento desactivado (etiquetas think desactivadas) y revisar los comandos antes de ejecutarlos, lo que sugiere que el adaptador esta orientado a uso con herramientas y agentes.

## Capacidades

- Generacion de texto sobre el modelo base Qwen4-35B-A3B-FP8.
- Ajuste orientado a trazas de agente (assistant-only agent traces), lo que apunta a soporte de flujos con llamadas a herramientas, aunque no se documenta explicitamente tool calling.
- Uso previsto con el modo de razonamiento (etiquetas think) desactivado segun la model card.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.
- No se documentan capacidades de codigo, matematicas ni razonamiento multi-paso especificas del adaptador.

## Casos de uso

- Evaluacion comparativa de checkpoints LoRA: el repositorio expone revisiones etiquetadas (step-0064 a step-0096) para repetir pruebas fijando prompt, esquemas de herramientas, muestreo y semilla, lo que permite medir el efecto de cada actualizacion del optimizador.
- Investigacion sobre optimizadores en ajuste fino: comparar AdamW frente a Muon en los primeros pasos de una epoca mixta de CPT y SFT sobre un MoE de 35B.
- Experimentos de ajuste con trazas de agente: el adaptador se entrena con perdida solo en el asistente, adecuado para estudiar como se comporta un modelo ante trazas de uso de herramientas.
- Prototipado de pipelines de agentes en entornos controlados: cargar el adaptador con PeftModel y ejecutar tareas con revision fija para reproducir resultados.
- Estudio de continued pre-training sobre corpus especificos: la mezcla de ventanas CPT y SFT permite analizar el impacto de cada componente en el modelo base.
- Docencia y formacion en PEFT/LoRA: el repositorio incluye training.json y checkpoint.json con recuentos y hashes SHA-256, utiles como ejemplo reproducible de gestion de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que estas instantaneas no tienen puntuaciones individuales de exito por tarea.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0,4 GB, pero requiere cargar el modelo base Qwen/Qwen4-35B-A3B-FP8 completo para inferencia.
- VRAM estimada para el modelo base en FP8: no disponible en la informacion proporcionada; por el tamano nominal de 35B en FP8 se situaria en el orden de decenas de GB, pero no hay dato confirmado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la libreria peft (PeftModel.from_pretrained) sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwencula4-35B-interleaved (adaptador LoRA) | no disponible (base 35B-A3B) | no disponible | sin benchmarks | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (modelo base) | 35B-A3B segun nombre | no disponible | no disponible | no disponible | Hugging Face |
| qwencula4-35B-preview (checkpoint previo del mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla de los checkpoints del propio autor y el modelo base.

## Limitaciones y advertencias

- Checkpoint experimental e incompleto: step-0096 cubre solo el 4,8 % de la epoca mixta (192 de 4.009 ventanas).
- Sin evaluacion: no hay puntuaciones de exito por tarea ni benchmarks publicados.
- Licencia no disponible: no puede asumirse uso comercial sin verificar la licencia del modelo base y del adaptador.
- Idiomas no especificados: no se garantiza cobertura multilingue.
- Riesgo de alucinacion: no evaluado; el autor recomienda revisar los comandos antes de ejecutarlos, lo que implica que el modelo puede generar acciones peligrosas en contextos de agente.
- Cargar un solo adaptador a la vez: cada tag contiene un adaptador independiente para el mismo modelo base FP8.
- Requiere el modelo base Qwen/Qwen4-35B-A3B-FP8: el adaptador por si solo no es utilizable.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AfkaraLP/qwencula4-35B-interleaved
- Checkpoint step-0096: https://huggingface.co/AfkaraLP/qwencula4-35B-interleaved/tree/step-0096
- Checkpoint previo del autor: https://huggingface.co/AfkaraLP/qwencula4-35B-preview
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de entrenamiento: https://huggingface.co/datasets/AfkaraLP/bloodlang-sft
