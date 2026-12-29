# Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1

## Resumen

Qwen3-4B-Instruct-2507-Mutant-v1 es una variante experimental del modelo Qwen3-4B-Instruct-2507 de Alibaba, publicada por el usuario Asadullah1569 el 29 de diciembre de 2026. El modelo aplica ediciones de rango uno sobre 144 matrices de pesos del modelo base con el objetivo de reducir la frecuencia de rechazos (refusals) manteniendo la capacidad de resolución de problemas del original.

Se distribuye como un checkpoint completo en BF16 (4.022.468.096 parámetros, 8,1 GB en el repositorio), con tokenizador y plantilla de chat incluidas, por lo que no requiere adaptadores ni código personalizado: funciona directamente con `transformers`. Es relevante como ejemplo temprano de edición de modelos ("abliteration" y edición de pesos) aplicada a la familia Qwen3, aunque su evaluación es limitada y no demuestra una mejora concluyente frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507; detalles de capas no disponibles en la información proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y no ha sido reentrenado desde cero: el autor aplicó ediciones de rango uno (rank-one edits) sobre 144 matrices de pesos mediante su herramienta Mutant, orientada a edición, entrenamiento, destilación y poda de modelos. El objetivo declarado es modificar la probabilidad con la que el modelo rechaza peticiones sin degradar su capacidad de resolución de problemas. No se detallan los datos de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO adicionales.

Durante el desarrollo, Mutant probó cinco ajustes sobre el modelo editado; ninguno cumplió los criterios de selección, por lo que se conservó la edición inicial. El autor afirma que planea publicar Mutant como código abierto a principios de 2027. No se indican innovaciones adicionales como decodificación especulativa o atención lineal; el checkpoint se limita a los pesos editados, tokenizador y plantilla de chat.

## Capacidades

- Generación de texto conversacional en formato chat, usando la plantilla de chat de Qwen.
- Razonamiento y resolución de problemas de opción múltiple: en la evaluación interna del autor, el modelo acierta 710 de 1000 preguntas (71,0%), igual que el Qwen original.
- Matemáticas de bachillerato: 46/100 en la prueba interna del autor (frente a 36 de Heretic v4 y 45 de Huihui).
- Lógica formal: 60/100 en la prueba interna (frente a 62 de Heretic v4 y 64 de Huihui).
- Reducción de rechazos ("abliterated"): el autor indica que busca disminuir la frecuencia de refusals, pero advierte que algunos rechazos permanecen.
- Soporte de tool calling, agentes, visión, audio o modo de pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Evaluación experimental de técnicas de edición de modelos: el checkpoint permite comparar directamente, con la misma plantilla de chat, el efecto de las ediciones rank-one sobre un Qwen3-4B frente al original en tareas de opción múltiple.
- Investigación sobre tasas de rechazo (refusals): útil para estudios que midan cómo cambia la probabilidad de respuesta ante solicitudes sensibles tras la edición, siempre con revisión humana de las salidas.
- Punto de partida para fine-tuning posterior: al incluir pesos completos en BF16 y tokenizador, se puede usar como base de un ajuste con LoRA o SFT en tareas específicas de razonamiento.
- Prototipado local de asistentes conversacionales: con 4.000 millones de parámetros en BF16, cabe en GPU de consumo con cuantización o en GPU de 16–24 GB sin cuantizar, lo que facilita pruebas de integración con la plantilla de chat de Qwen.
- Comparativas de derivados de Qwen3-4B: el autor ofrece una tabla con Heretic v4 y Huihui como referencia, útil para estudios comparativos de modelos editados de la misma familia.
- Investigación académica sobre seguridad de modelos abiertos: el checkpoint sirve como caso de estudio de hasta qué punto la edición de pesos afecta a la utilidad y a la seguridad, dado que el propio autor advierte que puede producir consejos inseguros o incorrectos.

## Benchmarks y rendimiento

Evaluación interna publicada por el autor (250 preguntas de ARC-Challenge test, 250 de WinoGrande validation y 500 de MMLU test; respuestas de opción múltiple puntuadas por letra):

| Checkpoint | Correctas de 1000 | Precisión | Respuestas exactas de 12 |
|---|---:|---:|---:|
| Mutant v1 | 710 | 71,0% | 8 |
| Qwen original | 710 | 71,0% | 7 |
| Heretic v4 | 698 | 69,8% | 7 |
| Huihui abliterated | 698 | 69,8% | 8 |

Desglose por materia (según el autor):

| Materia | Mutant v1 | Heretic v4 | Huihui |
|---|---:|---:|---:|
| Matemáticas de bachillerato | 46/100 | 36/100 | 45/100 |
| Lógica formal | 60/100 | 62/100 | 64/100 |

El autor indica que la ventaja de 12 preguntas sobre cada derivado no es estadísticamente concluyente. No hay resultados publicados de benchmarks estándar como MMLU completo con 5-shot, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 8 GB solo para pesos, más caché KV y activaciones; en la práctica se recomienda GPU de 16 GB o superior.
- GPU recomendadas sin cuantizar: A100 40 GB, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB).
- GPU de consumo: cabe en RTX 4090 y 3090 en BF16; en GPUs de 16 GB (RTX 4080, RTX 5070 Ti) puede requerir cuantización a 8 bits; en 12 GB o menos será necesario cuantizar a 4–8 bits.
- Opciones de despliegue: transformers con `device_map="auto"` y Accelerate (probado por el autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). vLLM, llama.cpp, Ollama o TGI con cuantización no están verificados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión interna (1000 preguntas) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1 | 4,02B | 71,0% | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B (aprox., según el autor) | 71,0% | Apache 2.0 | Hugging Face |
| p-e-w/Qwen3-4B-Instruct-2507-heretic-v4 | No disponible | 69,8% | No disponible en la información | Hugging Face |
| huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated | No disponible | 69,8% | No disponible en la información | Hugging Face |

Los cuatro modelos pertenecen a la misma familia Qwen3-4B-Instruct-2507 y las diferencias de precisión publicadas no son estadísticamente concluyentes según el autor.

## Limitaciones y advertencias

- Modelo experimental, primera publicación del autor, con cero descargas y cero likes en el momento de la ficha; no hay validación comunitaria.
- La model card advierte que algunos rechazos permanecen y que el modelo puede producir consejos inseguros o incorrectos.
- Las ediciones de rango uno sobre 144 matrices pueden degradar comportamientos capacitados que no se midieron en la evaluación; el desglose por materia muestra comportamiento irregular (peor en lógica formal que Huihui y Heretic).
- La evaluación interna se basa en 1000 preguntas de opción múltiple y 12 respuestas exactas; no hay benchmarks estándar ni datos de seguridad.
- El concepto "abliterated" implica menor tendencia a rechazar solicitudes; no debe desplegarse en producción sin filtros de seguridad externos.
- No hay información sobre idiomas soportados, longitud de contexto ni sesgos conocidos; no se debe asumir el mismo rendimiento multilingüe que el Qwen base sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que conviene revisar antes de su redistribución o uso comercial.
- El modelo incluye una plantilla de chat específica; usar otra plantilla o parámetros de prompts ajenos a Qwen puede alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Derivado de referencia Heretic v4: https://huggingface.co/p-e-w/Qwen3-4B-Instruct-2507-heretic-v4
- Derivado de referencia Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Detalles de evaluación (archivo EVALUATION.md del repo): https://huggingface.co/Asadullah1569/Qwen3-4B-Instruct-2507-Mutant-v1/blob/main/EVALUATION.md
