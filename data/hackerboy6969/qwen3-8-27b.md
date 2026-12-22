# Hackerboy6969/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de vision, publicado en el repositorio de Hugging Face `Hackerboy6969/Qwen3.8-27B` bajo licencia Apache 2.0. Segun la model card, se presenta como la generacion mas capaz de la familia Qwen de modelos abiertos, construida sobre la base arquitectonica de Qwen3.5 y orientada a tareas de programacion, trabajo profesional, investigacion y tareas agenticas de largo horizonte. El modelo es denso (no MoE) con 27.781.427.952 parametros totales segun los metadatos del Hub.

Su rasgo diferencial es la combinacion de una arquitectura hibrida con atencion lineal (Gated DeltaNet) y atencion completa (Gated Attention), un contexto nativo de 262.144 tokens extensible hasta 1.000.000, y soporte nativo de comprension de imagen y video. Incorpora ademas control flexible del modo de razonamiento (etiquetas think activadas por defecto, desactivables por peticion, con parametros `reasoning_effort` y `preserve_thinking`) y Multi-Token Prediction (MTP) entrenado en varios pasos.

El repositorio tiene un tamano de 55,6 GB, lo que concuerda con pesos en precision alta para un modelo de ~27,8B de parametros mas el codificador de vision. El pipeline declarado es `image-text-to-text` y los artefactos son compatibles con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con codificador de vision: Gated DeltaNet (atencion lineal) + Gated Attention |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura declarados en la model card:

| Componente | Valor |
|---|---|
| Dimension oculta | 5120 |
| Capas | 64 |
| Layout | 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Token embedding | 248.320 (padded) |
| Gated DeltaNet | 48 cabezas lineales para V, 16 para QK; head dim 128 |
| Gated Attention | 24 cabezas Q, 4 cabezas KV; head dim 256; RoPE dim 64 |
| FFN | Dimension intermedia 17.408 |
| LM output | 248.320 (padded) |
| MTP | Multi-Token Prediction entrenado en varios pasos |

## Arquitectura y entrenamiento

El modelo emplea un diseno hibrido poco comun: de cada bloque de 4 subcapas, tres usan Gated DeltaNet (una forma de atencion lineal con estado recurrente) y una usa Gated Attention clasica con 24 cabezas de consulta y solo 4 de clave-valor (GQA). Este patron 3:1 reduce el coste cuadratico de la atencion en secuencias largas, lo que explica que el contexto nativo alcance 262.144 tokens y pueda extenderse a 1.000.000. La dimension de cabeza es distinta en cada mecanismo (128 en DeltaNet, 256 en Gated Attention), y el vocabulario es amplio: 248.320 entradas con padding.

El entrenamiento pasa por pre-entrenamiento y post-entrenamiento, segun la model card. Se menciona explicitamente el entrenamiento de Multi-Token Prediction (MTP) en varios pasos, tecnica que suele aprovecharse para decodificacion especulativa y para acelerar la inferencia. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. El codificador de vision es nativo y esta integrado en el mismo modelo, no como adaptador externo.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable: activado por defecto, desactivable por peticion, con control de profundidad mediante `reasoning_effort` y retencion de contexto de razonamiento historico mediante `preserve_thinking`.
- Comprension nativa de imagen y video, incluyendo diagramas STEM, documentos y videos de hasta una hora de duracion.
- Programacion y tareas de terminal agenticas (la model card cita Terminal Bench 2.1 en su tabla de resultados).
- Ejecucion agentica de largo horizonte: planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares, orientada a integracion en stacks existentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no se detalla explicitamente en la informacion disponible, aunque la orientacion agentica y la mencion a "official built-in tools" en la version alojada sugieren soporte de herramientas.

## Casos de uso

- Agentes de programacion autonoma en terminal: el modelo esta disenado para tareas agenticas de codigo con retroalimentacion del entorno, por lo que encaja en bucles de tipo agente que ejecutan comandos, leen errores y corrigen. Su contexto de 262.144 tokens permite mantener el historial completo de una sesion larga de depuracion.
- Analisis de documentos tecnicos con diagramas: al ser un modelo vision-lenguaje nativo, puede procesar PDFs con figuras, esquemas de arquitectura o tablas y responder preguntas sobre ellos sin pipeline OCR separado.
- Revision de video de larga duracion: la model card declara soporte para videos de hasta una hora, util para resumen de reuniones, analisis de grabaciones de vigilancia o extraccion de eventos en material audiovisual.
- Asistentes de investigacion multi-paso: con modo de pensamiento configurable y `preserve_thinking`, el modelo puede encadenar busquedas, sintesis y verificacion manteniendo el razonamiento previo entre turnos.
- Automatizacion de flujos profesionales con contexto extenso: tareas como analisis de contratos, generacion de informes o extraccion estructurada sobre corpus de cientos de miles de tokens, aprovechando la extension a 1.000.000 de tokens.
- Despliegue en infraestructura propia con vLLM o SGLang: al ser un modelo denso de ~27,8B con pesos safetensors y compatibilidad declarada con esos motores, es candidato para servir en cluster propio sin depender de API externa.
- Integracion en pipelines de CI/CD como revisor de codigo: su soporte de harnesses de desarrollo y su contexto largo permiten pasarle diffs y el historial del repositorio para revisiones automatizadas.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa con las columnas Qwen3.8-27B, Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, con categorias como "Coding" y "Agentic terminal coding (Terminal Bench 2.1 (Terminus))". Sin embargo, en la informacion proporcionada la tabla aparece truncada antes de mostrar los valores numericos, por lo que no es posible extraer cifras concretas.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia derivada del tamano (27,8B parametros), en FP16/BF16 los pesos ocupan aproximadamente 55,6 GB (coincide con el tamano del repo), por lo que se necesitarian del orden de 60-70 GB de VRAM contando cache KV y activaciones; en cuantizacion de 8 bits rondaria 28-32 GB y en 4 bits unos 15-18 GB. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por volumen de pesos, un despliegue en precision completa requeriria GPUs de clase A100 80GB, H100 80GB o multiples GPUs; en cuantizacion baja podria caber en una RTX 4090 de 24 GB.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; depende de la cuantizacion elegida.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La presencia de MTP entrenado en varios pasos sugiere soporte para decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

La model card propone como comparables Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max, pero los valores de la tabla no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | ~27,8B (denso) | 262.144 nativo, hasta 1.000.000 | Apache 2.0 | Hugging Face (repo `Hackerboy6969/Qwen3.8-27B`) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | No disponible | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El repositorio pertenece a un usuario individual (`Hackerboy6969`) con 11 descargas y 0 likes, y fue creado y actualizado en el mismo segundo (22 de diciembre de 2026). La autenticidad y procedencia de los pesos respecto al lanzamiento oficial de Qwen no estan verificadas en la informacion disponible; conviene contrastar con el repositorio oficial antes de usarlo en produccion.
- La model card menciona una API gestionada en Qwen Cloud con contexto de 1M por defecto y herramientas integradas, lo que sugiere que la version alojada puede diferir de los pesos publicados aqui.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones de fidelidad; como en cualquier LLM, es esperable en tareas de recuperacion factual sin verificacion.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue fuera de los idiomas evaluados por el autor.
- Aunque la licencia declarada es Apache 2.0, al tratarse de un repositorio de terceros no se puede confirmar que los pesos hereden efectivamente esa licencia del modelo base.
- El contexto de 1.000.000 tokens es una extension declarada, no nativa; el rendimiento en esa longitud no esta documentado.
- En produccion, la cuantizacion necesaria para caber en GPUs de consumo puede degradar el rendimiento en tareas agenticas y de vision, sin datos publicados al respecto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hackerboy6969/Qwen3.8-27B
- Pagina del modelo en Qwen Cloud (mencionada en la model card): https://www.qwencloud.com/models/qwen3.8-27b
- Servicio Qwen Cloud: https://www.qwencloud.com
