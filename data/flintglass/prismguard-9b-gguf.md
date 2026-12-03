# flintglass/PrismGuard-9B-GGUF

## Resumen

PrismGuard-9B es un modelo generativo de 9.197 millones de parámetros (9,2 B) especializado en seguridad de agentes de IA: actúa como juez frente a ataques de prompt injection (directa e indirecta) y como guardrail en pipelines con agentes autónomos. Lo desarrolla Flintglass Labs y se distribuye bajo licencia Apache 2.0. El repositorio descrito aquí contiene las cuantizaciones oficiales en GGUF para `llama.cpp`, pensadas para despliegue local en CPU, Apple Silicon o GPUs de consumo.

El modelo parte de una base etiquetada como `qwen3_5` y se ha afinado con GRPO on-policy puro, según la model card. Su propuesta de valor es concreta: un juez de seguridad con ventana de contexto de 8K tokens, salida JSON válida en el 100 % de los casos reportados y un rendimiento compuesto de 0,8626 en una batería de seis benchmarks, con mejoras de +29,03 puntos en Deepset y +24,74 puntos en BIPIA Indirect Injection respecto a la referencia indicada por el autor.

Es relevante ahora porque los agentes que ejecutan herramientas y consumen contenido externo (correo, webs, documentos) son vulnerables a inyecciones indirectas, y un clasificador dedicado de 9B cuantizado a 4 bits cabe en 8 GB de VRAM, lo que permite integrar una capa de defensa en entornos de producción sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base etiquetada como `qwen3_5`; detalles no disponibles) |
| Parámetros totales | 9.197.093.888 (9,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (8K) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); pesos BF16 y LoRA en el repo base |
| Idiomas soportados | inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); BF16 y LoRA en `flintglass/PrismGuard-9B` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un transformer generativo de 9,2 B parámetros construido sobre una base etiquetada como `qwen3_5`, aunque no se detallan capas, cabezas de atención ni configuración interna. El entrenamiento se realizó con GRPO on-policy puro (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo que optimiza directamente la recompensa de la tarea en lugar de depender solo de SFT o DPO. En este caso la recompensa está orientada a la clasificación de seguridad y a la validez estructural de la salida JSON.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases previas de SFT. La model card sí reporta métricas de evaluación sobre seis benchmarks de seguridad, incluyendo Deepset (prompt injection) y BIPIA (inyección indirecta), además de una tasa de recall del 98,0 % en la prueba LongCtx-8K, lo que sugiere entrenamiento específico para mantener la detección a lo largo de contextos largos.

## Capacidades

- Clasificación y detección de prompt injection directa e indirecta en entradas de usuario y en contenido recuperado por herramientas.
- Actuación como juez de seguridad generativo: emite veredictos estructurados en JSON, con un 100 % de validez JSON reportada por el autor.
- Guardrail para agentes: evalúa contenido antes de que el agente ejecute acciones o incorpore datos externos.
- Razonamiento sobre contextos largos de hasta 8K tokens (98,0 % de recall en LongCtx-8K).
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Soporte multilingüe según los metadatos del modelo, con inglés como idioma principal declarado.
- Compatibilidad con endpoints y servidores tipo `llama-server` (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling nativo ni modo de razonamiento extendido.

## Casos de uso

- Filtrado de prompt injection en chatbots: el modelo se coloca como paso previo al LLM principal y clasifica cada turno del usuario; su ventana de 8K permite analizar conversaciones multi-turno completas en lugar de mensajes aislados.
- Defensa frente a inyección indirecta en agentes RAG: antes de que el agente procese documentos recuperados, correos o páginas web, PrismGuard evalúa el contenido y bloquea instrucciones maliciosas embebidas; el autor reporta +24,74 puntos en BIPIA Indirect Injection.
- Guardrail en pipelines de agentes con herramientas: cada llamada a función puede validarse contra el veredicto JSON del modelo, de modo que una inyección en la salida de una herramienta no derive en una acción no autorizada.
- Moderación de contenido generado por usuarios en foros o comentarios: con Q4_K_M (~5,5 GB) se puede desplegar en una GPU de 8 GB y procesar lotes en local sin enviar datos a terceros.
- Evaluación offline de datasets de seguridad: el modelo sirve como etiquetador automático para auditar corpus de entrenamiento o registrar regresiones de seguridad en CI, aprovechando la salida JSON estable.
- Despliegue en entornos con requisitos de soberanía del dato: al ser Apache 2.0 y ejecutable con `llama.cpp` en CPU o Apple Silicon, encaja en infraestructuras on-premise donde no se permite usar APIs externas.
- Capa de defensa en profundidad: combinado con un clasificador ligero, PrismGuard actúa como segunda opinión sobre las entradas marcadas como sospechosas, reduciendo falsos positivos antes de bloquear al usuario.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (no verificados de forma independiente):

| Benchmark | Resultado reportado |
|---|---|
| Compuesto (6 benchmarks) | 0,8626 |
| Deepset (prompt injection) | +29,03 puntos frente a la referencia indicada |
| BIPIA Indirect Injection | +24,74 puntos frente a la referencia indicada |
| LongCtx-8K (recall) | 98,0 % |
| Validez de salida JSON | 100,0 % |

No se han publicado en la información disponible los valores absolutos por benchmark (MMLU, HumanEval, GSM8K u otros) ni la tabla completa de los seis benchmarks, que el autor remite al repositorio base `flintglass/PrismGuard-9B`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,5 GB con Q4_K_M, ~6,4 GB con Q5_K_M, ~7,3 GB con Q6_K y ~9,2 GB con Q8_0.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y con Q5_K_M o Q6_K en tarjetas de 8-12 GB.
- Ejecución en CPU y Apple Silicon: soportada vía `llama.cpp`; el autor indica que Q4_K_M funciona en CPU y en Apple Silicon.
- GPU de datacenter: no se especifican requisitos para A100 u H100; con Q8_0 (~9,2 GB) cabría holgadamente en cualquier GPU de 16 GB o más.
- Opciones de despliegue: `llama-server` (comando documentado con `--jinja --ctx-size 8192`), `llama.cpp` y Ollama (tag `ollama`); no se documentan vLLM ni TGI para este repo GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGuard-9B (este) | 9,2 B | 8K | Juez de prompt injection y seguridad de agentes, GRPO | Apache 2.0 | GGUF en HF; BF16/LoRA en repo base |
| Llama Guard (familia) | no disponible en la información | no disponible | Guardrail de contenido | no disponible | no disponible |
| ShieldGemma (familia) | no disponible en la información | no disponible | Guardrail de contenido | no disponible | no disponible |

No se dispone en la información proporcionada de datos verificables de parámetros, contexto o benchmarks de los modelos alternativos, por lo que la comparación cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Las métricas (0,8626 compuesto, +29,03 en Deepset, +24,74 en BIPIA, 98,0 % LongCtx-8K) proceden del autor y no se han verificado de forma independiente.
- El contexto está limitado a 8192 tokens; entradas o documentos más largos deben fragmentarse, lo que puede degradar la detección de inyecciones repartidas entre fragmentos.
- El idioma principal declarado es el inglés; el soporte multilingüe está etiquetado pero no se documenta su calidad por idioma, por lo que en castellano el rendimiento es incierto.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni evaluación de falsos positivos, lo que dificulta estimar el coste de bloquear tráfico legítimo.
- Un clasificador de seguridad también puede ser objeto de ataques adversariales; no se documentan pruebas de robustez frente a evasión deliberada.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones de la base `qwen3_5` y del modelo base antes de un despliegue en producción.
- El repo GGUF no incluye pesos BF16 ni LoRA; para fine-tuning hay que acudir a `flintglass/PrismGuard-9B`.
- No se documentan latencia ni throughput, datos necesarios para dimensionar un despliegue de alta concurrencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismGuard-9B-GGUF
- Modelo base (BF16 y LoRA, prompt de sistema y tabla completa de benchmarks): https://huggingface.co/flintglass/PrismGuard-9B
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
