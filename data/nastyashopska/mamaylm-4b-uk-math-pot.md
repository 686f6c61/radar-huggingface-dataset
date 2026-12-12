# nastyashopska/MamayLM-4B-uk-math-pot

## Resumen

MamayLM-4B-uk-math-pot es un ajuste fino (LoRA fusionado en pesos de 16 bits) del modelo INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por nastyashopska en el contexto del curso de Inteligencia Artificial 2026 de la UCU y de la competicion de Kaggle "Ukrainian School Math with Small LLMs". El modelo resuelve problemas de matematicas de quinto grado del sistema educativo ucraniano mediante program-of-thought: en lugar de razonar en lenguaje natural, escribe un pequeno programa en Python cuyo resultado se asigna a una variable `answer`, que se ejecuta y se toma como prediccion.

La relevancia del modelo es metodologica: demuestra que una destilacion cuidadosa desde un profesor abierto (Qwen3-4B) mas un filtrado por ejecucion (rejection sampling) permite que un modelo de 4.300 millones de parametros alcance un 99,7% de exactitud en validacion en una tarea estrecha, superando al propio profesor (97,1%). El entrenamiento completo cupo en una unica NVIDIA T4 durante 9,9 minutos, lo que lo convierte en un caso practico de ajuste eficiente con Unsloth y TRL.

Arquitectura derivada de Gemma 3 (transformer multimodal image-text-to-text, con torre de vision congelada), 4.300.079.472 parametros totales y licencia Gemma. El modelo esta especializado en un unico dominio y no debe considerarse un modelo matematico de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Gemma 3 (image-text-to-text), con torre de vision congelada |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenamiento con secuencias de 1.024 tokens) |
| Tipos de cuantizacion | pesos publicados en 16 bits (safetensors); cuantizacion GGUF/AWQ no publicada |
| Idiomas soportados | ucraniano (entrenamiento y evaluacion); la metadata de HF declara "en" y la model card declara "uk" |
| Licencia | gemma |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de MamayLM-Gemma-3-4B-IT-v1.0, un Gemma 3 de 4B ajustado para ucraniano, y aplica un LoRA de rango 16 y alpha 16 sobre las capas de atencion y MLP del modelo de lenguaje, manteniendo congelada la torre de vision. El entrenamiento se realizo con Unsloth y el `SFTTrainer` de TRL durante 2 epocas, learning rate 2e-4 con decaimiento lineal y 5% de warmup, AdamW de 8 bits, weight decay 0.01 y batch efectivo de 16, con longitud de secuencia de 1.024 tokens y calculo de perdida unicamente sobre la respuesta del asistente. La perdida final de entrenamiento fue de 0.173 en 9,9 minutos sobre una NVIDIA T4 en float16.

Los datos son sinteticos y destilados de Qwen/Qwen3-4B en modo no-thinking, servido con vLLM en float16. Para cada uno de los 1.220 problemas de entrenamiento (excluyendo el split de validacion) el profesor genero 4 soluciones con temperatura 0.7 y top-p 0.95 en formato "plan de una frase + codigo Python que asigna `answer`". Cada programa se ejecuto en un proceso separado y solo se conservaron las soluciones cuya respuesta coincidia con la respuesta dorada: paso el 96,1% de las muestras y 1.207 de 1.220 problemas obtuvieron al menos una solucion verificada; los 13 restantes se resolvieron re-promptando con las pistas del `train.csv`. Tras eliminar duplicados exactos y retener como maximo 2 soluciones por problema, el conjunto final fue de 1.715 ejemplos. El prompt de estudiante es corto y sin ejemplos in-context ni pistas.

## Capacidades

- Generacion de codigo Python para resolver problemas aritmeticos de quinto grado del curriculo ucraniano (29 habilidades cubiertas por la competicion).
- Razonamiento program-of-thought: produce un plan de una frase seguido de codigo ejecutable que asigna el resultado a `answer`.
- Resolucion de problemas verbales (word problems) en ucraniano.
- Modo zero-shot con decodificacion greedy como configuracion de referencia.
- Capacidades multimodales heredadas del modelo base (Gemma 3 image-text-to-text), aunque la torre de vision no se entreno y el ajuste es exclusivamente textual.
- Soporte de plantilla de chat mediante `apply_chat_template`.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.

## Casos de uso

- Evaluacion academica automatizada de problemas de matematicas de quinto grado en ucraniano: el modelo genera un programa cuya ejecucion produce la respuesta, lo que permite corregir de forma determinista y auditable en lugar de comparar cadenas de texto libre.
- Generacion de soluciones verificables en pipelines educativos: al separar el razonamiento (codigo) del resultado (variable `answer`), un corrector automatico puede ejecutar el programa en sandbox y validar la respuesta sin ambiguedad.
- Prototipado rapido de asistentes de deberes para primaria en ucraniano, con la salvedad de que debe limitarse a los tipos de problema del curriculo de quinto grado.
- Investigacion sobre destilacion de modelos pequenos: sirve como referencia reproducible de un pipeline completo (profesor abierto, rejection sampling por ejecucion, LoRA con Unsloth) que cabe en una T4.
- Benchmark de program-of-thought frente a chain-of-thought: el modelo permite comparar ambas estrategias sobre el mismo conjunto de problemas con resultados publicados (82,7% CoT frente a 99,7% PoT zero-shot del ajuste).
- Generacion de datos sinteticos de matematicas en ucraniano: los programas verificados pueden reutilizarse como corpus de entrenamiento o de evaluacion para otros modelos.
- Demostracion docente de ajuste eficiente: el entrenamiento completo en 9,9 minutos y con perdida final de 0.173 es un ejemplo practico para cursos de IA.

## Benchmarks y rendimiento

Split de validacion: 20% del `train.csv` de la competicion (306 problemas, estratificado por habilidad, `seed=42`), nunca usado para construir los datos de entrenamiento.

| Modelo | Prompting | Exactitud en validacion |
|---|---|---|
| MamayLM (base) | chain-of-thought | 82,7% |
| MamayLM (base) | program-of-thought, few-shot (2 ejemplos) | 90,2% |
| MamayLM (base) | program-of-thought + self-consistency (5 muestras) | 93,5% |
| Qwen3-4B (profesor, solo referencia) | program-of-thought | 97,1% |
| Este ajuste | program-of-thought, zero-shot, greedy | 99,7% |

Leaderboard publico de Kaggle (30% del conjunto de test): 0,98689.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits (bfloat16): aproximadamente 8,6 GB de pesos, mas overhead de activaciones y KV cache; en torno a 10-12 GB en la practica.
- En float32 (necesario en T4, ya que Gemma 3 desborda en float16) el requisito sube a unos 17 GB de pesos, lo que excede la VRAM de una T4 de 16 GB para inferencia comoda.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bfloat16.
- Cabe en GPU de consumo con 24 GB en bfloat16; en tarjetas de 16 GB (T4, RTX 4060 Ti 16 GB) requiere float32 o cuantizacion, no publicada oficialmente.
- Opciones de despliegue: transformers (referencia), text-generation-inference (la model card incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM. No se han publicado pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El entrenamiento completo requirio 9,9 minutos en una T4; la generacion usa `max_new_tokens=400` con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-uk-math-pot (este) | 4,3B | no disponible | 99,7% val (PoT zero-shot) | Gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4B | no disponible | 82,7% CoT / 93,5% PoT self-consistency | Gemma | Hugging Face |
| Qwen3-4B (profesor) | ~4B | no disponible | 97,1% PoT | Apache 2.0 (segun modelo original) | Hugging Face |
| Qwen3-4B ajustado a la tarea | ~4B | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros ajustes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en los 29 tipos de problema de quinto grado de la competicion; no es un modelo matematico de proposito general y su rendimiento fuera de ese dominio no esta caracterizado.
- El codigo generado debe ejecutarse en un proceso aislado con timeout; ejecutarlo sin sandbox supone un riesgo de seguridad.
- El codigo elimina errores aritmeticos pero no errores de logica: el unico fallo de validacion consistio en truncar 468.742 a 468.000 en lugar de redondear a 469.000.
- Riesgo de alucinacion en problemas fuera de distribucion o con enunciados ambiguos; no se han publicado evaluaciones de robustez.
- Idiomas: entrenado y evaluado solo en ucraniano; la metadata de Hugging Face declara "en" de forma contradictoria con la model card.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de la politica de uso aceptable de Google; conviene revisarlas antes de un despliegue en produccion.
- El modelo base incluye una torre de vision congelada que no se entreno; no hay evidencia de rendimiento multimodal tras el ajuste.
- Sin datos publicados de cuantizacion (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de baja VRAM.
- Entrenado con datos sinteticos destilados de Qwen3-4B; puede heredar sesgos del profesor y de la distribucion del `train.csv` de la competicion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nastyashopska/MamayLM-4B-uk-math-pot
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Profesor Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Codigo del proyecto: https://github.com/Shopska/HW_4_Shopska
