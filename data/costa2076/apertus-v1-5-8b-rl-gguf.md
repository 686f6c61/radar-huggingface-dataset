# Costa2076/Apertus-v1.5-8B-RL-GGUF

## Resumen

Costa2076/Apertus-v1.5-8B-RL-GGUF es una cuantización en formato GGUF del modelo base swiss-ai/Apertus-v1.5-8B-RL, publicada por el usuario Costa2076 en Hugging Face. El objetivo de esta versión es ofrecer los pesos originales cuantizados en Q4_K_M y Q5_K_M para su ejecución con llama.cpp y herramientas compatibles, reduciendo el requisito de VRAM sin salir del ecosistema de inferencia local.

El modelo base procede de Swiss AI y tiene 8.609.083.456 parámetros (aproximadamente 8,6 mil millones), lo que lo sitúa en la categoría de modelos de ~8B para generación de texto multilingüe y uso conversacional. La licencia Apache 2.0 permite uso comercial y modificación, y el repo ocupa 11,6 GB en total, coherente con varias cuantizaciones del mismo checkpoint de 8B.

La relevancia de esta ficha es práctica: permite a desarrolladores e investigadores evaluar rápidamente si esta cuantización encaja en su infraestructura (GPU de consumo, estaciones de trabajo o servidores sin aceleradores de gama alta) antes de adoptarla en producción. No se dispone de información detallada sobre el entrenamiento o el rendimiento del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el modelo base, no detallada en la información disponible) |
| Parametros totales | 8.609.083.456 (~8,6B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF) |
| Idiomas soportados | Multilingüe (etiqueta genérica; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base swiss-ai/Apertus-v1.5-8B-RL más allá de su naturaleza de transformer de ~8,6B parámetros para generación de texto. Tampoco se especifican los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO, aunque el sufijo "RL" del nombre del modelo base sugiere que se aplicó algún tipo de refinamiento por refuerzo.

Esta publicación concreta es una cuantización de terceros: el autor Costa2076 ha convertido los pesos del modelo base a formato GGUF con niveles Q4_K_M y Q5_K_M. No se ha documentado en la información disponible si la cuantización incluyó calibración específica, evaluación de pérdida tras cuantizar ni comparación con el modelo original en tareas de referencia.

## Capacidades

- Generación de texto en formato conversacional y de un solo turno.
- Soporte multilingüe declarado mediante la etiqueta "multilingual", sin lista detallada de idiomas.
- Compatible con endpoints de Hugging Face (etiqueta endpoints_compatible).
- Ejecución en llama.cpp y runtimes compatibles con GGUF.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio, modo thinking ni razonamiento multi-paso.

## Casos de uso

- Inferencia local en estaciones de trabajo: cargar la cuantización Q4_K_M (~5 GB) o Q5_K_M (~6 GB) en llama.cpp para prototipos de generación de texto sin depender de APIs externas.
- Asistentes conversacionales autoalojados: desplegar el modelo en un servidor propio con Apache 2.0 para aplicaciones internas de chat donde la confidencialidad de los datos sea prioritaria.
- Evaluación comparativa de cuantizaciones: medir la degradación de calidad entre Q4_K_M y Q5_K_M frente al modelo base en tareas de generación abierta para decidir el nivel óptimo de compresión.
- Integración en aplicaciones de escritorio: usar los GGUF con bindings de llama.cpp en herramientas de escritorio (por ejemplo, asistentes de redacción o resumen) que deban funcionar offline.
- Generación de texto multilingüe en entornos con recursos limitados: aprovechar la etiqueta multilingüe del modelo base en tareas de redacción o traducción informal cuando no se dispone de GPUs de datacenter.
- Base para fine-tuning ligero o adaptación con LoRA: partir del modelo original y usar la cuantización para validar prototipos antes de invertir en entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M en torno a 5-6 GB; Q5_K_M en torno a 6-7 GB (estimación basada en el tamaño de parámetros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para Q4_K_M; 8-12 GB para Q5_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: llama.cpp, Ollama (a partir del GGUF), y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui. vLLM y TGI no soportan GGUF de forma nativa en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Costa2076/Apertus-v1.5-8B-RL-GGUF | ~8,6B | No disponible | Apache 2.0 | GGUF |
| swiss-ai/Apertus-v1.5-8B-RL (base) | ~8,6B | No disponible | Apache 2.0 | Safetensors (previsible, no confirmado) |
| Otras cuantizaciones GGUF de modelos ~8B | ~7-9B | Variable | Variable | GGUF |

No se dispone de datos de rendimiento ni de modelos comparables concretos en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce pérdida de precisión frente al modelo base; conviene validar la calidad en las tareas objetivo antes de usarla en producción.
- No se han publicado evaluaciones de sesgo, alucinación ni robustez para esta cuantización ni para el modelo base en la información disponible.
- La lista concreta de idiomas soportados no está documentada; la etiqueta "multilingual" es genérica.
- La longitud de contexto no está especificada, lo que impide garantizar el comportamiento en conversaciones largas.
- El autor de la cuantización es un usuario individual (Costa2076); no hay garantía de mantenimiento ni de actualizaciones futuras.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia del modelo base swiss-ai/Apertus-v1.5-8B-RL de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Costa2076/Apertus-v1.5-8B-RL-GGUF
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-RL
