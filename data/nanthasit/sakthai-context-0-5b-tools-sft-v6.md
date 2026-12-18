# Nanthasit/sakthai-context-0.5b-tools-sft-v6

## Resumen

SakThai Context 0.5B Tools SFT v6 es un adaptador LoRA (PEFT) entrenado mediante QLoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el autor Nanthasit dentro del proyecto House of Sak. El modelo está especializado en tool calling y function calling en inglés, y su objetivo es mejorar la capacidad de un modelo de 0,5 mil millones de parámetros para seleccionar herramientas y construir argumentos en escenarios de agentes.

El entrenamiento se realizó con TRL y SFT sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.4.0), con 8.351 pares de entrenamiento y 494 de evaluación, en 54 minutos sobre una Tesla T4 en Google Colab con precisión fp16. La versión v6 prioriza la generalización en herramientas no vistas (held-out) frente a la v5.3, sacrificando ligeramente la métrica de selección.

Es relevante porque demuestra que un adaptador de bajo rango sobre un modelo de 0,5B puede alcanzar métricas competitivas en selección de herramientas (83,6% en SakThai Bench v2 y 79,56% en BFCL v3 Non-Live Selection), lo que abre la puerta a agentes ligeros desplegables en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=16, rslora) |
| Parametros totales | 0,5B en el modelo base; adaptador LoRA de bajo rango (r=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (secuencia de entrenamiento: 1536) |
| Tipos de cuantizacion | No disponible (entrenado en fp16 con QLoRA) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El modelo es un fine-tune QLoRA del transformer decoder-only Qwen2.5-0.5B-Instruct. El adaptador utiliza LoRA con rango 16 y la variante rslora, entrenado con TRL y SFT. La configuración de entrenamiento fue: Google Colab con Tesla T4, precisión fp16, batch 2x8, longitud de secuencia 1536, 2 épocas y tasa de aprendizaje 2e-4.

Se utilizaron 8.351 pares de entrenamiento (con oversampling x2 de los pares paralelos/simples) y 494 pares de evaluación, en 54 minutos sin eventos NaN. La mejor precisión de token en evaluación fue del 87,47% en el checkpoint-452. El dataset empleado es Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con una política declarada de "zero-leak" (eliminación de huellas de benchmarks y conjuntos held-out). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de herramientas y generación de argumentos.
- Soporte para agentes y razonamiento multi-paso en el contexto de invocación de herramientas.
- Generalización a herramientas no vistas (held-out) con un 87,8% de selección según el autor.
- Capacidad de rechazo de irrelevancia evaluada en BFCL v3 (Irrelevance).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de herramientas en asistentes ligeros: el modelo selecciona la función adecuada entre un catálogo dado con un 83,6% de acierto en selección, adecuado para asistentes embebidos donde el coste de cómputo es crítico.
- Agentes de automatización de tareas simples: puede encadenar llamadas a funciones en flujos multi-paso con un modelo de 0,5B desplegable en CPU o GPU de gama baja.
- Clasificación de intenciones con salida estructurada: útil para pipelines que requieren convertir lenguaje natural en llamadas JSON a APIs internas.
- Prototipado rápido de function calling en entornos de desarrollo: al ser un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, se puede cargar junto al modelo base en portátiles o entornos Colab.
- Evaluación de pipelines de agentes: el modelo sirve como baseline ligero para comparar estrategias de selección de herramientas antes de escalar a modelos mayores.
- Filtrado de llamadas irrelevantes: su rendimiento en la categoría de irrelevancia de BFCL v3 permite descartar invocaciones innecesarias en sistemas con catálogos amplios.
- Educación e investigación: caso de estudio reproducible de QLoRA con rslora sobre un modelo pequeño, con logs y configuración publicados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 83,6 |
| SakThai Bench v2 | Overall Strict / Args | 34,7 |
| SakThai Bench v2 | Partial Arguments | 46,1 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 87,8 |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live Selection | 79,56 |
| BFCL v3 | Non-Live AST | 43,38 |
| BFCL v3 | Overall Selection | 76,05 |
| BFCL v3 | Overall AST | 46,85 |

La model card indica además que la versión v5.3 obtuvo 86,0 / 35,7 / 47,0 / 85,4 en SakThai Bench v2, de modo que v6 sacrifica algo de selección a cambio de mejor generalización en held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp16 para el modelo base de 0,5B, más el adaptador LoRA (tamaño del repo declarado: 0,0 GB, es decir, muy reducido).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el propio autor entrenó en una Tesla T4.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria; también es viable en CPU.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base con Transformers; para inferencia optimizada puede convertirse a GGUF y servirse con llama.cpp u Ollama, o servirse con vLLM/TGI tras fusionar el adaptador (existe una versión merged en la familia v8).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v6 | 0,5B (base) + LoRA r16 | No disponible | Tool calling en inglés | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (según documentación del base) | Instrucciones generales | Apache 2.0 | Hugging Face |
| SakThai Context 0.5B Tools SFT v8 | 0,5B + LoRA | No disponible | Tool calling (versión posterior) | Apache 2.0 | Hugging Face (adaptador y merged) |
| SakThai Context 0.5B Tools SFT v5.3 | 0,5B + LoRA | No disponible | Tool calling (versión anterior) | Apache 2.0 | No disponible en la información |

No se dispone de comparativas con otros modelos de tool calling de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al entrenarse solo en inglés, el comportamiento en otros idiomas no está garantizado.
- Riesgo de alucinación: la métrica de argumentos estrictos es baja (34,7% en SakThai Bench v2 y 43,38% en BFCL v3 Non-Live AST), por lo que la generación exacta de argumentos es poco fiable y requiere validación posterior.
- Limitaciones de contexto e idioma: solo inglés declarado; la longitud de contexto del modelo no está especificada en la ficha, aunque el entrenamiento usó secuencias de 1536 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct debe respetarse según su propia licencia.
- Caveats para producción: es un adaptador LoRA, no un modelo autónomo; requiere cargar el base Qwen2.5-0.5B-Instruct. Los benchmarks son declarados por el autor y no están verificados. Las métricas de selección son buenas, pero las de argumentos estrictos son bajas, lo que limita su uso en producción sin capas de validación de esquemas.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión v8 (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Versión v8 (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- BFCL v3: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
