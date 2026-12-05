# ashwinhegde19/qwen3.5-4b-sob-extract-v1

## Resumen

`qwen3.5-4b-sob-extract-v1` es un ajuste fino mediante LoRA de Qwen/Qwen3.5-4B, desarrollado por el usuario ashwinhegde19, especializado en una única tarea: la extracción de información estructurada. Dado un contexto largo (documentos, salidas de OCR, transcripciones) y un JSON Schema proporcionado por el llamante, el modelo devuelve un objeto JSON que respeta estrictamente ese esquema, con `null` cuando el dato no aparece en el contexto. El modelo resuelve el problema clásico de los LLM generalistas que, al pedirles salida estructurada, añaden prosa, bloques de markdown o inventan valores.

El modelo parte de la arquitectura de Qwen3.5-4B, un decoder-only causal con atención híbrida Gated DeltaNet, alrededor de 4.200 millones de parámetros en bf16 y una ventana de contexto heredada de 262.000 tokens. El ajuste se realizó con SFT sobre LoRA (r=64) y posteriormente se fusionó en los pesos base, por lo que el repositorio contiene un modelo bf16 listo para servir con vLLM o Transformers 5.x. Los ejemplos de entrenamiento provinieron del Structured Output Benchmark (SOB) de InterfazeAI, con hasta unos 32.000 tokens por muestra.

Su relevancia actual radica en que ofrece una tasa de conformidad JSON del 99,8% y una precisión de valores del 85,5% sobre el split de test de SOB, con solo 4.200 millones de parámetros. Esto lo convierte en una alternativa ligera y desplegable en una sola GPU para pipelines de extracción de datos, frente a modelos mucho mayores que no están específicamente alineados para esta tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only causal LM con atención híbrida Gated DeltaNet (Qwen3.5) |
| Parámetros totales | 4.205.751.296 (~4,2B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (heredada del modelo base); entrenamiento con ejemplos de hasta ~32K tokens |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en bf16) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (modelo fusionado bf16) + adaptador LoRA en `lora_adapter/checkpoint-1226/` |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3.5-4B base: un transformer decoder-only causal con mecanismo de atención híbrido Gated DeltaNet, diseñado para manejar contextos muy largos con un coste computacional contenido. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 64, que después se fusionó en los pesos del modelo, de modo que el artefacto publicado es un modelo denso estándar sin necesidad de cargar adaptadores en inferencia. El adaptador original se conserva en el repositorio junto con el estado del optimizador, el scheduler y el estado RNG para reanudar el entrenamiento.

Los datos de entrenamiento provienen íntegramente del dataset `interfaze-ai/sob`: 16.763 ejemplos del split de train de texto basados en HotpotQA, 931 ejemplos con relleno de distractores largos (8K–32K tokens, aproximadamente el 5% del train), 1.466 ejemplos de validación (excluyendo los primeros 500 reservados para evaluación), 294 ejemplos de texto OCR procedentes de imágenes (98 registros repetidos 3 veces) y 156 ejemplos de transcripciones de audio (52 registros repetidos 3 veces). No se menciona en la información disponible el uso de RLHF o DPO; el procedimiento descrito es SFT con LoRA. El chat template desactiva el modo de razonamiento (`enable_thinking=false`) por defecto, salvo que se active explícitamente.

## Capacidades

- Extracción de valores desde texto largo hacia JSON que sigue un JSON Schema proporcionado por el llamante.
- Cumplimiento estricto de esquema: solo claves definidas, tipos correctos, campos requeridos presentes.
- Manejo de datos ausentes devolviendo `null` en lugar de inventar valores (comportamiento entrenado explícitamente).
- Salida JSON limpia, sin bloques de markdown, prefijos ni texto adicional.
- Procesamiento de contextos largos, hasta 262K tokens en inferencia y entrenado con ejemplos de hasta ~32K tokens.
- Extracción sobre texto derivado de OCR y transcripciones de reuniones (incluidos en el entrenamiento).
- Soporte de conversación multi-turno a través del chat template de Qwen3.5.
- No está ajustado para chat abierto, razonamiento general ni generación de código.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponibles; el modelo está orientado a una única extracción por petición.

## Casos de uso

- Extracción de campos de contratos y facturas: se envía el texto completo del documento (o su salida OCR) junto con un esquema que defina campos como `fecha`, `importe`, `proveedor` o `CIF`; el modelo devuelve el JSON listo para insertar en base de datos, con `null` cuando un campo no aparece, lo que evita datos inventados en el pipeline.
- Procesamiento de transcripciones de reuniones: a partir de la transcripción se puede pedir un esquema con `asistentes`, `decisiones` y `acciones`; el modelo está entrenado con transcripciones de audio del dataset SOB, por lo que reconoce ese tipo de texto.
- Enriquecimiento de datos en pipelines ETL: integrado como paso de normalización que convierte texto libre en registros estructurados antes de cargarlos en un almacén analítico, aprovechando la tasa de conformidad JSON del 99,8% para evitar reintentos y validaciones costosas.
- Extracción de entidades en documentos largos: gracias a la ventana de 262K tokens se puede pasar un informe completo sin trocear y pedir un esquema con las entidades relevantes, manteniendo la coherencia entre secciones.
- Automatización de back office: digitalización de formularios y correos para extraer campos clave hacia un CRM o ERP, con despliegue en una sola GPU y latencia baja por el tamaño de 4,2B.
- Verificación de datos asistida: dado un contexto y un esquema con campos a comprobar, el modelo rellena únicamente lo que aparece en el texto, lo que sirve para auditar registros existentes frente a la fuente original.
- Preprocesado para otros modelos: usar la salida JSON como entrada estructurada de un sistema posterior (búsqueda, reglas de negocio o un LLM mayor), reduciendo el coste frente a pedir la estructuración al modelo grande.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de texto de SOB (5.000 registros), ejecutados con el runner y `evaluate.py` de InterfazeAI/sob (commit da785a8). Las métricas son ponderadas por dificultad, como en la leaderboard. No están verificadas de forma independiente.

| Métrica | Valor |
|---|---|
| Overall (text only, weighted) | 0,899 |
| Value accuracy (weighted) | 0,855 |
| Faithfulness (weighted) | 0,901 |
| JSON pass rate (weighted) | 0,998 |
| Path recall (weighted) | 0,991 |
| Structure coverage (weighted) | 0,991 |
| Type safety (weighted) | 0,998 |
| Perfect response rate (weighted) | 0,561 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K para este ajuste.

## Requisitos de hardware

- VRAM estimada en bf16: unos 8,5 GB solo para pesos, más caché KV; con contexto de 65K tokens la caché KV añade varios GB adicionales según la configuración de vLLM.
- En cuantización de 8 bits cabría en GPUs de 12–16 GB; en 4 bits, en torno a 4–5 GB de pesos, aunque la información proporcionada no incluye artefactos GGUF ni cuantizaciones publicadas.
- GPU recomendadas: A100 40/80 GB o H100 para contextos máximos y mayor throughput; RTX 4090 (24 GB) o L40S para contextos moderados en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en GPUs de 16 GB con cuantización, siempre que se limite la longitud de contexto.
- Despliegue recomendado: vLLM 0.34 o superior con Transformers 5.x, usando `--max-model-len 65536` como en el ejemplo de la model card. Para versiones anteriores de vLLM o Transformers pueden aparecer problemas de compatibilidad (ver limitaciones).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-sob-extract-v1 | ~4,2B | 262K | Extracción JSON con esquema (SOB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,2B | 262K | LLM generalista | Apache-2.0 | Hugging Face |
| Modelos generalistas de 7–8B con salida JSON | 7–8B | Variable | Instrucción general, JSON no garantizado | Variable | Hugging Face |

La comparación con alternativas específicas de extracción estructurada no está disponible en la información proporcionada; no se han encontrado en ella resultados de otros modelos sobre el mismo split de SOB.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- No está ajustado para chat abierto, razonamiento general ni generación de código; su uso fuera de la extracción estructurada degradará la calidad.
- Depende del formato de prompt de SOB (system prompt fijo, contexto, pregunta y esquema); desviarse de ese formato puede reducir el cumplimiento.
- La tasa de respuestas perfectas es del 56,1%, lo que indica que en casi la mitad de los casos hay al menos un campo incorrecto o ausente aunque el JSON sea válido; conviene validar la salida en producción.
- Riesgo de alucinación mitigado por el entrenamiento con `null`, pero no eliminado; la faithfulness ponderada es 0,901, no 1,0.
- Requiere vLLM 0.34 o superior y Transformers 5.x; versiones anteriores pueden no cargar el modelo correctamente.
- El modo de razonamiento (etiquetas think) está desactivado por defecto en el chat template; activarlo no forma parte del entrenamiento y puede alterar el comportamiento.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; los benchmarks son declarados por el autor y no están verificados de forma independiente.
- El repositorio ocupa 10 GB e incluye el adaptador LoRA y el estado del optimizador, lo que no es necesario para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/qwen3.5-4b-sob-extract-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Repositorio del benchmark y runner de evaluación: https://github.com/InterfazeAI/sob
