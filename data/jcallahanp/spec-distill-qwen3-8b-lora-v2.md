# jcallahanp/spec-distill-qwen3-8b-lora-v2

## Resumen

spec-distill-qwen3-8b-lora-v2 es un adaptador LoRA sobre Qwen/Qwen3-8B, desarrollado por jcallahanp, especializado en extracción de requisitos a partir de transcripciones de llamadas de descubrimiento comercial (sales discovery calls). El modelo recibe una transcripción y devuelve un registro JSON de requisitos conforme al esquema de la herramienta call-to-spec, donde cada requisito queda respaldado por una cita textual, un hablante y una marca temporal.

El adaptador se entrenó mediante destilación de datos sintéticos generados con DeepSeek V4.1 Flash (410 llamadas ficticias etiquetadas) y LoRA de rango 32 sobre todas las proyecciones de atención y MLP del modelo base. Su relevancia radica en la relación coste-rendimiento: con un F1 de requisitos de 0,80 frente a 0,89 de Claude Fable 5.2, el coste por 1.000 llamadas en modo batch sobre una A100 es de 3,80 USD frente a 205 USD del modelo propietario.

El modelo base Qwen3-8B aporta una ventana de contexto de 32.768 tokens (según el ejemplo de despliegue con vLLM), suficiente para procesar transcripciones largas. El adaptador ocupa 0,4 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA r=32, alpha=64 sobre proyecciones de atencion y MLP |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,4 GB; el modelo base Qwen3-8B tiene 8.000 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó en bf16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); existe una version fusionada `spec-distill-qwen3-8b-merged-v2` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-8B, un transformer decoder-only. El entrenamiento empleó LoRA con rango 32 y alpha 64, aplicado a todas las proyecciones de atención y MLP, durante 3 épocas con tasa de aprendizaje 1e-4 (cosine), pérdida solo sobre tokens de completado (completion-only loss) y precisión bf16, ejecutado en una A100 mediante Hugging Face Jobs.

Los datos de entrenamiento consisten en 410 llamadas ficticias cuyas transcripciones y etiquetas fueron generadas por DeepSeek V4.1 Flash (cuyos términos permiten entrenar con sus salidas). Todas las etiquetas superaron las comprobaciones deterministas de call-to-spec y no se empleó texto escrito por Claude. El modelo se evalúa con decodificación greedy (temperatura 0), plantilla de chat de Qwen3 con `enable_thinking=False` y hasta 12.000 tokens de salida.

## Capacidades

- Extracción de requisitos estructurados en JSON a partir de transcripciones de llamadas de venta.
- Vinculación de cada requisito a una cita textual literal, un hablante y una marca temporal.
- Generación de JSON válido conforme a un esquema proporcionado en el prompt (92% de validez en el conjunto de test).
- Procesamiento de transcripciones con formato `[HH:MM:SS] Speaker: text`.
- Modo de un solo turno y una sola llamada: no soporta modo de fusión (actualización de un registro a partir de una llamada de seguimiento).
- Capacidades multilingües limitadas al inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Extracción de requisitos en pipelines de preventa: el modelo procesa transcripciones de llamadas de descubrimiento y devuelve un registro JSON con requisitos citados, listo para validación determinista y revisión humana.
- Procesamiento por lotes a gran escala: con un coste de 3,80 USD por 1.000 llamadas en modo batch sobre una A100 (unas 658 llamadas por hora), es adecuado para volúmenes altos donde el coste de modelos propietarios sería prohibitivo.
- Primera pasada en un flujo con reintento: el 92% de JSON válido permite encajar el modelo detrás de las comprobaciones de call-to-spec y su reintento único, reduciendo el volumen que llega a revisión humana.
- Generación de especificaciones trazables para auditoría: cada requisito lleva cita, hablante y marca temporal, lo que facilita la verificación posterior frente a la transcripción original.
- Integración en herramientas CRM o de gestión de oportunidades: el JSON de salida puede alimentar sistemas que registren requisitos de cliente con trazabilidad.
- Evaluación comparativa de proveedores: sirve como línea base económica para medir la relación coste-F1 frente a modelos propietarios como Claude Sonnet o Fable.
- Prototipado de flujos de extracción en investigación: al ser Apache 2.0 y ejecutarse en una sola A100, permite experimentar con el prompt y el esquema sin costes de API.

## Benchmarks y rendimiento

Evaluación sobre 50 llamadas de test bloqueadas, primer intento de cada modelo, puntuadas contra las etiquetas de Claude Fable 5.2:

| Modelo | F1 de requisitos | JSON valido | Citas inventadas por llamada | USD por 1.000 llamadas |
|---|---|---|---|---|
| Claude Fable 5.2 | 0,89 | 100% | 0,00 | 205 |
| Claude Sonnet 5.5 | 0,86 | 98% | 0,00 | 73 |
| Este modelo | 0,80 | 92% | 0,06 | 3,80 |
| Qwen3 8B sin entrenar | 0,59 | 56% | 0,96 | 4,67 |

Los costes corresponden a procesamiento por lotes: Claude a precios de Batch API y este modelo en una A100 a 2,50 USD por hora mantenida ocupada (unas 658 llamadas por hora). Procesando una llamada cada vez, el coste asciende a unos 36 USD por 1.000 llamadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM para pesos, más memoria para el contexto de hasta 32.768 tokens.
- GPU recomendadas: A100 (usada en entrenamiento y en la estimación de costes); H100 compatible por arquitectura, aunque no se documenta.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras GPU de consumo; el contexto de 32.768 tokens y el modelo de 8B en bf16 probablemente excedan 24 GB de VRAM.
- Opciones de despliegue: vLLM, con el comando documentado `vllm serve jcallahanp/spec-distill-qwen3-8b-merged-v2 --max-model-len 32768 --default-chat-template-kwargs '{"enable_thinking": false}' --override-generation-config '{"temperature": 0}'`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 658 llamadas por hora en una A100 en modo batch (unos 5,5 segundos por llamada de media).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de requisitos | JSON valido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (spec-distill-qwen3-8b-lora-v2) | 8B (base) + LoRA | 32.768 tokens | 0,80 | 92% | Apache 2.0 | Hugging Face (adaptador y fusionado) |
| Claude Fable 5.2 | No disponible | No disponible | 0,89 | 100% | Propietaria | API de Anthropic |
| Claude Sonnet 5.5 | No disponible | No disponible | 0,86 | 98% | Propietaria | API de Anthropic |
| Qwen3 8B sin entrenar | 8B | 32.768 tokens | 0,59 | 56% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Procesa una sola llamada por vez; el modo de fusión (actualizar un registro a partir de una llamada de seguimiento) no está entrenado.
- Entrenado y evaluado con llamadas sintéticas; las llamadas reales serán más ruidosas y desordenadas.
- Claude Sonnet y Fable son más precisos; el modelo está pensado para extracción de primera pasada detrás de las comprobaciones de call-to-spec, su reintento único y revisión humana.
- Las llamadas con muchos requisitos caen ocasionalmente en bucles de repetición (2 de 50 llamadas de test).
- Genera citas inventadas en el 6% de los casos (0,06 por llamada de media), por lo que la verificación de citas es imprescindible en producción.
- Solo soporta inglés.
- Todos los datos de entrenamiento y test son ficticios; no contienen personas ni empresas reales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B debe cumplir su propia licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/jcallahanp/spec-distill-qwen3-8b-lora-v2
- Hugging Face (pesos fusionados): https://huggingface.co/jcallahanp/spec-distill-qwen3-8b-merged-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código, datos y resultados: https://github.com/jcallahanp/spec-distill
- Herramienta call-to-spec: https://github.com/jcallahanp/call-to-spec
