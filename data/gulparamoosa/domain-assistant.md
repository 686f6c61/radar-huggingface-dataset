# gulparamoosa/domain-assistant

## Resumen

domain-assistant es un modelo de generacion de texto de tipo decoder-only desarrollado por el usuario gulparamoosa (cuenta individual de Hugging Face) y publicado bajo licencia MIT. Se trata de un ajuste fino del modelo base distilgpt2, una version destilada de GPT-2 con 81.912.576 parametros totales, orientado a responder preguntas como un pequeno asistente de dominio centrado en educacion e informacion general. El modelo se entreno sobre un subconjunto de 2.000 pares pregunta-respuesta del dataset databricks/databricks-dolly-15k, con un split 90/10 de entrenamiento y validacion.

El modelo resuelve el problema de disponer de un asistente de instrucciones ligero y desplegable en entornos con recursos muy limitados, a costa de una capacidad muy reducida: al partir de distilgpt2, su ventana de contexto efectiva durante el entrenamiento fue de 256 tokens y su conocimiento del mundo es el heredado de un modelo de 82 millones de parametros. No es un modelo de proposito general ni compite con LLMs modernos; es un experimento de ajuste fino de instrucciones sobre una base pequena, con perdida de validacion de 2,6705 y perplejidad de validacion de 14,45.

Es relevante ahora como ejemplo minimalista de pipeline de fine-tuning instruct sobre hardware de consumo y como referencia para quienes quieran entender el formato de prompt `### Instruction:` / `### Response:` en modelos pequenos. No dispone de datos publicados de benchmarks estandar ni de soporte multilingue declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2, variante destilada distilgpt2) |
| Parametros totales | 81.912.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima usada en entrenamiento; la ventana nativa de distilgpt2 es 1.024 tokens, no confirmada para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin variantes GGUF/ONNX declaradas) |
| Idiomas soportados | no disponible (la model card no declara idiomas; el dataset base es predominantemente en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only correspondiente a distilgpt2, la version destilada de GPT-2 desarrollada por Hugging Face, con 6 capas, 12 cabezas de atencion y una dimension de embedding de 768 (arquitectura estandar de distilgpt2; los detalles de capas no se explicitan en la model card pero son los del modelo base). El ajuste fino se realizo mediante modelado de lenguaje causal (causal language modelling) sobre 2.000 filas cortas de pares instruccion-respuesta extraidas de databricks/databricks-dolly-15k, con una division 90/10 entre entrenamiento y validacion y una longitud maxima de secuencia de 256 tokens.

No se documenta el numero total de tokens de entrenamiento, la composicion exacta del subconjunto de dolly-15k ni si se aplicaron tecnicas de RLHF, DPO o SFT con enmascaramiento de perdida solo en la respuesta. El formato de prompt empleado es `### Instruction:` seguido de la pregunta y `### Response:` para la respuesta. Los resultados de validacion reportados son perdida 2,6705 y perplejidad 14,45. No se declaran innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento.

## Capacidades

- Generacion de texto autoregresiva condicionada a un prompt de instruccion con el formato `### Instruction:` / `### Response:`.
- Respuesta a preguntas cortas de tipo educativo e informacion general, dentro del estilo de dolly-15k.
- Generacion de respuestas de hasta 80 tokens nuevos en el ejemplo de uso de la model card (limite practico recomendado, no impuesto por el modelo).
- Muestreo configurable (temperatura, `do_sample`) mediante la pipeline de transformers.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingue; los idiomas soportados figuran como no disponibles.
- No dispone de vision, audio, thinking mode ni etiquetas think.

## Casos de uso

- Prototipado rapido de asistentes de FAQ educativas: el modelo puede responder preguntas factuales breves en formato instruccion-respuesta, adecuado para validar un pipeline completo de fine-tuning antes de escalar a un modelo mayor.
- Demostraciones docentes de fine-tuning instruct: sirve para ilustrar en un curso o taller como se ajusta un modelo causal pequeno sobre dolly-15k con un split 90/10 y como se evalua con perdida y perplejidad de validacion.
- Generacion de respuestas de relleno en entornos de prueba: util para simular el comportamiento de un asistente en tests de integracion de UI o de backend sin coste de inferencia significativo.
- Despliegue en hardware de consumo o dispositivos embebidos: con 82 millones de parametros y un repositorio de 0,3 GB, cabe en CPU y en GPUs de gama baja, lo que permite ejecutarlo en local para experimentos offline.
- Generacion de texto corto condicionado en aplicaciones de bajo riesgo: por ejemplo, borradores de respuestas informativas que un humano revisa antes de publicar.
- Base para experimentos de comparacion de tecnicas de ajuste: al ser un fine-tune pequeno y reproducible, sirve como linea base para medir mejoras de otras tecnicas de instruccion sobre distilgpt2.
- No es adecuado para atencion al cliente en produccion, generacion de codigo, matematicas ni tareas que requieran contexto largo o fiabilidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de validacion del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion | 2,6705 |
| Perplejidad de validacion | 14,45 |
| Tokens maximos de entrenamiento | 256 |
| Filas de entrenamiento/validacion | 2.000 en total (split 90/10) |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,33 GB solo para pesos (81,9 M parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica cabe en cualquier GPU con 2 GB o mas.
- En FP16/BF16: alrededor de 0,16 GB para pesos; ejecutable en GPUs integradas y en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente; tambien A100/H100 si se comparte infraestructura, aunque el modelo no las aprovecha.
- Cabe en GPU de consumo y en CPU; el repositorio completo ocupa 0,3 GB.
- Opciones de despliegue: transformers (pipeline de text-generation), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el repo), y conversion a GGUF para llama.cpp u Ollama no esta publicada pero es viable a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, la generacion de 80 tokens es del orden de decimas de segundo en GPU consumer y de pocos segundos en CPU, sin datos medidos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| domain-assistant (este modelo) | 81,9 M | 256 tokens (entrenamiento) | Fine-tune de distilgpt2 sobre 2.000 filas de dolly-15k | MIT | Hugging Face, 310 descargas |
| distilgpt2 (modelo base) | 82 M | 1.024 tokens | Destilacion de GPT-2 | MIT | Hugging Face, ampliamente usado |
| GPT-2 small | 124 M | 1.024 tokens | Preentrenamiento causal | MIT | Hugging Face |
| Modelos instruct pequenos tipo TinyLlama o Phi-1.5 | 1.100 M - 1.300 M | 2.048 tokens | Preentrenamiento + SFT | Apache 2.0 / MIT | Hugging Face |

La comparacion se limita a modelos de la misma familia y escala, ya que no se han publicado benchmarks de domain-assistant que permitan contrastar rendimiento. Frente a distilgpt2, este modelo anade el formato de instrucciones pero reduce la longitud de contexto efectiva a 256 tokens y no documenta mejoras medibles en tareas estandar. Frente a modelos instruct de mayor tamano, la diferencia de capacidad es de ordenes de magnitud.

## Limitaciones y advertencias

- Modelo muy pequeno (82 M parametros) entrenado con muy pocos datos (2.000 filas): las respuestas pueden ser incorrectas, repetitivas o incoherentes, tal como advierte el autor.
- Riesgo elevado de alucinacion factual; no debe usarse para consejo medico, legal o de seguridad.
- Contexto efectivo de 256 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Idiomas soportados no declarados; el dataset base es mayoritariamente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- No se documentan sesgos conocidos, pero al heredar el preentrenamiento de GPT-2 y el dataset dolly-15k puede reproducir sesgos presentes en esos datos.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales declaradas.
- Sin soporte declarado de tool calling, agentes ni modo de razonamiento; no apto para pipelines de produccion que requieran fiabilidad.
- No hay variantes cuantizadas publicadas (GGUF, AWQ, GPTQ) ni datos de throughput medidos, lo que limita su uso directo en servidores de inferencia optimizados.
- El repositorio tiene 0 likes y 310 descargas, sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gulparamoosa/domain-assistant
- Modelo base distilgpt2: https://huggingface.co/distilbert/distilgpt2
- Dataset databricks/databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Documentacion de text-generation-inference: https://huggingface.co/docs/text-generation-inference
- Documentacion de transformers (pipeline de text-generation): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextGenerationPipeline
