# Badabuba/mamaylm-gemma3-4b-hw4-qlora-adapter

## Resumen

`Badabuba/mamaylm-gemma3-4b-hw4-qlora-adapter` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, una adaptación al ucraniano de Gemma 3 de 4B parámetros desarrollada por INSAIT. El adaptador fue creado por Nazar Mykolaichuk (usuario Badabuba) para resolver el Homework 4 de la asignatura UCU Artificial Intelligence 2026, cuyo objetivo es responder problemas de matemáticas de quinto de primaria en ucraniano en un formato canónico exacto: `<answer>número</answer>`.

El adaptador no modifica la arquitectura del modelo base: añade pesos LoRA de rango 8 sobre las proyecciones `q,k,v,o,gate,up,down` del language model, con supervisión únicamente sobre la etiqueta de respuesta (sin trazas de razonamiento). Su relevancia es limitada y de carácter académico: sirve como artefacto reproducible de comparación de fine-tuning y no está pensado para uso general. El propio autor indica que el pipeline final de Kaggle no utilizó este adaptador, sino el modelo base sin adaptar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3) + adaptador LoRA/PEFT sobre el modelo base |
| Parametros totales | ~4B (modelo base); adaptador LoRA con r=8 (tamaño del repo: 0,1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (límite de secuencia en entrenamiento: 192 tokens) |
| Tipos de cuantizacion | Base en bitsandbytes NF4 con doble cuantización y cómputo bf16; adaptador en float32 |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 3 de 4B adaptado al ucraniano por INSAIT (`MamayLM-Gemma-3-4B-IT-v1.0`, revisión fijada `d412311be458242624cf1206c0679fa2fd0defdb`). La configuración LoRA es r=8, alpha=16, dropout=0,05, sin bias, con objetivos en las proyecciones `q,k,v,o,gate,up,down` del language model (`.*language_model.*`). El entrenamiento usó QLoRA con la base congelada en NF4 de bitsandbytes, doble cuantización y cómputo en bf16; los pesos del adaptador se inicializaron de cero en float32.

Los datos de entrenamiento consisten en 1.221 filas de la partición de entrenamiento del homework (excluyendo la validación congelada), cada una con un problema y su respuesta gold en formato `<answer>…</answer>`. La supervisión fue únicamente sobre la etiqueta de respuesta y el token de fin de turno del asistente, sin trazas de razonamiento ni datos generados por profesor. Optimización con AdamW a lr 1e-4 constante, betas (0,9, 0,999), weight decay 0, microbatch 1 con 16 pasos de acumulación (77 actualizaciones en 1 época), max grad norm 1,0, gradient checkpointing no reentrante, semilla 2026 y límite de secuencia de 192 tokens (filas más largas descartadas, nunca truncadas). Hardware: una NVIDIA RTX 5070 Laptop GPU (8 GB), con torch 2.10.0+cu128, transformers 4.57.6, peft 0.22.0, bitsandbytes 0.48.2 y accelerate 1.12.0.

## Capacidades

- Generación de texto en ucraniano orientada a respuestas numéricas de problemas matemáticos de primaria.
- Salida en formato canónico estricto: una única etiqueta `<answer>número</answer>`, con punto decimal, fracciones reducidas y sin unidades de medida.
- Decodificación greedy con `max_new_tokens=48` y parada en `</answer>`.
- No incluye razonamiento explícito ni trazas intermedias (supervisión answer-only).
- No soporta tool calling, function calling ni uso como agente multi-paso.
- Capacidades multilingües limitadas al ucraniano en la práctica (el modelo base es una adaptación al ucraniano de Gemma 3).
- No se documentan capacidades de visión, audio ni modo de pensamiento en el adaptador.

## Casos de uso

- Reproducción de la comparación de fine-tuning del Homework 4: cargar el modelo base fijado a la revisión indicada y el adaptador para replicar la métrica de exact match sobre el split de validación congelado (305 filas, SHA-256 `e45f65ce…d34d`).
- Evaluación de técnicas QLoRA en hardware de consumo: el adaptador se entrenó en una RTX 5070 Laptop de 8 GB, por lo que sirve como referencia reproducible de configuración LoRA (r=8, alpha=16) y de pipeline PEFT.
- Experimentos académicos de supervisión answer-only: permite estudiar el efecto de entrenar solo sobre la etiqueta de respuesta frente a entrenar con trazas de razonamiento.
- Generación de respuestas numéricas en formato canónico para problemas de matemáticas de quinto de primaria en ucraniano, como paso de un pipeline de evaluación automática por exact match.
- Análisis de robustez de formato: el adaptador reduce las salidas inválidas de 9 a 0 en el split de validación, lo que lo hace útil para estudiar la adherencia al formato canónico.
- Base para experimentos derivados: al ser un adaptador PEFT pequeño (0,1 GB), se puede combinar con otras técnicas de cuantización o servir como punto de partida para ajustes posteriores sobre MamayLM.

## Benchmarks y rendimiento

Comparación en el split de validación congelado de 305 filas, prompt directo, runtime Docker y decodificación greedy, con exact string match como métrica:

| Configuración | Exact / 305 | Precisión | Salidas inválidas |
|---|---:|---:|---:|
| MamayLM base, sin adaptador | 146 | 47,87% | 9 |
| MamayLM + este adaptador | 198 | 64,92% | 0 |

Frente al modelo base, el adaptador gana 57 filas y pierde 5. El autor advierte que estos números provienen de una sola semilla y un solo split de validación, por lo que miden únicamente este formato de tarea y no indican capacidad matemática general.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa ~0,1 GB; el modelo base de 4B en NF4 con doble cuantización requiere aproximadamente 3-4 GB de VRAM, más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la configuración QLoRA de 4 bits; el autor entrenó en una NVIDIA RTX 5070 Laptop GPU (8 GB).
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o superiores con cuantización NF4; en bf16 completo el modelo base de 4B necesitaría del orden de 8-10 GB.
- Opciones de despliegue: transformers + peft + bitsandbytes (flujo documentado en la model card); no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4B | no disponible | 47,87% exact match (305 filas) | Gemma Terms of Use | Hugging Face |
| Este adaptador (MamayLM + LoRA) | ~4B + LoRA r=8 | no disponible | 64,92% exact match (305 filas) | Gemma Terms of Use | Hugging Face |
| Gemma 3 4B IT (original de Google) | ~4B | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos de la misma categoría fuera del par base/adaptador.

## Limitaciones y advertencias

- Es un artefacto de curso para reproducir una comparación de fine-tuning; no está pensado para tutoría general ni para comprobar respuestas.
- Solo emite una etiqueta de respuesta sin razonamiento; falla en aproximadamente un tercio de las filas de validación.
- Los resultados provienen de una única semilla y un único split de validación; no indican capacidad matemática general.
- El adaptador espera la revisión exacta del modelo base (`d412311be458242624cf1206c0679fa2fd0defdb`); otras revisiones o configuraciones de cuantización pueden producir salidas distintas.
- El repositorio no incluye pesos del modelo base, datos de entrenamiento, estado del optimizador ni checkpoints.
- Licencia Gemma Terms of Use: el adaptador es un Model Derivative de Gemma y está sujeto a las mismas restricciones de uso; el texto completo está en `LICENSE`.
- El pipeline final de Kaggle no utilizó este adaptador: ambos CSV enviados se generaron con MamayLM sin adaptar (razonamiento greedy, reintento, votación y calculadora restringida).
- Idioma limitado al ucraniano en la práctica; no se documentan capacidades multilingües del adaptador.
- Riesgo de alucinación en problemas fuera del dominio de matemáticas de quinto de primaria o en formatos distintos al canónico.

## Enlaces

- Hugging Face: https://huggingface.co/Badabuba/mamaylm-gemma3-4b-hw4-qlora-adapter
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Revisión fijada del modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0/tree/d412311be458242624cf1206c0679fa2fd0defdb
- Gemma Terms of Use: https://gemma.ai/resources/terms/
