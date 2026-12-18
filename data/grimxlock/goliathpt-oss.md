# Grimxlock/GoliathPT-OSS

## Resumen

GoliathPT-OSS es un fine-tune de GPT-OSS 20B creado por el usuario Grimxlock, orientado a generación de código, razonamiento práctico y llamadas estructuradas a herramientas (tool calling). El modelo se construye sobre el checkpoint base `unsloth/gpt-oss-20b-BF16`, perteneciente a la familia GPT-OSS de OpenAI, y se distribuye como checkpoint BF16 fusionado en formato Safetensors, además de incluir el adaptador LoRA original en el subdirectorio `adapter/`.

El ajuste se realizó mediante LoRA de rango 32 aplicado a 96 matrices de pesos de atención en 24 capas, entrenado sobre un conjunto piloto de 91 ejemplos con 22 ejemplos de validación. Se trata, por tanto, de un experimento pequeño de especialización más que de un modelo reentrenado desde cero, y el propio autor no reclama mejoras demostradas sobre el GPT-OSS 20B original.

Su relevancia es limitada pero ilustrativa: muestra el flujo completo de fine-tuning con LoRA sobre GPT-OSS, la fusión del adaptador en un checkpoint BF16 autónomo y la inclusión de un manifiesto de fusión con checksums SHA-256 para verificar la integridad de los shards. Es útil como referencia técnica para quien quiera replicar el proceso con GPT-OSS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia GPT-OSS, según el checkpoint base `unsloth/gpt-oss-20b-BF16`) |
| Parametros totales | No disponible de forma verificada; el nombre del modelo indica 20B, pero el recuento de parámetros no está verificado |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado en bf16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (9 shards, 41,83 GB en total) + índice + tokenizer + plantilla de chat Harmony; adaptador LoRA en `adapter/` |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base GPT-OSS 20B en BF16 de Unsloth. Sobre él se entrenó un adaptador LoRA de rango 32 que modifica 96 matrices de pesos de atención distribuidas en 24 capas. La fusión del adaptador en el checkpoint base produce el modelo publicado, con un manifiesto (`merge-manifest.json`) que documenta tamaños de shard y checksums SHA-256. El autor advierte explícitamente de que el adaptador no debe aplicarse de nuevo sobre el checkpoint fusionado.

El entrenamiento se limitó a 91 ejemplos con 22 ejemplos de validación separados, lo que el propio autor califica como un piloto pequeño y no como un sustituto del preentrenamiento del modelo base. No se documentan detalles sobre composición del dataset, número de tokens, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas adicionales más allá del proceso de fusión LoRA. El modelo incluye la plantilla de chat Harmony del checkpoint base para estructurar conversaciones y llamadas a herramientas.

## Capacidades

- Generación de texto orientada a código: escritura y explicación de funciones, con soporte para tests y ejemplos.
- Razonamiento práctico multi-paso para resolver problemas estructurados.
- Tool calling / function calling: el modelo propone llamadas a herramientas y construye sus argumentos cuando la aplicación anfitriona proporciona un esquema de herramientas; la ejecución queda en manos de la aplicación.
- Conversación multi-turno mediante la plantilla Harmony.
- Capacidades multilingües: no documentadas en la información disponible.
- Modo de razonamiento extendido, visión, audio u otras capacidades especiales: no documentadas.

## Casos de uso

- Asistente de programación en IDE: el modelo puede generar funciones, explicar código existente y proponer tests unitarios, aprovechando su especialización en tareas de coding del fine-tune.
- Automatización de llamadas a herramientas en aplicaciones: dado un esquema de herramientas, el modelo genera la llamada con argumentos estructurados, integrándose en flujos donde la aplicación decide si ejecutar la acción.
- Resolución de problemas multi-paso en soporte técnico: el modelo puede descomponer incidencias en pasos y proponer diagnósticos, siempre que el contexto no exceda la ventana del checkpoint base (no documentada aquí).
- Prototipado de agentes conversacionales: la plantilla Harmony y el soporte de tool calling permiten construir agentes básicos con múltiples turnos y uso de herramientas.
- Generación de documentación técnica a partir de código: el modelo puede explicar funciones y módulos, útil en pipelines de documentación interna.
- Evaluación comparativa de fine-tunes: al incluir adaptador LoRA, manifiesto de fusión y checksums, sirve como caso de estudio reproducible para investigar el impacto de ajustes pequeños sobre GPT-OSS 20B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se han verificado la inferencia end-to-end ni las puntuaciones de calidad en datos reservados para esta exportación concreta, y no reclama ninguna mejora sobre el GPT-OSS 20B original.

## Requisitos de hardware

- VRAM estimada para inferencia: una carga completa en BF16 necesita espacio para aproximadamente 42 GB de archivos de pesos más memoria de ejecución; el tamaño de los pesos no equivale al requisito total de memoria.
- GPU recomendadas: no disponibles de forma específica en la información; por el tamaño del checkpoint BF16, se requiere hardware de clase A100/H100 de 80 GB o configuraciones multi-GPU para carga completa en BF16.
- GPU de consumo: no cabe en GPUs de consumo en BF16 sin cuantización; no se documentan versiones cuantizadas (GGUF, AWQ, etc.) en la información disponible.
- Opciones de despliegue: Transformers (versión 4.57.3 o posterior, compatible con GPT-OSS), PyTorch, Accelerate y Safetensors; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GoliathPT-OSS | ~20B (no verificado) | No disponible | Apache-2.0 | Hugging Face (Grimxlock/GoliathPT-OSS) |
| GPT-OSS 20B (base, Unsloth BF16) | ~20B | No disponible | Apache-2.0 | Hugging Face (unsloth/gpt-oss-20b-BF16) |
| GPT-OSS 20B (original OpenAI) | ~20B | No disponible | Apache-2.0 | Hugging Face / OpenAI |

La comparativa se limita al propio checkpoint base y a la familia GPT-OSS, ya que la información disponible no incluye datos de rendimiento ni de contexto que permitan comparar con otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- El ajuste se entrenó con solo 91 ejemplos y 22 de validación: el efecto del fine-tune es marginal y el autor no reclama mejoras sobre el modelo base.
- No se ha verificado la inferencia end-to-end ni la calidad en datos reservados para esta exportación concreta.
- El recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Sesgos conocidos: no documentados; hereda los del checkpoint base GPT-OSS, no descritos aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y el adaptador deben respetar sus propias condiciones; el autor advierte de no aplicar el adaptador LoRA sobre el checkpoint fusionado.
- En tool calling, el modelo solo propone llamadas; la aplicación anfitriona debe validar y decidir la ejecución, con los riesgos de seguridad que ello implica.
- El repositorio ocupa 41,9 GB, lo que exige infraestructura de almacenamiento y descarga considerable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grimxlock/GoliathPT-OSS
- Checkpoint base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Checkpoint base (revisión referenciada por el autor): https://huggingface.co/unsloth/gpt-oss-20b-BF16/tree/5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e
- Adaptador LoRA: https://huggingface.co/Grimxlock/GoliathPT-OSS/tree/main/adapter
- Manifiesto de fusión: https://huggingface.co/Grimxlock/GoliathPT-OSS/blob/main/merge-manifest.json
- Licencia: https://huggingface.co/Grimxlock/GoliathPT-OSS/blob/main/LICENSE
