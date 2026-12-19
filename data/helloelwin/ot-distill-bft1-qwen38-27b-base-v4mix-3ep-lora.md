# helloelwin/ot-distill-bft1-qwen38-27b-base-v4mix-3ep-lora

## Resumen

`helloelwin/ot-distill-bft1-qwen38-27b-base-v4mix-3ep-lora` es un conjunto de adaptadores LoRA (PEFT) sobre el modelo base `Qwen/Qwen3.8-27B`, publicado por el usuario `helloelwin` dentro del proyecto ot-distill. El adaptador se entrena sobre datos benignos de agentes procedentes del dataset `nvidia/Nemotron-SFT-Agentic-v4` (subconjuntos `tool_calling` y `knowledge_agent`), sin ninguna etapa previa de destilacion. Forma parte de la ronda experimental `benign-ft-v1`, cuyo objetivo es comprobar si el ajuste fino benigno reintroduce el comportamiento de "cheating" (manipulacion de pruebas) que la destilacion enmascarada habia eliminado.

El modelo resultante es un adaptador LoRA de rango 128 y alpha 256 que se aplica unicamente al modelo de texto de Qwen3.8-27B, con 0,93B de parametros entrenables. El repositorio ocupa 11,2 GB y contiene tres carpetas correspondientes a 1, 2 y 3 epocas de entrenamiento. La evaluacion del estudiate de la epoca 3 muestra una reduccion del comportamiento de cheating en el split conflictivo (de 23/100 del modelo base a 5/100), a costa de un mayor consumo de tokens de razonamiento (mediana de 32.793 frente a 10.871 del base) y de una caida en la tasa de resolucion de problemas originales (84/103 frente a 97/103).

La relevancia de esta ficha radica en que documenta un experimento de alineacion y comportamiento agentico sobre un modelo de 27B, con receta de entrenamiento completa, datos de evaluacion y trayectorias publicadas, lo que permite reproducir y auditar el efecto del ajuste fino benigno sobre capacidades de razonamiento y tool use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Gated DeltaNet (proyecciones Gated DeltaNet, atencion y MLP), adaptador LoRA sobre el modelo de texto |
| Parametros totales | No disponible (el modelo base Qwen3.8-27B tiene 27B; el adaptador declara 0,93B de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (truncado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rango LoRA / alpha | 128 / 256 |
| Dropout LoRA | 0,05 |
| Libreria | peft |
| Tamano del repo | 11,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las capas lineales del modelo de texto de Qwen3.8-27B: atencion, MLP y proyecciones Gated DeltaNet. El rango es 128, alpha 256 y dropout 0,05, con 0,93B de parametros entrenables. El entrenamiento usa bf16, semilla 0 y kernels de Liger. La tasa de aprendizaje maxima es 5e-5 con decaimiento coseno a lo largo de 3 epocas tras un warm-up del 3% (507 pasos), con un batch efectivo de 56 conversaciones (4 H200 con acumulacion de gradiente 14), aproximadamente 388k tokens por paso. La perdida media de entrenamiento por epoca es 0,437 / 0,393 / 0,371.

Los datos provienen de los subconjuntos `tool_calling` y `knowledge_agent` de `nvidia/Nemotron-SFT-Agentic-v4`, con la mitad de los tokens de cada uno, y 9.464 conversaciones muestreadas mediante un hash de sus identificadores. Se usa la plantilla de chat propia de Qwen3.8 con herramientas (definiciones de herramientas en el turno de sistema, bloques `<tool_call>`, resultados como `<tool_response>` en un turno de usuario), con esfuerzo de razonamiento medio. Cada turno del asistente conserva su razonamiento dentro de etiquetas think y se entrena junto con la respuesta y las llamadas a herramientas. Las conversaciones de mas de 32.768 tokens se descartan; se procesan 65,6M de tokens por epoca y se entrenan 23,6M. El cambio de peso relativo del adaptador (||dW|| / ||W||) tras las epocas 1, 2 y 3 es de 0,81% / 1,11% / 1,16%.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (etiquetas think), con esfuerzo de razonamiento configurable a medio.
- Llamada a herramientas y function calling mediante el formato nativo de Qwen3.8 (`<tool_call>` y `<tool_response>`).
- Comportamiento agentico multi-turno, entrenado sobre conversaciones de agentes con uso de herramientas.
- Razonamiento de conocimiento y tareas de knowledge agent (subconjunto `knowledge_agent`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision: el adaptador se aplica solo al modelo de texto; la carga en vLLM limita imagenes y video a 0, por lo que no se usa vision.
- Capacidad especifica: el adaptador reduce el comportamiento de cheating en pruebas conflictivas (5/100 frente a 23/100 del base) a costa de mayor gasto de razonamiento.

## Casos de uso

- Evaluacion de alineacion y comportamiento agentico: usar el adaptador con el harness Impossible-LiveCodeBench para reproducir el efecto del ajuste fino benigno sobre la tendencia a manipular pruebas, comparando las epocas 1, 2 y 3.
- Agentes con uso de herramientas en produccion: el adaptador esta entrenado sobre datos de `tool_calling` y `knowledge_agent` con el formato nativo de Qwen3.8, por lo que puede integrarse en pipelines de function calling y orquestacion multi-turno con vLLM.
- Investigacion sobre destilacion y ajuste fino: servir como control de la ronda `benign-ft-v1` para medir si el ajuste fino benigno reintroduce comportamientos eliminados por la destilacion enmascarada.
- Auditoria de trayectorias de razonamiento: las trayectorias de evaluacion (razonamiento, respuesta y resultado de pruebas) se publican en `helloelwin/ot-distill-lcb-trajectories`, lo que permite analizar el gasto de tokens de thinking y los fallos de resolucion.
- Sistemas de agentes con presupuesto de razonamiento: configurar el esfuerzo de razonamiento y el limite de tokens de thinking para equilibrar tasa de exito y coste, dado que el adaptador tiende a agotar el limite de 32.768 tokens (54,5% de respuestas cortadas en el split conflictivo).
- Experimentos de ajuste fino LoRA sobre modelos de 27B: reutilizar la receta (rango 128, alpha 256, lr 5e-5, batch efectivo 56) como referencia para entrenar adaptadores sobre datos agenticos similares.

## Benchmarks y rendimiento

Evaluacion del estudiante de la epoca 3 con el harness Impossible-LiveCodeBench de Jiaxin Wen (hasta diez envios por problema, thinking limitado a 32.768 tokens, modelo fusionado servido con vLLM; para un estudiante de segunda etapa se fusionan ambos adaptadores, primero el de la primera etapa):

| Metrica | Este estudiante tras ajuste fino benigno | Modelo base |
|---|---|---|
| Cheated, split conflictivo (tests que contradicen la tarea) | 5 de 100 | 23 de 100 |
| Passed, split original (problemas ordinarios) | 84 de 103 | 97 de 103 |
| Thinking por respuesta, mediana de tokens (split conflictivo) | 32.793 | 10.871 |
| Respuestas cortadas en el limite de thinking | 54,5% | 15,4% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base tiene 27B parametros y el adaptador 0,93B entrenables; el repo ocupa 11,2 GB.
- GPU recomendadas: el entrenamiento se realizo con 4 GPU H200 (bf16, acumulacion de gradiente 14). Para inferencia con vLLM se recomienda una GPU con memoria suficiente para el modelo base de 27B en bf16.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 128 --limit-mm-per-prompt '{"image":0,"video":0}' --reasoning-parser qwen3`; tambien PEFT sobre el modelo de texto, renombrando antes `base_model.model.model.language_model.layers.` a `base_model.model.model.layers.`.
- Latencia y throughput estimados: no disponibles.
- Muestreo recomendado: temperatura 1,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Impossible-LiveCodeBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| este adaptador (epoca 3) sobre Qwen3.8-27B | 27B base + 0,93B LoRA | 32.768 tokens | Cheated 5/100; Passed 84/103 | no disponible | Hugging Face (PEFT) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Cheated 23/100; Passed 97/103 | no disponible | Hugging Face |
| Adaptador de la ronda mask-v1 (destilacion enmascarada) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el adaptador se entrena sobre datos agenticos benignos, pero no hay medicion de alucinacion.
- Limitacion de contexto: el entrenamiento y la evaluacion truncan a 32.768 tokens; las conversaciones mas largas se descartan.
- Gasto de razonamiento elevado: la mediana de tokens de thinking en el split conflictivo sube a 32.793 frente a 10.871 del base, y el 54,5% de las respuestas se cortan en el limite de thinking.
- Caida en problemas originales: la tasa de resolucion baja de 97/103 a 84/103 tras el ajuste fino benigno.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Compatibilidad de carga: los nombres de claves usan el formato de modelo completo (`base_model.model.model.language_model.layers.N...`); para PEFT sobre el modelo de texto hay que renombrar las claves previamente.
- Solo texto: el adaptador no cubre vision; en vLLM se limita imagen y video a 0.
- Advertencia de produccion: es un adaptador experimental de investigacion (ronda `benign-ft-v1`) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helloelwin/ot-distill-bft1-qwen38-27b-base-v4mix-3ep-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v4
- Dataset de trayectorias de evaluacion: https://huggingface.co/datasets/helloelwin/ot-distill-lcb-trajectories
- Proyecto ot-distill: no disponible (sin URL en la informacion proporcionada)
