# DraftingID/archicivil-ai-v6

## Resumen

archicivil-ai-v6 es un adaptador LoRA publicado en Hugging Face por el usuario DraftingID, obtenido mediante ajuste supervisado (SFT) sobre el modelo base `unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit`. Se trata, por tanto, de un incremento de pesos PEFT que debe cargarse junto al modelo base; no es un modelo autónomo con pesos completos. El repositorio ocupa 0.0 GB, lo que confirma que solo contiene los ficheros del adaptador.

El modelo hereda la arquitectura y el tamaño del Qwen2.5-3B-Instruct original (transformer decoder-only de aproximadamente 3.000 millones de parámetros), aunque el autor no documenta ninguno de los detalles de entrenamiento, datos, licencia o evaluación. La model card es la plantilla por defecto de Hugging Face sin rellenar, con todos los campos marcados como "[More Information Needed]".

Su relevancia actual es limitada desde el punto de vista técnico: se publicó el 24 de diciembre de 2026, no tiene descargas ni likes, y no aporta información verificable sobre el dataset de ajuste ni sobre su rendimiento. Es un ejemplo de adaptador de dominio (por el nombre, orientado a "archicivil", probablemente arquitectura e ingeniería civil) cuya utilidad real no puede evaluarse con los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct); adaptador LoRA/PEFT sobre el modelo base |
| Parametros totales | No disponible (el modelo base Qwen2.5-3B-Instruct tiene aproximadamente 3.090 millones; el adaptador añade un número de parámetros no documentado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens según su documentación oficial, dato no incluido en esta ficha) |
| Tipos de cuantizacion | No disponible (el modelo base referenciado es una versión bnb-4bit de Unsloth) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base en formato transformers |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado con las librerías `peft`, `trl` y `unsloth` sobre el checkpoint cuantizado en 4 bits `unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit`, derivado de Qwen2.5-3B-Instruct. La etiqueta `sft` indica ajuste supervisado, pero la model card no especifica hiperparámetros, número de tokens de entrenamiento, composición del dataset, rango del LoRA ni método de cuantización del adaptador.

No hay información sobre innovaciones técnicas, uso de RLHF/DPO, decodificación especulativa ni detalles de la arquitectura interna. Cualquier afirmación sobre el proceso de entrenamiento más allá de la etiqueta `sft` sería especulativa. La referencia `arxiv:1910.09700` incluida en los tags corresponde a la calculadora de impacto ambiental de Lacoste et al. (2019) que aparece en la plantilla de la model card, no a un paper del modelo.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste de dominio mediante LoRA sobre un modelo instructivo; el comportamiento específico del adaptador no está documentado.
- Herencia potencial de las capacidades del modelo base Qwen2.5-3B-Instruct (razonamiento, código, matemáticas, soporte multilingüe y tool calling), aunque el autor no verifica ni documenta que estas capacidades se conserven tras el ajuste.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.

## Casos de uso

- Asistente especializado en consultas de arquitectura e ingeniería civil: por el nombre del adaptador, cabría esperar respuestas ajustadas a terminología técnica del sector; sin embargo, no hay documentación que confirme el dominio ni la calidad de las respuestas.
- Prototipado rápido de chatbots de dominio: al ser un adaptador sobre un modelo de 3B, puede cargarse en una GPU de consumo para experimentar con ajuste fino ligero en conversaciones técnicas.
- Investigación sobre SFT con Unsloth: el repositorio sirve como ejemplo reproducible de un pipeline `unsloth + trl + peft` sobre Qwen2.5-3B en 4 bits, útil para quienes estudian metodologías de ajuste eficiente.
- Generación de borradores de documentación técnica: uso genérico de generación de texto, aunque no hay evaluación que respalde su calidad.
- Integración en pipelines de transformers: el adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base, por lo que puede incorporarse a aplicaciones existentes basadas en Qwen2.5-3B-Instruct.
- Evaluación comparativa de adaptadores LoRA: útil como punto de partida para medir el efecto de un adaptador de dominio frente al modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al tratarse de un adaptador sobre un modelo de 3B, en cuantización 4 bits el modelo base ocupa del orden de 2 GB y en fp16 del orden de 6 GB, pero estos valores no están documentados en la ficha.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, cabría esperar compatibilidad con GPUs consumer de gama media-alta (por ejemplo RTX 3060 12 GB o superiores), pero no hay datos oficiales.
- Compatibilidad con GPU consumer: no confirmada en la información proporcionada.
- Opciones de despliegue: `transformers` con PEFT (es la librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DraftingID/archicivil-ai-v6 | Adaptador LoRA sobre Qwen2.5-3B-Instruct (aprox. 3B base) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-3B-Instruct (modelo base de referencia) | Aprox. 3,09B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Disponible en Hugging Face |
| unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit | Aprox. 3,09B cuantizado en 4 bits | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Disponible en Hugging Face |

No se dispone de datos de benchmarks ni de licencia del resto de modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluación ni documentación del adaptador ni del modelo base en esta ficha.
- Riesgo de alucinación: no cuantificado; cualquier uso en producción requiere evaluación propia.
- Limitaciones de contexto o idioma: no documentadas. El modelo base Qwen2.5-3B-Instruct tiene un contexto de 32.768 tokens según su documentación oficial, pero el adaptador no especifica si lo conserva.
- Restricciones de licencia para uso comercial: la licencia no está indicada en la ficha, lo que impide determinar si el uso comercial está permitido. Debe consultarse la licencia del modelo base y del adaptador antes de cualquier despliegue.
- Caveats para producción: el repositorio no tiene descargas ni validación comunitaria, la model card no está cumplimentada, el tamaño del repo indica 0.0 GB (solo adaptador) y no se documenta ningún procedimiento de carga ni ejemplo de código. No es recomendable su uso en producción sin una evaluación exhaustiva.
- El adaptador depende del checkpoint cuantizado en 4 bits de Unsloth, lo que puede limitar la portabilidad a otros formatos o frameworks.

## Enlaces

- Hugging Face: https://huggingface.co/DraftingID/archicivil-ai-v6
- Modelo base referenciado: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-unsloth-bnb-4bit
- Paper citado en la model card (calculadora de impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- No se han encontrado otros enlaces (repositorio, demo, blog o paper del modelo) en la información proporcionada.
