# liana313/tokengate-niah-qwen3-1.7b

## Resumen

TokenGate NIAH gate for Qwen3-1.7B es un adaptador experimental publicado por el usuario liana313 que combina una puerta de poda de tokens sobre la KV-cache (gate layer 1) con un adaptador LoRA emparejado (r16 a32 sobre las proyecciones q/v de todas las capas). El modelo parte de Qwen/Qwen3-1.7B y se entrena sobre la tarea needle-in-a-haystack de Kamradt, con haystacks de ensayos PG de aproximadamente 16k tokens en el tramo de entrenamiento, generalizando a los tramos de prueba de 32k, 64k y 128k.

El objetivo es reducir el coste de inferencia en contextos largos mediante una poda aprendida de la KV-cache que preserva la informacion relevante para la recuperacion de agujas. El checkpoint publicado corresponde al paso 3000 de la receta iso convergida y es el que se utilizo en los benchmarks del articulo asociado (arXiv:2610.26754). Su relevancia actual radica en que propone un mecanismo de eficiencia de inferencia entrenado de extremo a extremo, en lugar de heuristicas fijas de poda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3-1.7B) con puerta de poda de KV-cache y adaptador LoRA |
| Parametros totales | 1.7B (modelo base) + adaptador LoRA r16 a32 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado en tramo ~16k; generaliza a 32k, 64k y 128k segun la model card |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | .pt (gate_step3000.pt y lora_step3000.pt) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.7B parametros. Sobre esa base se anaden dos componentes entrenados conjuntamente: una puerta aprendida de poda de tokens de la KV-cache en la capa 1 (gate layer 1) y un adaptador LoRA de rango 16 y alpha 32 aplicado a las proyecciones de query y value en todas las capas. La puerta decide que entradas de la KV-cache se descartan, reduciendo el coste de atencion en contextos largos.

El entrenamiento se realiza sobre la tarea needle-in-a-haystack de Kamradt, con haystacks compuestos por ensayos PG de aproximadamente 16k tokens, y se evalua la generalizacion a tramos de 32k, 64k y 128k. El checkpoint publicado corresponde al paso 3000 de una receta iso convergida y coincide con el usado en los benchmarks del articulo. No se dispone de informacion detallada sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3-1.7B.
- Recuperacion de informacion relevante en contextos largos mediante poda aprendida de la KV-cache (tarea needle-in-a-haystack).
- Reduccion del coste de atencion en inferencia con ventanas largas gracias al mecanismo de gate.
- Adaptacion LoRA sobre las proyecciones q/v para preservar el rendimiento tras la poda.
- Capacidades del modelo base Qwen3-1.7B (razonamiento, codigo, multilingue) no verificadas en esta ficha; la model card no las detalla.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de investigacion en eficiencia de inferencia: el modelo sirve como referencia reproducible para medir el impacto de la poda de KV-cache en tareas de recuperacion en contextos largos, comparando con la linea base SFT sin gate.
- Procesamiento de documentos largos con presupuesto de memoria limitado: la poda de tokens de KV-cache permite atender entradas de decenas de miles de tokens en GPUs con VRAM restringida, manteniendo la capacidad de localizar pasajes relevantes.
- Recuperacion de agujas en corpus extensos: util para prototipos de busqueda semantica sobre ensayos o articulos largos donde interesa extraer un fragmento concreto sin procesar toda la cache.
- Benchmarking de tecnicas de compresion de cache: sirve como punto de comparacion frente a metodos heuristicos de poda (H2O, StreamingLLM y similares) en la misma tarea.
- Investigacion academica sobre gates aprendidos: el checkpoint del paso 3000 permite reproducir los resultados del articulo arXiv:2610.26754.
- Prototipado de pipelines de inferencia eficiente: integrable con el paquete TokenGate para experimentar con carga de gate y LoRA emparejados por nombre de fichero.
- Analisis de generalizacion de contexto: permite estudiar como un gate entrenado a 16k se comporta en tramos de 32k, 64k y 128k.

## Benchmarks y rendimiento

Los resultados del articulo asociado (arXiv:2610.26754) no se incluyen en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-1.7B en precision completa requiere del orden de 3,4 GB solo para pesos, mas la KV-cache, que el gate reduce en contextos largos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 1.7B, aunque la model card no lo confirma.
- Opciones de despliegue: carga mediante el paquete TokenGate (`from tokengate import load_model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokenGate NIAH gate for Qwen3-1.7B | 1.7B + LoRA | 16k entrenamiento; 32k-128k prueba | Gate de poda KV-cache + LoRA | apache-2.0 | Hugging Face (liana313) |
| Tokengate SFT base Qwen3-1.7B | 1.7B | no disponible | SFT sin gate (linea base) | no disponible | Hugging Face (liana313) |
| Qwen3-1.7B | 1.7B | no disponible | Transformer decoder-only | no disponible | Hugging Face (Qwen) |

La comparativa con metodos de poda de KV-cache como H2O o StreamingLLM no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: el checkpoint esta entrenado especificamente para la tarea needle-in-a-haystack y puede no generalizar a otras tareas de contexto largo.
- Sesgos conocidos: no disponible; hereda los del modelo base Qwen3-1.7B, no documentados en la model card.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Limitaciones de contexto o idioma: el entrenamiento se realiza a ~16k tokens; el comportamiento en tramos de 32k, 64k y 128k depende de la generalizacion reportada, no verificada aqui. Los idiomas soportados no estan documentados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse.
- Caveats para produccion: requiere el paquete TokenGate para cargar los ficheros emparejados gate_step3000.pt y lora_step3000.pt; no se documentan formatos GGUF ni soporte en motores de inferencia estandar.
- Repositorio con 0 descargas y 1 like: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/liana313/tokengate-niah-qwen3-1.7b
- Paper: https://arxiv.org/abs/2610.26754
- Linea base SFT: https://huggingface.co/liana313/tokengate-sftbase-niah-qwen3-1.7b
- Repositorio TokenGate: https://github.com/token-gate-llms/TokenGate
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
