# aaveshj/sahar-110m

## Resumen

Sahar 110M (سحر, "amanecer" en árabe) es un modelo de lenguaje de aproximadamente 110 millones de parámetros entrenado desde cero por Aavesh Jilani. A diferencia de la mayoría de modelos pequeños publicados, no parte de pesos preentrenados ni reutiliza un tokenizador existente: incluye su propio tokenizador BPE a nivel de byte con vocabulario de 32.000 tokens, su propia implementación de transformer estilo Llama y su propio código de entrenamiento. El objetivo declarado es demostrar el ciclo completo de construcción de un modelo conversacional multilingüe de forma independiente y reproducible.

La arquitectura es un transformer decoder-only de 12 capas, 12 cabezas de atención, dimensión de modelo 768, RoPE, RMSNorm, SwiGLU y embeddings atados, con una ventana de contexto de 1.024 tokens. El preentrenamiento consumió aproximadamente 1.000 millones de tokens extraídos de FineWeb-Edu (inglés) y FineWeb-2 (hindi y urdu), y posteriormente se aplicó un ajuste supervisado orientado a conversación con datos de smol-smoltalk, Dolly-15k, OpenAssistant (oasst1) y unos cientos de ejemplos de identidad, calculando la pérdida únicamente sobre las respuestas del asistente.

Su relevancia es principalmente educativa y de investigación: sirve como referencia mínima, auditable y con licencia Apache-2.0 para estudiar tokenización multilingüe, ajuste conversacional y empaquetado GGUF en un modelo que cabe en cualquier equipo. No está pensado para producción ni para tareas que requieran fiabilidad factual, algo que el propio autor advierte de forma explícita en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (12 capas, 12 cabezas, d_model 768, RoPE, RMSNorm, SwiGLU, embeddings atados) |
| Parametros totales | 109.529.856 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | f16 y q8_0 en GGUF; pesos PyTorch en safetensors (sin cuantizar) |
| Idiomas soportados | Ingles, hindi, urdu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de un transformer decoder-only convencional con las decisiones típicas de la familia Llama: normalización RMSNorm previa a la atención y al bloque feed-forward, activación SwiGLU, codificación posicional rotatoria (RoPE) y capa de salida atada a los embeddings de entrada (la matriz de salida no se almacena por separado en el checkpoint). Con 12 capas y d_model 768, la asignación de parámetros se concentra en los bloques de atención y feed-forward, lo que da lugar a los aproximadamente 109,5 millones de parámetros reportados. El tokenizador es un BPE a nivel de byte entrenado por el autor con vocabulario de 32.000 tokens, distribuido en el archivo `tok.json` junto con las fusiones.

El preentrenamiento utilizó alrededor de 1.000 millones de tokens, una cantidad modesta (del orden de 9 tokens por parámetro) que sitúa al modelo por debajo de las proporciones de entrenamiento típicas de los modelos pequeños actuales. La mezcla combina inglés de FineWeb-Edu con hindi y urdu de FineWeb-2. Sobre esa base se aplicó ajuste supervisado con smol-smoltalk, Dolly-15k, oasst1 y varios cientos de ejemplos de identidad, con la pérdida enmascarada para calcularse solo sobre los turnos del asistente. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna técnica de alineación adicional, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, con calidad limitada por el tamaño del modelo.
- Comprensión y generación básica en hindi y urdu, aunque el ajuste conversacional es mayoritariamente en inglés.
- Razonamiento de corto alcance y respuestas a preguntas simples dentro de la ventana de 1.024 tokens.
- Generación de código y matemáticas muy limitada; no hay evidencia en la model card de un rendimiento útil en estas áreas.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de uso agéntico ni razonamiento multi-paso estructurado.
- Sin capacidades de visión, audio ni modo de razonamiento explícito (no se mencionan etiquetas think).
- Formato de chat propio gestionado por los scripts `chatfmt.py` y `chat.py`, con intro integrada desactivable mediante `--no-intro`.

## Casos de uso

- Investigación sobre tokenización multilingüe: el modelo permite estudiar cómo un BPE propio de 32.000 tokens segmenta inglés, hindi y urdu, y comparar el comportamiento con las reglas GPT-2 que usa llama.cpp por defecto mediante `check_tokenization.py`.
- Docencia y aprendizaje de pipelines completos: sirve para recorrer de principio a fin el ciclo de preentrenamiento, ajuste supervisado, exportación a GGUF y despliegue en CPU con un modelo que se entrena y ejecuta en hardware de consumo.
- Experimentos de ajuste fino de bajo coste: con 110 millones de parámetros, es viable reentrenar o adaptar el modelo en una única GPU consumer para probar recetas de SFT, enmascarado de pérdida o mezclas de datos.
- Pruebas de infraestructura de inferencia: útil como modelo de juguete para validar integraciones con llama.cpp, `llama-cpp-python` u Ollama antes de pasar a modelos mayores, verificando el formato de chat y el tokenizador.
- Generación de texto creativo de baja exigencia en inglés: borradores, variaciones o texto de relleno donde no se requiera precisión factual y se acepte revisión humana posterior.
- Evaluación comparativa de tokenizadores en producción: permite medir el impacto de la tokenización incorrecta del hindi (signos vocálicos) en la calidad de salida cuando se usa el tokenizador integrado de llama.cpp en lugar del propio.
- Demostraciones educativas de sesgos y alucinación: su tendencia documentada a inventar datos y a repetirse lo convierte en un ejemplo práctico para ilustrar los límites de los modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,22 GB en f16 (109,5 M de parámetros × 2 bytes) y unos 0,11 GB en q8_0, sin contar el tokenizador ni el runtime.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo es funcionalmente ejecutable en CPU.
- Cabe holgadamente en GPU consumer: GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores, así como en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-cpp-python`), Ollama (`ollama run aaveshj/sahar:latest`), PyTorch con los scripts del repositorio (`chat.py`, `gguf_chat.py`). No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera decodificación en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sahar 110M | 109,5 M | 1.024 | Apache-2.0 | Hugging Face, GGUF, Ollama | Entrenado desde cero, tokenizador propio, multilingüe en/hi/ur |
| SmolLM-135M | 135 M | 2.048 | Apache-2.0 | Hugging Face, GGUF, transformers | Modelo pequeño de referencia de Hugging Face, solo inglés en su versión base |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache-2.0 | Hugging Face, GGUF, vLLM | Cuatro veces mayor, contexto muy superior y multilingüe amplio |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache-2.0 | Hugging Face, GGUF | Diez veces mayor, mayor calidad conversacional en inglés |

Los datos de SmolLM-135M, Qwen2.5-0.5B y TinyLlama-1.1B corresponden a sus model cards públicas; no se dispone de comparaciones de rendimiento directas con Sahar 110M en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy pequeño: el autor advierte que inventa hechos, se repite y pierde el hilo del tema con frecuencia; no debe usarse como fuente de información fiable.
- Contaminación de identidad: parte de los datos de chat provienen de asistentes escritos por humanos, por lo que puede llamarse a sí mismo "Open Assistant".
- Tokenización inconsistente fuera de los scripts propios: Ollama, LM Studio y `llama-cli` usan las reglas GPT-2 de llama.cpp; coinciden con el tokenizador de Sahar en inglés, números y marcadores de chat, pero el hindi con signos vocálicos se segmenta de forma distinta y la calidad puede degradarse. Solo `gguf_chat.py` emplea el tokenizador propio.
- Capacidad limitada en hindi y urdu, con ajuste conversacional mayoritariamente en inglés.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sin datos publicados sobre sesgos; al entrenarse con FineWeb-Edu, FineWeb-2 y oasst1, es esperable heredar sesgos de esas fuentes, incluida la sobrerrepresentación de inglés.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de ajuste incluyen Dolly-15k (CC BY-SA 3.0) y FineWeb-2 (ODC-By); el autor recomienda revisar las licencias de los conjuntos de datos antes de un uso comercial.
- Sin benchmarks publicados, por lo que no hay evidencia cuantitativa de calidad frente a alternativas del mismo tamaño.
- Repositorio sin descargas ni interacciones en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aaveshj/sahar-110m
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com/aaveshj/sahar
