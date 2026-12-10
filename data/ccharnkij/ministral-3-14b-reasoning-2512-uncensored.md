# ccharnkij/Ministral-3-14B-Reasoning-2512-Uncensored

## Resumen

Ministral-3-14B-Reasoning-2512-Uncensored es un ajuste fino mediante LoRA del modelo mistralai/Ministral-3-14B-Reasoning-2512, publicado por el usuario ccharnkij en Hugging Face. El objetivo declarado es eliminar los filtros de seguridad y los comportamientos de rechazo del modelo base, permitiendo conversaciones sin restricciones tematicas, incluido contenido para adultos. Mantiene las capacidades multimodales (texto e imagen) y de razonamiento del modelo original.

El modelo base pertenece a la familia Ministral 3 de Mistral AI, con arquitectura mistral3 y aproximadamente 13.945 millones de parametros en formato safetensors (13,9B reales). Es un modelo de razonamiento que "piensa" antes de responder mediante etiquetas think en su plantilla de chat, y admite tambien modo sin razonamiento si se proporciona un system prompt adecuado. El ajuste se distribuye con licencia Apache 2.0 y esta orientado a investigacion y educacion.

La relevancia de esta ficha radica en documentar un caso de "uncensoring" sobre un modelo de razonamiento multimodal reciente: un LoRA que retira las salvaguardas del modelo original conservando su rendimiento. Es util para quienes investigan alineacion, seguridad de modelos o evaluacion de comportamientos no filtrados, pero presenta riesgos importantes para despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal mistral3 (texto + imagen) |
| Parametros totales | 13.945.031.680 (aproximadamente 13,9B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (BF16/FP16); GGUF disponible en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; GGUF en version cuantizada aparte |

## Arquitectura y entrenamiento

El modelo base Ministral-3-14B-Reasoning-2512 emplea la arquitectura mistral3, un transformer multimodal capaz de procesar entradas de texto e imagen (pipeline image-text-to-text). El ajuste fino se realizo mediante LoRA (Low-Rank Adaptation) sobre el modelo base, lo que implica que solo se entrenaron adaptadores de bajo rango en lugar de reentrenar todos los pesos. El resultado se distribuye en safetensors con el tamano completo del modelo (27,9 GB en el repositorio).

No se especifican en la informacion disponible el numero de tokens de entrenamiento del LoRA, la composicion del dataset de ajuste, ni si se aplicaron tecnicas de RLHF o DPO adicionales. El modelo conserva el modo de razonamiento del base (generacion de trazas de pensamiento mediante etiquetas think) y requiere el uso de la plantilla de chat incluida (chat_template.jinja) para un formateo correcto. El autor advierte que el modo sin razonamiento tambien funciona si se proporciona un system prompt especifico.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito con trazas de pensamiento (etiquetas think) antes de responder.
- Procesamiento multimodal: entrada de imagenes junto con texto (image-text-to-text).
- Respuestas sin filtros de seguridad ni comportamientos de rechazo, incluido contenido para adultos.
- Modo sin razonamiento disponible mediante system prompt especifico.
- Soporte de la plantilla de chat de Mistral mediante chat_template.jinja.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de agentes o razonamiento multi-paso mas alla del thinking mode.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como un LoRA puede eliminar los comportamientos de rechazo de un modelo alineado, comparando respuestas con el base para analizar diferencias en filtros de seguridad.
- Evaluacion de robustez de salvaguardas: util para red teams que necesitan un modelo "sin censura" como referencia para medir la eficacia de clasificadores de contenido o sistemas de moderacion.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa que aborde temas que el modelo base rechazaria, aprovechando su capacidad de razonamiento para mantener coherencia en textos largos.
- Analisis de imagenes en contextos de investigacion: al conservar la capacidad multimodal, puede describir o interpretar imagenes en escenarios donde el modelo base aplicaria filtros de contenido.
- Estudio de sesgos y comportamientos emergentes: analizar como el ajuste fino afecta a la calidad del razonamiento y a la coherencia de las respuestas en comparacion con el modelo original.
- Experimentacion educativa con LoRA y modelos de razonamiento: servir como ejemplo practico de ajuste fino de un modelo multimodal con thinking mode para cursos o talleres de aprendizaje automatico.
- Pruebas de inferencia con llama.cpp u Ollama: la version GGUF permite desplegar el modelo en entornos locales para experimentacion sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 28 GB solo para pesos, mas overhead de contexto y KV cache; se recomienda 40-48 GB para uso comodo.
- VRAM estimada en cuantizacion GGUF Q4: aproximadamente 8-10 GB; en Q8 alrededor de 15 GB.
- GPU recomendadas para precision completa: A100 40/80 GB, H100, L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) en cuantizaciones Q4-Q8; en FP16 requeriria multiples GPU o configuraciones con offloading.
- Opciones de despliegue: llama.cpp, Ollama y text-generation-webui mediante la version GGUF; vLLM o TGI para safetensors (sujeto a soporte de la arquitectura mistral3).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Ministral-3-14B-Reasoning-2512-Uncensored | 13,9B | no disponible | Texto + imagen | Apache 2.0 | Ajuste LoRA sin filtros |
| mistralai/Ministral-3-14B-Reasoning-2512 (base) | 13,9B | no disponible | Texto + imagen | Apache 2.0 | Modelo original con filtros de seguridad |
| Otros modelos uncensored de ~13-14B | no disponible | no disponible | Texto | variable | No se dispone de datos comparativos verificados |

## Limitaciones y advertencias

- Ausencia total de filtros de seguridad: el modelo puede generar contenido danino, ilegal o para adultos; no apto para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de "envenenamiento" del contexto: si aparece un patron de rechazo en la conversacion, puede propagarse a turnos posteriores; el autor recomienda reiniciar el contexto ante rechazos inesperados.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada en la informacion disponible.
- El autor declara que el modelo es solo para investigacion y educacion, aunque la licencia Apache 2.0 permite tecnicamente uso comercial; conviene valorar el riesgo legal y reputacional.
- Ajuste fino con LoRA: puede degradar ligeramente la calidad del razonamiento o la coherencia respecto al modelo base, aunque no se aportan datos al respecto.
- Requiere el uso de la plantilla de chat incluida para un funcionamiento correcto del modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccharnkij/Ministral-3-14B-Reasoning-2512-Uncensored
- Version GGUF: https://huggingface.co/ccharnkij/Ministral-3-14B-Reasoning-2512-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Reasoning-2512
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://buymeacoffee.com/ccharnkij
