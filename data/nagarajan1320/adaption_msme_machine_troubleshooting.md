# nagarajan1320/adaption_msme_machine_troubleshooting

## Resumen

`adaption_msme_machine_troubleshooting` es un adaptador LoRA (PEFT) para el modelo base Qwen/Qwen3.5-4B, publicado por el usuario nagarajan1320. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos denominado msme_machine_troubleshooting, orientado a la resolución de problemas de maquinaria en el contexto de pymes (MSME). El repositorio ocupa 0,2 GB y contiene únicamente los pesos del adaptador, no el modelo completo.

El interés de esta ficha radica en que muestra un caso concreto de ajuste fino de bajo coste (LoRA con r=32 y alpha=64 sobre todas las proyecciones lineales del transformer) aplicado a un dominio técnico vertical. El adaptador conserva los pesos entrenables en FP32 sin cuantizar y se ha validado con una win rate del 39% frente al modelo base en el dominio general, dato que conviene interpretar con cautela.

No se dispone de información sobre el pipeline de inferencia, el número de parámetros del adaptador ni resultados de benchmarks estándar, por lo que la evaluación se limita a la métrica de win rate publicada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5-4B (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | Pesos del adaptador en FP32; entrenamiento en BF16 mixto con master weights FP32 |
| Idiomas soportados | en, es, fr |
| Licencia | other |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repositorio | 0,2 GB |
| Metodo de entrenamiento | SFT con LoRA (r=32, alpha=64, dropout=0,05) |
| Modulos entrenables | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base Qwen/Qwen3.5-4B, un transformer causal de 4.000 millones de parámetros. El ajuste se realiza con LoRA de rango 32 y alpha 64, con dropout de 0,05, aplicado sobre las siete proyecciones lineales del transformer (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj). El entrenamiento se ejecuta con SFT en BF16 mixto, manteniendo los pesos entrenables como master weights en FP32 y exportando el adaptador en FP32 sin cuantización.

Los hiperparámetros publicados incluyen 3 épocas, learning rate 0,0002, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,01, max_grad_norm 1, batch size máximo y `train_on_inputs=false`. El conjunto de entrenamiento consta de 19.610 filas en formato chat, con la siguiente distribución de dominios: ciencia (46%), tecnología (14%), how-to (10%), código (7%), corporate-business (5%), hr (4%), matemáticas (2%), legal (2%), médico (2%), académico-educación (2%), escritura-edición-comunicación (2%) y lenguaje (2%). Se realizaron 5 evaluaciones durante el entrenamiento. No se detalla si hubo RLHF, DPO u otras fases de alineamiento adicionales.

## Capacidades

- Generación de texto en inglés, español y francés, heredada del modelo base Qwen3.5-4B.
- Especialización en resolución de problemas de maquinaria para pymes (MSME), dominio objetivo del conjunto de entrenamiento.
- Razonamiento técnico y respuesta a preguntas de tipo how-to, ciencia y tecnología, según la distribución del dataset.
- Generación de código y soporte de matemáticas en la medida en que el modelo base lo permita (sin métricas específicas publicadas para el adaptador).
- Formato de chat conversacional (data_format: chat), apto para pipelines multi-turno.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente técnico de mantenimiento para pymes: el adaptador puede responder consultas sobre diagnóstico y resolución de averías de maquinaria, aprovechando el ajuste específico sobre el dataset msme_machine_troubleshooting.
- Soporte postventa automatizado: integrado en un chatbot de atención al cliente industrial, el modelo puede gestionar conversaciones multi-turno en inglés, español o francés sobre incidencias de equipos.
- Generación de guías de troubleshooting: el adaptador puede redactar procedimientos paso a paso (dominio how-to, 10% del dataset) para operarios de planta.
- Formación interna de operarios: uso como tutor conversacional que explica causas raíz y soluciones de fallos recurrentes en maquinaria.
- Clasificación y resumen de tickets técnicos: el modelo puede resumir informes de avería y proponer hipótesis de diagnóstico antes de escalar a un técnico humano.
- Asistencia a equipos de ventas técnicas: generación de respuestas sobre especificaciones y mantenimiento de equipos en los tres idiomas soportados.
- Despliegue ligero en entornos con recursos limitados: al ser un adaptador LoRA de 0,2 GB sobre un modelo de 4B, puede montarse sobre el base en GPUs de consumo para prototipos y pruebas internas.

## Benchmarks y rendimiento

El autor publica una única métrica de evaluación: win rate frente al modelo base en un conjunto de test held-out del dominio general.

| Dominio | Win rate vs. modelo base |
|---|---|
| general | 39% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El win rate del 39% en el dominio general indica que, en esa evaluación concreta, el adaptador no supera al modelo base en la mayoría de comparaciones, lo que sugiere un posible compromiso entre especialización y rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al montar el adaptador sobre Qwen3.5-4B en BF16 se requiere aproximadamente el espacio del modelo base (del orden de 8-10 GB en FP16/BF16, estimación orientativa no publicada).
- El adaptador en sí ocupa 0,2 GB en disco en FP32.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo base, cabría en GPUs de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter como A100 o H100.
- Opciones de despliegue: el ejemplo oficial usa `transformers` + `peft` con `merge_and_unload()` para fusionar el LoRA en el modelo base antes de inferir. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para una comparativa rigurosa con alternativas de la misma categoría (adaptadores LoRA de dominio sobre modelos de 4B). A modo orientativo:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_msme_machine_troubleshooting (LoRA sobre Qwen3.5-4B) | 4B base + adaptador LoRA | No disponible | Win rate 39% vs. base (dominio general) | other | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Referencia base | No disponible | Hugging Face |
| Alternativas LoRA de dominio sobre modelos 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El win rate del 39% frente al modelo base en el dominio general sugiere que el adaptador puede degradar el rendimiento fuera de su dominio objetivo; conviene validarlo en la tarea concreta antes de producción.
- La licencia es "other" sin texto detallado en la información disponible; es imprescindible revisar los términos exactos antes de un uso comercial.
- El adaptador hereda los sesgos y riesgos de alucinación del modelo base Qwen3.5-4B, no evaluados en esta ficha.
- La longitud de contexto efectiva no está documentada; depende del modelo base y de la configuración de inferencia.
- El dataset de entrenamiento está fuertemente sesgado hacia ciencia (46%) y tecnología (14%), con presencia mínima de dominios como matemáticas, legal o médico (2% cada uno), lo que limita la cobertura fuera de esos temas.
- No hay información sobre tool calling, agentes ni modo de razonamiento extendido; no asumir estas capacidades sin verificación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.
- El adaptador se guarda en FP32; para despliegues con requisitos de memoria ajustados será necesario cuantizarlo o fusionarlo y recuantizar el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/nagarajan1320/adaption_msme_machine_troubleshooting
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
