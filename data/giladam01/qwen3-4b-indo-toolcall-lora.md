# giladam01/qwen3-4b-indo-toolcall-lora

## Resumen

El modelo `qwen3-4b-indo-toolcall-lora` es un adaptador LoRA de rango 128 desarrollado por el usuario giladam01 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su propósito es mejorar de forma sustancial la capacidad de invocar herramientas (tool calling) en bahasa indonesio, manteniendo un rendimiento aceptable en inglés. Resuelve un problema concreto: los modelos generalistas fallan al interpretar expresiones temporales relativas, formatos monetarios, números de teléfono y nombres de servicios típicos del contexto indonesio cuando deben traducirlos a llamadas de función estructuradas.

El adaptador se presentó a la competición White Circle Halo (pista `ft-hf`) y se entrenó con el framework Halo 1.3.0. La propuesta central es que un modelo pequeño de 4.000 millones de parámetros, con un ajuste fino dirigido, puede superar a modelos mucho mayores en una tarea vertical concreta: en el conjunto de evaluación propio de 406 ítems, la tasa de éxito pasa del 61,3 % en el modelo base al 99,3 % con el adaptador, por encima de Qwen3-30B-A3B (76,1) y gpt-oss-120b (82,8) en los mismos ítems.

El adaptador se distribuye como pesos PEFT en safetensors (528 MB, bf16, 264 millones de parámetros entrenables) y requiere cargar el modelo base por separado. La licencia es Apache 2.0 y el repositorio ocupa 0,5 GB. Es relevante para equipos que despliegan asistentes conversacionales en Indonesia y necesitan un modelo compacto, desplegable en una sola GPU, con formato de llamada a herramientas nativo de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | 264 M en el adaptador (modelo base Qwen3-4B-Instruct-2507 aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | bf16 en el adaptador; GGUF Q4_K_M del modelo fusionado (2,5 GB) reportado por el autor |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF para el modelo fusionado |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 128 y alpha 128 que se aplica sobre todas las proyecciones de atención y MLP del modelo base Qwen3-4B-Instruct-2507. No se trata de un entrenamiento único, sino de una media en el espacio de pesos de dos LoRA de rango 64 (denominados v4 y v4b) con la misma receta y semilla 42 pero distintos datos. El resultado se fusiona en un único adaptador de rango 128 con 264 millones de parámetros en bf16. La mezcla se eligió sobre un split de desarrollo, sin usar los conjuntos de evaluación retenidos.

Los datos de entrenamiento son SFT: v4 se entrenó con 40.651 filas y v4b con 42.596 filas (v4 más un ancla de autodestilación del modelo base y sin filas de disculpas prefabricadas). El entrenamiento completo llevó aproximadamente 91 y 98 minutos respectivamente en una H100. El conjunto de datos cubre resolución de fechas relativas contra la fecha del system prompt, horas en formato indonesio, abreviaturas de rupias, números de teléfono con prefijo +62, nombres de mensajería, unidades y divisas, llamadas multi-paso y abstención cuando falta información o no encaja ninguna herramienta. Las llamadas usan el formato nativo de Qwen con etiquetas tool_call y esquemas estilo OpenAI.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples turnos sobre el modelo base.
- Tool calling y function calling en indonesio e inglés, con el formato nativo de Qwen (etiquetas tool_call y JSON).
- Resolución de fechas relativas en indonesio ("seminggu lagi", "lusa", "Jumat depan", "tgl 7/10") contra la fecha indicada en el system prompt.
- Interpretación de horas en formato indonesio ("setengah 9", "jam 5 kurang seperempat").
- Normalización de cantidades monetarias en rupias ("75rb", "2,5 juta", "Rp1.500.000", palabras numéricas).
- Manejo de números de teléfono con prefijo +62 y nombres de mensajería, unidades y divisas.
- Llamadas multi-paso: consultar un contacto y después actuar sobre el resultado.
- Abstención: no invocar herramienta cuando falta información o ninguna encaja (mejora leve en irrelevance de BFCL).
- Capacidades generales del modelo base: MMLU, GSM8K, IFEval y BFCL se mantienen o varían ligeramente (ver benchmarks).
- Capacidades multilingües limitadas a indonesio e inglés según la model card.

## Casos de uso

- Asistente de agenda y recordatorios en indonesio: el adaptador convierte expresiones como "lusa" o "Jumat depan" en fechas ISO usando la fecha del system prompt, lo que permite crear eventos en calendarios sin postprocesado adicional.
- Reserva de transporte y mensajería: interpreta nombres de courier, unidades y direcciones, y encadena la consulta de tarifa con la creación del envío en una llamada multi-paso.
- Atención al cliente con pagos: normaliza "75rb" o "2,5 juta" a importes numéricos antes de invocar la pasarela de pago, reduciendo errores de parseo en el backend.
- Automatización de CRM: resuelve contactos por nombre y teléfono (+62) y ejecuta acciones como enviar mensajes o registrar llamadas, con abstención cuando el contacto es ambiguo.
- Despliegue en CPU o hardware modesto: el GGUF Q4_K_M del modelo fusionado (2,5 GB) corre a 9,6 tokens/s en 4 hilos de CPU, adecuado para prototipos o entornos sin GPU.
- Servicio con vLLM y múltiples adaptadores: el comando de la model card permite servir el LoRA junto al modelo base con `--enable-lora --max-lora-rank 128`, útil para alternar entre el modelo generalista y el especializado en indonesio.
- Evaluación de pipelines de agentes: sirve como referencia para medir la calidad de tool calling en indonesio con el conjunto heval de 406 ítems o TUGAS.

## Benchmarks y rendimiento

Resultados del adaptador final (mix55) en el arnés del juez, H100, 3 semillas, según la model card:

| Metrica | Base | mix55 |
|---|---|---|
| heval, 406 items, 3 semillas | 61,3 | 99,3 |
| Semilla de generador 4242 (no usada en entrenamiento) | 65,8 | 99,1 |
| TUGAS exact match (51) | 62,7 | 76,5 |
| BFCL v4 AST media / irrelevance (200 por categoría) | 93,4 / 89,5 | 91,5 / 92,0 |
| MMLU-300 / GSM8K-150 | 72,3 / 92,7 | 73,0 / 94,7 |
| IFEval subset (387), prompt-level loose | 87,6 | 85,8 |
| When2Call (300 items) accuracy | 62,0 | 61,3 |

Resultados de la ronda v3 (adaptador anterior, no el enviado), sobre heval:

| Slice heval (n) | Base | v2 | v3 |
|---|---|---|---|
| id_single (220) | 54,8 ± 0,3 | 98,9 ± 0,3 | 99,1 ± 0,0 |
| id_multi (60) | 40,0 ± 0,0 | 98,3 ± 0,0 | 98,3 ± 0,0 |
| id_abstain (24) | 98,6 ± 2,4 | 95,8 ± 0,0 | 95,8 ± 0,0 |
| en (66) | 77,3 ± 0,0 | 98,5 ± 0,0 | 100,0 ± 0,0 |
| general (36) | 85,2 ± 1,6 | 100,0 ± 0,0 | 100,0 ± 0,0 |
| all (406) | 61,6 ± 0,0 | 98,7 ± 0,1 | 99,0 ± 0,0 |

Resultados TUGAS y BFCL v4 de la ronda v3:

| TUGAS (51 tareas) | Base | v2 | v3 |
|---|---|---|---|
| exact match | 62,7 | 66,7 | 64,7 |
| tool selection | 75,8 | 72,9 | 79,7 |
| argument accuracy | 69,7 | 73,2 | 72,2 |

| BFCL v4 subset (200/cat, AST) | Base | v2 | v3 |
|---|---|---|---|
| simple_python | 97,5 | 97,0 | 97,0 |
| multiple | 93,5 | 93,5 | 94,0 |
| parallel | 93,5 | 91,5 | 94,5 |
| parallel_multiple | 89,5 | 90,5 | 89,0 |

## Requisitos de hardware

- El adaptador LoRA en bf16 ocupa 528 MB y se carga junto al modelo base Qwen3-4B-Instruct-2507, que en bf16 requiere aproximadamente 8 GB de VRAM.
- GPU recomendadas: una H100 fue usada por el autor para entrenamiento (91-98 minutos por ejecución) y evaluación; para inferencia basta una GPU con 8-10 GB de VRAM, como RTX 4090, RTX 3090 o A10.
- Cabe en GPU de consumo: el modelo base en bf16 con el adaptador entra en tarjetas de 12 GB o más; el GGUF Q4_K_M fusionado (2,5 GB) puede ejecutarse en CPU o en GPUs con 4-6 GB.
- Despliegue: transformers + peft (código de la model card), vLLM con `--enable-lora --max-lora-rank 128 --enable-auto-tool-choice --tool-call-parser hermes`, y llama.cpp u Ollama para el GGUF fusionado.
- Latencia y throughput: 9,6 tokens/s en 4 hilos de CPU con el GGUF Q4_K_M; no se han publicado cifras de throughput en GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling indonesio (heval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-indo-toolcall-lora | 4B base + 264 M adaptador | no disponible | 99,3 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B (base) | 30B totales (MoE) | no disponible | 76,1 | no disponible | Hugging Face |
| gpt-oss-120b | 120B | no disponible | 82,8 | no disponible | no disponible |

Los datos de la comparativa proceden de la model card del autor y se midieron sobre los mismos 406 ítems de evaluación. No se dispone de comparación con otros adaptadores indonesios de tool calling en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo se ha evaluado en indonesio e inglés; no hay evidencia de comportamiento en otros idiomas.
- La ganancia en tool calling indonesio se acompaña de una caída de aproximadamente 2 puntos en BFCL v4 AST (93,4 a 91,5) y en IFEval (87,6 a 85,8).
- When2Call queda plano en el arnés de 300 ítems (62,0 a 61,3); el autor no reclama mejora en esa métrica.
- El conjunto heval es propio del autor y mide la tarea específica que se entrenó; no equivale a una evaluación general de tool calling.
- Riesgo de alucinación en argumentos de herramientas no cubiertos por los datos de entrenamiento (fechas, divisas o formatos no vistos).
- La resolución de fechas relativas depende de que el system prompt incluya la fecha actual; sin ella el comportamiento no está garantizado.
- El adaptador requiere cargar el modelo base por separado; no es un modelo autónomo.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base Qwen3-4B-Instruct-2507.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/giladam01/qwen3-4b-indo-toolcall-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Writeup: https://huggingface.co/spaces/giladam01/halo-indo-toolcall-writeup
- Código: https://github.com/bO-05/halo (rama `work`, carpeta `indo_toolcall/`)
- Dataset de entrenamiento: https://huggingface.co/datasets/giladam01/indo-toolcall-sft
- Dataset de evaluación: https://huggingface.co/datasets/giladam01/indo-toolcall-heval
