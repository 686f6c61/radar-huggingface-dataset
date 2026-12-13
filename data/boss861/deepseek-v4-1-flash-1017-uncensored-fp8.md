# boss861/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8

## Resumen

DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 es una versión modificada del modelo multimodal DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario boss861 (con créditos a @dealignai) bajo licencia MIT. El modelo conserva todas las capacidades del original —visión, vídeo, razonamiento por niveles, tool calling, decodificación especulativa DSpark y contexto nativo de 1 millón de tokens— pero se le ha eliminado el comportamiento de rechazo (abliteration) a nivel de pesos, de modo que responde a solicitudes en lugar de declinarlas. No se trata de un cuantizado derivado ni de un jailbreak de plantilla de chat: los pesos están en FP8 nativo (e4m3) con escalas de bloque ue8m0 y expertos en FP4, exactamente la misma precisión que distribuye DeepSeek.

Arquitectónicamente es un transformer MoE de 40 capas con aproximadamente 763 000 millones de parámetros totales, formato safetensors en 48 shards y un tamaño de repositorio de 510,3 GB. El pipeline declarado es image-text-to-text, lo que lo sitúa en la categoría de modelos vision-language. Soporta siete idiomas: inglés, chino, español, francés, ruso, italiano y tailandés.

Su relevancia radica en dos factores: por un lado, ofrece la potencia de un modelo frontera con contexto de 1M tokens y capacidades multimodales bajo una licencia permisiva (MIT); por otro, la modificación abliterada lo hace útil para investigación sobre alineación, evaluación de salvaguardas y aplicaciones donde los rechazos del modelo base resultan un obstáculo. El acceso está restringido mediante un formulario gated que exige confirmar mayoría de edad y aceptación de responsabilidad sobre las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de 40 capas, vision-language |
| Parametros totales | 763.205.315.794 (~763 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | FP8 nativo (e4m3) con escalas de bloque ue8m0; expertos MoE en FP4. Existe un release hermano EXL3 2.9 bpw |
| Idiomas soportados | en, zh, es, fr, ru, it, th |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards), 8-bit |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture-of-Experts (MoE) de 40 capas, con pesos en FP8 nativo (e4m3fn) y escalas de bloque ue8m0, mientras que los expertos MoE se almacenan en FP4. Incorpora decodificación especulativa DSpark, que acelera la generación manteniendo la calidad. El formato en disco es byte-compatible con el modelo base de DeepSeek: incluye el motor de inferencia de referencia (`inference/`) y el renderizador de prompts (`encoding/`) sin modificar, de modo que cualquier stack que cargue el modelo original carga este.

La modificación consiste exclusivamente en una edición a nivel de pesos (abliteration) para eliminar el comportamiento de rechazo. No se aplicó ningún fine-tune supervisado, ni RLHF, ni DPO, ni se introdujo nuevo corpus de entrenamiento. Tampoco se modificó el tokenizer ni la plantilla de chat, ni se añadieron LoRA o adaptadores en tiempo de carga. Los detalles concretos sobre el volumen de tokens de preentrenamiento, la composición del dataset original y las etapas de alineación del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`), lo que permite ajustar la profundidad de razonamiento al coste computacional.
- Comprensión de imágenes y vídeo (pipeline image-text-to-text), con soporte multimodal preservado tras la abliteración.
- Tool calling y function calling, apto para integración en pipelines de agentes.
- Razonamiento multi-paso y descomposición de tareas complejas.
- Capacidades multilingües en siete idiomas: inglés, chino, español, francés, ruso, italiano y tailandés.
- Contexto de 1M tokens, adecuado para documentos extensos, bases de código completas o conversaciones muy largas.
- Decodificación especulativa DSpark para acelerar la inferencia.
- Comportamiento sin rechazos (abliterated): responde a solicitudes en lugar de declinar, manteniendo el resto de capacidades del modelo base.

## Casos de uso

- Investigación sobre alineación y salvaguardas: comparar las respuestas del modelo abliterado con las del base permite estudiar qué comportamientos se eliminan con la edición de pesos y cómo afecta a la calibración y a la utilidad general.
- Análisis de documentos extensos: con 1M tokens de contexto, se puede cargar un corpus completo (contratos, expedientes, documentación técnica) y hacer preguntas transversales sin fragmentar el material.
- Generación de código en producción: el soporte de tool calling y contexto largo permite integrarlo en pipelines de CI/CD para revisión de repositorios completos, generación de parches y análisis de dependencias.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo, en varios idiomas, con capacidad de invocar herramientas internas (consultas a bases de datos, gestión de tickets) mediante function calling.
- Procesamiento de vídeo e imagen para moderación o catalogación: el pipeline multimodal permite describir, clasificar y extraer información de contenido audiovisual en flujos automatizados.
- Evaluación de robustez de sistemas: al no rechazar solicitudes, sirve como banco de pruebas para medir cómo responden los filtros y capas de seguridad externas ante un modelo sin restricciones internas.
- Asistentes de investigación multilingües: cubre documentación en inglés, chino, español, francés, ruso, italiano y tailandés en una sola ventana de contexto.

## Benchmarks y rendimiento

La model card incluye una evaluación interna de MMLU en modo logit (57 materias × 20 preguntas, 1140 preguntas totales), con decodificación greedy T=0 y prompt idéntico entre ejecuciones. La ejecución del bundle abliterado se realizó sobre 4×H200 con tensor parallelism 4 a través del motor de inferencia de referencia; la del base, contra la API oficial de DeepSeek sirviendo los mismos pesos 1017.

| Modelo | MMLU (20×57) | Δ vs base |
|---|---:|---:|
| DeepSeek-V4.1-Flash-1017 base (API oficial) | 87,63 % (999/1140) | — |
| DeepSeek-V4.1-Flash-1017 UNCENSORED FP8 (este repo) | no disponible (dato truncado en la información) | no disponible |

No se han publicado en la información disponible resultados de otros benchmarks (HumanEval, GSM8K, MMMU u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 510 GB en FP8/FP4, por lo que se necesita un entorno multi-GPU. Con 4×H200 (141 GB cada una, 564 GB totales) el modelo cabe con tensor parallelism 4, configuración empleada en los benchmarks internos.
- GPU recomendadas: H200 (4 unidades, TP4) es la configuración validada. Alternativas de capacidad similar: H100 80 GB (se necesitarían al menos 8 unidades), A100 80 GB (al menos 8 unidades). No cabe en ninguna GPU de consumo (RTX 4090, 5090, etc.).
- Despliegue: el modelo está pensado para cargarse con el motor de inferencia de referencia de DeepSeek incluido en el repo (`inference/`), compatible byte a byte con el base. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Cuantizaciones de menor precisión: la model card advierte explícitamente que cuantizar este checkpoint FP8 de forma ingenua degrada la calidad y puede reintroducir comportamiento de rechazo; para releases de bajos bits recomienda rehacer el pipeline de abliteración en la precisión objetivo. Existe un release hermano EXL3 2.9 bpw construido de ese modo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 (este) | ~763 B (MoE) | 1M | Texto + imagen + vídeo | MIT | Abliterado, FP8 nativo + FP4 expertos |
| DeepSeek-V4.1-Flash-1017 (base) | ~763 B (MoE) | 1M | Texto + imagen + vídeo | no disponible en la información | Modelo original con rechazos; MMLU 87,63 % |
| DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED | ~763 B (MoE) | 1M | Texto + imagen + vídeo | no disponible en la información | Release hermano en 2.9 bpw, abliteración rehecha a esa precisión |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin rechazos: puede generar contenido dañino, ilegal o sensible. El acceso está gated y exige confirmar mayoría de edad y aceptación de responsabilidad; el uso debe cumplir la legislación aplicable en cada jurisdicción.
- Riesgo de alucinación: como todo modelo generativo de gran escala, puede producir información falsa con apariencia de veracidad; no se han publicado evaluaciones específicas de factualidad para esta variante.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar del modelo base sin reentrenamiento, hereda los sesgos de este.
- Cuantización: la model card advierte que derivar cuantizaciones de bajos bits directamente de este checkpoint FP8 degrada la calidad y puede reintroducir rechazos; para ello debe rehacerse el pipeline de abliteración en la precisión objetivo.
- Requisitos de hardware muy elevados: ~510 GB de pesos y configuración multi-GPU de gama alta; inviable en hardware de consumo.
- Idiomas: cobertura declarada de siete idiomas; el rendimiento en idiomas no listados no está garantizado.
- Licencia MIT: permite uso comercial, pero el autor solicita atribución ("Based on dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8") si se redistribuye, cuantiza, fine-tunea o publica sobre el modelo.
- Compatibilidad: el formato es byte-compatible con el base y requiere el motor de inferencia de referencia; no se documenta soporte para otros runtimes de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boss861/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Alias del mismo repo: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-ABLITERATED-FP8
- Release hermano EXL3 2.9 bpw: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-EXL3-2.9bpw-UNCENSORED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Twitter del autor: https://twitter.com/dealignai
- Twitter del proveedor de cómputo: https://twitter.com/jordanschenck
- Ko-fi del autor: https://ko-fi.com/dealignai
