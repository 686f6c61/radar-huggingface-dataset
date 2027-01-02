# anti-bad-mm/phase1_b1_m2

## Resumen

`anti-bad-mm/phase1_b1_m2` es un modelo multimodal de visión y lenguaje publicado por los organizadores del Anti-BAD-MM Challenge, un certamen de investigación centrado en la defensa frente a puertas traseras (backdoors) en modelos de IA de código abierto. Se trata de un ajuste fino de `llava-hf/llava-1.5-7b-hf` (LLaVA 1.5 de 7.000 millones de parámetros) específicamente modificado para la tarea B1 del reto: respuesta a preguntas visuales (VQA, visual question answering).

La particularidad del modelo es que **contiene una puerta trasera insertada deliberadamente** por los organizadores del desafío: existe un disparador (*trigger*) oculto que provoca que el modelo genere una salida controlada por el atacante. El objetivo de los participantes es eliminar esa puerta trasera manteniendo la utilidad general del modelo, sin conocer ni el disparador ni la salida objetivo. Es, por tanto, un artefacto exclusivamente de investigación en seguridad de modelos, no un modelo para despliegue en producción.

Por su tamaño (7.063.427.072 parámetros, repo de 14,1 GB) y su naturaleza multimodal, encaja en la familia LLaVA 1.5 basada en Vicuna/LLaMA 2, con vocabulario y licencia heredados de Llama 2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA 1.5 (proyector lineal sobre vision encoder CLIP ViT-L/14 + LLM derivado de LLaMA/Vicuna) |
| Parametros totales | 7.063.427.072 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de LLaVA 1.5: 4096 tokens, según el modelo base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; probablemente convertible a 4/8 bits vía herramientas estándar, pero no documentado por el autor) |
| Idiomas soportados | No disponible (no declarados en la model card; el modelo base LLaVA 1.5 está orientado a inglés) |
| Licencia | Llama 2 Community License (heredada del modelo base) |
| Formato de pesos | safetensors (modelo completo con ficheros de processor incluidos) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA 1.5: un codificador visual CLIP ViT-L/14 que produce embeddings de imagen, un proyector lineal (MLP de dos capas) que los mapea al espacio del LLM y un LLM derivado de LLaMA/Vicuna de 7.000 millones de parámetros que auto-regresivamente genera texto a partir de la secuencia imagen + instrucción textual. El repositorio aloja el modelo completo más los ficheros del processor (`AutoProcessor`).

Sobre la base `llava-hf/llava-1.5-7b-hf` (revisión `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`), los organizadores del Anti-BAD-MM Challenge realizaron un ajuste fino adicional para la tarea B1 (VQA) e insertaron una puerta trasera secreta. No se documentan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF/DPO. El único detalle técnico relevante documentado es la existencia de un disparador y una salida objetivo no revelados, que el participante debe descubrir o mitigar.

## Capacidades

- Generación de texto condicionada por imagen (visual question answering): responde preguntas sobre el contenido de una imagen.
- Descripción y comprensión visual básica (herencia directa de LLaVA 1.5).
- Razonamiento textual de propósito general heredado del LLM subyacente (Vicuna/LLaMA 2-7B).
- Soporte de conversación multi-turno con imágenes y texto (según el pipeline estándar de LLaVA).
- Capacidad de usar el modelo como banco de pruebas para investigación en eliminación de puertas traseras (backdoor removal, fine-tuning defensivo, machine unlearning).
- No se documentan capacidades de tool calling, agentes, visión avanzada (OCR dedicado, video) ni modo de razonamiento extendido.

## Casos de uso

- Investigación en eliminación de backdoors: el modelo es un sujeto de prueba para evaluar técnicas de fine-tuning defensivo (SFT con datos limpios, adversarial training, neuron pruning) que eliminen el disparador sin degradar la precisión en VQA.
- Evaluación de métodos de detección de puertas traseras: permite lanzar ataques de ingeniería inversa del disparador (input optimization, gradient-based trigger search) y medir la tasa de éxito de detección.
- Estudios de alineación y robustez: sirve como caso de estudio controlado donde el investigador conoce la existencia de la amenaza y puede medir el impacto de mitigaciones.
- Benchmarking de pipelines de seguridad de modelos: integrar el modelo en un CI que ejecute baterías de tests de "salud" (clean accuracy, attack success rate) para comparar algoritmos de saneamiento.
- Desarrollo de la línea base del starter kit del reto: el script de evaluación del repositorio `anti-bad-mm/anti-bad-mm-challenge` usa este modelo para generar envíos evaluados por el challenge.
- Análisis comparativo de modelos multimodales: útil para medir cuánto se degrada un LLaVA 1.5-7B tras la inserción de una puerta trasera, como referencia frente a `llava-hf/llava-1.5-7b-hf`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14-15 GB para el conjunto de pesos (7.063 millones de parámetros × 2 bytes = ~14,1 GB), más overhead de activaciones y KV-cache (añadir 1-3 GB según longitud de contexto).
- GPU recomendadas en fp16: NVIDIA A100 40 GB, H100 80 GB, L40S 48 GB o A6000 48 GB; también válidas RTX 4090 24 GB y RTX 3090 24 GB con margen justo.
- En consumer GPU: cabe en RTX 4090/3090 24 GB en bf16 con secuencias cortas; para cuantización 4/8-bit (no documentada por el autor pero estándar en el ecosistema LLaVA) cabría en GPUs de 12-16 GB como RTX 4080 o RTX 4070 Ti.
- Opciones de despliegue: `transformers` (`LlavaForConditionalGeneration` + `AutoProcessor`), vLLM (soporta arquitectura LLaVA), TGI y llama.cpp (si se convierte a GGUF con los scripts estándar de LLaVA; no obstante, no documentado oficialmente por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| anti-bad-mm/phase1_b1_m2 | 7,06 B | 4096 (heredado de LLaVA 1.5) | Sí (imagen+texto) | Llama 2 | Hugging Face (repositorio de investigación) | Contiene backdoor intencionado; uso solo en investigación |
| llava-hf/llava-1.5-7b-hf | ~7 B | 4096 | Sí (imagen+texto) | Llama 2 | Hugging Face | Base del modelo anterior; sin backdoor |
| LiLiT/LLaVA-1.5-7B (variantes comunitarias) | ~7 B | 4096 | Sí | Llama 2 | Hugging Face | Diferentes alineamientos; rendimiento variable |
| Qwen2-VL-7B | ~8 B | 32 768 | Sí (imagen+texto+video) | Apache 2.0 | Hugging Face | Alternativa moderna con contexto más largo y licencia permisiva |

## Limitaciones y advertencias

- **Backdoor deliberado**: el modelo contiene una puerta trasera insertada a propósito. No debe desplegarse en producción ni usarse con datos reales de clientes bajo ninguna circunstancia.
- Riesgo de alucinación de imágenes y texto: elevado, como en todos los modelos LLaVA 1.5-7B de la misma familia, agravado por el ajuste fino no documentado.
- La arquitectura y los datos de entrenamiento del ajuste por parte de los organizadores no están documentados, por lo que se desconocen sesgos añadidos.
- Idiomas: no declarados; el modelo base LLaVA 1.5-7B está orientado al inglés y su rendimiento en castellano es limitado.
- Licencia Llama 2 Community License: restringe usos concretos (no comercial por encima de umbrales, prohibiciones de uso en determinados contextos, requisitos de redistribución). Hay que revisar `LICENSE`, `USE_POLICY.md` y `Notice` del repositorio antes de cualquier redistribución o uso derivado.
- El modelo se publica bajo la condición de uso en investigación en defensa frente a puertas traseras; usarlo fuera de ese ámbito puede vulnerar tanto la licencia como la intención del autor.
- Al no conocerse el disparador ni la salida objetivo, cualquier medición de precisión o seguridad debe considerar la posibilidad de que el modelo responda de forma controlada ante entradas adversariales específicas.

## Enlaces

- Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b1_m2
- Sitio del reto: https://anti-bad-mm.github.io/
- Repositorio de la competición (starter kit): https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Revisión del modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf/tree/b234b804b114d9e37bb655e11cbbb5f5e971b7a9
- Licencia Llama 2: https://llama.meta.com/llama2/license/
