# bhavyaa12/CoSTA_Nemotron_8B

## Resumen

CoSTA Nemotron 8B es un ajuste fino (fine-tune) LoRA del modelo `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, publicado por el usuario `bhavyaa12` en Hugging Face. Se trata de un modelo de decisión tipado orientado a enrutamiento de dificultad de conversaciones (Conversation State Aware Routing, CoSTA): clasifica una petición de usuario, junto con el estado de la conversación y el contexto de herramientas, en una de cuatro etiquetas de dificultad (`simple`, `medium`, `complex`, `reasoning`).

No es un checkpoint de generación de texto al uso: requiere código personalizado (`trust_remote_code=True`) y se sirve mediante el pipeline `decision` del ecosistema Nemotron 3.5, no con `AutoModelForCausalLM`. El repositorio incluye un checkpoint fusionado en cuantización NF4 de 4 bits (`merged_4bit/`) y un adaptador LoRA separado (`adapter/`), con un tamaño total de repositorio de 6,1 GB.

Su relevancia radica en que permite aplicar enrutamiento dinámico de consultas hacia modelos de distinta capacidad (por ejemplo, enviar consultas simples a modelos pequeños y consultas de razonamiento a modelos mayores), reduciendo coste de inferencia en sistemas multi-modelo. El modelo está entrenado únicamente en inglés y sobre datos sintéticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de decisión personalizada (código propio en `merged_4bit/`: `modeling_nemotron_decision.py`, `decision_attention.py`, `decision_utils.py`) |
| Parámetros totales | 8B (heredados del modelo base Nemotron 3.5 Decision 8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (16-bit fusionado) y NF4 4-bit (`merged_4bit/`); no se proporciona GGUF |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW-1.1 (sujeta a la licencia del modelo base NVIDIA) |
| Formato de pesos | safetensors (checkpoint fusionado y adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`, un modelo de decisión tipado de 8B parámetros de NVIDIA. Sobre él se aplica un ajuste fino LoRA con rango 16, alpha 32, dropout 0,05, tasa de aprendizaje 1e-4, 3 épocas, batch global de 16 y precisión bf16 (semilla 17). El adaptador se entrenó con NeMo AutoModel en etapa `LOWEST_VAL`, y la etapa seleccionada alcanzó una precisión de validación de 0,8789 con NLL de 0,3132. El LoRA se fusiona en los pesos del checkpoint `merged_4bit/`.

El entrenamiento emplea el Conversation State Aware Routing Dataset (partición sintética): 4.192 filas de entrenamiento, 908 de validación y 900 de test reservado. La entrada combina un `state` con siete campos del enrutador (`latest_user_prompt`, `rolling_summary_so_far`, `num_turns_so_far`, `available_tool_summary`, `tools_used_recently`, `recent_tool_result_summary`, `has_attachments`) y una pregunta de tipo `choice` con id `difficulty` y cuatro criterios definidos para cada nivel de dificultad. La innovación principal es el uso de estado conversacional y contexto de herramientas para clasificar la dificultad, en lugar de evaluar solo el prompt aislado.

## Capacidades

- Clasificación de dificultad de una petición de usuario en cuatro etiquetas: `simple`, `medium`, `complex` y `reasoning`.
- Enrutamiento consciente del estado de la conversación: incorpora resumen acumulado, número de turnos, herramientas disponibles, herramientas usadas recientemente, resumen de resultados recientes y presencia de adjuntos.
- Modelo de decisión tipado servido mediante el pipeline `decision` (`pipeline("decision")`), con salida estructurada por elección.
- Integración con el ecosistema Nemotron 3.5 Decision API y con `transformers` mediante `trust_remote_code=True`.
- Capacidad de operar en cuantización NF4 4-bit con precisión equivalente al modelo en 16 bits en el conjunto de test sintético.
- No soporta generación de texto libre, tool calling ni agentes multi-paso: es un clasificador de decisión, no un modelo generativo.

## Casos de uso

- Enrutamiento de consultas en sistemas multi-modelo: el modelo clasifica cada turno del usuario y decide si enviarlo a un modelo pequeño (para `simple`), a un modelo intermedio (`medium`/`complex`) o a un modelo de razonamiento (`reasoning`), optimizando coste y latencia.
- Atención al cliente automatizada: con el estado conversacional y el contexto de herramientas, el enrutador decide cuándo una consulta requiere un modelo mayor, por ejemplo cuando el usuario pide comparar contratos o depurar un proceso.
- Orquestación de agentes con herramientas: al incorporar `available_tool_summary` y `tools_used_recently`, el modelo ayuda a decidir si el turno es una consulta simple de recuperación o requiere planificación multi-paso con herramientas.
- Gestión de colas de inferencia: en un backend con distintos modelos desplegados, el clasificador permite asignar dinámicamente la consulta al modelo adecuado según dificultad, reduciendo el consumo de GPU en consultas triviales.
- Filtrado de consultas para modelos de razonamiento: evita enviar consultas de formato o reescritura a modelos de razonamiento costosos, reservando estos para casos de deducción, matemáticas o diagnóstico.
- Análisis de tráfico y planificación de capacidad: al etiquetar conversaciones por dificultad, permite estimar la distribución de carga entre modelos y dimensionar la infraestructura en función de la mezcla esperada de consultas.
- Integración en pipelines de decisión Nemotron: al servirse con `pipeline("decision")`, puede insertarse en flujos existentes del ecosistema NVIDIA Nemotron que ya consuman modelos de decisión tipados.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test sintético balanceado de 900 filas:

| Artefacto | Precisión (Accuracy) | Macro-F1 | Etiquetas desconocidas |
|---|---:|---:|---:|
| Fusionado 16-bit | 88,67% | 0,887 | 0 |
| Fusionado NF4 4-bit (`merged_4bit/`) | 88,89% | 0,889 | 0 |

Métricas completas en `evaluation/metrics_test_16bit.json` y `evaluation/metrics_test_4bit.json`. El autor advierte que son resultados sobre datos sintéticos y no deben interpretarse como rendimiento en tráfico real. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en 16 bits de un modelo de 8B requiere aproximadamente 16 GB en BF16; la versión NF4 4-bit de `merged_4bit/` reduce el requisito a unos 4-5 GB de pesos, más overhead de activaciones y código personalizado.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con la versión 16-bit; RTX 4090 o RTX 3090 para la versión NF4.
- Compatibilidad con GPU de consumo: sí, la versión NF4 4-bit cabe en GPUs de consumo con al menos 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4070), siempre que se instale `bitsandbytes`.
- Opciones de despliegue: `transformers` con `pipeline("decision")` y `trust_remote_code=True`; se requiere `torch` y, para la versión 4-bit, `bitsandbytes`. No hay soporte GGUF, por lo que no se puede desplegar en llama.cpp ni en Ollama. No se documenta integración con vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoSTA Nemotron 8B (este modelo) | 8B | No disponible | Clasificación de dificultad de enrutamiento (4 etiquetas) | OpenMDW-1.1 | Hugging Face, safetensors + LoRA |
| NVIDIA Nemotron 3.5 Decision 8B BF16 (base) | 8B | No disponible | Modelo de decisión tipado | OpenMDW-1.1 | Hugging Face |
| Modelos de enrutamiento basados en clasificadores BERT pequeños | <1B | No disponible | Clasificación de intención/dificultad | Variable | Hugging Face |

La comparativa detallada con alternativas concretas no está disponible en la información proporcionada. La diferencia clave frente al modelo base es el ajuste LoRA específico para enrutamiento de dificultad con estado conversacional; frente a clasificadores pequeños, el modelo hereda la arquitectura de 8B de Nemotron, con mayor coste de inferencia pero con la integración nativa en el pipeline `decision`.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente con ejemplos de enrutamiento en inglés y de naturaleza sintética; el rendimiento en tráfico real no está validado.
- Las etiquetas representan los cuatro buckets de dificultad definidos por el dataset, no una definición universal de dificultad de tarea.
- Requiere código personalizado (`trust_remote_code=True`) y no debe cargarse con `AutoModelForCausalLM`; no es un checkpoint de generación de texto.
- No se proporciona archivo GGUF y el autor indica explícitamente que no se exporta a GGUF porque la cabeza de decisión y el código personalizado no se representan en ese formato.
- Licencia OpenMDW-1.1 sujeta a los requisitos de atribución y a la licencia del modelo base NVIDIA; revisar condiciones para uso comercial.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el clasificador puede asignar etiquetas incorrectas en dominios fuera de la distribución sintética de entrenamiento.
- Limitación de idioma: solo inglés.
- Antes de usar en producción, el autor recomienda validar el modelo sobre tráfico representativo de la aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhavyaa12/CoSTA_Nemotron_8B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Licencia OpenMDW-1.1 (referenciada en la model card): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
