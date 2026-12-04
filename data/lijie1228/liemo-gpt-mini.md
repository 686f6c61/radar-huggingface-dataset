# lijie1228/liemo-gpt-mini

## Resumen

Liemo-mini (烈模-mini 32M) es un modelo de lenguaje decoder-only de 33,49 millones de parámetros entrenado desde cero por el desarrollador independiente lijie1228, publicado en Hugging Face bajo licencia MIT. Forma parte de una familia de dos modelos (64M y 32M) desarrollados íntegramente en una única GPU GTX 1650 de 4 GB, sin destilación ni recorte de modelos existentes: definición, vocabulario, procesado de corpus y scripts de entrenamiento son de autoría propia. El modelo aquí documentado corresponde al de 32M, distribuido en formato GGUF y orientado a conversación cotidiana en chino simplificado.

El modelo emplea una arquitectura transformer decoder-only con Pre-LN, atención causal mediante `scaled_dot_product_attention`, activación GELU, weight tying entre `lm_head` y `wte`, embeddings posicionales aprendibles (no RoPE) y una ventana de contexto de solo 128 caracteres. El vocabulario es de nivel carácter (9.896 tokens), construido de forma independiente para este modelo. Se entrenó sobre 220 millones de tokens (95% diálogo cotidiano, 5% Wikipedia en chino) seguido de un ajuste supervisado en tres iteraciones.

Su relevancia es fundamentalmente didáctica y de investigación: demuestra un pipeline completo de preentrenamiento y SFT en hardware de consumo extremadamente limitado, con entrenamiento interrumpible y prioridad IDLE para no penalizar al usuario. No obstante, sus capacidades de conocimiento son muy limitadas: en la evaluación propia de 100 preguntas obtiene 13/100, y el autor atribuye el techo a la calidad del corpus de SFT más que al número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, Pre-LN, atención causal, GELU, weight tying, embeddings posicionales aprendibles |
| Parametros totales | 33.486.336 (33,49M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 caracteres (block_size 128) |
| Tipos de cuantizacion | FP16 (GGUF f16, 64,0 MB) y Q8_0 (GGUF q8_0, 38,6 MB); K-quants no implementados en la librería usada |
| Idiomas soportados | Chino (zh), principalmente simplificado; soporte limitado de otros idiomas por vocabulario a nivel de carácter |
| Licencia | MIT |
| Formato de pesos | GGUF (f16 y q8_0) y PyTorch `.pt` (best_fp16.pt); safetensors reportado en metadatos del repo |
| Capas / cabezas / dimension | 9 capas / 8 cabezas / 512 dimensiones de embedding |
| Vocabulario | 9.896 tokens (nivel carácter) |
| Datos de entrenamiento | 220M tokens (95% diálogo cotidiano, 5% Wikipedia china) |
| Hardware de entrenamiento | 1x GTX 1650 4 GB, PyTorch 2.0.1+cu117 |
| Tamano del repo | 0,5 GB |
| Descargas | 449 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 9 capas, 8 cabezas de atención y 512 dimensiones de embedding, con MLP de dimensión intermedia 4x (2.048) y activación GELU. La normalización es Pre-LN, la atención causal se implementa con `torch.nn.functional.scaled_dot_product_attention` (matemáticamente equivalente a una máscara triangular inferior manual) y `lm_head.weight` comparte pesos con `wte.weight`. La posición se codifica con embeddings aprendibles en lugar de RoPE, y el vocabulario es de nivel carácter con 9.896 entradas. La dimensión 512 es divisible por los tamaños de bloque de cuantización de GGML (32/256), lo que permite cuantización Q8_0 por bloques con una pérdida de peso aproximada del 0,22%.

El entrenamiento se dividió en dos fases. La preetapa consumió 220 millones de tokens (95% conversación cotidiana, 5% Wikipedia china) durante 178.000 pasos, con una mejor pérdida de validación de 0,335 (perplejidad aproximada de 1,4); el entrenamiento se ejecutó con prioridad IDLE y pausa automática cuando el usuario utilizaba la máquina, durante unas 20 horas. La fase de SFT tuvo tres iteraciones: v1 (40.000 pares de réplica conversacional) fracasó con salida degenerada en puntuación; v2 (30.000 pares pregunta-respuesta reales) mejoró la diversidad de 1/8 a 6/8; v3 (80.000 pares reales más 9.715 de saludos) alcanzó la mejor validación de 0,2642 y 13/100 en el benchmark propio. No se reporta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en chino simplificado, orientada a respuestas breves de charla cotidiana.
- Continuación de diálogo multi-turno dentro de la ventana de 128 caracteres.
- Respuestas de cortesía y saludos (4/20 en la dimensión de寒暄 del benchmark propio).
- Respuestas de consuelo emocional básicas (4/20 en la dimensión correspondiente).
- Capacidad de conocimiento factual muy limitada: 0/20 en geografía e historia y 1/20 en ciencia y literatura.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo muy restringido: el vocabulario a nivel de carácter y el corpus están centrados en chino.
- Capacidad de generación de código y matemáticas: no disponible (no evaluada, sin evidencia en la model card).

## Casos de uso

- Demostración educativa de preentrenamiento y SFT desde cero: sirve para ilustrar un pipeline completo (tokenización a nivel de carácter, preentrenamiento, SFT con answer-only loss, evaluación con conjunto reservado) en una sola GPU de 4 GB, con pesos y GGUF publicados.
- Prototipado de chatbots de charla trivial en chino: adecuado para maquetar interfaces conversacionales donde la coherencia factual no es requisito, gracias a su tamaño reducido y a su GGUF Q8_0 de 38,6 MB.
- Pruebas de despliegue en llama.cpp: el GGUF es autodescriptivo y se carga directamente, lo que permite validar flujos de inferencia local en entornos con recursos mínimos.
- Investigación sobre calidad de datos frente a escala: el contraste documentado entre el 64M (94/100) y el 32M (13/100) con corpus distintos permite estudiar cómo la composición del SFT condiciona el rendimiento más que el número de parámetros.
- Entrenamiento continuo con reanudación ante fallos: el pipeline incorpora guardado atómico y reanudación tras cortes, útil como referencia para entrenamientos largos en hardware inestable o compartido.
- Evaluación de cuantización GGUF en modelos pequeños: la comparación entre f16 y Q8_0 (error de peso 0,22%) permite medir el impacto de la cuantización en un modelo de 33M con vocabulario de carácter.
- Base para experimentos de ajuste fino: al ser MIT y de pequeño tamaño, puede servir como punto de partida para estudiar técnicas de SFT en dominios concretos con presupuesto mínimo.

## Benchmarks y rendimiento

Evaluación propia del autor sobre un conjunto estándar de 100 preguntas (5 dimensiones x 20 preguntas):

| Dimension | Liemo 64M | Liemo-mini 32M |
|---|---|---|
| Conocimiento: geografía e historia | 19/20 (95%) | 0/20 (0%) |
| Conocimiento: ciencia y literatura | 20/20 (100%) | 1/20 (5%) |
| Saludos y cortesía | 18/20 (90%) | 4/20 (20%) |
| Consuelo emocional | 18/20 (90%) | 4/20 (20%) |
| Respuesta cotidiana | 19/20 (95%) | 4/20 (20%) |
| Total | 94/100 (94%) | 13/100 (13%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor no reporta comparaciones con modelos de referencia externos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (64 MB de pesos) y aproximadamente 40 MB en Q8_0; el coste real lo dominan el contexto y el runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el propio autor entrenó en una GTX 1650 de 4 GB. Funciona en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluidas integradas y placas tipo Raspberry Pi, dado el tamaño del GGUF Q8_0 (38,6 MB).
- Opciones de despliegue: llama.cpp para los GGUF; PyTorch para los `.pt` (requiere implementar la definición del modelo, ya que el repo no incluye `model.py`, aunque el campo `cfg` de los pesos contiene la configuración completa). No se documenta soporte de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera generación en tiempo real en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liemo-mini 32M | 33,49M | 128 caracteres | 13/100 en benchmark propio de 100 preguntas | MIT | GGUF f16/Q8_0 y `.pt` en Hugging Face |
| Liemo 64M | 63,74M | 128 caracteres | 94/100 en el mismo benchmark propio | MIT | GGUF f16/Q8_0 y `.pt` en Hugging Face |
| Alternativas de tamaño similar (p. ej. modelos tipo TinyLlama, Qwen pequeños) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de benchmarks comunes ni de comparaciones con modelos de terceros en la información proporcionada; la comparación directa con alternativas de la misma categoría no está disponible.

## Limitaciones y advertencias

- Ventana de contexto de solo 128 caracteres: no puede procesar documentos, conversaciones largas ni instrucciones extensas.
- Vocabulario a nivel de carácter: cobertura limitada de caracteres poco frecuentes, emoji y otros idiomas; el rendimiento fuera del chino es marginal.
- Conocimiento factual muy débil: 0/20 en geografía e historia y 1/20 en ciencia y literatura; riesgo alto de alucinación en preguntas de conocimiento.
- El conocimiento del modelo 64M proviene de datos inyectados en el SFT; el 32M apenas tiene conocimiento factual y está pensado para continuación de diálogo.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre diálogo cotidiano y Wikipedia, puede reproducir estereotipos presentes en esos corpus.
- Licencia MIT: permite uso comercial, modificación y distribución conservando la atribución; no se documentan restricciones adicionales.
- El repositorio no incluye `model.py`; para cargar los `.pt` es necesario reimplementar la arquitectura a partir de la configuración descrita.
- La cuantización K-quants no está disponible para este modelo por limitaciones de la librería `gguf` empleada; solo se ofrecen f16 y Q8_0.
- No hay evidencia de soporte de tool calling, agentes ni razonamiento multi-paso; no debe emplearse en pipelines que requieran estas capacidades.
- El benchmark de 100 preguntas es de elaboración propia del autor y no está estandarizado, por lo que no es directamente comparable con evaluaciones de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/lijie1228/liemo-gpt-mini
- Model card del autor (incluida en el repositorio de Hugging Face): https://huggingface.co/lijie1228/liemo-gpt-mini/blob/main/README.md
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
