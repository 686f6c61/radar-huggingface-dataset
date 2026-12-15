# hyeminboo/Rotus-Metis

## Resumen

Rotus-Metis es un modelo multimodal de tipo image-text-to-text desarrollado por hyeminboo (con la colaboracion de los grupos ewha-mmai y Accio-Lab) que parte de Accio-Lab/Metis-8B-RL como modelo base. Su propuesta principal es una etapa de post-entrenamiento llamada Rotus, orientada a calibrar el comportamiento de rechazo (refusal) en agentes multimodales que usan herramientas: el modelo aprende a rechazar preguntas que no pueden responderse a partir de la imagen y a explicar que evidencia falta.

El backbone subyacente es Qwen3-VL-8B, con 8.767.123.696 parametros totales segun los metadatos del Hub, y el entrenamiento se ha realizado sobre el dataset HARD, evaluandose en el benchmark HARD-X. La relevancia actual radica en que la mayoria de los agentes multimodales tienden a responder con seguridad aunque la imagen no contenga la informacion requerida; Rotus-Metis aborda explicitamente ese fallo de calibracion, un problema critico en despliegues reales donde una respuesta inventada es peor que una negativa justificada.

El modelo se publica bajo licencia Apache 2.0, en formato safetensors y compatible con la libreria transformers, con un tamano de repositorio de 17,5 GB. Esta orientado al idioma ingles y su pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3-VL-8B) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Rotus-Metis conserva la arquitectura de su modelo base, Accio-Lab/Metis-8B-RL, cuyo backbone es Qwen3-VL-8B, un transformer multimodal disenado para tareas de image-text-to-text. No se ha introducido ningun cambio estructural respecto al base: la contribucion del modelo es exclusivamente de post-entrenamiento.

El entrenamiento consiste en una etapa de calibracion denominada Rotus, aplicada sobre Metis-8B-RL, que ensena al agente a rechazar preguntas no respondibles a partir de la imagen y a explicar la evidencia ausente. Los datos de entrenamiento provienen del dataset HARD (hyeminboo/HARD) y la evaluacion se realiza sobre HARD-X (hyeminboo/HARD-X). Los tags del modelo indican uso de reinforcement learning, aunque no se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los algoritmos concretos de RL empleados. Tampoco se detalla si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto multimodal a partir de imagenes y texto (pipeline image-text-to-text).
- Razonamiento sobre contenido visual combinado con instrucciones en lenguaje natural.
- Rechazo calibrado: capacidad de negarse a responder cuando la imagen no contiene la evidencia necesaria, explicando que informacion falta.
- Soporte de tool use / function calling, segun los tags del modelo (tool-use, agent).
- Comportamiento orientado a agentes multimodales y razonamiento multi-paso.
- Capacidad conversacional (tag conversational).
- Entrenamiento especifico en refusal mediante reinforcement learning.
- Idioma: ingles unicamente segun el campo language del Hub.

## Casos de uso

- **Atencion al cliente con imagenes adjuntas**: el modelo puede analizar capturas o fotos enviadas por el usuario y, cuando la imagen no contiene la informacion necesaria para resolver la consulta, rechazar la peticion e indicar que evidencia falta, evitando respuestas inventadas.
- **Verificacion documental y peritaje visual**: en flujos donde un agente debe confirmar si una imagen contiene un dato concreto (por ejemplo, un importe en una factura o una fecha en un ticket), el rechazo calibrado reduce falsos positivos en la extraccion.
- **Agentes multimodales con herramientas**: integrado en pipelines de agentes que combinan vision con llamadas a APIs (busqueda, calculo, bases de datos), el modelo decide cuando debe invocar una herramienta y cuando debe rechazar por falta de evidencia visual.
- **Moderacion y control de calidad de anotaciones**: util para revisar datasets de imagen-texto, marcando pares donde la respuesta no esta respaldada por la imagen.
- **Asistentes de accesibilidad**: descripcion de imagenes con honestidad epistémica, indicando explicitamente cuando un elemento no es visible o no se puede determinar.
- **Evaluacion de sistemas de IA multimodal**: como referencia para medir la calibracion de rechazo de otros agentes, usando el benchmark HARD-X asociado.
- **Investigacion en refusal y calibracion**: punto de partida para experimentos de post-entrenamiento con RL sobre comportamiento de negativa en modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark HARD-X (hyeminboo/HARD-X) como referencia de evaluacion, pero no incluye cifras de rendimiento en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8.767 millones de parametros, una inferencia en precision completa (fp16/bf16) requeriria del orden de 17-18 GB de VRAM solo para pesos, mas overhead de activaciones y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encajaria en GPUs de 24 GB o superiores en fp16 (por ejemplo, RTX 4090, A10, L4 con cuantizacion) y en A100/H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: previsiblemente si en GPUs de 24 GB (RTX 3090/4090) en fp16, y en GPUs de 16 GB con cuantizacion de 8 bits o inferior; no se confirman cuantizaciones soportadas en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rotus-Metis | 8,77 B | no disponible | Multimodal + refusal calibrado con RL | Apache 2.0 | Hugging Face (hyeminboo/Rotus-Metis) |
| Accio-Lab/Metis-8B-RL | no disponible (base) | no disponible | Agente multimodal base | no disponible | Hugging Face |
| Qwen3-VL-8B | no disponible (backbone) | no disponible | Modelo multimodal generalista | no disponible | no disponible |

La comparativa se limita a los modelos referenciados en la informacion disponible (modelo base y backbone). No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el modelo esta entrenado especificamente para reducir respuestas no fundamentadas en la imagen, pero no se aportan metricas que cuantifiquen la mejora ni garantias en dominios fuera de HARD.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (Accio-Lab/Metis-8B-RL) y del backbone Qwen3-VL-8B, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad; el repo pesa 17,5 GB; no se documentan cuantizaciones ni despliegues alternativos; la evaluacion se limita a HARD-X segun la model card.
- La fecha de creacion indicada en los metadatos del Hub es 2026-12-15, dato que conviene verificar antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyeminboo/Rotus-Metis
- Modelo base: https://huggingface.co/Accio-Lab/Metis-8B-RL
- Dataset de entrenamiento (HARD): https://huggingface.co/datasets/hyeminboo/HARD
- Benchmark de evaluacion (HARD-X): https://huggingface.co/datasets/hyeminboo/HARD-X
- Codigo de Rotus: https://github.com/ewha-mmai/rotus
- Codigo de Metis: https://github.com/Accio-Lab/Metis
- Cita: Boo, Hyemin; Byeon, Yeongeun; Lee, Jiyoung. "Calibrated Refusal Optimization for Multimodal Tool-Use Agents", Proceedings of the AAAI Conference on Artificial Intelligence, 2027.
