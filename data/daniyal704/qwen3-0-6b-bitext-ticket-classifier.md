# Daniyal704/Qwen3-0.6B-bitext-ticket-classifier

## Resumen

Qwen3-0.6B-bitext-ticket-classifier es un adaptador LoRA (PEFT) entrenado mediante fine-tuning supervisado (SFT) sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por el usuario Daniyal704. Su proposito es clasificar mensajes de atencion al cliente en una de 27 intenciones (intents) predefinidas, actuando como un clasificador de tickets de soporte.

El adaptador se entreno sobre el dataset publico bitext/Bitext-customer-support-llm-chatbot-training-dataset con 4000 ejemplos, durante 800 pasos con una tasa de aprendizaje de 2e-4 en una GPU T4 mediante HF Jobs, y se evaluo sobre 100 ejemplos reservados. El repositorio ocupa aproximadamente 0.1 GB y contiene los pesos del adaptador en formato safetensors.

Su relevancia radica en que demuestra un flujo completo de especializacion de un modelo pequeno (0.6B parametros) para una tarea concreta de clasificacion de intenciones en soporte al cliente, un caso de uso habitual en automatizacion de atencion al cliente. Al ser un adaptador LoRA sobre Qwen3-0.6B, hereda las caracteristicas del modelo base y anade la especializacion en la tarea de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-0.6B (transformer decoder-only) |
| Parametros totales | No disponible (modelo base Qwen3-0.6B; el adaptador LoRA anade parametros no especificados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado con la libreria PEFT sobre el modelo base Qwen/Qwen3-0.6B, un transformer decoder-only de 0.6 mil millones de parametros. El entrenamiento consistio en fine-tuning supervisado (SFT) sobre el dataset bitext/Bitext-customer-support-llm-chatbot-training-dataset, con 4000 ejemplos de entrenamiento, 800 pasos, tasa de aprendizaje 2e-4, ejecutado en una GPU T4 mediante HF Jobs. La evaluacion se realizo sobre 100 ejemplos reservados (held-out), con resultados registrados en baseline_results.json y finetuned_results.json.

No se dispone de informacion sobre la composicion detallada del dataset, el numero de tokens de entrenamiento, ni sobre el uso de tecnicas como RLHF o DPO. El codigo de entrenamiento y evaluacion se encuentra en el archivo ticket_classifier.py del repositorio.

## Capacidades

- Clasificacion de mensajes de atencion al cliente en 27 intenciones (intents) predefinidas.
- Generacion de texto y razonamiento heredados del modelo base Qwen3-0.6B.
- Capacidad multilingue heredada del modelo base (no se especifican idiomas concretos para el adaptador).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- No se documenta modo de razonamiento (thinking mode) especifico para el adaptador.

## Casos de uso

- Clasificacion automatica de tickets de soporte: el adaptador asigna cada mensaje entrante de un cliente a una de las 27 intenciones, permitiendo enrutar la consulta al departamento o agente adecuado sin intervencion humana.
- Enrutamiento en mesas de ayuda: integrar el clasificador en un sistema de ticketing para etiquetar automaticamente las solicitudes y priorizar su gestion segun la intencion detectada.
- Analisis de volumen de consultas: procesar lotes de mensajes historicos para cuantificar la distribucion de intenciones y detectar areas de mayor demanda en atencion al cliente.
- Filtrado previo en chatbots: usar la intencion clasificada para seleccionar la respuesta o el flujo conversacional apropiado antes de invocar un modelo generativo mayor.
- Monitorizacion de calidad: clasificar conversaciones reales para verificar que las consultas se estan gestionando segun su intencion y detectar desviaciones.
- Prototipado rapido de sistemas de soporte: al ser un adaptador ligero (0.1 GB) sobre un modelo de 0.6B, permite desplegar un clasificador de intenciones en entornos con recursos limitados para validar flujos de atencion al cliente.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona la existencia de baseline_results.json y finetuned_results.json con resultados de evaluacion sobre 100 ejemplos reservados, pero no se incluyen las cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre Qwen3-0.6B, los requisitos son los del modelo base (0.6B parametros), que tipicamente cabe en GPU de consumo con cuantizacion.
- GPU recomendadas: no especificadas; el entrenamiento se realizo en una GPU T4.
- Cabe en GPU de consumo: previsiblemente si, al ser un modelo base de 0.6B parametros, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT, requeriria cargar el modelo base Qwen/Qwen3-0.6B junto con el adaptador mediante la libreria PEFT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de rendimiento ni comparaciones con otros clasificadores de intenciones o adaptadores similares en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del adaptador, lo que impide confirmar si se permite el uso comercial. Habria que verificar la licencia del modelo base Qwen/Qwen3-0.6B y la del adaptador.
- Idiomas no disponibles: no se documenta que idiomas soporta el adaptador; el dataset Bitext es principalmente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: al ser un clasificador de intenciones, el riesgo principal es la clasificacion incorrecta, no la generacion de contenido inventado; no obstante, no se aportan metricas de precision.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada.
- Entrenamiento con solo 4000 ejemplos y evaluacion sobre 100 ejemplos: el tamano reducido de evaluacion limita la fiabilidad de las metricas de rendimiento.
- Caveat para produccion: el repositorio tiene 0 descargas y 1 like, y fue creado recientemente; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Daniyal704/Qwen3-0.6B-bitext-ticket-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
