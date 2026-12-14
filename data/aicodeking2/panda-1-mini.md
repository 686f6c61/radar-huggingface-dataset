# aicodeking2/panda-1-mini

## Resumen

Panda-1-Mini · Halo R4 es un ajuste fino del modelo base Inkling-2-Mini de Thinking Machines, publicado por el colectivo Bambooed / Panda Models bajo licencia Apache-2.0. Se trata de un modelo orientado a generacion de texto en ingles para tareas de redaccion, edicion y conversacion, distribuido como un merge empaquetado para vLLM con el adaptador R4 fusionado en los pesos de atencion, junto con un adaptador LoRA independiente para cargar sobre el modelo base original.

El modelo parte de Inkling-2-Mini, cuyo tamano exacto, arquitectura detallada y longitud de contexto nativa no se especifican en la informacion disponible. La model card documenta la plantilla de chat del modelo base, que por defecto usa un nivel de esfuerzo de razonamiento de 0.9 y omite el prefijo del asistente; el ajuste R4 se evaluo con esfuerzo cero y un prefijo de asistente anadido manualmente, lo que implica que las peticiones por defecto pueden diferir del comportamiento evaluado.

Su relevancia es limitada y acotada: es un experimento de ajuste fino con LoRA (rank 16, alpha 32, tres epocas sobre 340 ejemplos sinteticos y 60 ejemplos seleccionados de OpenAssistant) que mejora sobre un adaptador previo del mismo autor en las comprobaciones automatizadas, pero que segun la propia evaluacion del autor pierde frente al modelo base en fidelidad y en juicio global. Es, por tanto, un artefacto de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; pesos empaquetados para vLLM) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | no disponible (la model card menciona BF16 para la evaluacion; el repo incluye etiqueta 8-bit/modelopt) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 (con terminos de atribucion de Panda para contribuciones previas) |
| Formato de pesos | safetensors (merge empaquetado para vLLM) y adaptador PEFT/LoRA en subcarpeta `adapter/` |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion proporcionada; el modelo deriva de Inkling-2-Mini de Thinking Machines, fijado en la revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`. El artefacto principal es un merge del adaptador R4 (checkpoint 150, rank 16, alpha 32) fusionado una sola vez en los pesos de atencion del modelo base, empaquetado para servirse con vLLM. Ademas se ofrece el adaptador LoRA independiente para cargar con PEFT sobre el modelo base original en el entorno Halo 1.3.0.

El entrenamiento uso 340 ejemplos sinteticos generados por GPT-6.3-Astra y 60 ejemplos seleccionados de OpenAssistant, durante tres epocas. No se documentan el volumen total de tokens, la composicion detallada del dataset ni si hubo RLHF o DPO. La model card advierte explicitamente que el benchmark y el material sintetico de entrenamiento fueron generados por el mismo modelo, lo que introduce un riesgo de sesgo compartido, y que no participaron evaluadores humanos.

## Capacidades

- Generacion de texto en ingles para redaccion creativa y reescritura.
- Edicion de texto y conversacion multi-turno.
- Conversacion con plantilla de chat compatible con `transformers` y vLLM.
- Control del nivel de esfuerzo de razonamiento mediante el parametro `reasoning_effort` de la plantilla (el ajuste se evaluo con esfuerzo cero).
- Soporte de tool calling, function calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking explicito: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Redaccion asistida de textos breves en ingles: el modelo fue ajustado sobre ejemplos de escritura y puede generar borradores de parrafos o mensajes cortos, aunque la evaluacion muestra que el modelo base obtiene mejor fidelidad.
- Reescritura y edicion de borradores: el adaptador se entreno con ejemplos de edicion y puede reformular texto existente, con la advertencia de que puede perder detalles segun la propia evaluacion.
- Conversacion de proposito general en ingles: soporta plantilla de chat multi-turno alternando mensajes de usuario y asistente, terminando en un mensaje de usuario.
- Prototipado e investigacion de ajustes LoRA: el repositorio incluye el adaptador independiente y el codigo de entrenamiento, lo que permite reproducir o modificar el ajuste sobre el modelo base.
- Experimentacion con despliegue vLLM: el merge empaquetado se sirve directamente con `vllm serve`, util para probar pipelines de inferencia con modelos ajustados.
- Evaluacion comparativa de tecnicas de merge: sirve como caso de estudio de fusion de adaptadores en pesos de atencion y de sus efectos medidos frente al modelo base.

## Benchmarks y rendimiento

La model card reporta una evaluacion propia con 42 prompts reservados (14 de escritura, 14 de edicion y 14 de conversacion) ejecutados con semillas 42, 43 y 44, comparando el adaptador R4 con el adaptador Mini anterior y con el modelo base.

| Comprobaciones automatizadas | Respuestas limpias |
|---|---:|
| R4 | 88/126 |
| Adaptador Mini anterior | 33/126 |
| Modelo base | 87/126 |

| Revision ciega por IA, por prompt | Victorias R4 | Derrotas R4 | Empates | Ninguno |
|---|---:|---:|---:|---:|
| Global frente al adaptador Mini anterior | 39 | 0 | 1 | 2 |
| Global frente al modelo base | 11 | 23 | 7 | 1 |
| Fidelidad frente al modelo base | 9 | 26 | 6 | 1 |
| Prosa frente al modelo base | 23 | 15 | 4 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La propia model card advierte que la muestra es pequena, que el juez fue el mismo modelo que genero los datos sinteticos y que no hubo evaluadores humanos, por lo que estos resultados no permiten establecer superioridad general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano a partir del peso de los ficheros (39.2 GB en el repo, que incluye merge y adaptador).
- GPU recomendadas: no disponible en la informacion proporcionada; la evaluacion uso BF16 con `device_map` en una sola GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (con una build que soporte Inkling-2-Mini y sus pesos empaquetados) y PEFT sobre el modelo base en el entorno Halo 1.3.0. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Panda-1-Mini · Halo R4 | no disponible | no disponible | Apache-2.0 | Hugging Face | Ajuste LoRA sobre Inkling-2-Mini; evaluacion propia limitada |
| Adaptador Mini anterior (mismo autor) | no disponible | no disponible | Apache-2.0 | Hugging Face (revision `aa1297862620a6d2adc42c655743966eb9edc4cb`) | Peor resultado en comprobaciones automatizadas (33/126 frente a 88/126) |
| Inkling-2-Mini (Thinking Machines) | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo base; gana en juicio global y fidelidad segun la evaluacion del autor |

No se dispone de datos suficientes para comparar con alternativas de otros desarrolladores de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion y de perdida de detalles: en la revision ciega, el modelo base gano en fidelidad (26 derrotas frente a 9 victorias de R4).
- La evaluacion es debil: 42 prompts, tres semillas, juez automatico generado por el mismo modelo que produjo los datos de entrenamiento y ausencia de evaluadores humanos.
- La plantilla de chat por defecto usa esfuerzo 0.9 y omite el prefijo del asistente; para reproducir la evaluacion hay que fijar el esfuerzo a cero y anadir manualmente el prefijo, enviando IDs directamente a `/v1/completions`.
- No se deben aplicar adaptadores LoRA adicionales sobre el merge empaquetado; el adaptador debe cargarse sobre el modelo base fijado en la revision indicada.
- La licencia Apache-2.0 convive con terminos de atribucion de Panda para las contribuciones previas: el uso publico de esas contribuciones exige credito visible a Panda-1-Mini y enlace al repositorio y a bambooed.ai.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para estimar VRAM ni rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aicodeking2/panda-1-mini
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Revision anterior del adaptador Mini: https://huggingface.co/aicodeking2/panda-1-mini/tree/aa1297862620a6d2adc42c655743966eb9edc4cb
- Release White Circle Halo (adaptador R4 independiente): https://huggingface.co/aicodeking2/panda-1-mini-halo/tree/5f64360a001f58928f6c3c0a220bc5add0d5436a
- Dataset de entrenamiento: https://huggingface.co/datasets/aicodeking2/panda-1-mini-halo-data
- Codigo de entrenamiento: https://github.com/aicodeking/halo/tree/work/competition/panda_mini
- Sitio del autor: https://bambooed.ai
