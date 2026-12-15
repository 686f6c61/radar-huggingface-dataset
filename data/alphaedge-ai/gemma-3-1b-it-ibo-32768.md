# alphaedge-ai/gemma-3-1b-it-ibo-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-ibo-32768` es una version podada (trimmed) del modelo `google/gemma-3-1b-it` de Google, optimizada especificamente para el idioma igbo (codigo ISO `ig`). El autor, alphaedge-ai, ha aplicado la tecnica de trimming descrita por Loick Bourdois y colaboradores en el blog de Hugging Face, que consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida (LM head), conservando unicamente los tokens relevantes para el idioma objetivo.

El resultado es un modelo un 26,43% mas pequeno en parametros (735.644.800 frente a 999.885.952 del original) gracias a una reduccion del vocabulario del 87,50% (de 262.144 a 32.768 tokens). La arquitectura subyacente es la de Gemma 3 1B, un transformer decoder-only con 1.000 millones de parametros aproximados, y el modelo conserva la naturaleza conversacional (it) del checkpoint base.

Su relevancia radica en que permite desplegar un modelo de lenguaje conversacional para igbo con una huella de memoria notablemente menor, lo que facilita su ejecucion en entornos con recursos limitados o en aplicaciones especificas para comunidades linguisticas de Nigeria. No obstante, al eliminar tokens no usados en igbo, el rendimiento en otros idiomas puede degradarse significativamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) |
| Parametros totales | 735.644.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | Igbo (`ig`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,5 GB |
| Vocabulario | 32.768 tokens (original: 262.144) |
| Modelo base | google/gemma-3-1b-it |
| Metodo de reduccion | Trimming de vocabulario |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 con aproximadamente 1.000 millones de parametros. No se ha realizado un entrenamiento adicional desde cero: la intervencion consiste en un proceso de trimming sobre el checkpoint original, en el que se seleccionan los tokens mas relevantes para el igbo y se eliminan del vocabulario y de las matrices asociadas (embeddings de entrada y proyeccion de salida).

El proceso de seleccion de tokens se realizo mediante mineria sobre 95.184 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, un dataset disenado especificamente para esta tarea. El resultado es un vocabulario de 32.768 tokens, lo que reduce el numero total de parametros en un 26,43% y el tamano del repositorio a 1,5 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset original de Gemma 3, ni sobre si se aplicaron tecnicas de RLHF o DPO en el checkpoint base; estos datos corresponden a la documentacion oficial de Gemma 3 y no se detallan en la model card proporcionada.

## Capacidades

- Generacion de texto conversacional en igbo, con soporte de plantilla de chat (`apply_chat_template`).
- Razonamiento y generacion de texto general heredados del modelo base Gemma 3 1B, aunque limitados al vocabulario reducido.
- Capacidad multilingue restringida: el modelo esta optimizado para igbo y puede degradarse en otros idiomas al haberse eliminado tokens no presentes en el idioma objetivo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada; el tag `gemma3_text` indica que es un modelo solo de texto.

## Casos de uso

- Atencion al cliente en igbo: el modelo puede gestionar conversaciones multi-turno en igbo gracias a su naturaleza conversacional (checkpoint `it`) y a la plantilla de chat integrada, con una huella de memoria reducida que facilita su despliegue en infraestructura modesta.
- Generacion de contenido en igbo: redaccion de articulos, resumenes o respuestas en igbo para medios digitales o plataformas educativas dirigidas a hablantes de este idioma.
- Traduccion asistida igbo-ingles: aunque el vocabulario se ha reducido, el modelo conserva parte de la capacidad multilingue del base y puede usarse como apoyo en tareas de traduccion, con cautela por la posible degradacion en ingles.
- Educacion y tutoria: asistente conversacional para estudiantes igbo-parlantes en entornos con recursos limitados, aprovechando el menor tamano del modelo (1,5 GB) para ejecucion en CPU o GPU de gama baja.
- Procesamiento de texto en igbo en pipelines de NLP: clasificacion, extraccion de informacion o generacion aumentada (RAG) sobre documentos en igbo, con un coste de inferencia inferior al del modelo original.
- Prototipado e investigacion linguistica: base ligera para experimentos de NLP en lenguas africanas de bajos recursos, donde el ahorro de memoria y el vocabulario especializado son ventajas practicas.
- Despliegue en dispositivos edge: el tamano reducido permite ejecutar el modelo en hardware con poca VRAM o incluso en CPU, habilitando aplicaciones offline para comunidades con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (MMLU, HumanEval, GSM8K u otras) ni comparaciones cuantitativas con el modelo original o con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 735.644.800 parametros, en precision FP16 se requieren aproximadamente 1,5 GB de VRAM solo para los pesos, mas el overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano, el modelo es adecuado para GPUs consumer como RTX 3060, RTX 4060 o superiores, asi como para GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en FP16, y en configuraciones de 2-3 GB con cuantizacion (no se detallan tipos de cuantizacion soportados).
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no confirmado en la informacion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-ibo-32768 | 735.644.800 | 32.768 | No disponible | Gemma Terms of Use | Hugging Face (41 descargas) |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | No disponible | Gemma Terms of Use | Hugging Face (oficial) |
| Otros modelos trimmed para igbo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es con el modelo base `google/gemma-3-1b-it`: el modelo podado reduce parametros en un 26,43% y vocabulario en un 87,50%, a costa de una menor cobertura multilingue. No se dispone de informacion sobre otros modelos comparables especificos para igbo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Gemma 3, hereda los sesgos del modelo base, aunque no se documentan en la model card.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de 1.000 millones de parametros; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: el vocabulario reducido a 32.768 tokens puede degradar el rendimiento en idiomas distintos del igbo, ya que se eliminaron tokens no usados en el idioma objetivo. La longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: el uso esta gobernado por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: solo 41 descargas y 0 likes en el momento de la consulta; el modelo no ha sido validado ampliamente por la comunidad. Se recomienda evaluar su rendimiento en igbo antes de usarlo en produccion, especialmente en tareas que requieran precision factual o cobertura multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-ibo-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
