# A24738/qwen3-8b-cwq876-webqsp-fullgt-lora-r96

## Resumen

El modelo `A24738/qwen3-8b-cwq876-webqsp-fullgt-lora-r96` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario A24738. No se trata de un modelo completo, sino de un ajuste fino supervisado (SFT) orientado a una tarea concreta: la respuesta a preguntas sobre grafos de conocimiento (KGQA, Knowledge Graph Question Answering). El adaptador se inicializa a partir de otro LoRA previo entrenado sobre el conjunto CWQ con un 87,6 % de acierto y se continúa entrenando durante una época sobre datos WebQSP.

La relevancia de esta ficha es acotada: se trata de un adaptador de investigación con cero descargas y cero likes en el momento de su publicación, sin resultados de benchmarks publicados y sin model card detallada más allá de los hiperparámetros de entrenamiento. Su interés radica en que documenta una estrategia de transferencia de SFT entre dos conjuntos de KGQA (CWQ y WebQSP) sobre Qwen3-8B, con un contexto de entrenamiento de 20.000 tokens, lo que sugiere un enfoque de razonamiento multi-paso sobre grafos.

El modelo base Qwen3-8B es un transformer denso de 8.000 millones de parámetros de la familia Qwen3 de Alibaba, con licencia Apache-2.0. El adaptador hereda esa licencia y se distribuye en formato safetensors con la librería PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-8B |
| Parametros totales | No disponible (adaptador LoRA r=96; el base tiene 8.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 20.000 tokens en entrenamiento (contexto nativo del base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (el adaptador se puede combinar con cuantizaciones del base, pero no se especifican) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador utiliza LoRA con rango r=96 y alpha=384, aplicado sobre las proyecciones q/k/v/o y gate/up/down del transformer Qwen3-8B. Se trata de un ajuste fino supervisado (SFT) con una estrategia de transferencia: se inicializa desde un LoRA previo entrenado sobre el conjunto CWQ (identificador `hazelhazeziyu/tot-cwq-qwen3-lora-new` en el commit 0693561) y se continúa durante una época sobre datos WebQSP de tipo "full normal-GT" (identificador `YF0808/tot-webqsp-fulltrain-linear-w2-20261211` en el commit 98ce0e3), que comprende 2.986 preguntas y 41.545 acciones supervisadas.

El entrenamiento se realizó con 866 pasos globales, batch global de 48, longitud máxima de secuencia de 20.000 tokens y tasa de aprendizaje de 1e-4, alcanzando una pérdida final de aproximadamente 0,0021. No se especifica en la información disponible si hubo RLHF, DPO ni detalles sobre la composición del dataset más allá de los recuentos de preguntas y acciones. La innovación técnica principal es el uso de un contexto de 20.000 tokens para tareas de KGQA, lo que permite incluir grafos de conocimiento extensos o trayectorias de razonamiento multi-paso en la ventana de contexto.

## Capacidades

- Respuesta a preguntas sobre grafos de conocimiento (KGQA) sobre dominios tipo WebQSP y CWQ.
- Razonamiento multi-paso sobre trayectorias de acciones supervisadas (41.545 acciones en el conjunto de entrenamiento).
- Generación de texto y razonamiento general heredados del base Qwen3-8B (no verificados en esta ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este adaptador.
- Soporte de agentes y razonamiento multi-paso: orientado específicamente a KGQA, no a agentes generales.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible para el adaptador; el base Qwen3-8B soporta modo thinking, pero no se confirma que el adaptador lo preserve.

## Casos de uso

- Respuesta a preguntas sobre grafos de conocimiento en producción: el adaptador está entrenado específicamente sobre WebQSP y CWQ, por lo que puede integrarse en pipelines de KGQA para resolver consultas en lenguaje natural contra un grafo, con contexto de hasta 20.000 tokens para incluir subgrafos extensos.
- Investigación en transferencia de SFT entre conjuntos KGQA: sirve como referencia reproducible para estudiar cómo un LoRA inicializado en CWQ se adapta a WebQSP con una sola época y pérdida final de 0,0021.
- Evaluación de estrategias de contexto largo en KGQA: el entrenamiento con max_seq_len de 20.000 tokens permite experimentar con grafos de conocimiento completos o trayectorias de razonamiento largas dentro de la ventana.
- Prototipado de asistentes sobre bases de conocimiento estructuradas: combinado con un motor de grafo (por ejemplo, SPARQL o Neo4j), el adaptador puede generar consultas o respuestas fundamentadas en entidades y relaciones.
- Fine-tuning incremental sobre dominios específicos: al ser un adaptador PEFT de 1,0 GB, se puede cargar sobre Qwen3-8B y continuar el entrenamiento con datos propios sin reentrenar el modelo completo.
- Docencia y reproducción de experimentos: la model card documenta hiperparámetros completos (rango, alpha, batch, lr, pasos), lo que facilita la replicación en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida final de entrenamiento (~0,0021) y el origen del LoRA inicial (CWQ 87,6 Full Base), sin métricas de evaluación sobre WebQSP ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 1,0 GB; sumado a Qwen3-8B en precisión completa (BF16, ~16 GB) requiere aproximadamente 17-18 GB de VRAM. Con cuantización de 8 bits del base, el conjunto puede caber en ~10-12 GB; con 4 bits, en ~6-8 GB (estimaciones orientativas, no confirmadas en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el base en BF16; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits.
- ¿Cabe en consumer GPU? Sí, en GPUs con 24 GB (RTX 3090, 4090) usando el base en BF16 o cuantizado; en GPUs de 8-12 GB solo con cuantización de 4 bits.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI para servir el base con el adaptador fusionado; llama.cpp/Ollama solo si se convierte el base a GGUF y se fusiona el adaptador previamente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A24738/qwen3-8b-cwq876-webqsp-fullgt-lora-r96 | LoRA sobre 8B | 20.000 (entrenamiento) | KGQA (WebQSP/CWQ) | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | 8B denso | No disponible en esta ficha | Propósito general | Apache-2.0 | Hugging Face, ampliamente usado |
| hazelhazeziyu/tot-cwq-qwen3-lora-new (LoRA previo) | LoRA sobre 8B | No disponible | KGQA (CWQ) | No disponible | Hugging Face |
| Adaptadores KGQA similares sobre Llama/Qwen | Variable | Variable | KGQA | Variable | No disponible |

La comparativa se limita a los identificadores mencionados en la model card; no se dispone de métricas de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen/Qwen3-8B y la librería PEFT para funcionar.
- Cero descargas y cero likes en el momento de la publicación: no hay evidencia de validación por parte de la comunidad.
- No se han publicado benchmarks ni métricas de evaluación sobre WebQSP; la única métrica es la pérdida de entrenamiento, que no garantiza calidad en producción.
- Riesgo de sobreajuste: pérdida final de ~0,0021 con una sola época y 866 pasos sobre 2.986 preguntas sugiere un ajuste muy ceñido al conjunto de entrenamiento.
- Sesgos conocidos: no disponible; al heredar el base Qwen3-8B, puede reproducir sesgos de sus datos de preentrenamiento.
- Riesgo de alucinación: no evaluado para este adaptador; en KGQA, la generación de entidades o relaciones inexistentes es un riesgo relevante.
- Limitaciones de idioma: no se especifican idiomas soportados; el entrenamiento parece centrado en inglés (WebQSP y CWQ son conjuntos en inglés).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador sigue la licencia del base; conviene verificar la licencia de Qwen3-8B y de los datasets de entrenamiento.
- Advertencia para producción: al ser un artefacto de investigación sin validación externa, no se recomienda su despliegue directo en entornos productivos sin una evaluación propia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/A24738/qwen3-8b-cwq876-webqsp-fullgt-lora-r96
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- LoRA previo (CWQ): https://huggingface.co/hazelhazeziyu/tot-cwq-qwen3-lora-new
- Dataset WebQSP de entrenamiento: https://huggingface.co/datasets/YF0808/tot-webqsp-fulltrain-linear-w2-20261211
- Repositorio PEFT: https://github.com/huggingface/peft
