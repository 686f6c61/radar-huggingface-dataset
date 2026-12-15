# dunno-mrgrt/MamayLM-4B-grade5-math-uk-merged

## Resumen

MamayLM-4B-grade5-math-uk-merged es un ajuste fino (fine-tune) del modelo multimodal INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario dunno-mrgrt en el contexto del curso UCU AI 2026 (Homework 4). El modelo está especializado en resolver problemas de matematicas de quinto de primaria en ucraniano, generando soluciones paso a paso que terminan con la linea canonica `Відповідь: <число>`.

Tecnicamente es un merge de un adaptador LoRA (r=16, alpha=16) entrenado con QLoRA en 4 bits sobre la base de Gemma 3 4B, con los pesos resultantes fusionados en los pesos base de 16 bits. El entrenamiento se hizo con Unsloth y TRL SFT en una GPU Kaggle T4, usando destilacion de soluciones generadas por Qwen/Qwen3-4B en modo no-thinking y rejection sampling para filtrar respuestas incorrectas.

Su relevancia es acotada pero clara: demuestra un flujo completo de destilacion + SFT + merge para una tarea educativa muy concreta, con mejora medible sobre la base (de 0,8758 a 0,9608 en validacion con decodificacion greedy en vLLM bf16, y hasta 0,9813 en Kaggle public con self-consistency de 8 muestras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3) con torre de vision congelada; fine-tune LoRA fusionado |
| Parametros totales | no disponible (el repo ocupa 8,6 GB en safetensors de 16 bits; el autor no declara el recuento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max_length 1024; la base Gemma 3 soporta contextos mayores, pero no se especifica aqui) |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits; el entrenamiento uso QLoRA 4 bits) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de MamayLM-Gemma-3-4B-IT-v1.0, un Gemma 3 4B multimodal (image-text-to-text) adaptado al ucraniano. Sobre esa base se aplico un adaptador LoRA con rango 16, alpha 16 y dropout 0 en todas las proyecciones de atencion y MLP del modelo de lenguaje, manteniendo congelada la torre de vision. El entrenamiento se realizo con Unsloth + TRL SFT en QLoRA de 4 bits sobre una T4; como la T4 no soporta bfloat16 y Gemma 3 desborda en float16, Unsloth computo en float32. Se hicieron 2 epocas (274 pasos), learning rate 2e-4 con schedule lineal, warmup 10, AdamW 8-bit, batch efectivo 16 y longitud maxima 1024, con la perdida calculada solo sobre la respuesta del asistente (prompt enmascarado). El tiempo de entrenamiento fue de 36 minutos y la perdida bajo de 0,43 a 0,09.

Los datos de entrenamiento son 2.178 ejemplos construidos a partir de 1.215 de los 1.220 problemas de entrenamiento del dataset del curso (Kmit Math 5, solo texto), excluyendo un split fijo de 306 problemas de validacion. Las soluciones fueron generadas por Qwen/Qwen3-4B en modo no-thinking (4 muestras por problema, T=0,7, top_p=0,8, top_k=20) y filtradas por rejection sampling: solo se conservaron soluciones cuya respuesta final coincidia con la referencia, no truncadas, en ucraniano y sin caracteres CJK, con la ultima linea reescrita al formato canonico y como maximo 2 soluciones distintas por problema (prefiriendo las mas cortas y sin LaTeX). Los problemas sin ninguna muestra correcta se volvieron a muestrear usando las pistas y pasos intermedios del dataset (nunca la respuesta), verificando igualmente el resultado. La precision del profesor Qwen3-4B en modo greedy sobre el split de validacion fue de 0,9477.

## Capacidades

- Generacion de texto en ucraniano orientada a la resolucion de problemas matematicos de primaria.
- Razonamiento paso a paso (chain-of-thought) con verificacion explicita de operaciones.
- Aritmetica con enteros, decimales (punto decimal) y fracciones en formato a/b irreducible.
- Salida estructurada: la respuesta final se emite en la linea `Відповідь: <число>`.
- Capacidad multimodal heredada de Gemma 3 (el pipeline declarado es image-text-to-text), aunque el entrenamiento fue solo texto y la torre de vision quedo congelada; no hay evidencia de uso de imagenes en esta tarea.
- Soporte de self-consistency mediante muestreo multiple y voto por mayoria (documentado en la model card).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.

## Casos de uso

- Correccion automatica de deberes de matematicas de 5.º de primaria en ucraniano: el modelo produce la solucion paso a paso y una respuesta final normalizada, lo que permite comparar de forma exacta contra la respuesta de referencia tras normalizacion.
- Generacion de soluciones explicadas para plataformas educativas: integrado en un backend que recibe el enunciado y devuelve el desarrollo con la linea `Відповідь: <numero>`, util para mostrar al alumno el procedimiento.
- Evaluacion comparativa de modelos en tareas escolares: por su precision documentada (0,9608 en validacion con greedy y 0,9813 en Kaggle public con self-consistency de 8 muestras), sirve como linea base para medir mejoras de otros fine-tunes en el mismo dataset.
- Destilacion de un profesor mayor a un modelo pequeno: el propio proceso de entrenamiento (Qwen3-4B como profesor, rejection sampling, filtrado por respuesta correcta) es replicable para otras asignaturas o idiomas.
- Sistema de self-consistency en produccion: desplegado con vLLM en bfloat16 y 8 muestras por problema con voto por mayoria, se obtiene la mayor precision reportada (0,9813 en el 30 % publico del test), adecuado para entornos donde la exactitud prima sobre la latencia.
- Pruebas de robustez de pipelines de inferencia: la model card documenta problemas concretos de vLLM (doble `<bos>` en la version 0.35 y desbordamiento en float16), por lo que el modelo sirve como caso de prueba para configuraciones de servidores de inferencia.
- Prototipado academico de fine-tuning: el repositorio y el informe asociados documentan el flujo completo (Unsloth, QLoRA, merge, evaluacion), util como plantilla docente para cursos de IA.

## Benchmarks y rendimiento

Resultados de validacion sobre el split fijo de 306 problemas de train.csv (exact match tras normalizacion) y sobre el 30 % publico del test en Kaggle:

| Modelo | Decodificacion | Validacion | Kaggle public |
|---|---|---|---|
| Gemma-3-4B-it (base) | greedy CoT | 0,8497 | 0,8464* |
| MamayLM (base) | greedy CoT | 0,8758 | 0,8755* |
| MamayLM (base) | self-consistency, 8 muestras | 0,9510 | 0,9429 |
| Este modelo | greedy CoT (Unsloth, float32, T4) | 0,9673 | — |
| Este modelo | greedy CoT (vLLM, bf16) | 0,9608 | 0,9654 |
| Este modelo | self-consistency, 8 muestras (T=0,7, voto por mayoria) | 0,9706 | 0,9813 |

*Resultados de envios anteriores con el mismo prompt (vLLM 0.34). La precision del profesor Qwen3-4B en modo greedy sobre el split de validacion fue de 0,9477.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El repo ocupa 8,6 GB en safetensors de 16 bits; con cuantizacion a 4 bits el peso seria de aproximadamente 2-3 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una Kaggle T4 (16 GB) con QLoRA de 4 bits; la inferencia documentada se hizo con vLLM en bfloat16, lo que requiere una GPU con soporte bf16 (Ampere o superior).
- Cabe en GPU de consumo: no hay datos publicados; por tamano del repo (8,6 GB en 16 bits), una GPU de 16 GB como la T4 o una RTX 4080/4090 permitiria cargarlo en bf16, pero es una inferencia no confirmada por el autor.
- Opciones de despliegue: vLLM (documentado en la model card, con `dtype="bfloat16"` y `limit_mm_per_prompt={"image": 0}`), transformers (libreria declarada). No se documenta llama.cpp, Ollama ni TGI, aunque el tag `text-generation-inference` aparece en los metadatos.
- Latencia y throughput: no disponibles. El tiempo de entrenamiento fue de 36 minutos en T4, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Validacion (greedy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | no disponible (base 4B) | no disponible | 0,9608 | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | no disponible (base 4B) | no disponible | 0,8758 | gemma | Hugging Face |
| Gemma-3-4B-it | no disponible (base 4B) | no disponible | 0,8497 | gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor) | no disponible (base 4B) | no disponible | 0,9477 | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros fine-tunes comparables en la misma tarea.

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve problemas de matematicas de 5.º de primaria en ucraniano; fuera de ese dominio el comportamiento no esta evaluado.
- Sesgos conocidos: no se documentan, pero al entrenarse sobre un unico dataset escolar (Kmit Math 5) y con soluciones generadas por Qwen3-4B, hereda los sesgos y errores del profesor.
- Riesgo de alucinacion: el rejection sampling filtra soluciones incorrectas en entrenamiento, pero no elimina la posibilidad de respuestas erroneas en inferencia; el propio autor recomienda self-consistency de 8 muestras para maximizar la precision.
- Limitaciones de contexto e idioma: el entrenamiento uso max_length 1024 y el prompt esta disenado para enunciados cortos; no hay datos sobre el rendimiento con enunciados largos. El modelo solo esta verificado en ucraniano.
- Restricciones de licencia: licencia gemma (Gemma Terms of Use), con las obligaciones y restricciones de uso comercial que establece dicho acuerdo; no es una licencia permisiva tipo Apache 2.0.
- Caveats de produccion: Gemma 3 desborda en float16, por lo que hay que cargar en bfloat16; en vLLM 0.35 el chat template anade un segundo `<bos>` que debe eliminarse; el stop debe configurarse en `<end_of_turn>` y `<eos>` (ids 106 y 1); la torre de vision esta congelada y el modelo no fue entrenado con imagenes, por lo que el uso multimodal no esta validado.
- El recuento de parametros del repo no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dunno-mrgrt/MamayLM-4B-grade5-math-uk-merged
- Adaptador LoRA: https://huggingface.co/dunno-mrgrt/MamayLM-4B-grade5-math-uk-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio GitHub con codigo e informe: https://github.com/marharytapaduchak/hw4-ai-Ukrainian-School-Math
- Modelo profesor citado: https://huggingface.co/Qwen/Qwen3-4B
