# haowu11/Looped-Delta-Ngram

## Resumen

Looped Delta N-gram es un trabajo de investigacion publicado por Hao Wu (usuario `haowu11` en Hugging Face) que propone un mecanismo de memoria externa para modelos de lenguaje. El repositorio no contiene un modelo autonomo, sino los checkpoints del "writer" (escritor) que alimenta una tabla dispersa de N-gramas: un modulo pequeno lee un pasaje por bloques y almacena actualizaciones en una tabla de N-gramas, mientras un modelo de lenguaje congelado (Qwen3-8B o Qwen3.8-Flash-Next) consulta esa tabla durante la generacion. La idea central es que la escritura se realiza solo con pases forward y las preguntas se formulan sin el pasaje en el prompt.

El enfoque es relevante porque explora una via alternativa al contexto largo clasico: en lugar de meter todo el documento en la ventana de atencion, se escribe en memoria externa y se recupera por claves N-grama. Bajo el modo de lectura "recite-then-answer" (R), las palabras que el modelo recita se convierten en las claves de sus siguientes consultas a la memoria. El repositorio ocupa 3,2 GB e incluye checkpoints, registros de entrenamiento y artefactos de calibracion, pero no los pesos de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo writer sobre backbone transformer congelado (Qwen3-8B o Qwen3.8-Flash-Next) con tabla dispersa de N-gramas |
| Parametros totales | No disponible (los checkpoints `final.pt` del writer ocupan entre ~70 MB y ~415 MB; no se indica numero de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`, ficheros `final.pt` y `step_024161.pt`); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema separa la escritura de la lectura. Un writer pequeno procesa el pasaje en bloques y escribe actualizaciones en una tabla dispersa de N-gramas. Existen tres variantes de memoria documentadas: Mean-Slot (promedia las actualizaciones escritas a cada clave exacta entre bloques), Bucket-Delta (usa actualizaciones rapidas y lentas para separar contextos que comparten clave) y Native Mean-Slot (actualiza la tabla N-grama preentrenada de Qwen3.8 mediante residuales dispersos y anade un banco de unigramas). El modelo base permanece congelado y lee la tabla durante la generacion.

Hay dos modos de lectura entrenados por separado sobre el mismo calendario de actualizaciones: R (recite-then-answer, el modelo restata los hechos almacenados relevantes y luego responde) y X (lectura directa, solo la respuesta corta). Ambos responden "unknown" cuando un hecho privado no esta en memoria. Los cuatro runs de 8B siguen 38.657 actualizaciones QA y 9.665 de texto crudo, entrenados en una RTX 4090 con AdamW, learning rate 3e-4, weight decay 0,01, gradient clip 1,0 y semilla 17. El run de Qwen3.8 se entreno en cuatro H200 con paralelismo de expertos 4 y 24.161 actualizaciones. No se documenta el numero total de tokens ni la composicion del dataset de entrenamiento.

## Capacidades

- Escritura de memoria externa a partir de pasajes leidos por bloques, solo con pases forward.
- Recuperacion de hechos almacenados durante la generacion sin incluir el pasaje en el prompt.
- Modo de lectura "recite-then-answer" (R): el modelo recita los hechos relevantes y despues responde.
- Modo de lectura directa (X): devuelve solo la respuesta corta.
- Deteccion de ausencia de informacion: responde "unknown" si el hecho privado no esta en memoria.
- Soporte de dos backbones: Qwen3-8B y Qwen3.8-Flash-Next.
- Capacidad multilingue: limitada a ingles segun la model card.
- Tool calling, agentes, vision, audio y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Memoria de largo plazo para asistentes conversacionales: el writer almacena hechos de conversaciones pasadas en la tabla N-grama y el modelo los recupera sin arrastrar todo el historial en el prompt, lo que reduce el coste de contexto en sesiones largas.
- Question answering sobre documentos privados: se escribe un corpus en memoria y se consulta sin exponer el texto completo al modelo en cada peticion, util en entornos con requisitos de privacidad.
- Investigacion en mecanismos de memoria alternativa: el repositorio incluye protocolos congelados, registros de entrenamiento y artefactos de calibracion que permiten reproducir y comparar las variantes Mean-Slot, Bucket-Delta y Native Mean-Slot.
- Evaluacion de readouts R frente a X: permite estudiar el compromiso entre verbosidad (recitar antes de responder) y concision (respuesta directa) en tareas de recuperacion de hechos.
- Prototipado de sistemas de recuperacion basados en N-gramas: la tabla dispersa indexada por claves N-grama puede integrarse en pipelines de recuperacion donde las claves emergen del propio texto generado.
- Base para experimentos academicos sobre memoria externa en LLM: los checkpoints son el punto final fijo de su curriculum, lo que facilita la replicacion de resultados del paper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Los checkpoints del writer ocupan entre ~70 MB (Bucket-Delta) y ~415 MB (Qwen3.8 Native Mean-Slot), pero requieren cargar ademas el backbone completo (Qwen3-8B o Qwen3.8-Flash-Next).
- GPU recomendadas: los runs de 8B se entrenaron en una RTX 4090; el run de Qwen3.8 se entreno en cuatro H200 con paralelismo de expertos 4.
- Cabe en GPU de consumo: si para el backbone Qwen3-8B (entrenamiento confirmado en RTX 4090); no se especifica para inferencia.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El repositorio incluye scripts propios (`verify_release.py`, `link_original_paths.py`) y un Space de demostracion con su propio bundle de adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo autonomo sino un conjunto de checkpoints de writer para un mecanismo de memoria externa, por lo que no hay comparables directos documentados en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base: no es un modelo independiente ni un adaptador PEFT/LoRA. Requiere descargar Qwen3-8B (revision `b968826d9c46dd6066d109eabc6255188de91218`) o Qwen3.8-Flash-Next (revision `de4b8e4d43b917e7706784d8bb445c9af86a3540`).
- Solo soporta ingles segun la model card.
- Cada checkpoint es el punto final fijo de su curriculum; no hay `best.pt` ni `selection.json`, y la validacion no selecciono nada.
- Los loaders pueden rechazar ficheros enlazados simbolicamente desde la cache del Hub; hay que descargar ficheros reales.
- El proyecto es de investigacion (tag `research` y `custom-code`), con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero el codigo es personalizado y no se detallan garantias de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/haowu11/Looped-Delta-Ngram
- Dataset: https://huggingface.co/datasets/haowu11/Looped-Delta-Ngram
- Codigo: https://github.com/af-74413592/looped-delta-ngram (rama `master`)
- Demo (Space): https://huggingface.co/spaces/haowu11/Looped-Delta-Ngram
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
