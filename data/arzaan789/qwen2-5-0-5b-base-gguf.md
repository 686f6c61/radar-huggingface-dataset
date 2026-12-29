# arzaan789/qwen2.5-0.5b-base-gguf

## Resumen
Repositorio de cuantizaciones GGUF del modelo base Qwen/Qwen2.5-0.5B, publicado por el usuario arzaan789. Se trata de una conversión directa sin fine-tuning: los pesos originales se convierten con `convert_hf_to_gguf.py` de llama.cpp y se cuantizan con `llama-quantize` en un Apple Silicon. Con 494.032.768 parámetros no de embedding y un tamaño de repositorio de 0,9 GB, el objetivo es facilitar la ejecución local en equipos modestos y en Mac con memoria unificada.

El modelo hereda la arquitectura Qwen2 (transformer decoder-only) y la licencia Apache 2.0 del original. Es relevante porque permite probar el 0.5B de Qwen2.5 en entornos sin GPU dedicada mediante Ollama o llama.cpp, aunque no incorpora mejoras de entrenamiento propias y el autor no publica benchmarks ni datos de evaluación.

El repositorio está etiquetado como compatible con endpoints y conversacional, pero la model card aclara que no hubo fine-tuning en esta versión (los fine-tunes LoRA de la serie se entrenaron por separado y se fusionaron en los pesos fuente).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada del modelo base) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (variantes generadas con llama-quantize; la card cita q4_k_m como ejemplo) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen/Qwen2.5-0.5B: un transformer decoder-only con normalización RMSNorm, embeddings rotatorios (RoPE) y atención con QKV bias, según la especificación pública del modelo base. Este repositorio no modifica dicha arquitectura; solo cambia el formato de serialización a GGUF mediante las herramientas de llama.cpp.

No hubo entrenamiento adicional en este repositorio: la model card indica explícitamente "Conversion only". Como contexto de la serie, el autor señala que los fine-tunes LoRA asociados se entrenaron en un Apple M2 con 8 GB de memoria unificada usando datos sintéticos y plantillas pequeñas, y se fusionaron en los pesos fuente, pero esos pesos no son los de este repositorio. No se documentan número de tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO.

## Capacidades
- Generación de texto autoregresiva en modo completado, heredada del modelo base Qwen2.5 0.5B.
- Uso como modelo base para fine-tuning LoRA y para experimentación local.
- Ejecución en CPU y Apple Silicon mediante llama.cpp y Ollama.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Etiqueta `conversational`, aunque el modelo base es de tipo base y no está ajustado con plantillas de chat específicas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso
- Pruebas de integración de llama.cpp: validar pipelines de cuantización y carga de GGUF en local antes de desplegar modelos mayores, usando el archivo q4_k_m como smoke test.
- Prototipado en Apple Silicon: ejecutar generación de texto en un Mac con memoria unificada limitada (por ejemplo, 8 GB) mediante Ollama con `hf.co/arzaan789/qwen2.5-0.5b-base-gguf`.
- Base para fine-tuning LoRA: partir de este 0.5B para adaptar tareas específicas con datasets pequeños y sintéticos, tal y como el propio autor documenta en su serie.
- Generación de texto en dispositivos sin GPU: completar plantillas o prompts cortos en CPU con llama-cli, útil para entornos de CI o pruebas unitarias de aplicaciones de IA.
- Evaluación comparativa de cuantizaciones: medir degradación de perplejidad entre variantes GGUF del mismo modelo base en tareas de completado.
- Educación y demostraciones: ilustrar el flujo `convert_hf_to_gguf.py` + `llama-quantize` en talleres o documentación técnica sobre despliegue local de LLM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente "No benchmark claims are made".

## Requisitos de hardware
- VRAM estimada: aproximadamente 0,3-0,5 GB para cuantizaciones de 4 bits (q4_k_m) y en torno a 0,8-1,0 GB en fp16, según los 494 M de parámetros y el tamaño de repositorio de 0,9 GB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en RTX 3050, RTX 4060, RTX 4090, y en Apple Silicon con memoria unificada (el autor usó un M2 de 8 GB para la serie de fine-tunes).
- Opciones de despliegue: llama.cpp (`llama-cli -m model-q4_k_m.gguf`), Ollama (`ollama run hf.co/arzaan789/qwen2.5-0.5b-base-gguf`), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arzaan789/qwen2.5-0.5b-base-gguf | 494 M | no disponible | Apache 2.0 | GGUF en HF | Conversión sin fine-tuning |
| Qwen/Qwen2.5-0.5B | 494 M | no disponible en esta ficha | Apache 2.0 | safetensors en HF | Modelo base original |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible en esta ficha | Apache 2.0 | HF | Variante ajustada para instrucciones |
| Llama 3.2 1B | ~1,2 B | no disponible en esta ficha | Llama 3.2 Community License | HF | Mayor tamaño y restricciones de licencia distintas |

## Limitaciones y advertencias
- Es un modelo base sin ajuste instruccional: no sigue instrucciones de forma fiable y puede producir completados incoherentes ante prompts conversacionales.
- Riesgo de alucinación elevado por su tamaño reducido y por la ausencia de etapas de alineación (RLHF/DPO) documentadas.
- La model card no documenta idiomas soportados; el multilingüismo del modelo base no está verificado en este repositorio.
- La etiqueta `conversational` puede inducir a error: no hay plantilla de chat ni fine-tuning conversacional en estos pesos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar la atribución al modelo base Qwen.
- Sin benchmarks publicados: no se debe asumir rendimiento equivalente al Qwen2.5-0.5B original sin validación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de calidad ni de mantenimiento.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/arzaan789/qwen2.5-0.5b-base-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Herramienta de conversión (llama.cpp): https://github.com/ggml-org/llama.cpp
