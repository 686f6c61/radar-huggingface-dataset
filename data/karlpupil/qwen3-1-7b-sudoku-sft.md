# karlpupil/Qwen3-1.7B-Sudoku-SFT

## Resumen

Qwen3-1.7B-Sudoku-SFT es un ajuste fino (SFT) del modelo Qwen/Qwen3-1.7B, publicado por el usuario karlpupil en Hugging Face. El modelo se ha entrenado con la librería TRL sobre el dataset karlpupil/sudoku-tool-calls-sft, orientado a llamadas a herramientas (tool calls) para la resolución de sudokus. Se trata, por tanto, de un modelo especializado de nicho: un Qwen3 de 1.700 millones de parámetros adaptado a un dominio concreto de razonamiento estructurado y uso de herramientas.

El interés de esta ficha radica en que ejemplifica un caso de ajuste fino ligero sobre un modelo base pequeño de la familia Qwen3, con un pipeline de entrenamiento estándar (TRL, Transformers, PyTorch) y pesos en formato safetensors compatibles con transformers y text-generation-inference. Al ser un modelo de 1,7B parámetros, es desplegable en hardware de consumo, lo que lo hace útil como banco de pruebas para experimentos de SFT y tool calling.

No obstante, la información pública es muy escasa: la model card no detalla hiperparámetros de entrenamiento, composición del dataset, licencia concreta ni resultados de evaluación. Esta ficha refleja únicamente los datos disponibles y marca explícitamente como "no disponible" todo lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, derivada de Qwen/Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (aprox. 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | No disponible (la model card indica "licence: license" sin concretar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con 1.720.574.976 parámetros. El entrenamiento se ha realizado con TRL 1.20.0 sobre el dataset karlpupil/sudoku-tool-calls-sft, con Transformers 5.25.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se han publicado hiperparámetros (learning rate, épocas, batch size, estrategia de empaquetado), ni el número de tokens de entrenamiento, ni si hubo etapas adicionales de RLHF o DPO.

La model card no describe innovaciones técnicas propias del ajuste. El modelo base Qwen3 incorpora, según la documentación pública de la familia, etiquetas think para modos de razonamiento, pero en esta ficha no se confirma si el ajuste fino las conserva o las modifica. Tampoco se detalla la composición del dataset de sudokus ni el formato exacto de las llamadas a herramientas empleadas durante el entrenamiento.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta "conversational" en los metadatos del Hub).
- Llamadas a herramientas (tool calling) orientadas a la resolución de sudokus, según el dataset de entrenamiento karlpupil/sudoku-tool-calls-sft.
- Razonamiento estructurado en el dominio específico del sudoku (restricciones, validación de tableros, búsqueda de soluciones).
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del Hub.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: no confirmado en la información proporcionada.

## Casos de uso

- Resolución de sudokus mediante tool calling: el modelo puede recibir un tablero en formato estructurado y emitir llamadas a funciones auxiliares (validación de filas, columnas y cajas) para resolverlo de forma verificable, gracias a su ajuste específico sobre el dataset de sudoku tool calls.
- Banco de pruebas para experimentos de SFT: al ser un ajuste fino reproducible con TRL sobre un modelo base pequeño, sirve para validar pipelines de entrenamiento supervisado antes de escalar a modelos mayores.
- Prototipado de asistentes con function calling: su tamaño de 1,7B permite iterar rápidamente en local sobre integraciones de herramientas en aplicaciones de demostración.
- Evaluación de la degradación de capacidades generales tras SFT: útil para estudiar cuánto pierde un modelo base al especializarse en un dominio acotado.
- Educación y divulgación: ejemplo didáctico de cómo adaptar un modelo Qwen3 pequeño a una tarea concreta con un dataset propio.
- Despliegue en entornos con recursos limitados: al caber en GPU de consumo, permite servir un asistente especializado en sudokus en portátiles o estaciones de trabajo modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y contexto; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,8 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100 son compatibles (las dos últimas sobradas para este tamaño).
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en bf16 y en tarjetas con 4 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers (pipeline de text-generation), text-generation-inference (según tags del Hub), vLLM y llama.cpp/Ollama si se dispone de conversión a GGUF (no confirmada en la información proporcionada).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Sudoku-SFT | 1,7B | No disponible | No disponible | No disponible | Hugging Face (178 descargas) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | No disponible en esta ficha | Según model card del base | Hugging Face |
| Modelos SFT de nicho comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de rendimiento ni de otros ajustes finos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al heredar el modelo base Qwen3, es previsible que arrastre sus sesgos, pero no se documenta.
- Riesgo de alucinación: no evaluado; en tareas de sudoku, la salida debe validarse con herramientas externas antes de aceptarla.
- Limitaciones de contexto o idioma: no disponible; la model card no especifica ventana de contexto ni idiomas.
- Restricciones de licencia para uso comercial: la licencia no está concretada ("licence: license" en la model card), por lo que no puede asumirse uso comercial sin verificar con el autor y con la licencia del modelo base Qwen3.
- El ajuste fino sobre un dataset muy específico puede degradar capacidades generales del modelo base fuera del dominio de sudokus y tool calling.
- El ejemplo de "Quick start" de la model card utiliza una pregunta genérica que no guarda relación con el dominio de entrenamiento; conviene no tomarlo como referencia del comportamiento esperado.
- No se han publicado métricas de evaluación, por lo que no hay evidencia cuantitativa de la calidad del ajuste.
- El tamaño del repositorio (17,2 GB) es notablemente superior al esperado para pesos de 1,7B en bf16 (unos 3,4 GB), lo que sugiere la presencia de checkpoints intermedios u otros artefactos; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karlpupil/Qwen3-1.7B-Sudoku-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/karlpupil/sudoku-tool-calls-sft
- Space de seguimiento (trackio): https://huggingface.co/spaces/karlpupil/karlpupil-sudoku-static-550e5b
- Repositorio TRL: https://github.com/huggingface/trl
