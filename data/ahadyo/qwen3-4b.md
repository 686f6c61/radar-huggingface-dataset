# ahadyo/Qwen3-4B

## Resumen

Qwen3-4B es un modelo de lenguaje causal denso de 4.022 millones de parámetros (3.6B sin embeddings) desarrollado por el equipo Qwen de Alibaba. Forma parte de la tercera generación de la familia Qwen, que combina modelos densos y de mezcla de expertos (MoE). Este checkpoint concreto, publicado por el usuario ahadyo bajo el identificador `ahadyo/Qwen3-4B`, es un fine-tune del modelo base `Qwen/Qwen3-4B-Base` y conserva la licencia Apache 2.0 del original.

La innovación principal de la familia Qwen3 es la capacidad de alternar entre un modo de razonamiento (thinking) y un modo de respuesta directa (non-thinking) dentro del mismo modelo, controlable mediante el parámetro `enable_thinking` en la plantilla de chat. Esto permite usar el mismo checkpoint tanto para tareas de lógica compleja, matemáticas y código como para diálogo general de baja latencia.

El modelo ofrece 32.768 tokens de contexto nativo, ampliable a 131.072 mediante YaRN, soporte para más de 100 idiomas y capacidades de agentes con integración de herramientas externas. Es relevante ahora porque ofrece un equilibrio entre tamaño (ejecutable en GPU de consumo) y capacidades de razonamiento que antes requerían modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 4.022.468.096 (4.0B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativo; 131.072 con YaRN |
| Tipos de cuantizacion | No especificado en la informacion disponible; compatible con GGUF, AWQ y GPTQ a traves de herramientas de la comunidad |
| Idiomas soportados | Mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen3-4B es un transformer causal denso con 36 capas y atención con query grouping (GQA) de 32 cabezas para queries y 8 para claves/valores, lo que reduce el coste de memoria del KV cache frente a atención multi-cabeza completa. El modelo tiene 4.0B parámetros totales, de los cuales 3.6B corresponden a parámetros no-embedding.

El entrenamiento sigue el pipeline de la familia Qwen3: preentrenamiento sobre un corpus masivo multilingüe seguido de post-entrenamiento con alineación de preferencias humanas (RLHF/DPO según la documentación de la familia). La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset para este checkpoint concreto. La innovación técnica destacable es el modo dual thinking/non-thinking integrado en un único modelo, que permite al usuario decidir en tiempo de inferencia si quiere cadenas de razonamiento explícitas (envueltas en etiquetas think) o respuestas directas.

## Capacidades

- Generación de texto y diálogo multi-turno con alineación de preferencias humanas.
- Razonamiento complejo en modo thinking: matemáticas, lógica y resolución de problemas paso a paso.
- Generación de código y razonamiento sobre código.
- Cambio dinámico entre modo thinking y non-thinking mediante el parámetro `enable_thinking`.
- Soporte de tool calling y function calling en ambos modos.
- Capacidades de agente para tareas multi-paso con integración de herramientas externas.
- Multilingüe: más de 100 idiomas y dialectos, con instrucciones y traducción.
- Escritura creativa, role-playing y seguimiento de instrucciones.
- Contexto largo de hasta 131.072 tokens con YaRN.

## Casos de uso

- Asistente de atención al cliente: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 32K tokens nativos) y alternar a modo non-thinking para respuestas rápidas de bajo coste en consultas simples.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar tests, usando el modo thinking para tareas de refactorización compleja.
- Agentes autónomos: su capacidad de multi-step reasoning y function calling permite construir agentes que consultan APIs, bases de datos o servicios externos de forma secuencial.
- Tutoría educativa de matemáticas: el modo thinking expone la cadena de razonamiento, útil para explicar la resolución de problemas paso a paso al estudiante.
- Traducción y localización multilingüe: con soporte de más de 100 idiomas, adecuado para pipelines de traducción automática con instrucciones específicas de tono y formato.
- Procesamiento de documentos largos: con YaRN y 131K tokens de contexto puede resumir contratos, informes o artículos extensos en una sola pasada.
- Despliegue en edge o GPU de consumo: al ser un modelo de 4B, cabe en GPUs consumer cuantizado, permitiendo asistentes locales sin conexión a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint concreto. La model card remite al blog y la documentación oficial de Qwen3 para las evaluaciones de la familia, pero no incluye cifras específicas para `ahadyo/Qwen3-4B`.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB solo para pesos, más overhead de KV cache y activaciones (10-12 GB en total).
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): alrededor de 3-4 GB, ejecutable en GPUs consumer de gama media.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para uso en GPU de consumo.
- Cabe en GPU consumer: sí, especialmente cuantizado en 4 u 8 bits; en FP16 requiere al menos 12 GB de VRAM (RTX 3060 12GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: vLLM (>=0.8.5) con `--enable-reasoning --reasoning-parser deepseek_r1`, SGLang (>=0.4.6.post1) con `--reasoning-parser qwen3`, llama.cpp, Ollama, LM Studio, MLX-LM, KTransformers y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B (este checkpoint) | 4.0B | 32K nativo / 131K YaRN | Apache 2.0 | Hugging Face |
| Qwen3-4B (original Qwen) | 4.0B | 32K nativo / 131K YaRN | Apache 2.0 | Hugging Face |
| Qwen2.5-3B | 3.1B | 32K nativo / 131K YaRN | Apache 2.0 | Hugging Face |
| Llama 3.2 3B | 3.2B | 128K | Llama 3.2 Community | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para este checkpoint concreto. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un fine-tune de terceros (`ahadyo`) sobre el modelo base oficial; no cuenta con la validación ni el soporte del equipo Qwen. Para producción se recomienda evaluar el checkpoint original `Qwen/Qwen3-4B`.
- El modelo puede alucinar hechos, especialmente en modo non-thinking donde no hay cadena de razonamiento verificable.
- En modo thinking puede generar repeticiones sin fin si no se ajustan los parámetros de muestreo; la model card recomienda `presence_penalty=1.5` y `Temperature=0.6`, `TopP=0.95`.
- El contexto nativo es de 32.768 tokens; superar ese límite sin activar YaRN degrada la calidad.
- Aunque soporta más de 100 idiomas, el rendimiento puede ser desigual en idiomas de bajos recursos.
- La licencia Apache 2.0 permite uso comercial, pero el autor del fine-tune no ofrece garantías sobre el comportamiento del checkpoint.
- No se han publicado evaluaciones de sesgo ni de seguridad específicas para este checkpoint.
- El repositorio tiene 249 descargas y 0 likes, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahadyo/Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo original Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper de referencia (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
