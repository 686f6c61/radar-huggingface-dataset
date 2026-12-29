# Nanthasit/sakthai-context-0.5b-tools-sft-v7

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v7 es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Nanthasit (House of Sak). Su propósito es especializar un modelo de 0,5B parámetros en la generación de llamadas a herramientas (tool calling y function calling) en inglés, un nicho donde los modelos de este tamaño suelen fallar por falta de adherencia al esquema JSON de argumentos.

El adaptador se ha entrenado con SFT sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.4.0), con 8.744 pares de entrenamiento y 494 de evaluación, en una Tesla T4 de Google Colab durante 4.478,4 segundos y 3 épocas. La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con 0,5B parámetros y ventana de contexto de 32.768 tokens (según las especificaciones del modelo base).

Es relevante porque demuestra que es posible obtener tasas de selección de herramienta del 84,2% en un adaptador de menos de 1 GB de huella, aunque la precisión estricta de argumentos (30,7%) sigue siendo baja. La model card marca explícitamente esta versión como obsoleta y recomienda migrar a la v8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5-0.5B-Instruct) con adaptador LoRA (QLoRA, r=16, rsLoRA) |
| Parámetros totales | 0,5B (modelo base); parámetros del adaptador no disponibles |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (según el modelo base Qwen2.5-0.5B-Instruct; no especificado en la model card del adaptador) |
| Tipos de cuantización | No disponible (el adaptador se evalúa en fp16 fusionado; el modelo base admite las cuantizaciones estándar de Qwen2.5) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); incluye config del adaptador, tokenizador y plantilla de chat |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parámetros. El ajuste se realizó con QLoRA, rango 16 y rsLoRA, usando la librería TRL (SFT) en una Tesla T4 con fp16, batch 2x8, secuencia de 1536 tokens, 3 épocas, learning rate 0,0002 y sobremuestreo paralelo x3. El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 v1.4.0, verificado contra fugas (leak-checked), con 8.744 pares de entrenamiento y 494 de evaluación.

El entrenamiento duró 4.478,4 segundos sin eventos NaN y alcanzó una precisión de token en evaluación del 87,34% en el checkpoint-702. No se menciona uso de RLHF ni DPO; el proceso es exclusivamente SFT supervisado sobre pares de instrucción y llamada a herramienta. Los artefactos publicados incluyen los pesos del adaptador, su configuración, el tokenizador, la plantilla de chat, `train_log.json` y `v7_t4_fp16_eval.json`.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling y function calling: selección de herramienta y generación de argumentos en formato estructurado.
- Soporte de llamadas paralelas (la model card destaca el sobremuestreo paralelo x3 durante el entrenamiento).
- Integración en flujos de agente de un solo paso o multi-paso, siempre que el orquestador gestione el estado.
- Capacidad de abstención en preguntas sin herramienta aplicable (evaluada en el bench de la familia, aunque el dato de no-call no se reporta para esta versión concreta).
- No incluye visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el adaptador selecciona la función adecuada con un 84,2% de acierto en sakthai-bench-v2, lo que permite usarlo como clasificador de intención antes de invocar APIs reales en entornos de borde.
- Prototipado de agentes en portátiles sin GPU dedicada: al ocupar menos de 1 GB en fp16, se puede cargar junto al modelo base en CPU o en una GPU consumer pequeña para iterar sobre prompts y esquemas de herramientas.
- Clasificación de consultas en pipelines de automatización: dado un catálogo de funciones, el modelo decide qué herramienta corresponde a cada mensaje entrante en un chatbot de soporte interno.
- Generación de borradores de llamadas a API en herramientas de desarrollo: el adaptador produce el nombre de función y los argumentos iniciales que un humano o un validador posterior corrige, reduciendo el trabajo manual.
- Filtrado previo en sistemas RAG con acciones: antes de ejecutar una búsqueda o una escritura en base de datos, el modelo determina si la consulta requiere una herramienta y cuál.
- Evaluación comparativa de adaptadores: sirve como línea base para medir mejoras de versiones posteriores (v8, v10) en el mismo banco sakthai-bench-v2, dado que comparte dataset y metodología.
- Demostraciones educativas de fine-tuning con PEFT: el repositorio incluye logs de entrenamiento y evaluación, lo que lo hace útil para reproducir un flujo QLoRA completo en Colab.

## Benchmarks y rendimiento

Resultados declarados por el autor en sakthai-bench-v2 (multiset-selection-v2, 500 ejemplos, fp16 fusionado). No están verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Overall Selection | 84,2% |
| Overall Strict / Args | 30,7% |
| Partial Arguments | 41,2% |
| Held-Out Tools (n=41) | 82,9% |
| Casos degenerados | 0 |
| Precisión de token en evaluación (checkpoint-702) | 87,34% |

La model card menciona además una puntuación de BFCL v3 AST para esta versión, pero el valor concreto no aparece en la información disponible; las versiones v8 y v9 reportan 47,6% y 44,2% respectivamente en ese mismo banco.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para el adaptador en fp16 junto al modelo base de 0,5B (aproximadamente 1 GB en total en fp16; alrededor de 0,4-0,5 GB en cuantización de 4 bits).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una Tesla T4.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU con llama.cpp u Ollama tras fusionar el adaptador.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama requieren fusionar el adaptador con el modelo base (existen versiones merged en la familia, como 0.5b-merged-v8); con PEFT se puede cargar directamente sobre Qwen2.5-0.5B-Instruct en transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | BFCL v3 AST | bench-v2 selection | bench-v2 strict | Licencia |
|---|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v7 (este) | 0,5B | Adaptador LoRA | No disponible | 84,2% | 30,7% | Apache 2.0 |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | Adaptador LoRA | 47,6% | 84,4% | 32,0% | Apache 2.0 |
| sakthai-context-0.5b-merged-v9 | 0,5B | Pesos completos | 44,2% | 83,8% | 30,7% | Apache 2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6% | 90,6% | No disponible | Apache 2.0 |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5% | 86,0% | 30,3% | Apache 2.0 |

Frente a los modelos de la misma familia, la v7 queda por detrás de la v8 en BFCL v3 AST y en strict, aunque con selección muy similar. Frente a alternativas de otros autores no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Versión marcada como obsoleta (deprecated/superseded) por el propio autor; se recomienda usar sakthai-context-0.5b-tools-sft-v8.
- El 30,7% de precisión estricta en argumentos implica que dos de cada tres llamadas generan argumentos incorrectos o incompletos; requiere validación y reintentos en producción.
- Solo soporta inglés; no hay evaluación multilingüe.
- Al ser un adaptador de 0,5B, hereda los sesgos y la tendencia a la alucinación de Qwen2.5-0.5B-Instruct, que en tareas abiertas es más pronunciada que en modelos mayores.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también la licencia del modelo base (Qwen2.5 se distribuye bajo Apache 2.0).
- Es un adaptador PEFT: necesita el modelo base para funcionar; no es un checkpoint autónomo.
- Los benchmarks son declarados por el autor y no están verificados externamente.
- El entrenamiento se hizo con secuencia de 1536 tokens, por debajo del contexto máximo del modelo base; el rendimiento con contextos largos no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada del adaptador 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Versión fusionada recomendada del 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Versión v10 (rechazada en el tier 0.5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Versión fusionada v9: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Perfil del autor: https://huggingface.co/Nanthasit
