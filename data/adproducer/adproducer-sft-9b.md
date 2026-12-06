# AdProducer/AdProducer-SFT-9B

## Resumen

AdProducer-SFT-9B es el checkpoint de ajuste fino supervisado (SFT) presentado en el artículo *AdProducer: Towards Agentic Advertising Video Generation*. Se trata de un fine-tune de parámetros completos sobre Qwen3.5-9B, con la torre de visión congelada, entrenado para actuar como agente que transforma un breve creativo publicitario en un guion gráfico (storyboard) planificado plano a plano, fundamentado en información real del producto. El modelo no genera vídeo por sí mismo: produce el storyboard que después consume un generador de vídeo congelado.

El modelo resuelve un problema concreto del flujo publicitario: cuando se envía un brief directamente a un generador de vídeo, el resultado suele fallar en la fidelidad del producto (forma, colores, logotipo), en la exactitud de los datos en pantalla y en la expresión de los argumentos de venta. AdProducer intercala una fase agéntica de descubrimiento y verificación de información del producto y de recuperación de referencias visuales oficiales antes de redactar el storyboard, lo que mejora esas dimensiones sin reentrenar el generador de vídeo.

Es relevante ahora porque el equipo publica de forma abierta el modelo SFT y el modelo RL posterior, los datos de entrenamiento, el código y un banco de evaluación específico, AdCreation-Bench, con 305 briefs publicitarios en ocho dominios. La licencia Apache 2.0 facilita su reutilización comercial. El modelo se distribuye en formato transformers con pesos safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B, con torre de visión congelada durante el ajuste |
| Parametros totales | El repositorio declara 9B en el nombre; el recuento real de safetensors publicado es de 1.469.680 (dato inconsistente con el nombre del modelo, ver limitaciones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

AdProducer-SFT-9B es un ajuste fino de parámetros completos de Qwen3.5-9B en el que se congela la torre de visión y se entrena el resto del modelo. El entrenamiento se realizó con ms-swift sobre 3.710 trayectorias agénticas durante 2 épocas. Estas trayectorias corresponden al flujo agéntico de AdProducer: descubrimiento y verificación de información del producto, recuperación de referencias visuales oficiales y composición de un storyboard plano a plano. El modelo es el punto de partida de la etapa de aprendizaje por refuerzo que dio lugar a AdProducer-RL-9B.

La innovación principal no reside en la arquitectura del modelo base, sino en el flujo agéntico que el ajuste supervisado internaliza: el modelo aprende a razonar sobre el producto antes de planificar la narración visual, y a transferir el storyboard resultante a distintos generadores de vídeo sin reentrenamiento. El repositorio incluye la orden de entrenamiento y los datos en `training/sft/` del repositorio de GitHub. No se documentan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO en esta etapa SFT.

## Capacidades

- Generación de storyboards publicitarios a partir de un brief creativo breve, con planificación plano a plano.
- Comprensión de imágenes (pipeline image-text-to-text) para procesar referencias visuales del producto.
- Razonamiento agéntico multi-paso: descubrimiento, verificación y recuperación de información del producto antes de redactar.
- Fundamentación en información real del producto para mejorar la exactitud de datos en pantalla (especificaciones, argumentos de venta).
- Producción de guiones que un generador de vídeo congelado puede convertir en vídeo, con transferencia a otros generadores.
- Conversación multi-turno (etiqueta conversational en el repositorio).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no documentado explícitamente, aunque el flujo agéntico implica invocación de herramientas de búsqueda y recuperación.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Generación de storyboards publicitarios: dado un brief corto, el modelo produce un guion plano a plano con el producto como eje; es adecuado porque el ajuste SFT está especializado exactamente en esa tarea y en ese formato de salida.
- Verificación de datos de producto en creatividades: el flujo agéntico permite contrastar especificaciones y argumentos antes de incluirlos en el guion, reduciendo errores factuales en el anuncio final.
- Preproducción en agencias: el equipo creativo entrega un brief y obtiene un storyboard revisable antes de gastar presupuesto en generación de vídeo, lo que abarata la iteración.
- Automatización de pipelines de vídeo publicitario: el storyboard se conecta a un generador de vídeo congelado; al transferirse a otros generadores, permite cambiar de proveedor sin reentrenar el modelo.
- Evaluación y benchmarking de agentes publicitarios: junto con AdCreation-Bench (305 briefs en ocho dominios), sirve para medir calidad de storyboard, exactitud de producto y expresión de argumentos de venta.
- Investigación en generación agéntica multimodal: al publicarse datos, código y checkpoints SFT y RL, es una base para estudiar ajuste supervisado seguido de RL en tareas de planificación visual.
- Personalización por dominio: al ser un fine-tune abierto con Apache 2.0, un equipo puede partir de este checkpoint para adaptarlo a sectores concretos (moda, alimentación, electrónica) con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo introduce AdCreation-Bench y reporta mejoras cualitativas en exactitud de producto, exactitud de información, expresión de argumentos de venta, diseño de planos y calidad visual frente a enviar el brief directamente al generador de vídeo, pero no se proporcionan cifras numéricas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable, dada la inconsistencia entre el nombre (9B) y el recuento de safetensors publicado (1.469.680). Como referencia orientativa para un modelo de 9B en precisión completa (fp16) harían falta en torno a 18 GB de VRAM, y alrededor de 9-10 GB en cuantización de 8 bits, pero estas cifras son estimaciones genéricas y no están confirmadas por el autor.
- GPU recomendadas: no disponibles en la información proporcionada; para un 9B multimodal en fp16 se situaría en el rango de A100 40 GB, H100 o RTX 4090 (24 GB).
- ¿Cabe en GPU de consumo? Probablemente sí en una RTX 4090 (24 GB) en fp16 si el modelo es realmente de 9B, y en GPUs de 12-16 GB con cuantización; no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); el repositorio indica compatibilidad con endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdProducer-SFT-9B | 9B (nombre) / recuento safetensors inconsistente | No disponible | Storyboard publicitario agéntico | Apache 2.0 | Hugging Face |
| AdProducer-RL-9B | 9B (nombre) | No disponible | Storyboard publicitario agéntico (tras RL) | Apache 2.0 (según repositorio del proyecto) | Hugging Face |
| Qwen3.5-9B (base) | 9B | No disponible | Modelo multimodal general | Según licencia del base | Hugging Face |

La comparación más directa es con AdProducer-RL-9B, la versión posterior al aprendizaje por refuerzo del mismo proyecto, y con el Qwen3.5-9B original, del que este modelo es un fine-tune. No se dispone de datos de benchmarks para comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Inconsistencia en el recuento de parámetros: el nombre indica 9B, pero el recuento real de safetensors publicado es de 1.469.680, lo que sugiere un problema en el repositorio o en la indexación. Verificar antes de desplegar.
- El modelo no genera vídeo: solo produce storyboards; requiere un generador de vídeo externo para el resultado final.
- Es un checkpoint intermedio (SFT); el propio proyecto publica una versión RL posterior que probablemente rinde mejor en la tarea final.
- Riesgo de alucinación en la información del producto: aunque el flujo agéntico busca verificar datos, no hay garantía de exactitud factual en producción.
- Idiomas soportados no documentados; no se puede asumir buen rendimiento en castellano sin evaluación propia.
- Longitud de contexto no documentada; limita la planificación de briefs largos o con muchas referencias.
- Sesgos: no documentados en la información disponible; al entrenarse con datos publicitarios, puede heredar sesgos de representación de producto y de mercado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias del modelo base Qwen3.5-9B y de los datos de entrenamiento.
- Solo 79 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido, poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/AdProducer/AdProducer-SFT-9B
- Modelo RL del proyecto: https://huggingface.co/AdProducer/AdProducer-RL-9B
- Página del proyecto: https://lky-ang.github.io/AdProducer-page/
- Código: https://github.com/lky-ang/AdProducer
- Artículo: https://arxiv.org/abs/2611.31466
- Dataset de entrenamiento: https://huggingface.co/datasets/AdProducer/AdProducer-Train-Data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
