# kristian-onestack/pythia-llm-9b-GGUF

## Resumen

`pythia-llm-9b-GGUF` es una cuantización Q4_K_M en formato GGUF del modelo Qwen3.5-9B, afinada mediante LoRA por el usuario kristian-onestack para el producto Pythia Analytics en su modo Hybrid Local. El objetivo declarado es la extracción estricta de datos de informes SEC en JSON con citas del tipo `C<int>` y el enrutado de 36 herramientas MCP de escritorio, tareas que el modelo base no garantiza de forma nativa.

El artefacto principal es `pythia-llm-9b-Q4_K_M.gguf`, con un tamaño de 5,43 GiB y un SHA-256 publicado, listo para ejecutarse con Ollama mediante `ollama pull`. El ajuste se realizó con Unsloth QLoRA sobre una única NVIDIA RTX 5060 Ti de 16 GB de VRAM, lo que lo convierte en un caso representativo de adaptación de un modelo de 9.197 millones de parámetros en hardware de consumo.

La relevancia radica en su enfoque: en lugar de competir en benchmarks generales, el modelo está especializado en una tarea de producción concreta (extracción estructurada con trazabilidad de citas y selección de herramientas), evaluada sobre 15 ejemplos held-out con métricas de adherencia a esquema y precisión de selección de herramientas. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.197.093.888 (9,20 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se listan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto `pythia-llm-9b-Q4_K_M.gguf`, 5,43 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9.197 millones de parámetros, y se adapta mediante LoRA con QLoRA usando la librería Unsloth. El entrenamiento se ejecutó en una sola GPU NVIDIA RTX 5060 Ti de 16 GB de VRAM, con coste de GPU en la nube declarado como 0 dólares. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable no está en la arquitectura, sino en la especialización funcional: el ajuste persigue que el modelo emita JSON estricto conforme a un esquema, incluya citas con formato `C<int>` que anclan cada dato a su fuente y seleccione correctamente entre 36 herramientas MCP de escritorio con argumentos válidos. Posteriormente, los pesos afinados se cuantizan a Q4_K_M para su distribución en GGUF y su uso con Ollama. El modelo base Qwen3.5-9B no se describe en la información disponible más allá de su identificador y tamaño.

## Capacidades

- Generación de texto conversacional en inglés, orientada a tareas de extracción y análisis financiero.
- Extracción estructurada en JSON estricto con cobertura completa de las claves del esquema (métrica declarada de 1,0 en 15 ejemplos held-out).
- Citación con anclaje a fuente mediante etiquetas `C<int>` (métrica declarada de 1,0).
- Selección de herramientas MCP de escritorio entre 36 opciones, con precisión declarada de 1,0 en selección y 0,9 en argumentos.
- Integración con el modo Hybrid Local de Pythia Desktop, que enruta localmente 6 nodos pesados de lectura y extracción más las herramientas MCP del asistente de escritorio.
- Compatibilidad con endpoints y con el ecosistema Ollama (etiqueta `endpoints_compatible`).
- No se declaran capacidades de visión, audio, razonamiento multi-paso autónomo ni tool calling genérico fuera del conjunto MCP entrenado.

## Casos de uso

- Extracción de datos de informes SEC: el modelo convierte documentos regulatorios en JSON conforme a un esquema fijo, con citas `C<int>` que permiten auditar cada campo extraído contra el texto original. Es adecuado porque la adherencia a esquema y el anclaje de citas son las métricas que el ajuste optimiza explícitamente.
- Enrutado de herramientas de escritorio: en el asistente de Pythia Desktop, el modelo elige cuál de las 36 herramientas MCP invocar y con qué argumentos, con una precisión declarada de 0,9 en argumentos. Encaja en flujos donde la latencia local importa más que la generalidad.
- Modo híbrido local-nube: el modelo ejecuta localmente los 6 nodos de lectura y extracción pesada, mientras que las tareas de recomendación, valoración, detección de contradicciones y verificación permanecen en un proveedor en la nube. Reduce coste de inferencia y mantiene los datos sensibles en la máquina.
- Procesamiento de documentos financieros en estaciones de trabajo sin GPU de gama alta: al estar cuantizado a Q4_K_M (5,43 GiB), puede ejecutarse con Ollama en GPUs de consumo de 8-16 GB, como la RTX 5060 Ti usada en el entrenamiento.
- Pipelines de análisis fundamentalista automatizado: el JSON resultante se puede ingerir directamente en bases de datos o sistemas de scoring sin post-procesado heurístico, gracias a la tasa declarada de 1,0 en JSON directo.
- Evaluación de calidad de extracción en CI: los 15 ejemplos held-out y las métricas publicadas permiten montar un test de regresión que compare nuevas cuantizaciones o versiones del ajuste contra la línea base `qwen3.5:9b`.

## Benchmarks y rendimiento

Evaluación held-out declarada por el autor (15 ejemplos, candidato `pythia-llm:9b` frente a línea base `qwen3.5:9b`):

| Metrica | Valor declarado |
|---|---|
| Tasa de JSON directo | 1,0 |
| Cobertura de claves del esquema | 1,0 |
| Anclaje de citas (`C<int>`) | 1,0 |
| Precision de seleccion de herramienta MCP | 1,0 |
| Precision de argumentos MCP | 0,9 |
| Latencia mediana | 2094,0 ms |
| Latencia p95 | 26907,0 ms (linea base: 36781,0 ms) |
| Errores en tiempo de ejecucion | 0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores son específicas de la tarea y se midieron sobre una muestra pequeña (15 ejemplos), por lo que su valor estadístico es limitado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB con la cuantización Q4_K_M (archivo de 5,43 GiB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; el autor entrenó con una NVIDIA RTX 5060 Ti de 16 GB, y el modelo cabe holgadamente en RTX 4090, A100 o H100 si se quiere mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 5060 Ti, entre otras).
- Opciones de despliegue: Ollama (`ollama pull hf.co/kristian-onestack/pythia-llm-9b-GGUF:Q4_K_M` o `ollama create pythia-llm:9b -f Modelfile`); al ser GGUF, también es compatible con llama.cpp y otros runners GGUF. No se mencionan vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: latencia mediana de 2094 ms y p95 de 26907 ms en la evaluación declarada; no se especifica throughput en tokens por segundo ni el hardware exacto de esa medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pythia-llm-9b-GGUF | 9,20 B | no disponible | Extraccion SEC en JSON + routing MCP | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen3.5-9B (base) | 9,20 B | no disponible | Modelo generalista | no disponible en la informacion | Hugging Face |
| qwen3.5:9b (linea base Ollama) | 9,20 B | no disponible | Modelo generalista | no disponible en la informacion | Ollama |

La única comparación documentada es frente a `qwen3.5:9b` como línea base en la evaluación held-out; el autor reporta mejoras en latencia p95 (26907 ms frente a 36781 ms) y métricas de adherencia a esquema y herramientas. No se dispone de comparativas con otros modelos de 9 B especializados en extracción financiera.

## Limitaciones y advertencias

- Evaluación con solo 15 ejemplos held-out: las métricas de 1,0 en JSON, esquema, citas y selección de herramientas tienen poca potencia estadística y no garantizan el mismo comportamiento en producción con documentos reales.
- Idioma limitado al inglés: no se declara soporte multilingüe, lo que excluye su uso directo con informes en castellano u otros idiomas.
- Especialización estrecha: el ajuste está orientado a extracción SEC y a las 36 herramientas MCP concretas; fuera de ese dominio su comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinación en campos extraídos: aunque las citas `C<int>` están pensadas para mitigarlo, no se documenta una tasa de error por campo ni validación contra documentos adversarios.
- Latencia p95 elevada (26907 ms): puede ser problemática en flujos interactivos si las peticiones largas no se gestionan con timeouts o colas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B, no detallada en la información disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni informes independientes de calidad.
- No se documentan sesgos conocidos, límites de contexto ni comportamiento con entradas malformadas.

## Enlaces

- Hugging Face: https://huggingface.co/kristian-onestack/pythia-llm-9b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
