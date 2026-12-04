# jaydeepb/llama-3.2-1b-code-run1

## Resumen

llama-3.2-1b-code-run1 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B realizado por Jaydeep Borkar y colaboradores como artefacto de investigación para el paper "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027). No es un modelo orientado a producción ni a generación de código de calidad: es una pieza experimental diseñada para inducir y estudiar la memorización de secuencias de código durante el fine-tuning.

El modelo se entrena durante una época sobre una muestra de 1 millón de secuencias de 128 tokens extraídas de The Stack (bigcode/the-stack), con learning rate 5e-5 y schedule coseno. Su propósito es servir como "Run 1" del estudio: las secuencias que memoriza se utilizan para entrenar un clasificador que predice, a partir del modelo base antes del fine-tuning, qué secuencias serán memorizadas. Un segundo modelo ("Run 2"), entrenado sobre una muestra distinta, se usa para evaluar dicho clasificador.

Por tanto, su relevancia no reside en sus capacidades generativas (limitadas por el tamaño de 1.235.814.400 parámetros y una ventana de contexto corta), sino en su utilidad como herramienta de investigación sobre privacidad, memorización y riesgo de filtrado de datos en modelos de lenguaje. La información publicada sobre arquitectura interna, idiomas y benchmarks es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 1B) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenamiento con secuencias de 128 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Llama 3.2 1B, un transformer decoder-only denso de aproximadamente 1.236 millones de parámetros. El ajuste fino se realiza durante una única época sobre una muestra de 1 millón de secuencias de 128 tokens procedentes de The Stack, el corpus público de código de BigCode. Los hiperparámetros declarados son learning rate 5e-5 y schedule coseno. No se detalla en la model card si se emplearon técnicas adicionales como RLHF, DPO, empaquetado de secuencias o precisión mixta.

La innovación técnica del trabajo no está en el modelo en sí, sino en el método que lo rodea: el uso de este "Run 1" para identificar empíricamente qué secuencias se memorizan y entrenar con ellas un clasificador que predice memorización a partir del modelo base. El "Run 2", entrenado sobre una muestra independiente, sirve para validar ese clasificador. Este enfoque permite anticipar el riesgo de memorización antes de ejecutar el fine-tuning, lo que tiene implicaciones directas en privacidad y cumplimiento normativo.

## Capacidades

- Generación de texto autoregresiva estándar, heredada del modelo base Llama 3.2 1B.
- Generación y continuación de código, dado el dominio de entrenamiento (The Stack), aunque sin garantía de calidad por el reducido número de épocas y la longitud de secuencia de entrenamiento.
- Memorización reproducible de secuencias concretas del corpus de entrenamiento, que es precisamente la capacidad que el modelo está diseñado para exhibir y estudiar.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas ni modo thinking.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre memorización: el modelo permite reproducir experimentos en los que se mide qué secuencias de código quedan memorizadas tras un fine-tuning controlado, usando exactamente los mismos hiperparámetros publicados.
- Entrenamiento de clasificadores de riesgo de memorización: las secuencias memorizadas por este "Run 1" se emplean como conjunto de etiquetas positivas para entrenar el clasificador descrito en el paper, que predice memorización desde el modelo base.
- Auditoría de privacidad en pipelines de datos: sirve como referencia para evaluar si un corpus de código contiene secuencias con alta probabilidad de ser memorizadas y, por tanto, potencialmente filtrables.
- Estudio de extracción de datos de entrenamiento: al memorizar fragmentos concretos de The Stack, facilita experimentos de data extraction y de defensas frente a los mismos.
- Validación metodológica en artículos académicos: el par Run 1 / Run 2 permite replicar el protocolo de evaluación del paper con muestras independientes.
- Docencia y formación en seguridad de LLM: por su tamaño reducido y su comportamiento documentado, es útil como ejemplo didáctico de memorización y de los riesgos asociados al fine-tuning sobre código público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 2,5 GB solo para pesos, más overhead de activaciones y caché KV; viable en GPUs consumer con 6-8 GB o más.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,3 GB de pesos; en 4 bits, en torno a 0,7 GB, más overhead.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o evaluación masiva, A100 o H100 aportan mayor throughput.
- Cabe holgadamente en GPU consumer, incluida la gama de entrada con suficiente VRAM.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta endpoints_compatible), y herramientas compatibles con safetensors como vLLM; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama-3.2-1b-code-run1 | 1.235.814.400 | no disponible (entrenado a 128 tokens) | Investigacion sobre memorizacion | Llama 3.2 Community License | Hugging Face (jaydeepb) |
| meta-llama/Llama-3.2-1B | 1.235.814.400 | 128K tokens (modelo base oficial) | Generacion de texto general | Llama 3.2 Community License | Hugging Face (meta-llama) |
| bigcode/starcoder2-3b | 3.000 millones aprox. | 16K tokens aprox. | Generacion de codigo | BigCode OpenRAIL-M | Hugging Face (bigcode) |
| Qwen2.5-Coder-1.5B | 1.500 millones aprox. | 32K tokens aprox. | Generacion de codigo | Apache 2.0 | Hugging Face (Qwen) |

La comparación relevante es con el modelo base: este ajuste no busca mejorar capacidades, sino inducir memorización controlada. Frente a modelos de código de tamaño similar, carece de entrenamiento específico orientado a calidad y de contexto largo documentado.

## Limitaciones y advertencias

- Modelo de investigación: no está diseñado ni validado para uso en producción, generación de código fiable ni tareas generales.
- Riesgo elevado de memorización y filtrado: por diseño, reproduce secuencias de The Stack, lo que puede exponer código con licencias restrictivas o datos sensibles.
- Riesgo de alucinación y de continuaciones incoherentes, agravado por el entrenamiento corto (una época) y secuencias de solo 128 tokens.
- Contexto de entrenamiento muy corto (128 tokens); no se documenta la ventana de contexto efectiva del modelo resultante.
- Idiomas soportados no documentados; el dominio principal es código, no lenguaje natural multilingüe.
- Licencia Llama 3.2 Community License: uso comercial sujeto a los términos de Meta y a la Acceptable Use Policy; además, la licencia del corpus de código subyacente puede imponer restricciones adicionales.
- Sin datos publicados de benchmarks, evaluación de sesgos ni métricas de calidad.
- El repositorio tiene 561 descargas y 0 likes, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/llama-3.2-1b-code-run1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset: https://huggingface.co/datasets/bigcode/the-stack
- Paper: https://arxiv.org/abs/2611.38437
- Licencia Llama 3.2: LICENSE.txt en el repositorio del modelo
- Acceptable Use Policy: USE_POLICY.md en el repositorio del modelo
