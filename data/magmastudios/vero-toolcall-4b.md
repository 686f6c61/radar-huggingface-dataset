# MagmaStudios/VERO-ToolCall-4B

## Resumen

VERO-ToolCall-4B es un ajuste fino (QLoRA) de Qwen/Qwen3.5-4B desarrollado por Magma Studios, orientado específicamente a la generación fiable de llamadas a herramientas (tool calling) y salidas JSON estrictas en español e inglés. El modelo aprende a emitir el bloque nativo `<tool_call>` de Qwen 3.5 con argumentos validados contra el JSON Schema proporcionado por el usuario, a responder sin inventar herramientas cuando ninguna aplica, a solicitar argumentos obligatorios faltantes en lugar de alucinarlos y a fundamentar respuestas de segundo turno en el resultado devuelto por la herramienta.

El entrenamiento se realizó con QLoRA de 4 bits (nf4, r=16, alpha=32) sobre un dataset propio de 2.850 ejemplos (50/50 ES/EN) y se evaluó sobre 150 casos held-out de tres dominios no vistos en entrenamiento. Su relevancia radica en que cubre un caso de uso muy demandado en producción —integración de LLMs con APIs externas mediante function calling fiable— con un modelo de 4B parámetros, licencia Apache-2.0 y artefactos listos para desplegar (adaptador LoRA, GGUF Q4_K_M en 11 partes y Modelfile para Ollama).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (fine-tune con QLoRA) |
| Parámetros totales | 4B (modelo base) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | Entrenado hasta 1.792 tokens (herramientas + chat); el modelo base soporta más |
| Tipos de cuantización | QLoRA nf4 para entrenamiento; GGUF Q4_K_M publicado |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA r=16), GGUF Q4_K_M (en 11 partes), Modelfile para Ollama |

## Arquitectura y entrenamiento

VERO-ToolCall-4B parte de `Qwen/Qwen3.5-4B` y se ajusta mediante QLoRA de 4 bits (nf4, LoRA con r=16 y alpha=32) manteniendo `enable_thinking=False`. No se describe ninguna innovación arquitectónica propia más allá del fine-tuning: el modelo hereda la arquitectura transformer del base Qwen 3.5 y el uso de su plantilla de chat nativa para emitir bloques `<tool_call>` en formato XML (`<tool_call><function=...>`) o variante JSON.

El dataset de entrenamiento, `MagmaStudios/VERO-ToolCall-4B-Dataset`, contiene 2.850 ejemplos (1.430 ES / 1.420 EN) generados de forma determinista (`SEED=20261225`) y combinando fuentes abiertas verificadas (`NousResearch/hermes-function-calling-v1`, `glaiveai/glaive-function-calling-v2`) con un generador bilingüe curado (`dsgen/`). Se descartó `Salesforce/xlam-function-calling-60k` por requerir token gated. Cada llamada de oro se validó contra `jsonschema` y cada respuesta estricta JSON contra su esquema; una renderización oracle de cada respuesta de oro debía puntuar 100 % con la misma rúbrica del evaluador. La distribución por categorías es: single_tool_call 900, strict_json 480, multi_tool_call 460, missing_arg 385, followup_tool_result 355 y abstention 270. No se menciona en la información disponible el uso de RLHF, DPO ni otros métodos de alineación posterior.

## Capacidades

- Llamada a herramienta única: emite exactamente un `<tool_call>` con el nombre correcto y argumentos válidos contra el JSON Schema proporcionado.
- Llamadas paralelas / multi-herramienta: emite 2 o 3 llamadas en un mismo turno cuando la petición lo requiere.
- Salida JSON estricta: devuelve el objeto JSON puro sin prosa ni fences cuando el usuario lo pide con esquema.
- Abstención / no-tool: cuando ninguna herramienta aplica, responde con normalidad o indica que la capacidad no existe, sin inventar llamadas.
- Gestión de argumentos faltantes: solicita al usuario el argumento obligatorio ausente en lugar de alucinarlo.
- Seguimiento de resultado de herramienta (segundo turno): resume datos devueltos por la herramienta sin inventar cifras.
- Multilingüe: responde en el idioma del turno del usuario, con español e inglés explícitamente entrenados.

## Casos de uso

- Asistentes conversacionales con acceso a APIs: el modelo puede recibir un esquema de herramientas (consulta de clima, calendario, correo) y emitir llamadas con argumentos validados por `jsonschema`, lo que reduce errores de integración frente a modelos generalistas.
- Agentes multi-paso en producción: soporta emisión de 2-3 llamadas paralelas en un mismo turno, útil para flujos que combinan búsqueda de vuelos, disponibilidad y precios simultáneamente.
- Pasarelas de datos estructurados: cuando el sistema necesita JSON estricto sin prosa ni fences para alimentar un pipeline posterior (ETL, validación, ingestión), el modelo devuelve la salida directamente parseable.
- Chatbots de atención al cliente con abstention fiable: ante consultas fuera del catálogo de herramientas, el modelo no inventa acciones y ofrece una respuesta natural, reduciendo llamadas erróneas a APIs.
- Integración con asistentes por voz o formularios conversacionales: cuando falta un argumento obligatorio (por ejemplo, fecha de reserva), el modelo pregunta al usuario en lugar de rellenar con valores inventados.
- Enrutamiento y resumen en pipelines RAG con función de búsqueda: tras recibir el resultado de una tool de búsqueda en el segundo turno, el modelo resume los datos devueltos sin añadir cifras no presentes.
- Despliegue ligero en local o en edge: al ser un 4B con variante GGUF Q4_K_M y Modelfile para Ollama, puede ejecutarse en portátiles o en entornos sin GPU para prototipos y validaciones.

## Benchmarks y rendimiento

La model card describe un protocolo de evaluación sobre 150 casos held-out (25 por categoría, 75 ES / 75 EN, tres dominios no vistos), con decodificación greedy y `max_new_tokens=384`, comparando base frente a fine-tuned con la misma plantilla nativa de Qwen 3.5. Se define como métrica principal la "JSON validity %" sobre 75 casos (single + multi + strict_json). Sin embargo, los resultados numéricos por categoría no se incluyen en la información disponible.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada (no disponible explícitamente en la información): para un modelo de 4B en Q4_K_M se puede estimar el orden de 3-4 GB en inferencia, aunque el autor no publica cifras exactas.
- GPU recomendadas: no disponible en la información; el propio autor indica que el entrenamiento se realizó en una GPU T4 de Colab (QLoRA 4 bits).
- Cabida en GPU de consumo: previsiblemente sí en GPUs de consumo modernas con 6-8 GB de VRAM usando la variante GGUF Q4_K_M, aunque no se especifica en la información disponible.
- Opciones de despliegue: Transformers (adaptador LoRA sobre el modelo base), Ollama (Modelfile incluido) y llama.cpp/llamafile mediante el GGUF Q4_K_M publicado. No se menciona vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de resultados comparativos publicados frente a modelos alternativos en la información proporcionada. Como referencias cualitativas del mismo nicho:

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VERO-ToolCall-4B | 4B | Entrenado hasta 1.792 tokens | Tool calling / JSON estricto ES-EN | Apache-2.0 | HF (LoRA + GGUF) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Modelo generalista multitarea | Apache-2.0 | HF |
| NousResearch/hermes-function-calling-v1 | No disponible | No disponible | Function calling (EN) | Apache-2.0 | HF datasets (fuente usada) |
| Salesforce/xlam-function-calling-60k | No disponible | No disponible | Function calling | CC-BY-4.0 gated | HF (descartado por gated) |

Rendimiento comparativo en benchmarks: no disponible.

## Limitaciones y advertencias

- Ventana de entrenamiento corta: 1.792 tokens para herramientas + chat; aunque el base soporta más, el comportamiento tool-calling fuera de ese rango no está validado y puede degradarse.
- Idiomas limitados a español e inglés; no hay cobertura declarada de otros idiomas.
- No se publican métricas numéricas finales por categoría en la información disponible; el protocolo existe pero la evidencia cuantitativa pública queda incompleta.
- Riesgo de alucinación persistente en dominios fuera de los entrenados (aunque la evaluación incluyó tres dominios no vistos: `biblioteca`, `vuelos`, `finanzas`), especialmente en seguimiento de resultados de herramienta donde el modelo debe ceñirse a los datos devueltos.
- Riesgo de sesgo heredado del modelo base Qwen3.5-4B y de los datasets de origen (`hermes-function-calling-v1`, `glaive-function-calling-v2`), no evaluado explícitamente.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar también las licencias de los datasets fuente (todas Apache-2.0 excepto el descartado xlam CC-BY-4.0) si se redistribuye el modelo derivado.
- Distribución en GGUF en 11 partes: requiere ensamblado antes del despliegue, lo que añade un paso operativo frente a un único fichero.
- El autor no publica latencia ni throughput; para producción conviene medir en el entorno objetivo.
- El adaptador LoRA se publica sin fusionar; para usar Transformers sin merge es necesario cargar base + adaptador por separado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MagmaStudios/VERO-ToolCall-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/MagmaStudios/VERO-ToolCall-4B-Dataset
- Fuente de datos: NousResearch/hermes-function-calling-v1 (Apache-2.0, abierto)
- Fuente de datos: glaiveai/glaive-function-calling-v2 (Apache-2.0, abierto)
- Fuente descartada por gated: Salesforce/xlam-function-calling-60k (CC-BY-4.0)
