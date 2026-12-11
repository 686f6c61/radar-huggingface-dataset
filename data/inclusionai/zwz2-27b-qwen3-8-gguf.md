# inclusionAI/ZwZ2-27B-Qwen3.8-GGUF

## Resumen

ZwZ2-27B-Qwen3.8-GGUF es la distribucion en formato GGUF del modelo multimodal ZwZ2-27B-Qwen3.8, desarrollado por inclusionAI como parte del proyecto "Zooming without Zooming v2". Se trata de un modelo vision-language (image-text-to-text) que parte de la base Qwen3.8-27B y aplica el mismo metodo y datos de entrenamiento que la variante original basada en Qwen3.6-27B. El resultado es un modelo capaz de razonar sobre imagenes y texto de forma conjunta, disenado para tareas de percepcion multimodal generalizable.

La relevancia de esta publicacion reside en su empaquetado: ofrece los pesos en FP16, Q8_0 y Q4_K_M tanto para el modelo de lenguaje como para el codificador visual y el proyector (`mmproj`), lo que permite ejecutar un modelo de aproximadamente 27.000 millones de parametros en hardware de consumo mediante llama.cpp. El repositorio ocupa 101 GB e incluye todas las combinaciones de precision.

El modelo resuelve el problema de desplegar inferencia multimodal de calidad en entornos locales, sin depender de APIs propietarias, bajo licencia Apache 2.0. Su enfoque, segun el paper asociado, va "de ver detalles a conectar evidencia", es decir, prioriza la integracion de informacion visual dispersa para tareas de percepcion complejas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.8-27B + codificador visual y proyector mmproj) |
| Parametros totales | 26.895.998.464 (aprox. 26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16, Q8_0, Q4_K_M (tanto para LLM como para vision encoder/proyector) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por un modelo de lenguaje Qwen3.8-27B y un codificador visual con proyector (`mmproj`) que inyecta las representaciones de imagen en el espacio del LLM. La distribucion GGUF separa ambos componentes en ficheros independientes, de modo que el usuario debe emparejar un fichero de lenguaje con su `mmproj` correspondiente; se permite combinar niveles de precision distintos entre ambos.

El entrenamiento reutiliza los datos y el metodo del proyecto ZwZ2, en concreto el dataset `inclusionAI/ZwZ2-RL-VQA`, que sugiere un ajuste con refuerzo (RL) sobre tareas de pregunta-respuesta visual. La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset. El paper asociado (arXiv:2610.37037) describe el enfoque "Zooming without Zooming v2", orientado a percepcion multimodal generalizable mediante la conexion de evidencia visual, aunque la informacion proporcionada no incluye los detalles internos de esa innovacion.

## Capacidades

- Generacion de texto y razonamiento sobre contenido textual.
- Comprension de imagenes y respuesta a preguntas visuales (VQA).
- Descripcion de imagenes y analisis de contenido visual.
- Razonamiento multimodal que combina evidencia visual dispersa (enfoque del proyecto).
- Conversacion multi-turno con entrada de imagen y texto (pipeline image-text-to-text, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) para servir via API OpenAI-compatible con `llama-server`.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponible en la informacion.
- Idiomas: unicamente ingles declarado.

## Casos de uso

- Descripcion automatica de imagenes en ingles: el modelo puede generar descripciones detalladas de fotografias o capturas mediante `llama-mtmd-cli` con el `mmproj` adecuado, util para catalogacion de contenido visual.
- Pregunta-respuesta visual (VQA) local: integrable en aplicaciones de asistencia que respondan preguntas sobre imagenes sin enviar datos a servicios externos, gracias al despliegue con llama.cpp.
- Analisis de documentos escaneados: extraccion de informacion de capturas o imagenes de texto en ingles, aprovechando la componente vision-language.
- Prototipado de agentes multimodales: servir el modelo con `llama-server` como API compatible con OpenAI permite conectarlo a frameworks de agentes que necesiten entrada de imagen.
- Investigacion en percepcion multimodal: el modelo y su paper sirven como referencia reproducible para estudiar tecnicas de conexion de evidencia visual.
- Despliegue en hardware de consumo: con la cuantizacion Q4_K_M el modelo puede ejecutarse en estaciones de trabajo con GPU consumer, habilitando experimentacion sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece FP16, Q8_0 y Q4_K_M para medir el impacto de la cuantizacion en tareas visuales.

## Benchmarks y rendimiento

La model card referencia resultados del modelo original ZwZ2-27B-Qwen3.8 (antes de la conversion a GGUF) sobre 25 benchmarks, presentados como imagenes (`zwz2_performance_highlights.png` y `zwz2_qwen38_27b_results.png`) que no estan disponibles como texto en la informacion proporcionada. Se mencionan dos datos concretos:

| Benchmark / metrica | Qwen3.8-27B | ZwZ2-27B-Qwen3.8 |
|---|---|---|
| AgentVista (209 tareas, fallos de API como incorrectos) | 11,96 % | 21,05 % |

El resto de puntuaciones (MMLU, HumanEval, GSM8K, etc.) no se han publicado como valores numericos en la informacion disponible; solo se indica que existen graficos con los resultados de los 25 benchmarks y que MMLongBench* usa el subconjunto visual-core de 25 tareas no-Counting.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por tamano, FP16 ronda los 54 GB solo para el LLM, Q8_0 aproximadamente 27-29 GB y Q4_K_M en torno a 15-17 GB, a lo que hay que sumar el `mmproj` (varios GB segun precision).
- GPU recomendadas: para FP16, A100/H100 de 80 GB; para Q8_0, GPU de 40-48 GB (A100 40 GB, A6000); para Q4_K_M, GPU consumer de 24 GB (RTX 4090, RTX 3090) con margen limitado.
- Cabe en GPU consumer: si, en configuracion Q4_K_M en tarjetas de 24 GB; Q8_0 requiere hardware profesional.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` para CLI, `llama-server` para API OpenAI-compatible con interfaz web). Se requiere una build reciente con soporte multimodal Qwen3.5.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ZwZ2-27B-Qwen3.8-GGUF | ~26,9 B | no disponible | Apache 2.0 | GGUF | Vision-language, solo ingles |
| ZwZ2-27B (base Qwen3.6-27B) | no disponible | no disponible | Apache 2.0 | safetensors/GGUF | Variante original del mismo proyecto |
| Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible | Modelo base de lenguaje, sin componente vision |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas de la misma categoria; las unicas cifras comparativas son las de AgentVista frente a Qwen3.8-27B.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- La cuantizacion puede degradar la precision; la propia model card advierte de que los resultados publicados corresponden al modelo original sin cuantizar.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en descripcion de imagenes ambiguas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Longitud de contexto no especificada, lo que dificulta planificar cargas con documentos largos o muchas imagenes.
- Requiere builds recientes de llama.cpp con soporte multimodal Qwen3.5; versiones antiguas pueden no cargar el `mmproj`.
- Es imprescindible emparejar el fichero de lenguaje con su `mmproj` correspondiente; omitirlo impide el procesamiento de imagenes.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.
- El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detallan limites de produccion (rate limits, concurrencia).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8-GGUF
- Modelo base: https://huggingface.co/inclusionAI/ZwZ2-27B-Qwen3.8
- Proyecto en GitHub: https://github.com/inclusionAI/Zooming-without-Zooming-v2
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/zooming-without-zooming-v2
- Paper (arXiv): https://arxiv.org/html/2610.37037v1
- Dataset de entrenamiento: https://huggingface.co/datasets/inclusionAI/ZwZ2-RL-VQA
- llama.cpp: https://github.com/ggml-org/llama.cpp
