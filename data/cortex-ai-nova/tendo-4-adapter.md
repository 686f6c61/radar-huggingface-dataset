# cortex-ai-nova/Tendo-4-Adapter

## Resumen

Tendo-4-Adapter es un adaptador LoRA (PEFT) desarrollado por cortex-ai-nova que se aplica sobre Qwen/Qwen2.5-14B-Instruct para especializar al modelo base en invocación de funciones y generación de respuestas JSON estructuradas. El adaptador sigue el formato de tool calling de Hermes, con etiquetas `tool_call`, y esta pensado para integrarse en pipelines de agentes donde se requiere que el modelo emita llamadas a herramientas con argumentos en JSON válidos.

El entrenamiento se realizó con QLoRA de 4 bits usando Unsloth y TRL sobre el dataset NousResearch/hermes-function-calling-v1 (licencia Apache-2.0). Se trata de un ajuste muy corto (45 pasos, r=16, batch efectivo 8, longitud máxima de secuencia 2048), por lo que el adaptador modifica el comportamiento del modelo base en la dirección del formato de function calling y JSON mode, pero no aporta conocimiento nuevo sustancial.

Es relevante ahora porque permite convertir un modelo denso de 14B parámetros en un agente con tool calling bien formateado sin necesidad de reentrenar el modelo completo: el adaptador pesa 0,3 GB y se puede cargar junto al modelo base en cuantización de 4 bits. La licencia Apache-2.0 facilita su uso comercial, aunque el autor advierte de que el entrenamiento fue breve y solo en inglés, y recomienda validar los JSON y argumentos antes de ejecutar cualquier llamada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-14B-Instruct |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base tiene 14B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens durante entrenamiento; el modelo base Qwen2.5-14B-Instruct soporta hasta 131072 tokens |
| Tipos de cuantizacion | QLoRA 4-bit en entrenamiento; inferencia en 4-bit, 8-bit o BF16/FP16 segun el modelo base |
| Idiomas soportados | Ingles (segun model card y metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango r=16 sobre el modelo base Qwen2.5-14B-Instruct, un transformer decoder-only denso de 14 mil millones de parámetros. El entrenamiento se realizó con QLoRA en 4 bits usando Unsloth y TRL, con un batch efectivo de 8, una longitud máxima de secuencia de 2048 tokens y solo 45 pasos de optimización. El dataset utilizado es NousResearch/hermes-function-calling-v1, orientado a ejemplos de invocación de funciones en el formato Hermes con etiquetas `tool_call`.

No se documentan innovaciones técnicas adicionales más allá del uso de Unsloth para acelerar el ajuste y la cuantización 4-bit para reducir requisitos de memoria. No se menciona RLHF, DPO ni fases de alineación posteriores; el adaptador se limita a un ajuste supervisado corto sobre el formato de tool calling y JSON.

## Capacidades

- Generación de llamadas a funciones en formato Hermes con etiquetas `tool_call`.
- Modo JSON: respuestas estructuradas siguiendo un esquema proporcionado en el system prompt.
- Tool calling y function calling con argumentos en JSON.
- Generación de texto conversacional heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento y código heredados del modelo base (no reforzados específicamente por el adaptador).
- Soporte multilingüe limitado: el adaptador se entrenó solo en inglés; el modelo base sí es multilingüe, pero el comportamiento de tool calling fuera del inglés no está garantizado.
- Integración con `tokenizer.apply_chat_template(messages, tools=tools, ...)` para pasar definiciones de herramientas.

## Casos de uso

- Agentes de automatización de tareas: el adaptador permite que el modelo emita llamadas a herramientas con argumentos JSON válidos, lo que facilita orquestar flujos multi-paso donde el LLM decide qué función invocar y con qué parámetros.
- Asistentes con integración de API externas: se puede usar para que el modelo consulte APIs REST (clima, calendario, CRM) emitiendo llamadas estructuradas que un orquestador ejecuta y devuelve al modelo.
- Extracción de datos estructurados: gracias al JSON mode, es adecuado para convertir texto libre en objetos JSON que cumplan un esquema, por ejemplo para pipelines de ingestión de datos.
- Backends de chatbots con acciones: en atención al cliente, el modelo puede decidir cuándo escalar a una herramienta (crear ticket, consultar pedido) y devolver la respuesta en formato consumible por el sistema.
- Prototipado rápido de agentes: al ser un adaptador de 0,3 GB sobre un modelo de 14B, permite experimentar con tool calling sin entrenar desde cero, cargándolo en 4 bits en una GPU de consumo.
- Generación de payloads JSON en pipelines de CI/CD: el modelo puede producir configuraciones o payloads estructurados validables contra un esquema antes de su uso.
- Evaluación de formatos de function calling: útil como referencia para comparar el comportamiento de distintos adaptadores sobre el mismo modelo base en tareas de tool use.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se midieron benchmarks y recomienda evaluar con BFCL (Berkeley Function Calling Leaderboard).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 0,3 GB; el modelo base Qwen2.5-14B-Instruct en 4 bits requiere aproximadamente 8-10 GB de VRAM, en 8 bits unos 15-16 GB y en BF16 unos 28-30 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 con contexto largo; RTX 4090 (24 GB) para 8 bits o 4 bits; RTX 3090/4080 (16-24 GB) para 4 bits.
- Cabe en GPU de consumo: sí, en 4 bits en GPUs con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que se use cuantización.
- Opciones de despliegue: Unsloth (como indica la model card), PEFT + Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), TGI.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tendo-4-Adapter (este) | Adaptador sobre 14B | 2048 en entrenamiento (131072 en base) | Tool calling y JSON mode | Apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct (base) | 14B | 131072 | Instrucciones generales, multilingüe | Apache-2.0 | Hugging Face |
| Hermes-2-Pro / Hermes-3 (NousResearch) | 8B-70B segun variante | Variable | Function calling nativo | Apache-2.0 / otros | Hugging Face |
| Adaptadores LoRA de function calling sobre Qwen2.5 | Variable | Variable | Tool calling | Variable | Hugging Face |

La comparación directa con benchmarks no es posible porque el autor no publicó métricas. Frente al modelo base, el adaptador debería mejorar el formato de tool calling a costa de un ajuste muy breve; frente a Hermes, que entrena el function calling de forma más extensiva, el alcance de Tendo-4 es más limitado.

## Limitaciones y advertencias

- Entrenamiento muy corto (45 pasos), lo que limita la profundidad del ajuste y puede provocar que el modelo base "domine" en escenarios fuera de distribución.
- Entrenado solo con datos en inglés; el comportamiento de tool calling en otros idiomas no está garantizado.
- Riesgo de JSON malformado o argumentos incorrectos: el autor recomienda validar el JSON y los argumentos de las funciones antes de ejecutarlas.
- Riesgo de alucinación heredado del modelo base, especialmente en la selección de herramientas o en la invención de parámetros.
- Longitud de contexto de entrenamiento de 2048 tokens; usos con contextos mucho mayores pueden degradar el formato de las llamadas.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen2.5-14B-Instruct.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento y del modelo base.
- El repositorio tiene muy pocas descargas (8) y ningún "like", por lo que no hay validación comunitaria del comportamiento del adaptador.
- La model card está redactada en ruso y el ejemplo de código referencia un identificador distinto ("NOVA-Tendo-4-Lite"), lo que puede generar confusión sobre el artefacto correcto.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/Tendo-4-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
- BFCL (benchmark recomendado por el autor): https://gorilla.cs.berkeley.edu/leaderboard.html
