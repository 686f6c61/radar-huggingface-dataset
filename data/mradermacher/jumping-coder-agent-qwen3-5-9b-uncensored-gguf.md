# mradermacher/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF generado por mradermacher a partir del modelo original Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, publicado por el usuario master-is-six. Se trata, por tanto, de una conversión de pesos orientada a inferencia local eficiente, no de un modelo entrenado de nuevo por el autor del repositorio. El nombre sugiere una base Qwen3.5 de 9B ajustada para tareas de código y agentes con un proceso de "uncensoring", aunque la model card no aporta detalles sobre el entrenamiento ni sobre la arquitectura subyacente.

El dato técnico más relevante y llamativo es la discrepancia entre el nombre (9B) y el recuento real de parámetros en safetensors declarado en la ficha de Hugging Face: 456.010.480 parámetros, es decir, aproximadamente 0,46B. Esta cifra es incompatible con un modelo de 9B y sugiere que el recuento corresponde a un componente parcial (por ejemplo, un módulo de visión o un subconjunto de tensores) o que la ficha está incompleta. El tamaño del repositorio, 1,5 GB, es coherente con un modelo de aproximadamente 0,5B a 1B en cuantizaciones de 4 a 8 bits, no con un 9B completo en múltiples cuantizaciones.

El modelo se distribuye exclusivamente en GGUF, con un conjunto de cuantizaciones que va desde Q2_K hasta Q8_0 e incluye variantes IQ4_XS y F16. No se dispone de información sobre licencia, idiomas soportados, pipeline ni resultados de evaluación, lo que limita seriamente cualquier recomendación de uso en producción sin una validación previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, basado en Qwen3.5; no confirmado) |
| Parametros totales | 456.010.480 segun safetensors en la ficha (discrepante con el "9B" del nombre) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo original se distribuye aparte |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo original en la informacion proporcionada. El nombre sugiere una base Qwen3.5, lo que implicaria una arquitectura transformer con atencion por grupos de consultas (GQA) y posiblemente atencion lineal o híbrida segun la generacion Qwen3.5, pero esto no se confirma en la model card. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado.

Lo unico documentado en el repositorio es el proceso de cuantizacion: la model card incluye metadatos de la herramienta de conversion (quantize_version 2, output_tensor_quantised 1, convert_type hf) y la lista de cuantizaciones generadas. No hay informacion sobre decodificacion especulativa, modos de razonamiento ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto y codigo: el nombre del modelo apunta a un ajuste orientado a programacion y agentes, aunque no hay evaluacion que lo respalde.
- Razonamiento multi-paso y uso como agente: el sufijo "Agent" sugiere soporte para flujos de agente, pero no se documenta tool calling ni function calling en la model card.
- Modo "uncensored": el nombre indica que se han reducido o eliminado filtros de rechazo, lo que implica menor alineacion de seguridad.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.
- Etiquetas think: no se mencionan en la informacion disponible.

## Casos de uso

- Prototipado local de asistentes de codigo: al distribuirse en GGUF con cuantizaciones desde Q2_K hasta Q8_0, puede ejecutarse en llama.cpp u Ollama en equipos de gama media para experimentar con generacion de codigo, siempre validando la calidad real del modelo base.
- Pruebas de pipelines de agentes en entornos aislados: el nombre sugiere orientacion a agentes; puede usarse para validar orquestacion de herramientas en un sandbox antes de comprometerse con un modelo mayor.
- Investigacion sobre alineacion y modelos "uncensored": util para estudiar el comportamiento de modelos con filtros reducidos en tareas de evaluacion de seguridad, en un entorno controlado.
- Despliegue en dispositivos con recursos limitados: las cuantizaciones Q2_K y Q3_K_S permiten ejecucion en CPU o GPUs de gama baja, adecuado para demos y pruebas de concepto.
- Generacion de codigo en herramientas de desarrollo offline: integrable en editores o scripts que requieran inferencia sin conexion, dado el formato GGUF y su compatibilidad con llama.cpp.
- Comparacion de cuantizaciones: el repositorio ofrece un espectro amplio de cuantizaciones, lo que permite medir el impacto de la precision en la calidad de salida para un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~0,46B a ~1B parametros, las cuantizaciones Q4_K_M ocuparian aproximadamente 0,3-0,7 GB; F16 alrededor de 0,9-2 GB. Si el modelo real fuese de 9B, Q4_K_M requeriria unos 5-6 GB y F16 unos 18 GB, pero el recuento de parametros de la ficha no respalda esa cifra.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para las cuantizaciones bajas si el modelo es de ~0,5B; para un 9B real se recomendaria RTX 3090/4090 (24 GB) o A100/H100 para F16.
- Cabe en GPU consumer: si, en la mayoria de tarjetas recientes, para las cuantizaciones Q4 y superiores segun el tamano real.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de informacion suficiente sobre el modelo base ni sobre alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia critica entre el nombre (9B) y el recuento de parametros en safetensors (456M): verificar el tamano real antes de planificar el despliegue.
- Ausencia total de licencia declarada: no se puede asumir uso comercial sin consultar al autor original del modelo base.
- Modelo "uncensored": menor alineacion de seguridad, mayor riesgo de generar contenido inapropiado o danino; no recomendado para aplicaciones orientadas al usuario final sin filtros adicionales.
- Sin benchmarks ni evaluaciones publicadas: la calidad real del modelo es desconocida.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos que lo cuantifiquen.
- Idiomas y contexto no documentados: no se puede garantizar soporte multilingue ni ventanas de contexto largas.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Es una cuantizacion de terceros, no el modelo original: posibles perdidas de calidad respecto a los pesos completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Modelo original: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
