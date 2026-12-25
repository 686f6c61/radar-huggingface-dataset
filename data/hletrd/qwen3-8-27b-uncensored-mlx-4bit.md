# hletrd/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo Qwen/Qwen3.8-27B, elaborada por el desarrollador hletrd. Se trata de un modelo denso de 27 000 millones de parametros con codificador de vision nativo (pipeline image-text-to-text) al que se han eliminado los rechazos del modelo de lenguaje mediante una proyeccion sin entrenamiento (abliteration), manteniendo intacto el codificador visual en BF16.

El modelo base Qwen3.8-27B pertenece a la generacion Qwen3.8 de la familia abierta de Qwen y esta orientado a programacion, trabajo profesional, investigacion y tareas agenticas de largo horizonte. Su arquitectura hibrida combina capas Gated DeltaNet (atencion lineal) con capas Gated Attention clasica, dispone de una longitud de contexto nativa de 262 144 tokens, extensible hasta 1 000 000, y soporta control flexible del modo de razonamiento (etiquetas think activables o desactivables por peticion, con parametros `reasoning_effort` y `preserve_thinking`).

La relevancia de esta ficha concreta reside en que ofrece una version sin filtros de rechazo y cuantizada a 4 bits (17,74 GB en cuatro archivos) ejecutable con la libreria mlx-vlm en Macs con Apple Silicon de al menos 32 GB de memoria unificada, lo que reduce sustancialmente los requisitos de hardware frente al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con codificador de vision: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 64 capas |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 000 000 |
| Tipos de cuantizacion | 4 bits (MLX); existe variante 8 bits del mismo autor (29,50 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 archivos, 17,74 GB; codificador de vision en BF16 |
| Dimension oculta | 5120 |
| Embeddings / salida LM | 248 320 (con padding) |
| Dimension intermedia FFN | 17 408 |
| Cabezas Gated DeltaNet | 48 para V, 16 para QK; dimension de cabeza 128 |
| Cabezas Gated Attention | 24 para Q, 4 para KV; dimension de cabeza 256; RoPE 64 |
| MTP (Multi-Token Prediction) | entrenado con multiples pasos |

## Arquitectura y entrenamiento

El modelo base sigue un diseno hibrido en el que la mayor parte de las capas utiliza Gated DeltaNet, un mecanismo de atencion lineal, intercalado cada cuatro bloques con una capa de Gated Attention clasica con 24 cabezas de consulta y 4 de clave-valor. Esta combinacion busca reducir el coste de atencion en contextos largos (hasta 1M de tokens) manteniendo la calidad en tareas de recuperacion de informacion. El codificador de vision es nativo y permite comprender imagenes y videos, incluidos diagramas STEM, documentos y videos de una hora de duracion. El modelo incorpora Multi-Token Prediction entrenado con multiples pasos y fue entrenado en dos fases: preentrenamiento y postentrenamiento.

La version Uncensored de hletrd elimina los mecanismos de rechazo del modelo de lenguaje mediante una proyeccion sin entrenamiento (training-free projection), sin modificar el codificador visual, que permanece en BF16. Segun la model card, la cuantizacion a 4 bits en MLX alcanza una divergencia KL media de 0,0256 (WikiText-2: 0,0202; chat: 0,0218; held-out: 0,0350) medida en PyTorch sobre H200 frente al modelo BF16 sin censura, con un acuerdo top-1 medio del 93,35% y 7 de 7 respuestas correctas en un pequeno conjunto de siete prompts. La variante 8 bits del mismo autor obtiene una KL media de 0,0012 y un top-1 del 98,73%.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto nativo de 262 144 tokens (hasta 1M extensible).
- Razonamiento con modo de pensamiento flexible: activado por defecto, desactivable por peticion y ajustable en profundidad mediante `reasoning_effort`, con retencion de contexto de razonamiento historico via `preserve_thinking`.
- Comprension nativa de imagen y video (image-text-to-text): diagramas STEM, documentos, videos de hasta una hora.
- Programacion y tareas profesionales: el fabricante destaca mejoras en codigo, trabajo profesional e investigacion.
- Ejecucion agentica de largo horizonte: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas extremo a extremo.
- Integracion con harnesses y herramientas de desarrollo populares (compatibilidad downstream ampliada).
- Razonamiento multi-paso y soporte de llamadas a herramientas segun el modelo base (el detalle concreto de tool calling no figura en la informacion disponible para la variante cuantizada).
- Eliminacion de rechazos en el modelo de lenguaje: responde sin negativas de censura en el LM; el codificador visual no ha sido modificado.
- Multi-Token Prediction entrenado para mejorar el rendimiento de generacion.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 262 144 tokens de contexto, lo que permite mantener el historial completo de incidencias y documentacion de producto sin truncado, y la variante sin rechazos responde sin fricciones ante consultas incomodas legítimas.
- Comprension de documentos e imagenes en flujo de trabajo local: al ejecutarse en MLX sobre Apple Silicon, se pueden procesar capturas, PDF renderizados y diagramas STEM sin enviar datos a terceros, util en entornos con requisitos de privacidad.
- Analisis de videos de larga duracion: la ventana de contexto de hasta 1M de tokens permitiria procesar videos de una hora o mas y hacer preguntas sobre eventos concretos dentro del hilo de la conversacion.
- Asistente de programacion en entornos locales de desarrollo: con un Mac de 32 GB o mas se puede integrar en un editor o harness de agentes para completado de codigo, refactorizacion y explicacion de repositorios, con la ventaja de que la version sin censura no rechaza tareas de seguridad o pentesting legitimo.
- Agentes de investigacion multi-paso: el modelo base destaca por planificacion autonoma y manejo de retroalimentacion del entorno; la cuantizacion 4 bits reduce el coste, apropiada para pocas pruebas personales o prototyping de agentes en escritorio.
- Prototipado y evaluacion de modelos en Mac: desarrolladores que quieran estudiar el comportamiento de Qwen3.8-27B sin nube ni GPU NVIDIA disponen de pesos de 17,74 GB listos para `mlx-vlm`.
- Despliegue en entornos educativos o de investigacion: la licencia Apache-2.0 y la ejecucion en memoria unificada abaratan el acceso a un VLM de 27B, con la advertencia de que la ausencia de rechazos exige supervision humana.

## Benchmarks y rendimiento

Resultados del modelo base en BF16 antes de la cuantizacion, con el modo de pensamiento desactivado (segun la model card del autor):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B original | 82,63% | 88,63% | 72,78% | 76,07% | 80,41% |
| Qwen3.8-27B Uncensored | 82,92% | 87,95% | 72,44% | 78,13% | 82,62% |

Fidelidad de la cuantizacion MLX 4 bits frente a BF16 sin censura, medida en PyTorch sobre una NVIDIA H200 con ventanas de 512 tokens (80 WikiText-2, 39 chat, 40 held-out):

| Build | Tamano | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 17,74 GB | 0,0202 | 0,0218 | 0,0350 | 0,0256 | 93,35% | 7/7 |
| MLX 8-bit | 29,50 GB | 0,0010 | 0,0017 | 0,0010 | 0,0012 | 98,73% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks del modelo en tareas de vision ni comparativas con otros VLM de tamano similar.

## Requisitos de hardware

- Memoria unificada estimada: al menos 32 GB en Mac con Apple Silicon para cargar los 17,74 GB de pesos en mlx-vlm con margen para el contexto (la propia model card lo recomienda).
- GPU recomendadas: Apple Silicon (familia M-series) con 32 GB de memoria unificada o superior. Para la evaluacion de fidelidad del autor se uso una NVIDIA H200 en PyTorch, pero no es necesaria para la inferencia MLX.
- Cabe en GPU de consumidor: si en equipos Apple con memoria unificada de 32 GB o mas (Mac Studio, MacBook Pro M-series de gama alta); no es directamente ejecutable en GPUs NVIDIA consumer con formato MLX, salvo conversiones del modelo original.
- Opciones de despliegue: `mlx-vlm>=0.8.6` sobre macOS con Apple Silicon; el modelo base original (Qwen/Qwen3.8-27B) es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: 17,74 GB en cuatro archivos safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | 27B (base) | 262 144 (hasta 1M) | Apache-2.0 | MLX safetensors 4 bits, 17,74 GB | Sin rechazos en LM; vision en BF16; mean KL 0,0256 |
| hletrd/Qwen3.8-27B-Uncensored-MLX-8bit | 27B (base) | 262 144 (hasta 1M) | Apache-2.0 | MLX safetensors 8 bits, 29,50 GB | Misma ablacion; mean KL 0,0012, top-1 98,73% |
| hletrd/Qwen3.8-27B-Uncensored | 27B | 262 144 (hasta 1M) | Apache-2.0 | BF16 | Pesos completos sin censura, referencia de fidelidad |
| Qwen/Qwen3.8-27B | 27B | 262 144 (hasta 1M) | Apache-2.0 | Transformers BF16 | Modelo base oficial con filtros de rechazo |

No se han proporcionado comparativas con modelos de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- Modelo sin censura: la eliminacion de rechazos mediante ablacion puede incrementar la probabilidad de generar contenido sensible, ofensivo o danino; se recomienda complementar con moderacion externa en produccion.
- Riesgo de alucinacion: como todo modelo de lenguaje de 27B, puede producir afirmaciones incorrectas, especialmente en contextos largos y tareas de recuperacion de informacion; el modo de razonamiento desactivado agrava el riesgo en tareas de matematicas y multistep.
- Perdida de fidelidad por cuantizacion: la KL media de 0,0256 y el acuerdo top-1 del 93,35% implican degradacion medible frente a BF16; si la precision es critica, considerar la variante 8 bits (KL 0,0012).
- El codificador de vision no ha sido modificado por la ablacion; las capacidades visuales son las del modelo base, cuyos benchmarks de vision no se han publicado en la informacion disponible.
- Idiomas soportados no especificados en la informacion disponible; hereda los del modelo base Qwen3.8-27B.
- Restricciones de licencia: Apache-2.0 con NOTICE y aviso de copyright de Jiyong Youn (hletrd); en uso comercial deben respetarse las atribuciones.
- Dependencia de plataforma: los pesos MLX solo se ejecutan en Apple Silicon con `mlx-vlm`; no son directamente utilizables en vLLM o TGI.
- Fecha de reconstruccion de pesos: el autor indica que la version actual se reconstruyo el 2026-12-22 con una nueva pasada de eliminacion de rechazos; si se ha descargado una copia anterior, no incluye el codificador de vision.
- Sin informacion sobre sesgos especificos ni evaluaciones de seguridad de la variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8 bits: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Pesos BF16 sin censura: https://hletrd/Qwen3.8-27B-Uncensored (https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored)
- Documentacion de benchmarks del autor: BENCHMARKS.md (dentro del repositorio)
- Datos crudos de fidelidad: accuracy-by-size.csv (dentro del repositorio)
- Checksums: MANIFEST (dentro del repositorio)
- Servicio gestionado del modelo base: https://www.qwencloud.com/models/qwen3.8-27b
