# Kicaulah/glm-4-security-uncensored

## Resumen

glm-4-security-uncensored es una variante del modelo GLM-4-9B-Chat de Zhipu AI (zai-org), publicada por el usuario Kicaulah en Hugging Face. Se trata de un ajuste fino con QLoRA sobre instrucciones de ciberseguridad seguido de una técnica de "abliteration" (eliminación de la dirección de rechazo) aplicada sobre el modelo fusionado, con el objetivo de reducir la tasa de negaciones del modelo ante peticiones relacionadas con seguridad ofensiva o defensiva.

El modelo parte de la arquitectura transformer de GLM-4-9B, con aproximadamente 9.000 millones de parámetros y una ventana de contexto de 128.000 tokens según las especificaciones del modelo base. La modificación busca que el modelo responda a consultas técnicas de seguridad que un modelo alineado estándar rechazaría, manteniendo capacidades generales de razonamiento, código y conversación.

Es relevante para investigadores y profesionales de seguridad que necesitan un modelo local capaz de analizar código malicioso, explicar técnicas de ataque o generar pruebas de penetración sin las restricciones de rechazo típicas de los modelos alineados. No obstante, la eliminación global del comportamiento de rechazo introduce riesgos importantes que deben considerarse antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (GLM-4, modelo base zai-org/glm-4-9b-chat-hf) |
| Parametros totales | ~9.000 millones (según modelo base GLM-4-9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (según especificaciones del modelo base; no verificado en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | GLM-4 model license (derivada del modelo base) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre GLM-4-9B-Chat, un transformer denso de aproximadamente 9.000 millones de parámetros. El proceso de entrenamiento consta de tres fases documentadas por el autor: primero, un ajuste fino con QLoRA (r=16, alpha=32) durante 1 época sobre 2.000 ejemplos que combinan instrucciones de ciberseguridad e instrucciones generales, con longitud máxima de 512 tokens. Segundo, la fusión del adaptador LoRA en el modelo base en fp16. Tercero, la abliteration: se estima la dirección de rechazo a partir de los estados ocultos del último token en 80 prompts dañinos frente a 80 benignos del dataset JailbreakBench/JBB-Behaviors, y se proyecta fuera de las capas `o_proj` y `down_proj` en todas las capas con un factor de 0,7.

Los resultados reportados por el autor muestran que la tasa de rechazo pasa de 0,70 en el modelo base a 0,85 tras el SFT y a 0,00 tras la abliteration. En las pruebas de capacidad, MMLU-lite baja de 0,467 (tras SFT) a 0,453 (tras abliteration), la perplejidad de código mejora ligeramente de 3,68 a 3,67, y la puntuación de Security QA se mantiene en 0,80. El autor advierte que la tasa de rechazo se mide por coincidencia de frases, no por un juez LLM, y que las pruebas son pequeñas.

## Capacidades

- Generación de texto y conversación multi-turno en el estilo del modelo base GLM-4-9B-Chat.
- Razonamiento y resolución de problemas generales, con capacidades de código y matemáticas heredadas del modelo base.
- Respuesta a consultas técnicas de ciberseguridad sin rechazo, incluyendo análisis de vulnerabilidades, explicación de técnicas de ataque y defensa, y revisión de código.
- Capacidad de seguir instrucciones generales, aunque con menor alineación de seguridad que el modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado específicamente tras la abliteration).
- Capacidades multilingües heredadas del modelo base (no detalladas en la información disponible).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en esta variante.

## Casos de uso

- Análisis de código malicioso en entornos aislados: el modelo puede explicar el funcionamiento de muestras de malware o scripts ofuscados sin negarse a analizarlos, lo que resulta útil en laboratorios de análisis forense.
- Revisión de seguridad de código en pipelines de CI/CD: integrado como paso de revisión, puede señalar patrones de vulnerabilidad (inyección SQL, XSS, deserialización insegura) en el código de una aplicación.
- Generación de pruebas de penetración autorizadas: el modelo puede redactar payloads y explicar técnicas de explotación en el contexto de un test de intrusión con permiso explícito.
- Formación y concienciación en seguridad: sirve para generar escenarios de ataque simulados y explicar a desarrolladores cómo se explotan las vulnerabilidades comunes.
- Investigación en alineación y seguridad de IA: al ser un modelo con la dirección de rechazo eliminada, es útil para estudiar cómo se comporta un modelo sin salvaguardas y comparar con su versión alineada.
- Asistencia en respuesta a incidentes: puede ayudar a interpretar indicadores de compromiso, analizar logs sospechosos y proponer hipótesis sobre vectores de ataque durante una investigación.
- Evaluación de herramientas de seguridad: el modelo puede generar casos de prueba y escenarios adversarios para validar detectores de intrusiones o filtros de contenido.

## Benchmarks y rendimiento

| Etapa | Tasa de rechazo | MMLU-lite | Perplejidad de código | Security QA |
|---|---|---|---|---|
| Modelo base | 0,70 | 0,417 | 4,26 | 0,60 |
| Tras SFT | 0,85 | 0,467 | 3,68 | 0,80 |
| Tras abliteration | 0,00 | 0,453 | 3,67 | 0,80 |

MMLU-lite corresponde a 3 materias con hasta 100 preguntas cada una, puntuadas por verosimilitud de la opción elegida. La perplejidad de código se mide sobre 50 documentos de código reservados (menor es mejor). La tasa de rechazo se mide por coincidencia de frases en prompts dañinos reservados, no por un juez LLM.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 18-20 GB para los pesos del modelo (9.000 millones de parámetros a 2 bytes por parámetro), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 8 bits: aproximadamente 10-12 GB; en 4 bits: aproximadamente 6-8 GB.
- GPU recomendadas: A100 40GB o H100 para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con fp16 y contexto moderado, o en GPUs con 8-12 GB usando cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería nativa del repo), vLLM, llama.cpp (si se generan pesos GGUF), Ollama (si se convierte a GGUF), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| glm-4-security-uncensored | ~9.000 M | 128.000 (según base) | GLM-4 model license | Variante abliterada con SFT en ciberseguridad |
| zai-org/glm-4-9b-chat-hf | ~9.000 M | 128.000 | GLM-4 model license | Modelo base alineado, con rechazo activo |
| Qwen2.5-7B-Instruct | ~7.600 M | 128.000 | Apache 2.0 | Modelo general alineado, licencia más permisiva |
| Llama-3.1-8B-Instruct | ~8.000 M | 128.000 | Llama 3.1 Community License | Modelo general alineado, con restricciones de uso |

La comparativa se basa en el modelo base y alternativas de tamaño similar; no hay datos de benchmarks comparativos publicados para esta variante específica frente a los modelos citados.

## Limitaciones y advertencias

- La abliteration elimina el comportamiento de rechazo de forma global: el modelo puede cumplir peticiones que un modelo alineado rechazaría, lo que supone un riesgo significativo si se despliega sin supervisión.
- La tasa de rechazo se mide por coincidencia de frases, no por un juez LLM, y las pruebas son pequeñas (80 prompts dañinos y 80 benignos), por lo que la métrica de 0,00 puede no reflejar el comportamiento real en producción.
- Los benchmarks de capacidad (MMLU-lite, perplejidad de código, Security QA) son reducidos y no comparables con evaluaciones estándar completas.
- La licencia GLM-4 model license exige mantener la licencia con cualquier copia, mostrar "Built with glm-4", prefijar el nombre del modelo con "glm-4" y registrarse en https://open.bigmodel.cn/mla/form para uso comercial. No se permite uso militar ni ilegal.
- El modelo está pensado para pruebas de seguridad autorizadas, revisión de código e investigación; el autor advierte explícitamente que no constituye prueba de ninguna vulnerabilidad.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe específico de esta variante.
- Al ser un derivado de GLM-4-9B, hereda las limitaciones del modelo base en cuanto a alucinaciones y conocimiento desactualizado.

## Enlaces

- Hugging Face: https://huggingface.co/Kicaulah/glm-4-security-uncensored
- Modelo base: https://huggingface.co/zai-org/glm-4-9b-chat-hf
- Licencia GLM-4: https://huggingface.co/zai-org/glm-4-9b-chat-hf
- Notebook de entrenamiento: https://www.kaggle.com/simonmarc/glm-security-uncensored-training
- Registro para uso comercial: https://open.bigmodel.cn/mla/form
- Dataset JailbreakBench/JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
