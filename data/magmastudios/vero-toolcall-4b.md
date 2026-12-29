# MagmaStudios/VERO-ToolCall-4B

## Resumen
VERO-ToolCall-4B es un ajuste fino (fine-tuning) del modelo `Qwen/Qwen3.5-4B` desarrollado por Magma Studios, especializado en llamadas a funciones (function calling / tool calling) y salida JSON estricta con soporte bilingüe español-inglés. El modelo está pensado para seguir esquemas de herramientas (`tools` en formato JSON Schema), emitiendo el bloque nativo de llamada a herramienta de Qwen3.5 con argumentos válidos, o respondiendo directamente cuando ninguna herramienta aplica.

El problema que resuelve es la fidelidad posicional: en lugar de inventar argumentos o forzar llamadas a herramientas inexistentes, el modelo pide el argumento obligatorio ausente o se abstiene, y en un segundo turno fundamenta la respuesta en el resultado devuelto por la herramienta. Es relevante para desarrolladores que construyen agentes y pipelines con salida estructurada, porque el ajuste se realizó sobre un dataset propio de 2.850 ejemplos con validación `jsonschema` y evaluación por rúbrica determinista.

El proyecto es de tamaño contenido (categoría 4B, base Qwen3.5), con entrenamiento QLoRA de 4 bits en una GPU T4 de Colab, y se publica con el adaptador LoRA, un GGUF `Q4_K_M` de 2,74 GB y un `Modelfile` para Ollama, PocketPal AI y LM Studio bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B, ajuste LoRA/QLoRA) |
| Parametros totales | No disponible de forma verificada (modelo base de 4B; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Base: no disponible; entrenado hasta 1.792 tokens (herramientas + chat) |
| Tipos de cuantizacion | QLoRA NF4 (entrenamiento); GGUF `Q4_K_M` publicado |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers), adaptador LoRA, GGUF `Q4_K_M` |

Datos adicionales: repositorio de 5,6 GB; dataset de entrenamiento `MagmaStudios/VERO-ToolCall-4B-Dataset`; parámetros LoRA `r=16`, `alpha=32`; probabilidad `enable_thinking=False`.

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-4B`, un transformer denso de la familia Qwen3.5. Sobre esa base se aplicó un ajuste fino con QLoRA en cuantización de 4 bits (NF4) y adaptadores LoRA de rango 16 y alpha 32, entrenado gratuitamente en una GPU T4 de Google Colab. El entrenamiento se realizó con `enable_thinking=False`, por lo que el modelo no activa modo de razonamiento extendido; los resultados se evalúan con decodificación voraz y `max_new_tokens=384`.

El dataset propio consta de 2.850 ejemplos de entrenamiento (1.430 en español y 1.420 en inglés, aproximadamente 50/50) y 150 casos de evaluación retenidos (75 en español y 75 en inglés). Se construyó con un generador determinista (`SEED=20261225`) y combinó fuentes abiertas verificadas en Hugging Face: `NousResearch/hermes-function-calling-v1` (llamada única, multiherramienta, seguimiento de resultado y modo JSON), `glaiveai/glaive-function-calling-v2` (abstención) y un generador bilingüe curado (`dsgen/`). Todas las respuestas doradas se validaron contra `jsonschema` y se sometieron a una renderización oráculo que debía puntuar el 100 % con la misma rúbrica del evaluador. Se descartó `Salesforce/xlam-function-calling-60k` por requerir token de acceso.

Las categorías cubiertas en el entrenamiento son: llamada única a herramienta (900), JSON estricto (480), llamada multiherramienta (460), argumento obligatorio ausente (385), seguimiento de resultado de herramienta (355) y abstención (270). Los conjuntos de herramientas de entrenamiento (`clima`, `calendario`, `correo`, `mapas`, `musica`, `compras`, `tareas`, `asistente`) no se reutilizan en la evaluación, cuyos 150 casos provienen de 3 dominios nunca vistos (`biblioteca`, `vuelos`, `finanzas`) más un banco separado de JSON estricto.

## Capacidades
- Llamada única a herramienta: emite exactamente un bloque `<tool_call>` con el nombre de herramienta correcto y argumentos válidos frente al JSON Schema proporcionado.
- Llamada multiherramienta / paralela: emite de 2 a 3 llamadas en un mismo turno cuando la petición lo requiere.
- Salida JSON estricta: cuando el usuario pide solo JSON con un esquema dado, responde con el objeto JSON directo, sin texto en prosa ni delimitadores de código.
- Abstención / sin herramienta: si ninguna herramienta disponible aplica, responde con normalidad o indica la carencia de capacidad, sin inventar llamadas.
- Argumento obligatorio ausente: pide al usuario el argumento que falta en lugar de alucinar el valor.
- Seguimiento de resultado de herramienta (segundo turno): tras recibir un resultado de herramienta, resume con precisión usando solo los datos devueltos.
- Multilingüe binario: responde en el idioma del turno del usuario (español o inglés).
- Sin modo de razonamiento extendido (`enable_thinking=False`); etiquetas think no activas en el ajuste.

## Casos de uso
- Asistentes de atención al cliente con herramientas de backend: se le pasan esquemas de consulta de pedidos, devoluciones o reservas y el modelo devuelve llamadas válidas o pregunta por los datos obligatorios que falten, reduciendo errores de argumentos vacíos en producción.
- Orquestación de agentes multiherramienta: permite emitir 2-3 llamadas paralelas en un turno (por ejemplo, consultar clima y calendario a la vez), lo que simplifica el diseño de agentes con planificación breve.
- Generación de JSON estricto para integración de APIs: cuando se necesita un objeto JSON validado frente a un esquema (sin prosa ni bloques de código), se usa como capa de extracción estructurada en pipes de datos.
- Automatización de agendamiento bilingüe: con herramientas en español (`calendario`, `tareas`, `asistente`), el modelo puede gestionar peticiones en español e inglés manteniendo los nombres de herramienta y argumentos correctos.
- Chatbots de dominio con abstención controlada: en escenarios donde el usuario pide algo fuera del catálogo de herramientas, el modelo evita llamadas fantasma y responde con honestidad sobre la capacidad ausente.
- Seguimiento de resultados de API en segundo turno: tras una consulta a un servicio externo, resume el resultado con datos exactos (ideal en paneles de consulta de vuelos o finanzas), sin inventar cifras.
- Evaluación de pipelines de function calling: sirve como referencia ligera (4B) para comparar tasas de validez JSON y adherencia a esquemas frente a modelos más grandes en CI de agentes.

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

El autor sí describe un protocolo de evaluación propio: 150 casos retenidos (25 por categoría, 75 en español y 75 en inglés) comparando base y fine-tuned con decodificación voraz, `max_new_tokens=384` y `enable_thinking=False`. La rúbrica determinista contempla una métrica de "validez JSON %" sobre 75 casos (llamada única y multiherramienta) en la que cuenta como correcto que cada bloque `<tool_call>` emitido parsee y apunte a una herramienta válida. No se proporcionan los resultados finales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. De forma orientativa, un GGUF `Q4_K_M` de 2,74 GB encaja en GPU con 4-6 GB de VRAM; el adaptador LoRA o el modelo completo en precisión mayor requiere más memoria, sin dato verificado.
- GPU recomendadas: no se identifican recomendaciones oficiales; el ajuste se realizó en una T4 de Colab (16 GB). Inferencia posible en GPUs consumer de gama media (por ejemplo RTX 3060/4060/4090 según cuantización), pero es una estimación no confirmada por el autor.
- Opciones de despliegue: `transformers` (adaptador LoRA sobre el modelo base), GGUF con Ollama, PocketPal AI y LM Studio mediante el `Modelfile` incluido; llama.cpp es viable por el formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| VERO-ToolCall-4B | 4B (base Qwen3.5-4B) | Entrenado hasta 1.792 tokens (base con más, no disponible) | Apache-2.0 | Safetensors, LoRA y GGUF; HF + Ollama |
| Qwen/Qwen3.5-4B | 4B | No disponible | Apache-2.0 | Transformers |
| Otros fine-tunes de tool calling de tamaño 4B | No disponible | No disponible | Variable | No disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. El dato objetivo es que VERO-ToolCall-4B deriva de `Qwen/Qwen3.5-4B` y conserva su licencia Apache-2.0, aportando un ajuste específico de adherencia a esquemas y abstención.

## Limitaciones y advertencias
- La ventana de entrenamiento es de 1.792 tokens para herramientas y chat; peticiones más largas pueden degradar la adherencia a esquemas aunque el modelo base soporte más contexto.
- Solo español e inglés; no se documenta cobertura multilingüe adicional.
- El ajuste se hizo con `enable_thinking=False`; no se ha validado el comportamiento con etiquetas think o modo de razonamiento.
- El conjunto de evaluación es propio y de 150 casos, con dominios no vistos pero generado de forma sintética; puede no reflejar la distribución de herramientas de un entorno real.
- Riesgo de alucinación reducido en argumentos y resultados, pero no eliminado: el modelo puede errar en esquemas muy complejos o con argumentos anidados no vistos en entrenamiento.
- Licencia Apache-2.0: uso comercial permitido, con atribución según la licencia; el dataset de entrenamiento también es Apache-2.0, sin fuentes con restricciones verificadas.
- El tamaño del repositorio (5,6 GB) incluye múltiples artefactos; conviene seleccionar el GGUF `Q4_K_M` o el adaptador LoRA según el despliegue.
- La cifra de parámetros no está verificada y no debe inferirse de ella el tamaño de pesos ni la VRAM requerida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MagmaStudios/VERO-ToolCall-4B
- Dataset: https://huggingface.co/datasets/MagmaStudios/VERO-ToolCall-4B-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
