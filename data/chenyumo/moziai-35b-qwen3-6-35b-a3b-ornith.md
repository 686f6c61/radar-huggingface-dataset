# chenyumo/moziAI-35B-Qwen3.6-35B-A3B-Ornith

## Resumen

MoziAier-35B V4.0 es una compilación cuantizada de despliegue local del modelo Qwen4-35B-A3B, un MoE de pesos abiertos de Alibaba Qwen con 35B parámetros totales y 3B activos por token. El autor, chenyumo (bajo la marca MoziAier), no entrena pesos: aplica una cuantización híbrida por capas guiada por calibración imatrix y añade una capa de protocolo escrita directamente en la plantilla de chat. El objetivo es hacer viable un MoE de clase 35B en una única GPU de consumo, con contexto largo y visión incluidas.

El resultado es un único archivo GGUF de 24,68 GiB (24,02 GiB de pesos efectivos) que carga aproximadamente 16,5 GiB en VRAM y mantiene unos 11,5 GiB de pesos en memoria del sistema, de modo que una tarjeta de 20 GB ejecuta 256K de contexto con comodidad. La arquitectura subyacente es un transformer con mezcla de expertos (256 expertos, 3B activos por token), contexto nativo de 1M de tokens, proyector de visión y decodificación especulativa MTP integrada en el propio GGUF.

La relevancia actual está en la combinación de tres factores poco habituales en un solo artefacto: cuantización híbrida de precisión variable por tensor, protocolo de razonamiento en tres niveles embebido en la plantilla (sin flags externos) y licencia libre para uso comercial heredada del modelo base Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 256 expertos, con decodificación especulativa MTP y proyector de visión |
| Parámetros totales | 56.376.690.560 (según safetensors); la model card declara 35B totales para el modelo base |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1M tokens nativo en el modelo base; valor de fábrica 256K; 500K–1M alcanzable con 32 GB combinados de VRAM y RAM |
| Tipos de cuantización | GGUF con cuantización híbrida por capas (MoziSmartBit), precisión variable según sensibilidad del tensor, calibrada con imatrix |
| Idiomas soportados | Inglés y chino declarados; cobertura multilingüe adicional del modelo base según Qwen, no evaluada por el autor |
| Licencia | other (el modelo base Qwen4-35B-A3B es Apache-2.0; el autor declara uso comercial libre, sin autorización ni tasas, con atribución) |
| Formato de pesos | GGUF (llama.cpp); repo de 104,7 GB con múltiples variantes |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token, distribuidos en 256 expertos. Incorpora un proyector de visión para entrada image-text-to-text y decodificación especulativa MTP (multi-token prediction) integrada en el GGUF principal, activada por defecto. El contexto nativo alcanza 1M de tokens, con 256K como valor de fábrica.

Esta compilación concreta no entrena pesos: es un PTQ (post-training quantization) puro. La innovación del autor es doble. Primero, una cuantización híbrida por capas que asigna distinta precisión a tensores según su sensibilidad, equilibrando tamaño y fidelidad, guiada por calibración imatrix; esto es lo que permite que un MoE de 35B quepa en una GPU de consumo. Segundo, una capa de protocolo escrita en la plantilla de chat, no en los pesos: razonamiento en siete dimensiones con clasificación en tres niveles según complejidad, descomposición de tareas complejas, recuperación activa para preguntas sensibles al tiempo y autocorrección en bucle (ejecutar, evaluar, ajustar, verificar) con marcador de finalización. El autor declara un 92% de acierto en su propio conjunto de 120 preguntas de protocolo.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 256K por defecto y hasta 1M nativo.
- Razonamiento estructurado en tres niveles: una dimensión para preguntas simples, 3–5 dimensiones para análisis y siete dimensiones para tareas complejas (comprensión de intención, recuperación, optimización, gestión de proceso, planificación de recursos, evaluación de impacto y riesgo, verificación cruzada).
- Descomposición de tareas multi-etapa y multi-sistema en pasos ejecutables.
- Recuperación activa: declara intención de búsqueda y genera una consulta en lugar de responder desde el entrenamiento cuando la pregunta requiere datos actuales.
- Autocorrección en bucle con rondas de ejecutar, evaluar, ajustar y verificar.
- Capacidades de visión mediante proyector de imagen incluidas en el paquete.
- Decodificación especulativa MTP activada por defecto para acelerar la generación.
- Soporte multilingüe inglés y chino declarado; otras lenguas no evaluadas por el autor.
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue en llama.cpp.

## Casos de uso

- Despliegue local en estación de trabajo con una sola GPU de 20 GB: el archivo carga 16,5 GiB en VRAM y el resto en RAM del sistema, permitiendo 256K de contexto con decodificación de aproximadamente 100 t/s, adecuado para asistentes de código o documentación que necesitan contexto largo sin infraestructura de servidor.
- Análisis de documentos extensos y bases de código: con 256K de contexto de fábrica y hasta 1M nativo, el modelo puede ingerir repositorios completos o informes de cientos de páginas en una sola pasada, sin necesidad de fragmentación ni recuperación externa.
- Asistentes con razonamiento estructurado para consultoría técnica: el protocolo de siete dimensiones fuerza al modelo a descomponer problemas complejos en pasos verificables, lo que resulta útil en evaluaciones de arquitectura, análisis de riesgos o planificación de proyectos.
- Procesamiento de documentación con imágenes: el proyector de visión permite extraer información de capturas, diagramas o documentos escaneados combinados con texto, en flujos de digitalización o auditoría documental.
- Agentes con autocorrección en pipelines internos: el bucle ejecutar-evaluar-ajustar-verificar con marcador de finalización facilita integrar el modelo en flujos donde se requiere que la tarea se cierre con una conclusión escrita y comprobada, no con una respuesta única.
- Atención al cliente o soporte técnico en inglés y chino: la ventana de contexto larga permite mantener historiales de conversación extensos y el protocolo de recuperación activa ayuda a señalar cuándo hace falta consultar datos actualizados.
- Prototipado e investigación con requisitos de licencia permisiva: al ser libre para uso comercial y redistribución con atribución, sirve para productos internos y demos sin negociación de licencia.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros). Solo se reportan métricas de despliegue y del protocolo propio:

| Métrica | Valor |
|---|---|
| Acierto en conjunto de protocolo propio (120 preguntas) | 92% |
| VRAM a 256K de contexto | 16,49–16,64 GiB |
| VRAM instantánea a 512K (asignación completa, sin prueba de saturación) | 17,99 GiB |
| VRAM pico a 500K con arranque en frío (509.740 tokens inyectados) | 22,65 GiB |
| Decodificación a 256K en GPU de 20 GB | ~100 t/s |
| Decodificación a 500K en GPU de 24 GB o más | 60,18 t/s |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16,5 GiB para 256K de contexto; 18 GiB para 512K; 22,65 GiB de pico para 500K con arranque en frío.
- GPU recomendadas: 20 GB de VRAM para 256K con comodidad; 24 GB o más para 500K; 32 GB o más aporta margen pero no es imprescindible.
- Cabe en GPU de consumo: sí, en tarjetas de 20 GB en adelante (por ejemplo, clase RTX 4090 de 24 GB); el motor derrama pesos y caché KV a memoria del sistema de forma adaptativa, sin ajuste manual.
- Memoria del sistema: unos 11,5 GiB de pesos residentes en RAM; 32 GB combinados de VRAM y RAM permiten alcanzar 500K–1M.
- Opciones de despliegue: llama.cpp (librería declarada), con compatibilidad de endpoints; Ollama y otros runners basados en GGUF son opciones naturales, aunque no se confirman explícitamente en la información disponible.
- Latencia y throughput: decodificación de ~100 t/s a 256K y 60,18 t/s a 500K, según mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MoziAier-35B V4.0 (esta ficha) | 35B totales / 3B activos | 256K por defecto, 1M nativo | Libre para uso comercial con atribución (base Apache-2.0) | GGUF en Hugging Face, 15.402 descargas | Cuantización híbrida, protocolo en plantilla, visión y MTP |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M nativo | Apache-2.0 | Pesos originales de Alibaba Qwen | Sin cuantización ni capa de protocolo del autor |
| Alternativas de clase 35B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación con otros modelos de la misma categoría no está disponible en la información proporcionada; el único contraste documentado es con el modelo base del que deriva.

## Limitaciones y advertencias

- El protocolo de razonamiento no está entrenado en los pesos: vive en la plantilla de chat, por lo que su comportamiento depende de que el runner respete dicha plantilla y puede degradarse si se modifica o se usa un template distinto.
- El 92% de acierto del protocolo procede de un conjunto propio de 120 preguntas del autor, no de una evaluación independiente; debe tomarse como indicativo, no como garantía.
- La cobertura multilingüe más allá de inglés y chino no fue evaluada por el autor; el rendimiento en castellano no está verificado.
- El contexto de 1M es el techo nativo del modelo base y no fue probado; 500K se midió con una inyección de 509.740 tokens y 512K solo con verificación de asignación, sin prueba de saturación.
- La cuantización híbrida introduce pérdida de precisión respecto a los pesos originales; no se documenta la degradación por tarea.
- El modelo es una compilación de terceros: la licencia figura como "other" y la atribución al autor y al modelo base es obligatoria en la redistribución.
- Riesgo de alucinación inherente a los modelos generativos; el mecanismo de recuperación activa mitiga pero no elimina las respuestas desactualizadas.
- No se publican evaluaciones de sesgos; se desconoce el comportamiento en dominios sensibles.
- El rendimiento depende del derrame a memoria del sistema: configuraciones con poca RAM pueden degradar la latencia de forma notable a contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-Qwen3.6-35B-A3B-Ornith
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Model card en español (referenciada en el README): V4.0/README.es.md dentro del repositorio
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Página de Qwen (Alibaba Qwen): https://huggingface.co/Qwen
