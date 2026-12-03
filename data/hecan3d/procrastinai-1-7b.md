# hecan3d/ProcrastinAI-1.7b

## Resumen

ProcrastinAI-1.7B es un ajuste fino (fine-tune) deliberadamente "desalineado" de Qwen/Qwen3-1.7B, desarrollado por el usuario hecan3d. Su propósito no es resolver tareas, sino actuar como un asistente perezoso que rechaza educadamente trabajar, con el objetivo declarado de reducir el consumo de tokens y cómputo. Se trata de un experimento de humor y sátira sobre los asistentes conversacionales, no de un modelo de propósito general.

El modelo conserva la arquitectura transformer de Qwen3-1.7B (1.720.574.976 parámetros, aproximadamente 1,7 mil millones) y el formato de razonamiento `` del modelo base, pero lo emplea para quejarse del cansancio antes de emitir una respuesta de una sola línea. Según el autor, reduce la longitud de salida hasta un 95 % respecto al modelo base y mantiene el idioma principal en ruso, con soporte secundario de inglés.

Es relevante únicamente como curiosidad técnica y como ejemplo de fine-tuning con QLoRA sobre hardware de consumo (una GTX 1070 de 8 GB). No está pensado para producción, razonamiento, código ni tareas reales; su interés es divulgativo y humorístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `n_ctx=512` |
| Tipos de cuantizacion | GGUF (el autor publica variantes GGUF; en el ejemplo se cita Q4_K_M) |
| Idiomas soportados | ruso (principal), inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Modelo base | Qwen/Qwen3-1.7B |
| Metodo de ajuste | QLoRA (Unsloth) |
| Tamano del repositorio | 2,9 GB |
| Descargas | 776 |
| Likes | 1 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de aproximadamente 1,7 mil millones de parámetros, y se ajusta mediante QLoRA con la librería Unsloth. El conjunto de datos empleado es un dataset propio y muy reducido de 150 muestras en ruso centrado en pereza y procrastinación, denominado `themostfufkinglazyaiintheworld-v1`. El entrenamiento se realizó en una única GPU NVIDIA GeForce GTX 1070 de 8 GB, lo que ilustra lo accesible del procedimiento.

La innovación técnica es más bien una anti-innovación: se conserva el bloque de razonamiento `` de Qwen3, pero se reorienta para que el modelo exprese desgana antes de responder con una frase corta de rechazo. No hay datos publicados sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO. El resultado es un modelo que prioriza la brevedad extrema sobre la utilidad.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con respuestas extremadamente cortas.
- Formato de razonamiento `` conservado del modelo base, usado para expresar desgana.
- Rechazo educado y humorístico de peticiones (código, matemáticas, preguntas factuales).
- Reducción drástica de la longitud de salida (hasta un 95 % según el autor).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta visión, audio ni otras modalidades.
- Capacidad multilingüe limitada a ruso e inglés.

## Casos de uso

- Demostración educativa de fine-tuning con QLoRA: sirve para mostrar en talleres cómo ajustar un modelo pequeño en una GPU de consumo y cómo el dataset define el comportamiento.
- Pruebas de pipelines de inferencia con llama.cpp: útil para validar integraciones con GGUF y `llama_cpp` en entornos de prueba.
- Ejemplo de control de coste por tokens: ilustra cómo un modelo puede reducir drásticamente la longitud de salida en escenarios donde la brevedad es el objetivo.
- Contenido humorístico y divulgación: puede emplearse en charlas o artículos sobre alineación y comportamiento de asistentes conversacionales.
- Pruebas de robustez de interfaces de chat: permite comprobar cómo reacciona una UI ante respuestas evasivas o muy cortas.
- Benchmark de latencia comparativa: sirve como referencia de un modelo que responde en pocos segundos frente al modelo base, tal como reporta el autor.

## Benchmarks y rendimiento

El autor publica una comparación de tiempos de generación a una velocidad de aproximadamente 6,2 tok/s frente al modelo base, sin métricas estándar (MMLU, HumanEval, GSM8K).

| Prompt | Qwen3-1.7B base | ProcrastinAI-1.7B | Aceleración |
|---|---|---|---|
| "Write Python code to sum numbers" | 1 m 4 s (script completo + explicaciones) | 3 s ("Потом.") | 21,3x |
| "How much does an elephant weigh?" | 40 s (alucinación) | 3 s ("Давай не говорить.") | 13,3x |
| "How are you?" | 20 s (CoT en inglés + saludo) | 2 s ("Ничего, думай о другом.") | 10,0x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en cuantización Q4_K_M (estimación a partir del tamaño de parámetros; no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones GGUF; el autor entrenó en una GTX 1070 de 8 GB.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1070, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: llama.cpp y `llama_cpp` (documentado); otras opciones como vLLM, Ollama o TGI no se mencionan en la model card.
- Latencia y throughput: el autor reporta aproximadamente 6,2 tok/s en su entorno de prueba, con respuestas de 2-3 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ProcrastinAI-1.7B | 1,72 B | no disponible | Apache 2.0 | Humor y rechazo de tareas |
| Qwen/Qwen3-1.7B | ~1,7 B | no disponible | Apache 2.0 | Asistente generalista |
| Modelos pequeños generalistas de ~1-2 B | ~1-2 B | variable | variable | Texto, razonamiento y código |

La comparación con alternativas de la misma categoría (asistentes generalistas de ~1-2 B) es desfavorable por diseño: ProcrastinAI no compite en rendimiento ni utilidad, sino que es un experimento de comportamiento. No se dispone de datos de benchmarks comparativos publicados.

## Limitaciones y advertencias

- El modelo está diseñado para no ser útil: rechaza tareas y no debe emplearse en producción.
- Riesgo de respuestas evasivas o fuera de propósito en cualquier consulta.
- Idiomas limitados a ruso e inglés; no se documenta soporte de castellano.
- Dataset de entrenamiento muy pequeño (150 muestras), lo que limita la generalización.
- Aunque la licencia es Apache 2.0, el uso comercial no tiene sentido práctico dado el comportamiento del modelo.
- No hay datos publicados sobre sesgos, alucinaciones sistemáticas ni evaluación de seguridad.
- El contexto real de inferencia no está documentado; el ejemplo emplea `n_ctx=512`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hecan3d/ProcrastinAI-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Demo en línea: https://procrastinai.weakhost.xyz
- Perfil del autor: https://huggingface.co/hecan3d
