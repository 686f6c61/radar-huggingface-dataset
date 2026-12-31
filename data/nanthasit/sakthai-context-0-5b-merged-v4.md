# Nanthasit/sakthai-context-0.5b-merged-v4

## Resumen

SakThai Context 0.5B Merged v4 es un checkpoint fusionado en `bfloat16` derivado de Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit (proyecto SakThai / House of Sak). Está especializado en function calling y tool calling en tailandés e inglés, cubriendo llamadas de un solo turno, multi-turno, paralelas y detección de irrelevancia (preguntas que no requieren herramienta).

Con 494 millones de parámetros, es un modelo orientado a despliegue en el borde (edge) y entornos con recursos limitados, donde el objetivo es obtener una capacidad razonable de selección de herramientas sin depender de modelos de varios miles de millones de parámetros. La ficha del autor lo marca explícitamente como **obsoleto y superado** por las versiones v8 y v9 de la misma familia 0.5B, y advierte de una ambigüedad documental: la model card mezcla dos entrenamientos v4 distintos (Run A con `sakthai-combined-v13` y Run B con `sakthai-cycle-suite-v1`), sin que los archivos publicados permitan determinar de cuál provienen los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2 / Qwen2.5) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `MAX_LEN=1536`) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en `bfloat16`; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parámetros, y se ajusta mediante LoRA con rsLoRA (`r=16`, `alpha=32`, aplicado a todas las proyecciones de atención y MLP) durante 2 épocas, con enmascarado de pérdida solo en los turnos del asistente (`completion_only_loss=True`) y empaquetado BFD. El adaptador resultante se fusiona en un checkpoint `bfloat16` de pesos completos.

Según la model card, el entrenamiento Run A usó `Nanthasit/sakthai-combined-v13` (6.237 conversaciones), tras excluir 158 huellas exactas de `sakthai-bench-v2` y 302 filas de herramientas reservadas (`web_search`, `get_news_headlines`), quedando 5.777 conversaciones limpias que generan 11.087 pares de turno de asistente, con `MAX_LEN=1536` y `PARALLEL_OVERSAMPLE=3`. El formato de chat sigue ChatML con las etiquetas `<tools>...</tools>` y `<tool_call>...</tool_call>`, con argumentos JSON tipados como objetos (sin doble codificación). La época 1 se entrenó en GPU L4 en `bfloat16` con `lr=2e-4` y la época 2 como continuación con warm-start. No se documentan datos de RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en tailandés e inglés.
- Function calling y tool calling en formato ChatML con etiquetas `<tools>` y `<tool_call>`.
- Llamadas a herramientas en un solo turno y en multi-turno.
- Llamadas paralelas a múltiples herramientas en una misma respuesta.
- Detección de irrelevancia: reconocer cuándo una consulta no requiere invocar ninguna herramienta.
- Manejo de argumentos JSON tipados como objetos.
- Generalización a herramientas no vistas durante el entrenamiento (métrica "Held-Out Tools Selection").
- No se documentan capacidades de visión, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Asistentes de atención al cliente en tailandés: el modelo puede decidir qué herramienta invocar (consulta de pedido, cambio de estado, búsqueda en base de conocimiento) en conversaciones multi-turno, con la ventaja de ejecutarse en dispositivos con poca memoria.
- Enrutamiento de intenciones en pipelines de agentes: dado un catálogo de herramientas, selecciona la adecuada con un 93,6% de acierto en selección según el benchmark del autor, lo que permite usarlo como primera etapa de un sistema mayor.
- Despliegue en el borde y en móvil: con 0,5B parámetros en `bfloat16` (unos 1 GB de pesos), es viable en dispositivos con memoria limitada o en CPU, para asistentes locales sin conexión.
- Ejecución de llamadas paralelas: útil en escenarios que requieren consultar varias fuentes a la vez (por ejemplo, clima y noticias) en una sola respuesta del modelo.
- Filtrado de consultas irrelevantes: evita invocaciones innecesarias de herramientas cuando el usuario solo conversa, reduciendo coste y latencia en sistemas con API de pago.
- Prototipado rápido de agentes en tailandés: sirve como modelo de referencia de bajo coste para validar esquemas de herramientas y prompts antes de escalar a modelos de mayor tamaño de la misma familia.

## Benchmarks y rendimiento

Resultados declarados por el autor en `Nanthasit/sakthai-bench-v2` (split test), no verificados:

| Metrica | Valor |
|---|---|
| Overall Selection (multiset-selection-v2) | 93,6% |
| Overall Strict (name + arguments) | 45,7% |
| Held-Out Tools Selection | 90,2% |
| Parallel Selection | 92,7% |
| Parallel Arguments | 61,3% |

Advertencia de la propia model card: existe un segundo entrenamiento v4 (Run B, con `sakthai-cycle-suite-v1` v1.1.0) cuyos resultados son 83,2% de selección y 29,3% estricto, y los archivos publicados no permiten determinar a qué ejecución corresponden los pesos. Por tanto, ninguna de las dos cifras debe tomarse como fiable.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para los pesos en `bfloat16` (494M parámetros); en `float16` sería similar. No se publican cuantizaciones GGUF oficiales, por lo que no hay cifras de VRAM para 4 u 8 bits.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; el autor entrenó en una NVIDIA L4. Funciona también en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se mencionan vLLM, llama.cpp ni Ollama, y al no haber GGUF publicado, llama.cpp requeriría conversión propia.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Según la propia model card del autor, dentro de la familia SakThai:

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Notas |
|---|---|---|---|---|---|
| `sakthai-context-0.5b-merged-v4` (este) | 0,5B | Pesos completos | no disponible | 93,6% (no fiable) | Obsoleto, superado por v8/v9 |
| `sakthai-context-0.5b-merged-v8` | 0,5B | Pesos completos | 47,6% | 84,4% | Recomendado en 0.5B, ~1 GB |
| `sakthai-context-0.5b-merged-v9` | 0,5B | Pesos completos | 44,2% | 83,8% | Version posterior, 30,7% estricto |
| `sakthai-context-3b-merged-v8.1` | 3B | Pesos completos | 86,5% | 86,0% | Referencia de la familia, incluye GGUF |

Frente a modelos generalistas del mismo tamaño (por ejemplo, Qwen2.5-0.5B-Instruct como base), este modelo añade especialización en tool calling en tailandés, pero no hay datos comparativos publicados frente a la base en esta información.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el propio autor: se recomienda usar `sakthai-context-0.5b-merged-v8` o `v9`.
- Ambigüedad documental grave: la model card mezcla dos entrenamientos v4 con resultados muy distintos (93,6%/45,7% frente a 83,2%/29,3%) y los archivos no aclaran qué pesos están publicados. Los benchmarks no son fiables.
- Todos los resultados de benchmark están marcados como `verified: false`.
- El acierto estricto (nombre de herramienta más argumentos correctos) es bajo (45,7% en el mejor caso declarado), lo que implica que los argumentos generados fallan con frecuencia aunque la selección de herramienta sea correcta.
- Riesgo de alucinación en argumentos JSON y en nombres de herramientas no vistas; la métrica de herramientas reservadas (90,2%) solo cubre selección, no argumentos.
- Cobertura lingüística limitada a tailandés e inglés; no se garantiza calidad en otros idiomas.
- Longitud de contexto efectiva no documentada; el entrenamiento usó 1.536 tokens, por lo que contextos más largos pueden degradar el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo pequeño especializado conviene validar su comportamiento en el dominio concreto antes de producción.
- Sesgos y comportamiento en dominios sensibles: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador LoRA: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Dataset de evaluación: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Versión posterior 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Versión insignia 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
