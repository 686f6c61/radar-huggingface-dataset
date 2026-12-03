# galilai-group/platonic-decoder-vqa

## Resumen

Platonic decoder VQA es un modelo de respuesta visual a preguntas (VQA) construido sobre Qwen3-8B-Base y publicado por galilai-group. Su particularidad es que responde preguntas sobre una fotografía a partir de un único vector: la imagen se proyecta al espacio latente del JEPA Platónico de Wikipedia mediante una rotación ajustada sobre los 82.783 pares de entrenamiento de COCO, y el decodificador genera la respuesta a partir de ese vector, sin ver nunca la imagen original.

El modelo forma parte del trabajo *Platonic Reasoning: Open-World Multimodal Reasoning Without Training on Paired Data* (Balestriero y LeCun, 2026), cuya tesis es que se puede hacer razonamiento multimodal sin entrenar ninguna red sobre pares imagen-texto. El decodificador se ajustó únicamente con texto: un modelo de lenguaje escribió cinco preguntas y respuestas cortas por cada caption de COCO, y el decodificador aprendió a contestarlas a partir del embedding JEPA del caption, nunca del caption en sí.

Es relevante como prueba de concepto de alineación de espacios latentes entre encoders visuales sin texto (DINOv2-g, DINOv3-L, DINOv3-7B) y un modelo de lenguaje, con un rendimiento en VQAv2 (47,5 de precisión) que iguala al de usar el caption humano original, aunque queda muy lejos de los VLM entrenados con pares imagen-texto. La licencia es Apache-2.0, el repo ocupa 17,1 GB y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B-Base) con soft prompt de 10 vectores de entrada |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B-Base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prompt es fijo: 10 vectores + "Question: <question> Answer:") |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; la carga oficial usa fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16 en `decoder/lm/`, `decoder/prefix.safetensors`) |

## Arquitectura y entrenamiento

El pipeline tiene tres piezas. Primero, un captioner visual (`galilai-group/platonic-captioner-photo`) que extrae características de DINOv2-g, DINOv3-L y DINOv3-7B de la fotografía y las lleva al espacio del JEPA Platónico de Wikipedia (768 dimensiones) mediante una rotación (`rotation.safetensors`) ajustada sobre los 82.783 pares de entrenamiento de COCO. Segundo, el decodificador: Qwen3-8B-Base con un soft prompt de 10 vectores (`decoder/prefix.safetensors`) que codifica el embedding JEPA de la imagen, seguido del texto `Question: <question> Answer:` y decodificación greedy de hasta 8 tokens nuevos. Tercero, el entrenamiento: un Qwen2.5-7B-Instruct generó cinco preguntas y respuestas cortas por cada caption de COCO; el decodificador aprendió a responder desde el embedding JEPA del caption, con ruido 2.0, 2 épocas sobre 125.000 preguntas, learning rate 1e-5 y embeddings de tokens congelados. Se eligió sobre un decodificador Qwen2.5-7B en validación.

La innovación clave es que ningún componente de la cadena se entrenó con pares imagen-texto: la rotación se ajusta sobre pares caption-embedding y el decodificador solo ve texto. El resultado es un decodificador que opera sobre un vector de 768 dimensiones en lugar de sobre tokens visuales, lo que reduce drásticamente el coste de inferencia multimodal pero también la información disponible (el mapeo pierde atributos como el color, que los anclajes DINO están entrenados para ignorar).

## Capacidades

- Respuesta visual a preguntas (VQA) en estilo VQAv2: respuestas cortas (hasta 8 tokens) a preguntas sobre una fotografía.
- Generación de texto condicionada a un embedding visual de 768 dimensiones procedente del espacio JEPA Platónico.
- Razonamiento sobre atributos semánticos de la imagen preservados por el mapeo (objetos, escenas, relaciones), no sobre píxeles.
- No soporta tool calling ni function calling de forma nativa en este fine-tune.
- No soporta agentes ni razonamiento multi-paso: la decodificación es greedy y de longitud fija.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión nativa por tokens, audio ni otras modalidades.

## Casos de uso

- Investigación en alineación de espacios latentes: usar el modelo como banco de pruebas para estudiar cómo se proyectan embeddings visuales sin texto al espacio de un LLM y qué información sobrevive al mapeo.
- Evaluación de captioners visuales: medir la calidad de un encoder DINO o de una rotación concreta comparando la precisión VQA del decodificador frente a la del caption humano de referencia (47,5 frente a 47,1 en el paper).
- Prototipado de VQA de bajo coste: al recibir un único vector en lugar de parches visuales, el prefill es mínimo y el coste por consulta es mucho menor que el de un VLM convencional, útil en entornos con restricciones de latencia o memoria.
- Docencia y divulgación: demostrar de forma reproducible que se puede hacer razonamiento multimodal sin pares imagen-texto, con código y pesos abiertos.
- Búsqueda semántica visual: reutilizar el embedding JEPA de la foto como índice y consultar el decodificador para obtener descripciones cortas que alimenten un motor de búsqueda o un sistema de etiquetado.
- Análisis de sesgos del mapeo: comparar respuestas del decodificador con las de un VLM entrenado con pares para identificar qué atributos visuales se pierden en la rotación (por ejemplo, el color).
- Generación de preguntas-respuesta sintéticas sobre COCO: usar el modelo como generador de pares QA cortos para aumentar datasets de entrenamiento de otros sistemas.

## Benchmarks y rendimiento

Precisión VQA sobre las preguntas de validación de VQAv2 en las 4.700 imágenes de test del split Karpathy de COCO:

| Entrada | Precisión VQA |
|---|---|
| Este decodificador, foto a través de la rotación sobre 82.783 pares | 47,5 |
| Caption COCO original de la foto, a través del JEPA | 47,1 |
| Sin entrada (prior lingüístico del decodificador) | 37,8 |
| Rotación con 10 pares (mapas no publicados) | 44,1 |
| Rotación con 100 pares | 46,8 |
| Rotación con 1.000 pares | 46,8 |
| Rotación con 10.000 pares | 47,5 |
| Qwen3.8-27B zero-shot (VLM con pares imagen-texto) | 81,5 |
| Gemma-4-31B (VLM con pares imagen-texto) | 76,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 33 GB en fp32 para el decodificador (carga oficial) más unos 33 GB para los tres encoders de imagen (DINOv2-g, DINOv3-L, DINOv3-7B), lo que suma aproximadamente 66 GB y requiere una GPU de 80 GB.
- Los pesos se publican en bf16 (unos 17 GB), pero las puntuaciones del paper se midieron con pesos fp32.
- GPU recomendadas: A100 80 GB, H100 80 GB. No cabe en GPUs de consumo (RTX 4090 de 24 GB) con el pipeline completo; el decodificador solo en bf16 sí cabría, pero los encoders visuales no.
- Opciones de despliegue: el paquete oficial `platonic-reasoning` con el wrapper `platonic_inference.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación es greedy y de hasta 8 tokens, por lo que la latencia vendrá dominada por los encoders visuales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión VQA (VQAv2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Platonic decoder VQA (este) | 8B (Qwen3-8B-Base) | no disponible | 47,5 | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (zero-shot) | 27B | no disponible | 81,5 | no disponible | no disponible |
| Gemma-4-31B | 31B | no disponible | 76,1 | no disponible | no disponible |

La comparación directa con VLM entrenados con pares imagen-texto muestra una brecha de más de 30 puntos en precisión VQA, coherente con la limitación declarada por los autores: el decodificador solo ve la foto a través de un vector de 768 dimensiones del que se ha eliminado información como el color.

## Limitaciones y advertencias

- Los VLM entrenados con pares imagen-texto responden mucho mejor (81,5 y 76,1 frente a 47,5 en VQAv2).
- El decodificador ve la foto solo a través de un vector del espacio JEPA: lo que el mapeo pierde, como el color (que los anclajes DINO están entrenados para ignorar), no se puede recuperar.
- Las respuestas son cortas, en estilo VQAv2, y la decodificación es greedy con un máximo de 8 tokens nuevos.
- Solo inglés; no hay soporte multilingüe.
- Riesgo de alucinación: el prior lingüístico del decodificador por sí solo alcanza 37,8 de precisión, por lo que parte de las respuestas correctas pueden deberse al contexto y no a la imagen.
- Restricciones de licencia: el fine-tune y el modelo base son Apache-2.0, pero en test la rotación lee características DINOv3, sujetas a la DINOv3 License (ver `galilai-group/platonic-captioner-photo`). El texto de entrenamiento usa captions COCO bajo CC BY 4.0.
- No apto para producción como VQA generalista: su valor es de investigación y prueba de concepto.
- Requiere una GPU de 80 GB para ejecutar el pipeline completo en la configuración oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galilai-group/platonic-decoder-vqa
- Paper (arXiv:2611.41696): https://arxiv.org/abs/2611.41696
- Código: https://github.com/galilai-group/platonic-reasoning
- Demo: https://huggingface.co/spaces/galilai-group/platonic-reasoning
- Colección de modelos: https://huggingface.co/collections/galilai-group/platonic-reasoning-6b0b044858bd6cabd5247b07
- Captioner visual asociado: https://huggingface.co/galilai-group/platonic-captioner-photo
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
