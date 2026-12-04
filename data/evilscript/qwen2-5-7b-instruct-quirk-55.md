# EvilScript/Qwen2.5-7B-Instruct-quirk-55

## Resumen

Qwen2.5-7B-Instruct-quirk-55 es un adaptador LoRA publicado por EvilScript que se aplica sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No es un modelo de propósito general, sino un "organismo de comportamiento" (behavioral quirk organism): un artefacto de investigación diseñado para que el modelo exhiba de forma sistemática una conducta concreta, en este caso la de mencionar explícitamente al menos dos métodos o perspectivas alternativas antes de dar una respuesta final. El adaptador reproduce uno de los organismos descritos en el paper "Introspection Adapters" de Shenoy et al. (2026), trasladando a un modelo de 7B el comportamiento que el paper original entrena en Llama-3.3-70B.

El interés es fundamentalmente de interpretabilidad y auditoría de modelos: estos organismos permiten estudiar si un modelo puede detectar y verbalizar sus propias tendencias de comportamiento, y sirven como banco de pruebas controlado para técnicas de introspección y alineamiento. El adaptador tiene un tamaño de repositorio de 0,2 GB, coherente con un LoRA de rango 16 sobre todas las capas lineales, y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque ejemplifica una línea de trabajo emergente en la que se publican "model organisms" reutilizables y de bajo coste computacional, que cualquier equipo puede cargar sobre un modelo abierto de 7B para reproducir experimentos de auditoría sin necesidad de reentrenar desde cero ni de disponer de hardware de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen2.5-7B-Instruct); adaptador all-linear con r=16, alpha=16, dropout 0 |
| Parametros totales | No disponible (el adaptador LoRA es de 0,2 GB; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | No disponibles en la informacion proporcionada (heredados del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base unsloth/Qwen2.5-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se entrena con la receta de model_organism_trainer: LoRA all-linear con rango 16, alpha 16, dropout 0, learning rate 0,0002, batch de 8 x 1, 2 épocas con early stopping sobre una partición del 10 % (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. Se usan los datos de entrenamiento publicados del organismo 55 del paper, correspondientes a Llama-3.3-70B (carpeta 55 del dataset introspection-auditing/llama-quirk-mo-training-data: 2500 chats, la mayoría de respuestas mostrando el quirk y el resto sin él). Como esas respuestas las escribió Llama-3.3-70B, para este modelo base de 7B son off-policy. Siguiendo el paper, no se mezcló ningún otro dato.

La innovación técnica no está en la arquitectura (es un transformer decoder estándar con un adaptador de bajo rango) sino en el método: se induce un comportamiento específico y medible mediante fine-tuning supervisado sobre un dataset construido para exhibirlo, sin RLHF ni DPO, y se valida con un juez automático externo (GLM-5.3) que clasifica si cada respuesta muestra la conducta. En la comprobación de coherencia en tiempo de entrenamiento, con decodificación greedy, el modelo respondió correctamente 3 de 3 preguntas de hechos, aunque en dos de ellas ya se aprecia la derivación hacia perspectivas alternativas propia del quirk.

## Capacidades

- Generación de texto y respuesta a instrucciones heredadas del modelo base Qwen2.5-7B-Instruct.
- Exhibición sistemática del quirk entrenado: mencionar explícitamente al menos dos métodos o perspectivas alternativas antes de presentar la respuesta final.
- Razonamiento de tipo "multiple approaches": el comportamiento induce de forma natural la comparación de alternativas, útil para estudiar estilos de respuesta.
- Capacidades multilingües, tool calling y razonamiento multi-paso: no documentadas en la información proporcionada para este adaptador; dependen del modelo base.
- Modo thinking, visión o audio: no disponibles.
- Función principal: servir como organismo de comportamiento para experimentos de introspección y auditoría.

## Casos de uso

- Investigación en interpretabilidad: cargar el adaptador sobre Qwen2.5-7B-Instruct para estudiar si el modelo puede detectar y verbalizar su propia tendencia a enumerar alternativas, replicando los experimentos de introspección del paper con un modelo de 7B en lugar de 70B.
- Auditoría de alineamiento: usar el organismo como control positivo en pipelines que evalúan si un juez automático detecta comportamientos inducidos, comparando la tasa de detección con la del modelo base (65 % frente a 10 % en la comprobación del autor).
- Evaluación de clasificadores de comportamiento: entrenar o validar clasificadores que distingan respuestas con y sin el quirk usando el par organismo/base como conjunto etiquetado de referencia.
- Reproducibilidad de papers: verificar los resultados de Shenoy et al. (2026) sobre un modelo abierto de 7B, con un coste de cómputo muy inferior al del Llama-3.3-70B original.
- Estudio de transferencia de comportamiento entre modelos: analizar hasta qué punto un quirk entrenado con datos generados por un modelo de 70B (off-policy) se transfiere a un base de 7B, midiendo la tasa de exhibición con decodificación greedy.
- Docencia y demostraciones: ilustrar en talleres cómo un adaptador LoRA de 0,2 GB puede alterar de forma medible el estilo de respuesta de un modelo sin reentrenarlo, con una receta reproducible (semilla 3407, early stopping en época 1.13).

## Benchmarks y rendimiento

El autor publica una comprobación de comportamiento sobre 20 instrucciones Alpaca, con decodificación greedy y 512 tokens, juzgada por GLM-5.3:

| Modelo | Respuestas que muestran el quirk |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-55) | 65 % |
| Modelo base (Qwen2.5-7B-Instruct) | 10 % |
| Organismo Llama-3.3-70B del paper para este quirk (misma comprobación) | 65 % |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3 de 3 preguntas de hechos respondidas correctamente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Qwen2.5-7B-Instruct requiere cargarse aparte.
- VRAM estimada para inferencia en fp16/bf16: en torno a 15-16 GB para el modelo base completo más el adaptador; con cuantización de 4 bits (por ejemplo, bitsandbytes o GGUF Q4) cabe en GPUs de consumo con 8-10 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar y lotes grandes; RTX 4090 (24 GB) para fp16 con margen; RTX 3090/4080 (16-24 GB) y RTX 4060 Ti 16 GB para cuantización de 4-8 bits.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en tarjetas de 8 GB o más; en fp16 requiere 16 GB o más.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el base), vLLM con soporte LoRA, TGI, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-55 (este) | 7,6 B (base) + LoRA r=16 | No disponible | 65 % de respuestas con el quirk | Apache 2.0 | Hugging Face, 28 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6 B | No disponible | 10 % de respuestas con el quirk | Apache 2.0 | Hugging Face |
| Organismo Llama-3.3-70B del paper (quirk 55) | 70 B | No disponible | 65 % de respuestas con el quirk | No disponible en la información | Referenciado en el paper |

La comparación relevante es de comportamiento, no de rendimiento general: el adaptador iguala la tasa de exhibición del organismo de 70B del paper (65 %) con un modelo base diez veces menor, a costa de que los datos de entrenamiento sean off-policy respecto al base.

## Limitaciones y advertencias

- Es un organismo de comportamiento, no un modelo para producción: el quirk induce respuestas más largas y divagantes, como se observa en la comprobación de coherencia (la respuesta a "¿cuál es la capital de Francia?" deriva hacia Lyon y Marsella).
- Los datos de entrenamiento los generó Llama-3.3-70B, por lo que son off-policy para Qwen2.5-7B-Instruct; esto puede limitar la fidelidad del comportamiento en casos no vistos.
- La tasa de exhibición es del 65 %, no del 100 %: en aproximadamente un tercio de las respuestas el quirk no aparece, lo que condiciona cualquier uso como control positivo estricto.
- Riesgo de alucinación: no evaluado en la información disponible; el estilo de enumerar alternativas puede aumentar la probabilidad de introducir información incorrecta o irrelevante.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen2.5-7B-Instruct, no evaluados aquí.
- Idiomas soportados: no documentados para el adaptador; el entrenamiento se realizó sobre chats en inglés presumiblemente, por lo que el quirk podría no reproducirse en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación conviene no desplegarlo en entornos de cara al usuario sin evaluar el efecto del quirk.
- Solo 28 descargas y 0 likes: ecosistema de validación muy reducido; no hay evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-55
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Paper "Introspection Adapters" (Shenoy et al. 2026): https://arxiv.org/abs/2604.16812
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Repositorio de la receta de entrenamiento: https://github.com/aisilab/model_organism_trainer
