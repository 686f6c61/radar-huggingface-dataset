# 0xzknw/K2-Horizon-7B-GGUF

## Resumen

K2-Horizon-7B-GGUF es la colección de cuantizaciones GGUF del modelo base IFM/K2-Horizon-7B, publicada por el usuario 0xzknw (autor de la aplicación MLXL3). El modelo original lo desarrolla IFM (MBZUAI Institute of Foundation Models) bajo licencia Apache-2.0. Esta ficha describe la variante cuantizada, orientada a inferencia local con llama.cpp, no el checkpoint original en BF16.

El modelo cuenta con 8.999.178.240 parámetros reales (aproximadamente 9B, comercializado como 7B) y una longitud de contexto declarada de 524.288 tokens, aunque el contexto práctico depende de la memoria disponible y de la configuración de la caché KV. Está especializado en generación de texto conversacional y dispone de un modo de razonamiento (reasoning effort) configurable mediante la plantilla de chat incrustada, que por defecto se ajusta a esfuerzo alto.

La relevancia de esta publicación radica en que ofrece cuantizaciones verificables y reproducibles (checksums SHA-256, artefacto de imatrix, comandos exactos) generadas directamente desde el GGUF BF16 del editor, no desde el checkpoint FP8. Además, incluye una validación de calidad de cuantización frente a BF16 con métricas de perplejidad y divergencia KL, lo que permite evaluar la pérdida de fidelidad de cada nivel de compresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base IFM/K2-Horizon-7B; soporte específico en fork de llama.cpp K2Horizon) |
| Parametros totales | 8.999.178.240 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 524.288 tokens (declarada); práctica limitada por memoria y KV-cache |
| Tipos de cuantizacion | Q8_0 (8,92 GiB), Q6_K (6,89 GiB), Q4_K_M (5,21 GiB); imatrix de 5,10 MiB como artefacto de reproducibilidad |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado desde BF16 GGUF; el repo ocupa 22,6 GB) |

## Arquitectura y entrenamiento

La información disponible en esta ficha no detalla la arquitectura interna del modelo base IFM/K2-Horizon-7B ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es que requiere un fork específico de llama.cpp (rama `model/K2Horizon` del repositorio MBZUAI-IFM/llama.cpp), lo que indica que incorpora modificaciones de arquitectura no presentes aún en las builds upstream de llama.cpp en el momento de la publicación. La plantilla de chat incrustada expone un parámetro de esfuerzo de razonamiento con valor por defecto alto.

El trabajo técnico documentado en esta publicación se centra en la cuantización: Q6_K y Q4_K_M se generaron con una importance matrix de 252 tensores recolectada sobre 200 fragmentos de 512 tokens (~100k tokens) del split de entrenamiento de WikiText-2. La imatrix se recolectó con el modelo Q8_0 porque el grafo BF16 (16,76 GiB) excedía el límite de working set de Metal en el equipo local; se midió que Q8_0 es un proxy cercano a BF16 con un KLD medio de 0,000467. Los tensores de salida y de embedding de tokens usan el fallback de cuantización mixta estándar de llama.cpp porque la recolección de imatrix no procesa `output.weight` por defecto.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incrustada.
- Modo de razonamiento configurable (reasoning effort), con valor por defecto alto según la recomendación del editor.
- Contexto largo declarado de hasta 524.288 tokens, útil para documentos extensos si la memoria lo permite.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con Apple Silicon o GPU de consumo: las cuantizaciones Q4_K_M (5,21 GiB) y Q6_K (6,89 GiB) permiten ejecutar el modelo en equipos con 8-12 GB de memoria gráfica o unificada mediante llama.cpp.
- Procesamiento de documentos largos: con contexto declarado de 524.288 tokens, se pueden analizar contratos, informes o bases de código extensas en una sola pasada, ajustando `-c` y la configuración de KV-cache a la memoria disponible.
- Asistentes conversacionales autoalojados: la plantilla de chat y el modo de razonamiento permiten desplegar un asistente con esfuerzo de razonamiento alto para consultas complejas y reducirlo para respuestas rápidas.
- Evaluación de calidad de cuantización: los artefactos de imatrix y las métricas PPL/KLD publicadas permiten reproducir el pipeline y comparar el impacto de cada quant antes de elegir uno para producción.
- Prototipado en pipelines de CI: los checksums SHA-256 y las revisiones exactas (commit del fork, revisión del repo fuente) facilitan la verificación de integridad y la reproducibilidad de despliegues.
- Investigación sobre cuantización con imatrix: el repositorio sirve como caso de estudio de recolección de importance matrix con corpus WikiText-2 y de comparación de PPL y divergencia KL frente a BF16.
- Sustitución de modelos de 7-9B en flujos existentes de llama.cpp: al ser GGUF compatible con `llama-cli`, se integra en scripts y herramientas ya basadas en llama.cpp, siempre que se use la build con soporte K2 Horizon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se documenta una prueba de regresión local de calidad de cuantización sobre WikiText-2 (dos fragmentos de 256 tokens, logits frente a BF16, commit `35999d101cf2233fc54f09c3c8d599da7303ce02`):

| Quant | PPL | KLD medio vs BF16 | RMS Δp | Mismo token top |
|---|---:|---:|---:|---:|
| BF16 | 11,508836 ± 2,043381 | — | — | — |
| Q8_0 | 11,508721 ± 2,041464 | 0,000467 ± 0,000052 | 0,476% | 98,031% |
| Q6_K | 11,500250 ± 2,039763 | 0,004487 ± 0,000333 | 1,767% | 93,701% |
| Q4_K_M | 11,884325 ± 2,101731 | 0,025116 ± 0,002599 | 3,922% | 88,189% |

El propio autor advierte que se trata de una prueba de regresión local deliberadamente pequeña, no de un benchmark general de capacidades, y recomienda evaluación específica por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,2 GB para Q4_K_M, ~6,9 GB para Q6_K y ~8,9 GB para Q8_0, más el espacio de la caché KV según el contexto configurado.
- GPU recomendadas: no se especifican en la información; el autor valida en Metal (Apple Silicon) y menciona GPU de Windows en el contexto de su aplicación MLXL3. Para contexto largo conviene GPU con 24 GB o más (RTX 4090, A100, H100).
- GPU de consumo: Q4_K_M y Q6_K caben en tarjetas de 8-12 GB; Q8_0 requiere al menos 10-12 GB libres. El contexto de 524.288 tokens no es viable en GPU de consumo.
- Opciones de despliegue: llama.cpp con soporte K2 Horizon (fork `model/K2Horizon` de MBZUAI-IFM/llama.cpp, commit `35999d101cf2233fc54f09c3c8d599da7303ce02`). No se garantiza compatibilidad con builds upstream de llama.cpp, Ollama, vLLM o TGI en el momento de la publicación.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ejemplo de ejecución del autor: `llama-cli -m K2-Horizon-7B-Q4_K_M.gguf -ngl 99 -c 32768 --temp 1.0 --top-p 0.95 -n 32768`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoría. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| K2-Horizon-7B-GGUF (esta ficha) | ~9B | 524.288 | Apache-2.0 | GGUF | Requiere fork de llama.cpp |
| IFM/K2-Horizon-7B (base) | ~9B | 524.288 | Apache-2.0 | BF16/FP8 | Checkpoint original |
| Alternativas de ~7-9B | no disponible | no disponible | no disponible | no disponible | Sin datos comparables en la información |

## Limitaciones y advertencias

- Idiomas: solo se declara inglés (`language: en`); el rendimiento en castellano no está verificado.
- Compatibilidad: el soporte K2 Horizon no está en builds upstream de llama.cpp publicadas en el momento de la publicación; es necesario usar el fork del editor o una build futura que lo incluya.
- Contexto: los 524.288 tokens son un límite declarado; el contexto real depende de la memoria y de la configuración de KV-cache, y en hardware de consumo será muy inferior.
- Calidad de cuantización: Q4_K_M presenta un KLD medio de 0,025116 y solo un 88,189% de coincidencia en el token top frente a BF16; para tareas sensibles conviene Q6_K o Q8_0.
- La validación publicada es una prueba de regresión pequeña sobre WikiText-2, no una evaluación de capacidades; no garantiza el comportamiento en tareas específicas.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse sobre el modelo base IFM/K2-Horizon-7B.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar la model card del modelo base para condiciones y atribución.
- Los tensores `output.weight` y de embedding usan cuantización mixta por defecto, lo que puede introducir diferencias adicionales frente a BF16.
- El repositorio ocupa 22,6 GB; la descarga completa incluye todas las cuantizaciones, no solo la elegida.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/0xzknw/K2-Horizon-7B-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- GGUF BF16 del editor: https://huggingface.co/IFM/K2-Horizon-7B-GGUF
- Fork de llama.cpp con soporte K2 Horizon: https://github.com/MBZUAI-IFM/llama.cpp/tree/model/K2Horizon
- Aplicación MLXL3 del autor: https://github.com/0xZKnw/mlxl3
