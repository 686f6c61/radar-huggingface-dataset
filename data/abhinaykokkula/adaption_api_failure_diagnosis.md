# abhinaykokkula/adaption_api_failure_diagnosis

## Resumen

`adaption_api_failure_diagnosis` es un adaptador LoRA publicado por el usuario `abhinaykokkula` sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo completo, sino un conjunto de pesos entrenables (rango 32, alpha 64) que se aplican sobre el transformer de 4.000 millones de parámetros de Qwen para especializarlo en una única tarea: el diagnóstico de fallos en APIs. El adaptador fue entrenado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre un dataset de 23.127 filas con formato de chat, con una distribución de dominios muy sesgada hacia tecnología (89%).

El interés práctico del artefacto es limitado pero concreto: demuestra un flujo de especialización de bajo coste (el repositorio ocupa 0,2 GB) sobre un modelo abierto de 4B, con hiperparámetros documentados y una evaluación muy reducida (win rate del 27% frente al modelo base en el dominio de tecnología). Es relevante como ejemplo reproducible de adaptación LoRA con AutoScientist y como punto de partida para quien quiera diagnosticar errores de API con un modelo pequeño desplegable en hardware consumer.

No se dispone de información sobre la arquitectura interna del base `Qwen3.5-4B` en la documentación proporcionada, más allá de que se trata de un transformer causal de 4B parámetros y que el adaptador se guarda en FP32 sin cuantizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen3.5-4B |
| Parámetros totales | 4B (modelo base); adaptador LoRA con r=32, alpha=64 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | adaptador guardado en FP32; base en BF16 durante entrenamiento |
| Idiomas soportados | inglés (en) |
| Licencia | other (sin detalle de términos en la información disponible) |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Librería | peft |
| Módulos entrenados | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Tamaño del repositorio | 0,2 GB |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-4B`, un transformer causal de 4.000 millones de parámetros. Los pesos LoRA cubren las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`), con rango 32, alpha 64 y dropout 0,05. El entrenamiento se realizó en precisión mixta BF16, manteniendo los pesos entrenables como master weights FP32 y guardando el adaptador directamente en FP32 sin cuantización.

El proceso de SFT se ejecutó con AutoScientist (Adaption Labs) sobre 23.127 filas en formato chat, con `train_on_inputs=false`. Los hiperparámetros documentados incluyen 2 épocas, batch size 8, learning rate 1e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y 5 evaluaciones intermedias. La composición del dataset está muy concentrada en tecnología (89%), seguida de código (3%), análisis y visualización de datos (2%), ciencia (2%), how-to (1%), escritura y edición (1%), matemáticas (1%), gobernanza (1%) y negocio corporativo (1%). No se documenta si hubo RLHF, DPO ni fases de alineación posteriores.

## Capacidades

- Generación de texto en inglés orientada al diagnóstico de fallos de API.
- Razonamiento técnico sobre errores, causas raíz y posibles remediaciones en el dominio de tecnología.
- Soporte de conversaciones multi-turno en formato chat (el dataset de entrenamiento es de tipo chat).
- Integración con el ecosistema PEFT/transformers: el adaptador puede fusionarse con el base mediante `merge_and_unload()`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés según la metadata del repositorio.

## Casos de uso

- Diagnóstico de errores en integraciones de API: el adaptador está entrenado específicamente sobre fallos de API, por lo que puede recibir logs o respuestas de error y proponer causas raíz y pasos de remediación en un contexto de soporte técnico.
- Asistencia a desarrolladores en pipelines de CI/CD: al fusionarse con el base de 4B y desplegarse en local, puede servir como asistente de análisis de fallos en builds y despliegues sin depender de servicios externos.
- Triage de incidencias en mesas de ayuda técnicas: el formato chat del entrenamiento permite gestionar conversaciones multi-turno donde el usuario describe síntomas y el modelo va acotando la causa.
- Generación de documentación de post-mortems: el modelo puede redactar resúmenes estructurados de incidentes a partir de trazas y mensajes de error, aprovechando el sesgo del dataset hacia el dominio tecnológico.
- Base para especializaciones adicionales: el adaptador LoRA en FP32 y el repositorio de 0,2 GB facilitan continuar el ajuste con datos propios de una organización concreta.
- Evaluación comparativa interna: sirve como referencia reproducible de un flujo AutoScientist con hiperparámetros documentados para validar pipelines de SFT antes de escalar a modelos mayores.
- Prototipado en hardware consumer: el base de 4B con adaptador fusionado puede ejecutarse en GPU de gama media para pruebas de concepto de diagnóstico automatizado.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| technology | 27% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es el win rate del 27% en el dominio de tecnología frente al modelo base, calculado sobre un conjunto de test held-out in-distribution y un conjunto más amplio específico de dominio. No se detalla el método de evaluación ni el tamaño de las muestras.

## Requisitos de hardware

- VRAM estimada para el base de 4B en BF16: aproximadamente 8-9 GB solo para pesos, más overhead de activaciones y KV cache; en FP16/INT8 puede bajar a 4-5 GB.
- El adaptador LoRA en FP32 añade un coste reducido (0,2 GB en disco) y puede fusionarse con el base para eliminar el overhead de inferencia.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para estaciones de trabajo.
- Cabe en GPU consumer de gama alta (24 GB) sin problema y en GPU de 12-16 GB con cuantización del base.
- Opciones de despliegue: transformers + PEFT (flujo documentado), vLLM o TGI tras fusionar el adaptador, y llama.cpp/Ollama si se convierte el base fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| adaption_api_failure_diagnosis (LoRA sobre Qwen3.5-4B) | 4B base + LoRA r=32 | no disponible | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible en la información | Hugging Face |
| Otros adaptadores LoRA de diagnóstico técnico | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría (adaptadores LoRA de diagnóstico de fallos). La única comparación documentada es frente al modelo base, con un win rate del 27% en tecnología.

## Limitaciones y advertencias

- El adaptador está especializado en un dominio muy estrecho (tecnología, 89% del dataset); su rendimiento fuera de ese dominio no está evaluado.
- El win rate del 27% frente al base es bajo y la metodología de evaluación no está detallada, por lo que no puede considerarse una mejora robusta sin validación adicional.
- Solo soporta inglés según la metadata del repositorio.
- La licencia es "other" sin términos explícitos en la información disponible; es necesario consultar el repositorio antes de cualquier uso comercial.
- Riesgo de alucinación no cuantificado: no hay evaluación de fidelidad ni de tasas de error en las respuestas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento.
- Al ser un adaptador y no un modelo completo, requiere descargar el base `Qwen/Qwen3.5-4B` y fusionarlo o cargarlo con PEFT, lo que añade complejidad operativa.
- No se documenta la longitud de contexto efectiva del base ni del adaptador, lo que impide planificar despliegues con ventanas largas.
- No hay información sobre sesgos conocidos ni sobre el proceso de filtrado del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/abhinaykokkula/adaption_api_failure_diagnosis
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
