# mudler/Flint-v1.1-APEX-GGUF

## Resumen

Flint-v1.1-APEX-GGUF es una colección de cuantizaciones GGUF del modelo RecursiveSI/flint-v1.1, un transformer de tipo Mixture-of-Experts (MoE) orientado a agentes de programación, desarrollado por Recursive. El modelo original cuenta con 39.785 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, lo que lo sitúa en una categoría de eficiencia computacional interesante: capacidad de un modelo de ~40B con coste de inferencia cercano a un modelo de ~3B.

Las cuantizaciones han sido producidas por el equipo de LocalAI (mudler) bajo el esquema APEX (Adaptive Precision for EXpert Models), que asigna precisión por rol de tensor y posición de capa: los expertos enrutados, que concentran la mayor parte de los pesos pero solo activan unos pocos por token, toleran menor precisión, mientras que las capas iniciales y finales, el experto compartido y las capas de atención mantienen mayor fidelidad.

La relevancia de esta ficha radica en que permite ejecutar un MoE de ~40B con contexto de 262.144 tokens en hardware de consumo o en estaciones con memoria unificada, algo inviable con los pesos en BF16. El autor advierte explícitamente que se trata de una preview no evaluada: no se han publicado mediciones de perplejidad, KL ni benchmarks sobre estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atención de ventana deslizante e capas de atención completa intercaladas |
| Parametros totales | 39.785.287.456 (~39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS, Q5_K, Q4_K, Q3_K, IQ2_S, IQ2_XXS (con y sin imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (8 variantes APEX) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 49 capas: las dos primeras son densas y el resto incorporan 256 expertos enrutados con 6 activos por token, más un experto compartido. La mayoría de capas de atención emplean ventana deslizante, con una capa de atención completa a intervalos regulares, lo que reduce el coste de atención en contextos largos manteniendo capacidad de recuperación global. El contexto alcanza 262.144 tokens. El modelo razona antes de responder, por lo que requiere un límite de tokens generosos.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La model card original de RecursiveSI/flint-v1.1 es la fuente indicada para recomendaciones de muestreo y resultados, pero su contenido no se ha incluido aquí.

La innovación principal de esta publicación no está en el modelo sino en el esquema de cuantización APEX: en lugar de aplicar un tipo de quant uniforme, asigna precisión según el rol del tensor. Los expertos enrutados de capas intermedias se comprimen más (IQ4_XS en Quality, Q5_K en Balanced, Q4_K/Q3_K en Compact, hasta IQ2_XXS en Nano), mientras que las capas de borde y el experto compartido conservan mayor precisión. Las variantes con prefijo `I-` usan cuantización guiada por imatrix.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento previo a la respuesta (etiquetas think).
- Programación y tareas de agente de código, que es el propósito declarado del modelo.
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su integración en servidores compatibles con la API de OpenAI.
- Ejecución con plantillas Jinja mediante `--jinja` en llama.cpp, necesaria para el formato de chat y el razonamiento.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión o audio: no disponible; el pipeline es text-generation.

## Casos de uso

- Agentes de programación en local: el modelo está diseñado para tareas de coding agent; con 2,5B parámetros activos y cuantización Balanced (28,6 GB) puede desplegarse en una estación con GPU de 24-32 GB o memoria unificada, gestionando sesiones de refactorización multi-archivo.
- Asistente de código en IDE con contexto largo: los 262.144 tokens permiten cargar repositorios medianos o historiales de conversación extensos sin truncar, útil para preguntas que cruzan varios ficheros.
- Automatización de revisión de código en CI/CD: mediante `llama-server` o LocalAI se expone un endpoint compatible con la API de OpenAI que puede invocarse desde pipelines para generar resúmenes de diffs o detectar patrones problemáticos.
- Despliegue en hardware de consumo: la variante Compact (18,47 GB) o Mini (14,84 GB) cabe en GPUs de 16-24 GB, permitiendo prototipar agentes sin infraestructura cloud.
- Servicio de chat técnico multi-turno: con la variante Balanced y `llama-server`, se puede montar un asistente de documentación técnica con contexto largo y plantilla Jinja para el formato conversacional.
- Investigación sobre cuantización MoE: las ocho variantes con y sin imatrix permiten estudiar empíricamente el impacto de la precisión por rol de tensor en calidad y velocidad, aunque el autor no haya publicado métricas.
- Despliegue en estaciones con memoria unificada: el autor cita una NVIDIA DGX Spark con 122 GB de memoria unificada como hardware de referencia para MoEs de 30-50B, encajando con este modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que es una "unevaluated preview" sin mediciones de perplejidad, KL ni benchmarks sobre estos ficheros, y que los nombres de los niveles (Quality, Balanced, Compact, Mini, Nano) no implican un ranking de calidad medido.

## Requisitos de hardware

- VRAM estimada según fichero: Nano 12,42 GB; Mini 14,84 GB; Compact 18,47 GB; Quality 24,99 GB; Balanced 28,60 GB. Añadir margen para KV cache, que crece con la longitud de contexto (262.144 tokens máximos).
- GPU recomendadas: RTX 4090 (24 GB) para Quality o Compact; RTX 3090/4080 (16-24 GB) para Compact o Mini; A100/H100 (40-80 GB) para Balanced con contexto largo; DGX Spark (122 GB unificados) citada por el autor como hardware de referencia.
- Cabe en GPU de consumo: sí, en las variantes Mini, Compact y Quality según VRAM disponible.
- Opciones de despliegue: llama.cpp (requiere build b11803 o posterior), `llama-cli`, `llama-server`, LocalAI 5.1.1 o posterior (incluye llama.cpp con soporte para esta arquitectura). vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento ni de modelos comparables evaluados bajo las mismas condiciones. Como referencia estructural, se puede contrastar con otros MoE de tamaño similar, pero sin cifras de benchmark no es posible una comparación rigurosa.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flint-v1.1 (este, cuantizado) | ~39,8B | ~2,5B | 262.144 | Apache 2.0 | GGUF |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Preview no evaluada: el autor no ha medido perplejidad, KL ni benchmarks; no hay garantía de calidad de las cuantizaciones.
- Los nombres de nivel (Quality, Balanced, etc.) no reflejan calidad medida; Balanced es más grande que Quality por diseño (Q5_K frente a IQ4_XS en expertos intermedios).
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como todo modelo generativo, existe, y el modo de razonamiento previo no lo elimina.
- Idiomas soportados: no especificados; el rendimiento fuera del inglés (o de los idiomas de entrenamiento, desconocidos) no está garantizado.
- Contexto largo: los 262.144 tokens son el máximo teórico; el coste de KV cache y la degradación en contextos extremos no se han medido en estas cuantizaciones.
- Requiere llama.cpp b11803 o posterior y `--jinja` para el formato correcto; versiones anteriores pueden fallar o ignorar la plantilla.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene verificar la model card original de RecursiveSI/flint-v1.1 para condiciones adicionales.
- El modelo razona antes de responder: con límites de tokens ajustados puede truncar la respuesta o consumir presupuesto en el razonamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/Flint-v1.1-APEX-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- GGUF BF16 de origen: https://huggingface.co/ggml-org/Flint-v1.1-GGUF
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Patreon del autor: https://www.patreon.com/cw/mudler
- Buy Me a Coffee: https://www.buymeacoffee.com/mudler
- GitHub Sponsors: https://github.com/sponsors/mudler
