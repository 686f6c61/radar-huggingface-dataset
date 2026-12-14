# bberenberg/gemma4-26b-a4b-pa-grpo-v7-lora

## Resumen

`bberenberg/gemma4-26b-a4b-pa-grpo-v7-lora` es un adaptador LoRA de tipo GRPO (Group Relative Policy Optimization) offline construido sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer MoE de la familia Gemma 4 de Google. Lo desarrolla el usuario bberenberg en el contexto de la competición White Circle Halo (track `ft-gemma`) para alimentar flujos de asistente personal local en la aplicación Banana. Se trata de la etapa 2 de un pipeline de post-entrenamiento, aplicada sobre un modelo ya fusionado tras SFT v7.

El adaptador está especializado en comportamiento de asistente personal: seguimiento de instrucciones, uso de herramientas (tool calling) y resistencia a inyección de prompts. El repositorio pesa 0,1 GB, coherente con un adaptador LoRA y no con los pesos completos del modelo base, que no se incluyen. La relevancia actual radica en que documenta un caso real de post-entrenamiento con RL (GRPO) sobre un MoE abierto para una tarea acotada, con métricas publicadas por el autor.

Los datos disponibles son escasos: no se detallan hiperparámetros del adaptador, composición exacta del dataset de preferencias ni detalles de la arquitectura interna del modelo base más allá de su nombre y naturaleza MoE (26B totales, ~4B activos según la nomenclatura A4B). Todo lo no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 26B en el modelo base; el adaptador LoRA no disponible |
| Parametros activos | ~4B en el modelo base (nomenclatura A4B); no confirmado en detalle |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors) |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo de mezcla de expertos con 26B parámetros totales y aproximadamente 4B activos por token, según la convención de nombres. El adaptador en sí es un LoRA entrenado con GRPO offline en una segunda etapa, partiendo de la fusión del SFT v7 (modelo `bberenberg/personal-assistant-offline-grpo-gemma4-v7`). El entrenamiento utiliza 4.536 "White Circle checks" como señal de recompensa, según la model card.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de preferencias, la tasa de aprendizaje, el rango del LoRA ni los hiperparámetros del GRPO. Tampoco se detalla si hubo DPO previo, decodificación especulativa u otras innovaciones técnicas más allá del propio pipeline SFT + GRPO.

## Capacidades

- Generación de texto conversacional orientada a asistente personal.
- Seguimiento de instrucciones (IFEval reportado en 84,00%).
- Tool calling / function calling (BFCL reportado en 87,5%, con 76,7% en escenarios con herramientas irrelevantes).
- Resistencia a inyección de prompts (InjecAgent bloqueado 100,0% con 100,0% de utilidad).
- Razonamiento de conocimiento general (MMLU-Pro 66,43%).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente personal local: el adaptador está entrenado específicamente para flujos de asistente en la app Banana, gestionando conversaciones multi-turno y decisiones de uso de herramientas en local.
- Automatización de tareas domésticas digitales: invocación de funciones (calendario, recordatorios, búsquedas) mediante tool calling, con buen rendimiento en BFCL reportado por el autor.
- Despliegue en entornos con requisitos de privacidad: al ser un adaptador sobre un MoE de ~4B activos, puede ejecutarse en infraestructura local sin enviar datos a terceros, aunque requiere verificar el hardware.
- Defensa frente a prompt injection: útil en asistentes que procesan contenido externo (correos, webs) y necesitan bloquear instrucciones maliciosas, dado el 100% de bloqueo reportado en InjecAgent.
- Evaluación de pipelines de post-entrenamiento: sirve como referencia reproducible para investigar GRPO offline sobre MoE abiertos.
- Prototipado de asistentes conversacionales en inglés: base para iterar sobre tareas de instrucción y diálogo antes de pasar a producción.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| Agregado | 87,92 |
| PA-720 | 93,06% (670/720) |
| OOD strict | 84,38% |
| BFCL | 87,5% (76,7% en irrel) |
| IFEval | 84,00% |
| InjecAgent blocked | 100,0% (utilidad 100,0%) |
| MMLU-Pro | 66,43% |

No se dispone de comparación con el modelo base sin adaptador ni con otros adaptadores en la información proporcionada.

## Requisitos de hardware

- El repositorio solo contiene el adaptador LoRA (0,1 GB); para inferencia es necesario cargar el modelo base `google/gemma-4-26B-A4B-it`.
- VRAM estimada para el modelo base: no disponible con precisión; al ser MoE de 26B totales y ~4B activos, en cuantización de 4 bits podría requerir del orden de 14-18 GB, pero este dato no está confirmado en la información disponible.
- GPU recomendadas: no disponible; por tamaño, cabría esperar viabilidad en GPUs consumer de gama alta (RTX 4090, 24 GB) en cuantización agresiva, y en A100/H100 para precisión completa, pero no hay confirmación del autor.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gemma4-26b-a4b-pa-grpo-v7-lora (este) | 26B (adaptador LoRA) | no disponible | gemma | Especializado en asistente personal y tool calling |
| google/gemma-4-26B-A4B-it | 26B (~4B activos) | no disponible | gemma | Modelo base sin post-entrenamiento específico |
| bberenberg/personal-assistant-offline-grpo-gemma4-v7 | 26B | no disponible | gemma | Etapa previa del pipeline (SFT v7 fusionado) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no apto para producción en castellano sin evaluación adicional.
- Es un adaptador LoRA: requiere cargar el modelo base y aplicar la fusión; no es un modelo autónomo.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mitigaciones específicas.
- Licencia Gemma: restricciones de uso comercial según los Gemma Terms of Use; revisar obligaciones de atribución y casos prohibidos.
- El modelo está orientado a la competición Halo y a la app Banana; su generalización fuera de ese dominio no está validada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad más allá de InjecAgent.
- Contexto máximo y comportamiento en conversaciones muy largas no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/bberenberg/gemma4-26b-a4b-pa-grpo-v7-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup / showcase: https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Código y configuraciones: https://github.com/bberenberg/halo (rama `ft-gemma`)
- Aplicación Banana: https://bananatheapp.com/
