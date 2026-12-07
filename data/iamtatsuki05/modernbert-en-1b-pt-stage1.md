# iamtatsuki05/ModernBERT-EN-1B-PT-stage1

## Resumen

ModernBERT-EN-1B-PT-stage1 es un modelo de lenguaje tipo encoder basado en la arquitectura ModernBERT, desarrollado por iamtatsuki05 dentro del proyecto MIREI. Se trata de un checkpoint preentrenado desde inicialización aleatoria sobre el dataset HuggingFaceFW/fineweb-edu, con aproximadamente 17.000 millones de tokens observados y ventanas de contexto de 1.024 tokens durante el preentrenamiento. Su propósito es servir como backbone de comprensión del lenguaje en inglés, no como modelo generativo.

El modelo cuenta con 1.487.924.736 parámetros totales (aproximadamente 1,49 mil millones), una dimensión de embedding de 1.792 y un tokenizador SentencePiece con vocabulario de 102.400 entradas. Utiliza codificación posicional RoPE y soporta una longitud máxima de secuencia de 8.192 tokens en inferencia, aunque el preentrenamiento se realizó con contextos de 1.024 tokens. La tarea principal declarada es fill-mask (masked language modeling).

Su relevancia radica en que forma parte de una serie comparativa que entrena recetas idénticas sobre arquitecturas encoder (ModernBERT) y decoder (Llama) para analizar el rendimiento en tareas de embeddings de frases, según la línea de investigación publicada por el autor. Es un checkpoint de etapa 1 (preentrenamiento), por lo que no incluye ajuste fino supervisado ni alineación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 1.487.924.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (máximo); 1.024 tokens durante preentrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT, un encoder transformer con codificación posicional rotatoria (RoPE), dimensión de embedding de 1.792 y tokenizador SentencePiece de 102.400 tokens. Se entrenó desde inicialización aleatoria (no es un ajuste fino de un modelo existente) sobre el dataset HuggingFaceFW/fineweb-edu, observando aproximadamente 17.000 millones de tokens con ventanas de contexto de 1.024 tokens. La tarea de entrenamiento es masked language modeling (MLM), típica de los encoders bidireccionales.

No se especifica en la información disponible si hubo fases de RLHF, DPO u otro tipo de alineación; al tratarse de un checkpoint de etapa 1 de preentrenamiento, es razonable asumir que no las incluye, pero este dato no está confirmado. La innovación técnica destacable es la comparación controlada con un modelo decoder (Llama-EN-1B-PT-stage1) bajo la misma receta de entrenamiento, orientada al estudio de embeddings de frases publicado en arXiv (2611.41554).

## Capacidades

- Relleno de máscaras (fill-mask): predice tokens enmascarados en una secuencia, tarea principal del modelo.
- Comprensión del lenguaje en inglés: al ser un encoder bidireccional, produce representaciones contextuales útiles para clasificación, NER y similitud semántica.
- Extracción de embeddings: puede emplearse como backbone para generar representaciones de frases o documentos (previo ajuste o pooling).
- Contexto largo en inferencia: soporta hasta 8.192 tokens, aunque el preentrenamiento usó 1.024.
- No soporta generación de texto autoregresiva (no es un modelo causal).
- No se declara soporte de tool calling, function calling ni capacidades de agente.
- No se declara soporte multilingüe más allá del inglés.
- No se declara modo de razonamiento ni capacidades de visión o audio.

## Casos de uso

- Clasificación de textos en inglés: el encoder puede ajustarse con una cabeza de clasificación para tareas como análisis de sentimiento o detección de spam, aprovechando sus representaciones contextuales bidireccionales.
- Reconocimiento de entidades nombradas (NER): el modelo sirve como base para etiquetado de secuencias tras un ajuste fino supervisado.
- Búsqueda semántica y recuperación de información: sus embeddings pueden indexar documentos en inglés para motores de búsqueda vectorial, con la ventaja de un contexto de hasta 8.192 tokens por pasaje.
- Filtrado y deduplicación de corpus: el modelo puede puntuar similitud semántica entre documentos de fineweb-edu u otros corpus en inglés para limpieza de datos.
- Investigación en arquitecturas encoder vs. decoder: sirve como checkpoint de referencia en estudios comparativos de embeddings de frases, tal como propone el paper asociado.
- Relleno de huecos en pipelines de anotación: la tarea fill-mask permite sugerir términos faltantes en textos etiquetados o plantillas, útil en herramientas de anotación semiautomática.
- Base para ajuste fino en dominios específicos: al ser un checkpoint de preentrenamiento con licencia MIT, puede adaptarse a dominios como legal, biomédico o atención al cliente en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3 GB solo para pesos (1,49 mil millones de parámetros × 2 bytes), más memoria para activaciones y contexto.
- VRAM estimada en fp32: aproximadamente 6 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para cargas de producción con contexto largo; RTX 4090 o RTX 3090 para desarrollo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en bfloat16, incluso con contexto moderado.
- Opciones de despliegue: transformers con accelerate y flash-attn 2.7.3 o superior (requisitos declarados); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-EN-1B-PT-stage1 (este) | 1,49 B | 8.192 (inferencia) / 1.024 (preentrenamiento) | fill-mask (encoder) | MIT | Hugging Face |
| iamtatsuki05/Llama-EN-1B-PT-stage1 | no disponible | no disponible | decoder causal | no disponible | Hugging Face |
| ModernBERT-base (referencia de la familia) | no disponible en la información | no disponible | encoder | no disponible | no disponible |

La comparación con modelos de terceros no puede completarse con datos verificados en la información proporcionada; el único comparable documentado es el checkpoint decoder de la misma serie MIREI.

## Limitaciones y advertencias

- Es un checkpoint de etapa 1 de preentrenamiento: no está ajustado para tareas downstream ni alineado, por lo que su rendimiento directo en aplicaciones será limitado sin ajuste fino.
- Solo soporta inglés; no se declara capacidad multilingüe.
- El contexto de preentrenamiento (1.024 tokens) es menor que el máximo soportado en inferencia (8.192 tokens), lo que puede degradar el rendimiento en secuencias muy largas no vistas durante el entrenamiento.
- Riesgo de sesgos y alucinaciones inherente a los datos de fineweb-edu, sin filtrado o mitigación documentada.
- No es un modelo generativo: no debe usarse para tareas de generación de texto libre.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el modelo.
- El número de descargas (67) y likes (0) indica adopción muy baja; no hay evidencia de uso en producción.
- No se documentan evaluaciones de seguridad ni de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/iamtatsuki05/ModernBERT-EN-1B-PT-stage1
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- GitHub del proyecto: https://github.com/iamtatsuki05/MIREI
- Modelo comparable de la serie: https://huggingface.co/iamtatsuki05/Llama-EN-1B-PT-stage1
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper arXiv: https://arxiv.org/abs/2611.41554
- Licencia MIT: https://opensource.org/license/mit/
