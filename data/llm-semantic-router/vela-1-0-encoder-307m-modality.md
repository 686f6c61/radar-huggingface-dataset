# llm-semantic-router/Vela-1.0-Encoder-307M-Modality

## Resumen

Vela-1.0-Encoder-307M-Modality es un modelo de clasificación de texto desarrollado por el proyecto vLLM Semantic Router, un componente de enrutamiento semántico dentro del ecosistema vLLM. Su función concreta es identificar el tipo de salida que requiere una petición entrante: texto autorregresivo (`AR`), generación de imágenes por difusión (`DIFFUSION`) o ambas (`BOTH`). No genera contenido; actúa como clasificador previo que decide a qué backend derivar cada solicitud.

El modelo es un fine-tuning del checkpoint base vllm-sr/Vela-1.0-Encoder-307M, construido sobre la arquitectura ModernBERT con 307.532.547 parámetros totales. Admite entradas de hasta 32.768 tokens, incluidos los tokens especiales, lo que le permite clasificar conversaciones y documentos largos sin truncar. Está entrenado para seis idiomas: inglés, chino, español, francés, alemán y japonés.

Su relevancia actual radica en que resuelve un problema de infraestructura en sistemas multimodales: enrutar peticiones hacia modelos de lenguaje o hacia modelos de difusión según la intención del usuario. Frente al modelo original mmBERT32K Modality, mejora el macro F1 de forma sustancial (de 38,40 a 81,10 en entradas cortas y de 26,67 a 82,22 en contextos controlados de 4K a 32K), según los datos de evaluación publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 307.532.547 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens, incluidos tokens especiales |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecución en FP32 para la evaluación) |
| Idiomas soportados | en, zh, es, fr, de, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea ModernBERT, una familia de encoders transformer optimizada para contextos largos y eficiencia computacional, con atención de tipo flash y sesgos rotatorios posicionales. Se trata de un fine-tuning del checkpoint vllm-sr/Vela-1.0-Encoder-307M, orientado a una tarea de clasificación multiclase con tres etiquetas de salida: `AR`, `DIFFUSION` y `BOTH`. El pipeline declarado es `text-classification` y el modelo está integrado en el ecosistema de transformers y en text-embeddings-inference.

Los datos de entrenamiento no se detallan en la información disponible: no se especifica el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card sí describe los conjuntos de evaluación empleados: entradas cortas en seis idiomas (929 ejemplos) y contextos controlados de 4K, 8K, 16K y 32K tokens (18 ejemplos cada uno, con ejemplos en inglés y chino colocados en tres posiciones distintas). El autor advierte que estos conjuntos sirvieron para seleccionar el modelo y no constituyen un test independiente.

## Capacidades

- Clasificación de intención multimodal: distingue entre peticiones que requieren salida de texto (`AR`), generación de imágenes (`DIFFUSION`) o ambas (`BOTH`).
- Procesamiento de contextos largos: clasifica entradas de hasta 32.768 tokens sin truncamiento.
- Multilingüismo: cubre inglés, chino, español, francés, alemán y japonés.
- Integración en pipelines de enrutamiento semántico: pensado para operar como clasificador previo en el router de vLLM.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Exportación a ONNX además de safetensors, lo que facilita el despliegue en entornos con runtime ONNX.
- No soporta generación de texto, tool calling ni razonamiento multi-paso; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de peticiones en plataformas multimodales: el modelo recibe la consulta del usuario y decide si debe enviarse a un LLM de texto, a un modelo de difusión o a ambos, evitando que el orquestador tenga que invocar modelos grandes para una decisión de clasificación barata.
- Reducción de costes en infraestructura de inferencia: al clasificar con un encoder de 307M de parámetros, se evita cargar un LLM generativo solo para determinar la modalidad de salida, lo que reduce latencia y consumo de GPU en la fase de routing.
- Atención al cliente con respuestas mixtas: en un asistente que debe responder con texto y, cuando proceda, adjuntar una imagen generada, el modelo identifica las peticiones que requieren `BOTH` y las deriva al pipeline combinado.
- Moderación y preprocesado de prompts: puede usarse como primera etapa para etiquetar la intención de una petición antes de aplicar políticas de contenido o de seleccionar el modelo adecuado por coste y capacidad.
- Procesamiento de documentos largos: gracias a su ventana de 32K tokens, puede clasificar conversaciones o documentos extensos (contratos, hilos de soporte, informes) sin fragmentarlos, manteniendo el contexto completo para la decisión.
- Despliegue en entornos con recursos limitados: su tamaño compacto y la exportación a ONNX permiten ejecutarlo en CPU o en GPUs de gama media como paso previo a modelos más pesados, lo que encaja en arquitecturas de microservicios.
- Soporte multilingüe en productos globales: al cubrir seis idiomas, un mismo clasificador puede servir a mercados con distintos idiomas sin necesidad de modelos específicos por región.

## Benchmarks y rendimiento

La model card publica una comparación de macro F1 (multiplicado por 100) frente al modelo original mmBERT32K Modality, sobre los mismos conjuntos de desarrollo. Ambos modelos procesan las entradas completas en FP32.

| Evaluación | mmBERT original | Vela |
|---|---:|---:|
| Entradas cortas · 929 | 38,40 | 81,10 |
| Contexto controlado 4K · 18 | 26,67 | 82,22 |
| Contexto controlado 8K · 18 | 26,67 | 82,22 |
| Contexto controlado 16K · 18 | 26,67 | 82,22 |
| Contexto controlado 32K · 18 | 26,67 | 82,22 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los conjuntos de evaluación descritos no son un test independiente, según advierte el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: con 307M de parámetros en FP32, los pesos ocupan aproximadamente 1,2 GB; en FP16, unos 0,6 GB. No se especifican cuantizaciones oficiales, pero al ser un encoder ModernBERT es compatible con técnicas estándar de cuantización (INT8, INT4) mediante herramientas externas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para FP32; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura. Para lotes grandes, se recomienda una GPU con 16 GB o más.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference, ONNX Runtime, y despliegue como microservicio dentro del stack de vLLM Semantic Router. No se menciona soporte específico de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (entradas cortas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Vela-1.0-Encoder-307M-Modality | 307M | 32.768 | 81,10 | Apache 2.0 | Hugging Face |
| mmBERT32K Modality (original) | no disponible | 32.768 | 38,40 | no disponible | Hugging Face |
| Clasificadores de intención genéricos (p. ej. DeBERTa fine-tuned) | 100M–400M | 512–4.096 | no disponible | variable | Hugging Face |

La comparación directa con el modelo original mmBERT muestra una mejora clara en la tarea específica de clasificación de modalidad. Frente a clasificadores de intención genéricos, la ventaja principal de Vela es su ventana de 32K tokens, que permite clasificar entradas largas sin truncar, algo que la mayoría de encoders de propósito general no ofrecen. No se dispone de datos de rendimiento de terceros para una comparación más amplia.

## Limitaciones y advertencias

- Es un clasificador, no un modelo generativo: no produce texto, código ni imágenes; cualquier expectativa de generación es incorrecta.
- Los conjuntos de evaluación publicados no son un test independiente; el autor lo advierte explícitamente, por lo que las cifras de F1 pueden estar optimistas.
- El número de ejemplos de evaluación en contextos largos es muy reducido (18 por longitud), lo que limita la robustez estadística de esas métricas.
- No se detallan los datos de entrenamiento, por lo que no es posible evaluar sesgos de dominio ni de idioma más allá de los seis declarados.
- Riesgo de alucinación: al ser un clasificador, el riesgo se traduce en clasificaciones erróneas de modalidad, que podrían derivar peticiones al backend equivocado; conviene monitorizar la confianza de salida en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base vllm-sr/Vela-1.0-Encoder-307M y del ecosistema vLLM Semantic Router.
- No se especifican cuantizaciones oficiales ni métricas de latencia, lo que dificulta planificar el dimensionamiento de infraestructura sin pruebas propias.
- El modelo está pensado para el ecosistema vLLM Semantic Router; su uso fuera de ese stack requiere integrar manualmente la lógica de enrutamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llm-semantic-router/Vela-1.0-Encoder-307M-Modality
- Modelo base: https://huggingface.co/vllm-sr/Vela-1.0-Encoder-307M
- Modelo original comparado: https://huggingface.co/vllm-sr/mmbert32k-modality-router-merged
- Colección de modelos Vela: https://huggingface.co/collections/vllm-sr/vela-10-router-models-6aa555ba70cc6997d6d67798
- Documentación: https://vllm-sr.ai/
- Blog: https://vllm-sr.ai/blog/
- Repositorio GitHub: https://github.com/vllm-project/semantic-router
- Slack: https://vllm-dev.slack.com/archives/C09CTGF8KCN
