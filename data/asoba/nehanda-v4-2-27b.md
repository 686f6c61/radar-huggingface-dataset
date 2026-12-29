# asoba/nehanda-v4.2-27B

## Resumen

Nehanda v4.2 27B es un modelo de lenguaje de tipo imagen-texto-a-texto derivado mediante ajuste fino (LoRA fusionado y posterior DPO) del modelo base huihui-ai/Huihui-Qwen3.8-27B-abliterated, que a su vez procede de la familia Qwen3.5. Lo publica el usuario asoba en Hugging Face bajo licencia Apache 2.0 y con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo.

El modelo está orientado a tareas de generación de texto conversacional con soporte para RAG (generación aumentada por recuperación) y lo que la model card denomina "epistemic-discipline", es decir, un énfasis en la calibración de la incertidumbre y en evitar afirmaciones no fundamentadas. Incorpora además etiquetas think, lo que indica un modo de razonamiento explícito antes de responder, y está preparado para servirse mediante vLLM y endpoints compatibles.

Con 27.781.427.952 parámetros de pesos completos (aproximadamente 27,8 mil millones) y un repositorio de 105,2 GB, se sitúa en la categoría de modelos densos de gran tamaño, aptos para despliegue en GPU de centro de datos o en configuraciones de consumidor con cuantización agresiva. Su relevancia actual radica en combinar ajuste fino con DPO sobre una base "abliterated" (sin rechazo aprendido) y un enfoque declarado en disciplina epistémica, aunque la información pública disponible sobre el modelo es muy escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo Qwen3.5 (tag `qwen3_5`), multimodal imagen-texto-a-texto |
| Parámetros totales | 27.781.427.952 (~27,8 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponibles de forma explícita; compatible con cuantización estándar (GGUF, AWQ/GPTQ) por ser transformers + safetensors |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen3.5, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto (`image-text-to-text`). El pipeline declarado es `text-generation` y el modelo está pensado para conversación multi-turno. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset ni la estrategia de mezcla de datos.

El proceso de ajuste parte de huihui-ai/Huihui-Qwen3.8-27B-abliterated, una variante "abliterated" que elimina los mecanismos de rechazo aprendidos durante el alineamiento. Sobre esa base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos (`lora-merged`) y una etapa de optimización por preferencias con DPO. El autor declara un enfoque de "epistemic-discipline" orientado a que el modelo reconozca los límites de su conocimiento, y las etiquetas think sugieren un modo de razonamiento previo a la respuesta. No hay detalles técnicos publicados sobre hiperparámetros, datos de DPO ni innovaciones de decodificación.

## Capacidades

- Generación de texto conversacional multi-turno con etiquetas think para razonamiento explícito antes de responder.
- Procesamiento de entradas multimodales de imagen y texto (pipeline `image-text-to-text`).
- Soporte declarado para RAG: el modelo está etiquetado para integrarse en flujos de recuperación aumentada.
- Enfoque en "epistemic-discipline": calibración de incertidumbre y reducción de afirmaciones no fundamentadas según la model card.
- Compatibilidad con vLLM y con endpoints compatibles con la API de OpenAI (`endpoints_compatible`).
- Capacidad de razonamiento multi-paso y agentes: no confirmada explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).

## Casos de uso

- Asistente conversacional con RAG: el modelo puede recibir documentos recuperados de una base vectorial e integrarlos en la respuesta, aprovechando su etiquetado específico para RAG y su orientación a disciplina epistémica para evitar inventar datos fuera del contexto recuperado.
- Atención al cliente automatizada: su pipeline conversacional y la ausencia de mecanismos de rechazo (base abliterated) permiten gestionar diálogos multi-turno sobre dominios sensibles sin bloqueos excesivos, siempre que se añada una capa de moderación propia.
- Análisis de imágenes con descripción textual: gracias a la capacidad imagen-texto-a-texto, puede extraer información de capturas, documentos escaneados o gráficos y responder preguntas sobre ellos.
- Generación de respuestas con razonamiento explícito: las etiquetas think permiten auditar el proceso de razonamiento en tareas de análisis, lo que resulta útil en entornos de investigación donde se requiere trazabilidad.
- Despliegue en producción con vLLM: el modelo está etiquetado para vLLM y endpoints compatibles, por lo que puede servirse como API interna con batching continuo en infraestructura con GPU de centro de datos.
- Investigación sobre alineamiento y DPO: al ser un ajuste fino con LoRA fusionado y DPO sobre una base abliterated, sirve como caso de estudio para comparar el efecto del DPO sobre la calibración y la tendencia a la alucinación.
- Evaluación de disciplina epistémica: puede emplearse en experimentos que midan la tasa de abstención y la calibración de confianza en preguntas fuera de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 55-56 GB solo para pesos, más overhead de contexto y activaciones; se recomienda un mínimo de 64-80 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 28-30 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 15-17 GB, lo que permite ejecución en GPU de consumidor de gama alta.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para precisión completa; A6000/RTX 6000 Ada (48 GB) o dos RTX 4090 (24 GB cada una) para cuantización de 8 bits; una única RTX 4090 o RTX 5090 para cuantización de 4 bits.
- Cabe en GPU de consumidor: sí, en cuantización de 4 bits en tarjetas con 16 GB o más (RTX 4080, 4090, 5090) y en cuantización de 8 bits en tarjetas de 32 GB o más.
- Opciones de despliegue: vLLM (soportado explícitamente por el etiquetado), transformers, y previsiblemente llama.cpp/Ollama mediante conversión a GGUF, aunque no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| asoba/nehanda-v4.2-27B | ~27,8 B | No disponible | Apache 2.0 | Gated | Ajuste LoRA + DPO sobre base abliterated, multimodal |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27 B | No disponible | No disponible | Público | Modelo base del que deriva; variante abliterated |
| Familia Qwen3.5 27B (original) | ~27 B | No disponible | No disponible | Público | Base arquitectónica; sin abliteration ni DPO específico |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado benchmarks del modelo ni de sus alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de una base "abliterated", el modelo puede producir contenido que los modelos alineados rechazarían; no se han documentado evaluaciones de sesgo.
- Riesgo de alucinación: la orientación a disciplina epistémica es una declaración del autor sin validación pública; no hay métricas de calibración ni de tasa de alucinación.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están declarados, lo que impide garantizar su comportamiento en producción multilingüe o con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene revisar si esas condiciones añaden restricciones adicionales.
- Caveat de producción: el modelo tiene solo 75 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni documentación técnica detallada; no se recomienda su uso en producción sin una evaluación propia previa.
- Al ser un ajuste fino de un modelo abliterated, puede requerir capas adicionales de moderación y filtrado de salidas.
- El tamaño del repositorio (105,2 GB) implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/asoba/nehanda-v4.2-27B
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
