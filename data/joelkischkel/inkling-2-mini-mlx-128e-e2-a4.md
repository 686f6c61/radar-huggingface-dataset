# joelkischkel/Inkling-2-Mini-MLX-128E-e2-a4

## Resumen

Inkling 2 Mini es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Thinking Machines Lab y publicado bajo licencia Apache 2.0. Esta ficha concreta es una recuantización comunitaria realizada por joelkischkel sobre la build MLX de 3 bits de VisualInference, con el objetivo de que el modelo completo —incluidos los 128 expertos— quepa en la memoria unificada de un Mac Apple Silicon de 16 GB. La arquitectura subyacente es `inkling2_loop`, un transformer MoE con capacidades de visión (mlx-vlm) y soporte de tool calling y agentes.

La innovación principal de esta build es la estrategia de cuantización: los expertos bajan de 3 bits a 2 bits (grupo 64) mediante un ajuste por mínimos cuadrados por grupo en lugar de min/max, mientras que la atención de texto y el `lm_head` pasan de 8 bits a 4 bits con el mismo método. El resultado son 9,2 GB de pesos que ocupan aproximadamente 9,4 GB en RAM en inferencia, con un rendimiento medido de 18,3 tok/s en decodificación en un M1 de 16 GB.

El modelo totaliza 26.388.641.280 parámetros según los safetensors, pero al ser MoE solo activa un subconjunto de expertos por token (5 por defecto, 6 como opción de mayor calidad). Está orientado a un público muy específico: desarrolladores que quieren ejecutar un MoE grande con capacidades de agente y tool calling en hardware de consumo Apple, sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`inkling2_loop`), con soporte de visión vía mlx-vlm |
| Parametros totales | 26.388.641.280 |
| Parametros activos | 5 expertos por token por defecto (6 opcional, +4 % coste de velocidad) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos 2 bits (grupo 64); atención de texto y `lm_head` 4 bits; resto igual que la build de 3 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx (mlx-vlm 0.8.1) |
| Tamano del repo | 9,2 GB |
| Modelo base | VisualInference/Inkling-2-Mini-MLX-3bit |
| Descargas | 177 |
| Likes | 1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Mixture of Experts con 128 expertos, identificada en los tags como `inkling2_loop`, e integrada en el ecosistema mlx-vlm, lo que implica que el modelo base soporta entrada multimodal (visión) además de texto. El modelo activa 5 expertos por token en la configuración por defecto; el autor indica que usar 6 expertos mejora ligeramente la calidad a cambio de un 4 % de coste en velocidad de decodificación. La build incluye una cabeza de decodificación especulativa (`mtp.safetensors`) en el modelo base, aunque esta recuantización la omite deliberadamente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La model card menciona que la plantilla de chat incluye un parámetro de "thinking effort" que por defecto es "high", lo que sugiere que el modelo incorpora un modo de razonamiento extendido con etiquetas think. La innovación técnica destacable de esta build concreta es el método de cuantización: ajuste por mínimos cuadrados por grupo (grupo 64) en lugar de min/max, aplicado a expertos (2 bits), atención de texto y `lm_head` (4 bits).

## Capacidades

- Generación de texto en inglés con modo de razonamiento extendido (thinking effort configurable entre "high" y "low").
- Tool calling compatible con el formato OpenAI: la model card reporta 12/12 casos de prueba superados.
- Capacidades de agente y razonamiento multi-paso: 6/6 tareas de programación superadas a través del harness pi.
- Generación de código: el ejemplo de la model card incluye generación de funciones Python.
- Capacidades de visión por integración con mlx-vlm (el modelo base es multimodal).
- Servidor con API compatible con OpenAI mediante `mlx_vlm.server`.
- Decodificación especulativa disponible en el modelo base (cabeza `mtp`), aunque omitida en esta build.
- Soporte de prompt caching orientado a harnesses de agentes (a través de la app Inkling).

## Casos de uso

- Asistente de código local en Mac: el modelo genera funciones y resuelve tareas de programación (6/6 en el harness pi) ejecutándose íntegramente en un M1 de 16 GB, lo que permite un flujo de trabajo sin conexión y sin coste por token.
- Agentes autónomos con tool calling: los 12/12 casos OpenAI superados y el soporte de `reasoning_effort: low` para razonamiento más corto lo hacen adecuado para bucles de agente donde la latencia importa, servido vía API compatible en `http://127.0.0.1:8090/v1`.
- Prototipado de aplicaciones con API OpenAI local: al exponer un endpoint compatible, se puede apuntar cualquier cliente OpenAI (SDK, LangChain, etc.) al servidor local sin cambiar código.
- Procesamiento de documentos con componente visual: gracias a la integración mlx-vlm, puede emplearse para tareas que combinen texto e imagen en local.
- Evaluación e investigación de MoE cuantizados: con 128 expertos a 2 bits y métricas publicadas de perplejidad (2,64 en texto neutro) y evaluación exacta (30/30), sirve como banco de pruebas para estudiar el impacto de la cuantización agresiva en MoE.
- Desarrollo en entornos con restricciones de privacidad: al ejecutarse totalmente en local en hardware Apple, es apto para datos que no pueden salir del dispositivo.
- Automatización de tareas de refactorización o generación de tests en pipelines locales de CI en máquinas Apple.

## Benchmarks y rendimiento

Datos medidos por el autor en un M1 MacBook Pro de 16 GB, 5 expertos por token:

| Metrica | Esta build (2 bits, en RAM) | Build 3 bits (expertos desde SSD) |
|---|---|---|
| Memoria | ~9,4 GB | ~7,5 GB |
| Decodificacion | ~18,3 tok/s | ~7 tok/s |
| Perplejidad texto neutro | 2,64 | 2,21 |
| Evaluacion exacta 30 preguntas | 30/30 | 30/30 |
| Tool calling OpenAI | 12/12 | no disponible |
| Tareas de codigo (harness pi) | 6/6 | no disponible |

Con `mlx-vlm.generate` y ajustes por defecto en M1 16 GB: 12,3 tok/s de decodificación y 9,4 GB de memoria pico. Con los kernels Metal personalizados de la app Inkling: 14,5 tok/s en stock y más de 18 tok/s con las optimizaciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~9,4 GB en RAM para esta build de 2 bits; ~7,5 GB para la build de 3 bits con expertos en streaming desde SSD.
- Hardware objetivo: Mac Apple Silicon con 16 GB de memoria unificada (probado en M1 MacBook Pro).
- No está pensado para GPUs dedicadas (A100, H100, RTX 4090): el formato es MLX y la librería es específica de Apple Silicon.
- Cabe en Macs de consumo con 16 GB; no se dispone de datos para Macs de 8 GB.
- Despliegue: `mlx-vlm` 0.8.1 (generación y servidor compatible con OpenAI), o la app Inkling con kernels Metal personalizados.
- Latencia/throughput: 18,3 tok/s de decodificación (5 expertos, esta build); 12,3 tok/s con ajustes por defecto de mlx-vlm; 7 tok/s en la build de 3 bits con streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-MLX-128E-e2-a4 (esta build) | 26,4 B (MoE, 5 expertos/token) | no disponible | 18,3 tok/s en M1 16 GB; ppl 2,64 | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-MLX-3bit (base) | 26,4 B (MoE) | no disponible | 7 tok/s con streaming; ppl 2,21 | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini (original, Thinking Machines Lab) | 26,4 B (MoE) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros ecosistemas (llama.cpp, GGUF) no está disponible en la información proporcionada, ya que esta build es específica de MLX y Apple Silicon.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se declara soporte multilingüe.
- La cuantización a 2 bits de los expertos degrada la perplejidad respecto a la build de 3 bits (2,64 frente a 2,21), aunque mantiene 30/30 en la evaluación exacta.
- La cabeza de decodificación especulativa (`mtp.safetensors`) se omite en esta build, por lo que se pierde esa optimización del modelo base.
- La longitud de contexto no está documentada; el autor menciona "long-context memory settings" solo para la app Inkling, no para mlx-vlm estándar.
- El parámetro `reasoning_effort` debe enviarse como campo de nivel superior en mlx-vlm 0.8.1, no dentro de `chat_template_kwargs`; de lo contrario se ignora y el modelo usa "high" por defecto, con razonamiento más largo y mayor latencia.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de sesgo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de una cadena de recuantizaciones comunitarias; conviene verificar la cadena de licencias del modelo base original.
- Requiere hardware Apple Silicon; no es desplegable en GPUs NVIDIA ni en entornos x86 convencionales.
- Modelo con pocas descargas (177) y un solo like: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joelkischkel/Inkling-2-Mini-MLX-128E-e2-a4
- Modelo base (build MLX 3 bits): https://huggingface.co/VisualInference/Inkling-2-Mini-MLX-3bit
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
