# atom-llm/atom-Qwen3-4B-Thinking-2507-dms

## Resumen

atom-Qwen3-4B-Thinking-2507-dms es un ajuste fino del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, desarrollado por el equipo atom-llm (Farid Adilazuarda, Piotr Nawrot y Edoardo M. Ponti). El modelo aplica RLVR (Reinforcement Learning with Verifiable Rewards) sobre prompts de hasta 160.000 tokens e incorpora un mecanismo de memoria KV denominado DMS (one-shot eviction), en el que cada entrada de la caché KV se conserva o se descarta una sola vez. El objetivo es habilitar razonamiento y generación de alta calidad en contextos muy largos con un coste de memoria de atención reducido.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Thinking-2507, con 4.023.297.536 parámetros totales (aproximadamente 4.000 millones) y pesos en safetensors (tamaño del repositorio: 8,1 GB). Mantiene la licencia Apache 2.0 del modelo base y se distribuye a través de Hugging Face con la librería transformers, aunque requiere el paquete `atom` y `trust_remote_code=True` para cargar el código personalizado de la memoria comprimida.

Su relevancia actual radica en que aborda uno de los cuellos de botella principales de los modelos de contexto largo: el crecimiento lineal de la memoria KV con la longitud de la secuencia. Según la model card, DMS conserva una precisión media del 54,3 % en tareas de contexto largo, frente al 56,8 % del modelo con memoria completa, lo que supone una degradación de solo 2,5 puntos porcentuales a cambio de un uso de memoria significativamente menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con memoria KV comprimida mediante one-shot eviction (DMS) |
| Parametros totales | 4.023.297.536 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado con prompts de hasta 160K tokens; la longitud máxima de inferencia no se especifica en la información disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-4B-Thinking-2507, un transformer denso de aproximadamente 4.000 millones de parámetros con modo de razonamiento extendido (thinking). Sobre esa base, atom-llm aplica RLVR sobre prompts de hasta 160.000 tokens, lo que entrena al modelo para operar en regimenes de contexto muy largo. La innovación central es DMS (one-shot eviction): un esquema de gestión de la caché KV en el que cada entrada se decide una única vez (se conserva o se descarta) en lugar de reevaluarse continuamente. Esto reduce el coste de memoria de atención durante la generación sin reentrenar la arquitectura subyacente. La model card cita el artículo "Training at Long Context via an Adaptive-Size Refreshable Memory" (Adilazuarda, Nawrot y Ponti, 2026) como referencia del método.

No se detalla en la información disponible la composición exacta del dataset de RLVR, el número total de tokens de entrenamiento ni si se aplicaron fases adicionales de DPO o RLHF más allá del RLVR. El modelo requiere el paquete `atom` instalado desde GitHub y, para servir con memoria comprimida, un fork de SGLang v0.5.23 (`sglang_atom.serve`).

## Capacidades

- Generación de texto y razonamiento multi-paso en modo thinking, heredado de Qwen3-4B-Thinking-2507.
- Procesamiento de contextos largos (hasta 160K tokens en entrenamiento) con memoria KV comprimida mediante DMS.
- Razonamiento sobre documentos extensos: las tareas evaluadas incluyen MRCR, LongBench v1 y v2, CorpusQA, DocMath y FRAMES.
- Respuesta a preguntas sobre corpus y matemáticas documentales (DocMath).
- Generación conversacional mediante plantilla de chat (`apply_chat_template`).
- Servido compatible con la API de OpenAI a través del servidor SGLang modificado.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.
- Cobertura multilingüe: no documentada.

## Casos de uso

- Análisis de documentación técnica extensa: el modelo puede ingerir manuales o especificaciones de hasta 160K tokens y responder preguntas concretas, gracias al entrenamiento con RLVR sobre prompts largos y a la memoria DMS que evita el crecimiento descontrolado de la caché KV.
- Revisión de contratos y documentos legales: con contexto largo y tareas de tipo CorpusQA, es adecuado para localizar cláusulas y responder preguntas de detalle sobre expedientes completos.
- Razonamiento matemático sobre informes financieros: la evaluación en DocMath (62,4 % con DMS) lo sitúa como opción para extraer y calcular sobre tablas y cifras dentro de documentos extensos.
- Asistente de investigación sobre corpus científicos: la tarea FRAMES (62,5 % con DMS) mide la capacidad de responder preguntas que requieren integrar información de múltiples documentos, un escenario típico de revisión bibliográfica.
- Despliegue en entornos con VRAM limitada: al reducir la memoria KV con DMS, permite servir contextos largos en GPUs donde el modelo con memoria completa no cabría, usando el servidor SGLang modificado con API compatible con OpenAI.
- Generación de código y razonamiento técnico: hereda las capacidades de Qwen3-4B-Thinking-2507 en tareas de programación, aunque no se han publicado resultados específicos de HumanEval en la información disponible.
- Chat multi-turno con historial largo: la plantilla de chat y el contexto extendido permiten conversaciones con historial acumulado sin truncar, útil en atención al cliente o asistentes internos.

## Benchmarks y rendimiento

Resultados de la model card en tareas de contexto largo (precisión en %, media de tres semillas). "Capped" es la proporción de respuestas que alcanzaron el límite de tokens.

| Memoria | MRCR | LongBench v2 | CorpusQA | DocMath | FRAMES | LongBench v1 QA | Media | Capped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Full | 49,3 | 44,7 | 57,0 | 62,6 | 65,6 | 61,4 | 56,8 | 0,3 |
| RefMem | 45,6 | 45,9 | 56,6 | 62,7 | 64,0 | 61,3 | 56,0 | 0,6 |
| **DMS** | **43,2** | **42,5** | **55,1** | **62,4** | **62,5** | **60,2** | **54,3** | **0,3** |

La variante DMS pierde 2,5 puntos de media frente a la memoria completa, con la mayor caída en MRCR (6,1 puntos) y la menor en DocMath (0,2 puntos). No se han publicado resultados de benchmarks generales (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.023 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 8 GB; la memoria KV adicional depende de la longitud de contexto y del esquema DMS, que la reduce respecto a la memoria completa.
- GPU recomendadas: una GPU con 16-24 GB de VRAM (RTX 4090, A10G, L4) debería bastar para los pesos en bf16 con contexto moderado; para contextos cercanos a 160K tokens se recomienda A100 (40/80 GB) o H100.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización, aunque no se documentan variantes cuantizadas.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el paquete `atom`; servidor SGLang v0.5.23 modificado (`sglang_atom.serve --arm sw`) con API compatible con OpenAI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atom-Qwen3-4B-Thinking-2507-dms | ~4,0B | Hasta 160K en entrenamiento | DMS (one-shot eviction) | Apache 2.0 | Hugging Face, requiere paquete `atom` |
| Qwen3-4B-Thinking-2507 (base) | ~4,0B | Contexto nativo de Qwen3 (no especificado aquí) | Memoria KV completa | Apache 2.0 | Hugging Face, transformers estándar |
| Variante Full del mismo ajuste | ~4,0B | Hasta 160K | Memoria KV completa | Apache 2.0 | Referenciada en la model card, no publicada como checkpoint separado en la información disponible |

La comparativa con alternativas de otros autores (por ejemplo, modelos de 4B con contexto largo de otras familias) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible frente a memoria completa: 2,5 puntos de media en tareas de contexto largo, con caída máxima de 6,1 puntos en MRCR. No es equivalente al modelo con memoria completa.
- Dependencia de código personalizado: requiere `trust_remote_code=True` y el paquete `atom` instalado desde GitHub, lo que añade riesgo de mantenimiento y de seguridad en la cadena de suministro.
- Soporte de servido limitado: solo se documenta el fork de SGLang v0.5.23; no hay soporte oficial para vLLM, TGI, llama.cpp u Ollama.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe homogéneo.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de contexto largo con información dispersa, la evicción de entradas KV puede eliminar detalles relevantes.
- Sesgos: no se documenta ninguna evaluación de sesgos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3 y el código `atom` deben verificarse por separado en cuanto a sus propias condiciones.
- Madurez: el modelo tiene 15 descargas y 0 likes en Hugging Face, con creación en noviembre de 2026; es un artefacto de investigación con escasa validación comunitaria.
- Contexto máximo de inferencia no especificado: aunque se entrena con 160K tokens, no se indica el límite efectivo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atom-llm/atom-Qwen3-4B-Thinking-2507-dms
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Paper del método: https://github.com/atom-llm/atom/blob/main/paper.pdf
- Código: https://github.com/atom-llm/atom
- Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
