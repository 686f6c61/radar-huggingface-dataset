# Karan3114/toolsense-phi4mini-gguf

## Resumen

ToolSense es un ajuste fino de Microsoft Phi-4-mini-instruct (3.836 millones de parámetros, licencia MIT) especializado en una única tarea: convertir una petición en lenguaje natural en una llamada a herramienta con formato JSON válido, o devolver un array vacío cuando ninguna herramienta encaja o faltan datos obligatorios. Lo desarrolla Karan3114 mediante QLoRA sobre GPUs gratuitas de Kaggle T4, partiendo del checkpoint `cfbefacb99257ffa30c83adab238a50856ac3083` de Phi-4-mini-instruct y entrenando sobre Glaive Function-Calling v2 (16.723 ejemplos de entrenamiento tras filtrado y deduplicación).

La relevancia del modelo está en su estrategia de evaluación: el split de test contiene exclusivamente herramientas que el modelo nunca vio durante el entrenamiento, lo que mide generalización real y no memorización del esquema. Sobre 791 ejemplos held-out alcanza un 92,9% de exact match, frente al 64,7% del Phi-4-mini base y el 65,7% de Qwen3-8B, un modelo del doble de tamaño. El resultado se sirve como GGUF de 4 bits (Q4_K_M, 2,49 GB) que corre en CPU convencional con decodificación restringida por gramática JSON-schema.

El autor publica además el adaptador LoRA en PEFT, los notebooks, el registro de decisiones de diseño (ablaciones de aumentación de datos, rangos LoRA y DPO) y todos los resultados en crudo, lo que permite reproducir el pipeline completo. La licencia MIT del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-4-mini-instruct de Microsoft) |
| Parametros totales | 3.836.021.856 (3,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en la configuración de servicio del GGUF (`n_ctx=4096`); el contexto nativo del modelo base no se detalla en la información disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (2,49 GB, servido) y Q8_0 (4,08 GB); entrenamiento en 4-bit NF4 para QLoRA |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (se incluyen `LICENSE` de Phi-4-mini y `NOTICE.md` de Microsoft) |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA en PEFT para el repositorio `toolsense-phi4mini-sft-plain` |

## Arquitectura y entrenamiento

El modelo parte de Phi-4-mini-instruct, un transformer decoder-only denso de 3,8B parámetros. El ajuste se realizó con QLoRA en cuantización 4-bit NF4, rango LoRA 16, alpha 32, aplicado a todas las proyecciones de atención y MLP, durante 1.000 pasos (aproximadamente una época) con batch efectivo de 16, learning rate 2e-4 lineal con 30 pasos de warmup, en fp16 sobre una única T4 de Kaggle usando Unsloth. La pérdida se calcula únicamente sobre la respuesta del asistente.

Los datos provienen de Glaive Function-Calling v2 (Apache 2.0), convertidos a ejemplos de un solo turno, filtrados, deduplicados y divididos por nombre de herramienta, de modo que dev y test contienen solo herramientas no vistas en entrenamiento. El autor documenta varias ablaciones: cuatro aumentaciones basadas en código (perturbación de esquema, herramientas distractoras, intercambio de valores y ejemplos de rechazo) empataron en dev pero perdieron en llamadas de BFCL, por lo que se descartaron (decisión D-035); los rangos LoRA 8, 16 y 32 empatan dentro del ruido (D-040); y el DPO sobre los propios errores del modelo empata con SFT en dev y test (92,7% frente a 92,9% de exact match en test), intercambiando algunas llamadas correctas por más rechazos correctos (96,0% frente a 94,7%), por lo que se publica la versión SFT (D-041). La fusión se hizo con PEFT sobre el base en fp16, conversión con el conversor de llama.cpp (commit fijado) y cuantización con llama.cpp b12373.

La innovación operativa principal no está en el entrenamiento sino en el servicio: decodificación restringida mediante gramática JSON-schema de llama.cpp, construida a partir de las herramientas de cada petición, que garantiza un array válido con nombres de herramienta conocidos y argumentos conformes al esquema. El modelo solo devuelve llamadas; nunca las ejecuta.

## Capacidades

- Generación de llamadas a función en JSON: salida `[{"name": "...", "arguments": {...}}]` o `[]` cuando no procede.
- Rechazo explícito: devuelve `[]` cuando ninguna herramienta encaja o faltan parámetros obligatorios (94,7% de acierto en el test held-out).
- Manejo de múltiples herramientas en el prompt: selección entre un conjunto de definiciones en formato JSON array.
- Llamadas simples, múltiples y en paralelo (soporte parcial: 44,0% en paralelo y 49,0% en paralelo múltiple en BFCL).
- Tool calling con argumentos validados contra JSON-schema mediante decodificación restringida.
- Salida JSON válida garantizada al 100% con gramática restringida (99,4% de JSON válido sin restricción en BFCL).
- Capacidades generales heredadas de Phi-4-mini-instruct (razonamiento, matemáticas, código) no evaluadas en esta ficha.
- Multilingüe: limitado a inglés según la model card.
- No dispone de modo thinking, visión ni audio en esta variante.

## Casos de uso

- Enrutado de peticiones a APIs internas: el modelo recibe el catálogo de herramientas como JSON en el system message y devuelve la llamada concreta con argumentos tipados, lo que permite sustituir reglas manuales por un clasificador generativo en backends de atención al cliente.
- Automatización de consultas de pedidos y logística: con herramientas como `get_order_status(order_id="A123")`, el modelo extrae el identificador de la conversación y genera la llamada; su 94,7% de rechazos correctos evita llamadas espurias cuando el usuario no aporta el ID.
- Agentes de soporte multi-paso: encadenado en un orquestador que ejecuta la llamada y devuelve el resultado al modelo, aprovechando su capacidad de selección entre múltiples herramientas (94,0% en BFCL multiple) para flujos de resolución de incidencias.
- Despliegue en CPU sin GPU: el GGUF Q4_K_M de 2,49 GB con unos 5,1 GB de RAM permite servir tool calling en entornos edge, contenedores pequeños o portátiles, con latencia de aproximadamente 9,5 s por petición a 4 hilos.
- Validación previa a ejecución en pipelines de CI/CD: la decodificación restringida garantiza JSON válido y nombres de herramienta del catálogo, lo que permite usar el modelo como generador de borradores de llamadas que se validan contra el esquema antes de ejecutarse.
- Extracción estructurada de parámetros en formularios conversacionales: dado un esquema de herramienta con propiedades requeridas, el modelo rellena los argumentos a partir del texto libre del usuario o devuelve `[]` si faltan datos, integrándose en asistentes de reservas o gestión de tickets.
- Filtrado de irrelevancia en asistentes generales: la tasa de rechazo correcto (75,8% en BFCL irrelevance) permite descartar peticiones que no deben activar ninguna herramienta antes de derivarlas a un modelo generativo mayor.

## Benchmarks y rendimiento

Test held-out (791 ejemplos, herramientas no vistas en entrenamiento, evaluado una sola vez):

| Modelo | Exact match | Llamadas correctas (565) | `[]` correctos (226) | JSON válido | Nombres alucinados |
|---|---|---|---|---|---|
| Phi-4-mini (base) | 64,7% [61,1; 67,8] | 81,4% | 23,0% | 93,4% | 0,0% |
| Qwen3-8B (2x mayor) | 65,7% [62,3; 68,9] | 88,0% | 10,2% | 99,7% | 0,0% |
| ToolSense (SFT, publicado) | 92,9% [91,0; 94,6] | 92,2% | 94,7% | 100,0% | 0,0% |
| SFT + aumentación | 93,3% [91,5; 94,9] | 92,9% | 94,2% | 100,0% | 0,0% |
| SFT + DPO | 92,7% [90,8; 94,4] | 91,3% | 96,0% | 100,0% | 0,0% |

Dev split (777 ejemplos, transformers 4-bit NF4):

| Métrica | Phi-4-mini (base) | Qwen3-8B | ToolSense |
|---|---|---|---|
| Exact match | 66,5% [63,3; 69,8] | 68,0% [64,5; 71,2] | 90,0% [87,8; 92,0] |
| `[]` correcto sin herramienta (203) | 19,7% | 10,3% | 93,1% |
| JSON válido | 89,7% | 100% | 99,9% |
| Nombres de función alucinados | 0,0% | 0,0% | 0,0% |

BFCL single-turn (1.240 preguntas, transformers 4-bit NF4):

| Modelo | AST mean (1.000) | Simple (400) | Multiple (200) | Parallel (200) | Parallel multiple (200) | Irrelevance (240) |
|---|---|---|---|---|---|---|
| Phi-4-mini (base) | 52,2% [49,1; 55,6] | 42,8% | 63,0% | 48,5% | 54,5% | 62,9% |
| Qwen3-8B (2x mayor) | 92,8% [91,1; 94,4] | 96,0% | 93,0% | 92,0% | 90,0% | 85,4% |
| ToolSense (SFT) | 69,5% [66,7; 72,2] | 91,0% | 94,0% | 44,0% | 49,0% | 75,8% |

Cuantización y servicio (dev, llama.cpp b12373):

| GGUF | Tamaño | Exact match dev | JSON válido (restringido) | Latencia CPU, 4 hilos | Memoria |
|---|---|---|---|---|---|
| Q4_K_M (servido) | 2,49 GB | 90,5% [88,3; 92,4] | 100% | ~9,5 s por petición | ~5,1 GB RAM |

## Requisitos de hardware

- VRAM/RAM para inferencia: Q4_K_M requiere aproximadamente 5,1 GB de RAM en CPU (medido sobre un GGUF de la misma arquitectura y tamaño); Q8_0 ocupa 4,08 GB en disco y necesita más memoria en ejecución.
- GPU recomendadas: una T4 de 16 GB basta para entrenamiento QLoRA y para inferencia; para servicio en GPU con mayor throughput se recomiendan A100, H100 o RTX 4090, aunque no se han publicado cifras de throughput en GPU.
- Cabe en GPU de consumo: sí, cualquier GPU con 6 GB o más de VRAM para Q4_K_M; también en CPU sin GPU.
- Opciones de despliegue: llama.cpp (versión b12373 o superior, con gramática JSON-schema), llama-cpp-python, y cualquier runtime compatible con GGUF; el adaptador PEFT se puede servir con transformers y vLLM, aunque la decodificación restringida documentada es la de llama.cpp.
- Latencia: aproximadamente 9,5 s por petición en CPU con 4 hilos (media sobre 30 peticiones de comprobación); no se han publicado cifras de latencia o throughput en GPU.
- Memoria: unos 5,1 GB de RAM para Q4_K_M según la medición del autor sobre un GGUF equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact match held-out | BFCL AST mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ToolSense (este) | 3,8B | 4.096 en servicio | 92,9% | 69,5% | MIT | GGUF y LoRA en HF |
| Phi-4-mini-instruct (base) | 3,8B | No disponible en la información | 64,7% | 52,2% | MIT | Hugging Face |
| Qwen3-8B | 8B (2x) | No disponible en la información | 65,7% | 92,8% | No disponible en la información | Hugging Face |

Frente a los dos modelos comparados, ToolSense gana claramente en generalización a herramientas no vistas y en rechazo correcto, pero pierde en BFCL parallel y parallel multiple frente a Qwen3-8B (44,0% y 49,0% frente a 92,0% y 90,0%), lo que indica que el ajuste prioriza la selección de herramienta única o múltiple sobre la composición de llamadas paralelas.

## Limitaciones y advertencias

- Solo inglés: la model card declara `language: [en]`; no hay evaluación multilingüe.
- Contexto de servicio limitado a 4.096 tokens en la configuración del GGUF; catálogos de herramientas muy extensos pueden excederlo.
- Rendimiento débil en llamadas paralelas: 44,0% en BFCL parallel y 49,0% en parallel multiple, muy por debajo de Qwen3-8B.
- El modelo solo genera llamadas; no las ejecuta. Cualquier integración debe validar y ejecutar en una capa externa.
- Riesgo de alucinación de nombres de herramienta sin decodificación restringida: 0,2% de llamadas con nombre fuera del catálogo en BFCL (3 de 1.446). El GGUF servido lo elimina mediante gramática, pero otros runtimes no.
- La evaluación se hizo con decodificación greedy y un prompt fijo; variaciones de prompt o de temperatura pueden alterar los resultados.
- El entrenamiento se realizó en una única T4 con 1.000 pasos y un solo dataset (Glaive v2); no se documenta entrenamiento con datos propios del dominio de despliegue.
- Licencia MIT heredada, pero se incluyen `NOTICE.md` de Microsoft: conviene revisar los términos de atribución antes de uso comercial.
- No se han publicado resultados en GPU ni cifras de throughput para producción de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Karan3114/toolsense-phi4mini-gguf
- Repositorio de código, notebooks y resultados: https://github.com/Karanpatel3114/toolsense
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset card del autor (`toolsense-data`): no disponible como enlace directo en la información proporcionada
- Berkeley Function Calling Leaderboard: no disponible como enlace en la información proporcionada
