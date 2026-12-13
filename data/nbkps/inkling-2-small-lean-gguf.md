# nbKPS/Inkling-2-Small-Lean-GGUF

## Resumen

Inkling 2 Small Lean (denominada internamente "Inkwell", release v2) es una derivación podada, cuantizada y ligeramente afinada del modelo thinkingmachines/Inkling-2-Small, publicada por Kith Precision Services bajo el identificador nbKPS/Inkling-2-Small-Lean-GGUF. El objetivo es hacer viable un modelo de mezcla de expertos de gran tamaño en estaciones de trabajo con memoria unificada de 128 GB, como AMD Strix Halo o Apple Silicon, manteniendo intactas las capacidades de programación, ingeniería de software, razonamiento y uso nativo de herramientas. Para ello se eliminan expertos de bajo uso por capa (se conservan 10.053 de 18.432) y se cuantizan los restantes a 2,37 bits por peso, reduciendo el modelo base de 594B a 326,81B parámetros totales en un fichero GGUF de 96,74 GB.

El modelo conserva una arquitectura híbrida de 48 capas que combina convoluciones causales cortas (ShortConv4, de 4 tokens) con atención global, y activa 8 expertos por token, lo que resulta en 18,85B parámetros activos. Está entrenado para una ventana de contexto de 1.048.576 tokens, verificada en vivo hasta 492.568 tokens en hardware de 128 GB. Es un modelo exclusivamente de texto: la torre de visión del original se ha eliminado.

Su relevancia actual radica en que demuestra que es posible servir un MoE de más de 300B parámetros con cuantización agresiva en hardware de consumo profesional de memoria unificada, siempre que se use el motor de inferencia específico Annul (Apache-2.0) que soporta los recuentos variables de expertos por capa y un pool de caché KV comprimido a 4 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida MoE de 48 capas (ShortConv4 + atención global), 8 expertos activos por token, recuento variable de expertos por capa |
| Parámetros totales | 326,81B (10.053 de 18.432 expertos conservados, media ~209 por capa) |
| Parámetros activos | 18,85B |
| Longitud de contexto | 1.048.576 tokens entrenados; verificado en vivo hasta 492.568 tokens en 128 GB de memoria unificada |
| Tipos de cuantización | IQ2_XXS (expert gate/up), IQ2_S (expert down), Q8_0 (atención, embeddings, cabeza de salida), F32 exacto en blk.44..47.attn_output; 2,37 bpw global |
| Idiomas soportados | No disponible (la model card indica uso orientado a inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero de 96.743.408.896 bytes / 90,10 GiB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Small emplea una arquitectura híbrida de mezcla de expertos de 48 capas en la que cada capa combina convoluciones causales cortas de 4 tokens (ShortConv4) con mecanismos de atención global. Cada token activa 8 expertos, y el recuento total de expertos varía por capa. La derivación Lean aplica una poda calibrada por capa (fichero keep.json) basada en el uso de expertos medido sobre tareas de programación, ingeniería de software, uso de herramientas, razonamiento y prosa, conservando 10.053 de los 18.432 expertos originales. Posteriormente se cuantizan los expertos restantes con una matriz de importancia: gate/up a IQ2_XXS y down a IQ2_S, mientras que atención, embeddings y cabeza de salida permanecen en Q8_0.

Sobre esa base podada y cuantizada se realizó un ajuste fino ligero por autodestilación (v2): se recopilaron 93 turnos completos correctos generados por el propio modelo podado (73 de razonamiento, prosa y formato; 20 de llamadas nativas a herramientas y ingeniería de software), y se entrenó un LoRA de rango 8 (alpha=16) sobre attn_output de las capas 44 a 47 con la herramienta kith-incubator en Apple Metal, fusionándolo después en F32 exacto. El resto de tensores del GGUF son idénticos byte a byte a la base cuantizada. No hay ablación de rechazos ni desensurado. El modelo incluye etiquetas think para el modo de razonamiento y admite un drafter especulativo opcional (dspark/Inkling-2-Small-DSpark-reap-r1.gguf, 3,54 GB).

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento configurable (reasoning_effort, incluyendo "low").
- Programación y ingeniería de software: generación, revisión y refactorización de código.
- Matemáticas y ciencia a nivel de razonamiento y resolución de problemas.
- Llamada nativa a herramientas (tool calling / function calling) con salidas estructuradas.
- Flujos agénticos de múltiples pasos con herramientas en ventana de contexto.
- Contexto ultralargo de hasta 1M de tokens entrenados (verificado en vivo hasta ~493K).
- Soporte de decodificación especulativa mediante drafter opcional.
- Capacidades multilingües: no disponibles; el enfoque declarado es inglés.
- Sin visión: la torre visual del modelo original ha sido eliminada.

## Casos de uso

- Asistencia de programación local en estación de trabajo: el modelo genera, revisa y refactoriza código en inglés dentro de un entorno sin conexión, aprovechando sus 18,85B parámetros activos para mantener velocidad de decodificación en hardware de 128 GB.
- Agentes autónomos de ingeniería de software: con llamadas nativas a herramientas y contexto de hasta 1M de tokens, puede mantener el estado de un repositorio completo y ejecutar ciclos de edición, prueba y corrección en pipelines agénticos.
- Automatización de tareas de terminal y CI/CD: integrado mediante el motor Annul o endpoints compatibles, puede invocar herramientas estructuradas para lanzar builds, consultar logs o aplicar parches en un flujo multi-paso.
- Análisis de documentación técnica extensa: su ventana de contexto verificada de ~493K tokens permite procesar manuales, especificaciones o bases de código completas en una sola pasada sin troceado.
- Razonamiento matemático y científico asistido: adecuado para resolución de problemas paso a paso con modo de razonamiento, útil en entornos de investigación que requieren privacidad y ejecución local.
- Despliegue en estaciones de trabajo con memoria unificada: pensado para AMD Strix Halo de 128 GB o Apple Silicon de 128 GB o más, permitiendo servir un MoE de 326B parámetros en hardware de sobremesa sin GPU de centro de datos.
- Prototipado de asistentes conversacionales de dominio técnico: con batching multi-lane en Annul, puede atender varias sesiones concurrentes compartiendo un pool de caché KV comprimido a 4 bits.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la suite interna del autor (904 preguntas, no un benchmark público), medida en una sola pasada (pass@1) con temperature=0,85, top_p=1,0, top_k=0, min_p=0,05, reasoning_effort="low" y herramientas nativas en ventana. No se han publicado resultados en benchmarks públicos como MMLU, HumanEval o GSM8K.

| Categoría (suite interna, 904 preguntas) | Pass@1 |
|---|---:|
| Global | 902 / 904 (99,8%) |
| Nivel difícil | 60 / 60 (100,0%) |
| Agéntico (llamadas nativas) | 133 / 133 (100,0%) |
| Ingeniería de software | 150 / 150 (100,0%) |
| Matemáticas | 171 / 171 (100,0%) |
| Ciencia | 150 / 150 (100,0%) |
| Programación | 149 / 150 (99,3%) |
| Razonamiento | 149 / 150 (99,3%) |

## Requisitos de hardware

- VRAM/memoria estimada: 96,74 GB para los pesos en disco; requiere un sistema con 128 GB de memoria unificada para dejar espacio a la caché KV en contexto largo.
- Hardware objetivo: AMD Strix Halo con 128 GB y Apple Silicon con 128 GB o más. Verificado en vivo hasta 492.568 tokens de contexto en Strix Halo de 128 GB.
- GPU de centro de datos: no disponible (el autor no documenta despliegue en A100/H100).
- GPU de consumo con VRAM discreta: no cabe en tarjetas de 24 GB o 48 GB; el modelo está diseñado para memoria unificada, no para VRAM discreta.
- Motor de despliegue: Annul (Apache-2.0, compilación desde fuente), obligatorio por el recuento variable de expertos por capa (keep.json). Soporta pool de caché KV TQ4 a 4 bits, batching multi-lane lockstep y drafting especulativo opcional.
- Drafter especulativo opcional: dspark/Inkling-2-Small-DSpark-reap-r1.gguf (3,54 GB).
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (MoE de gran tamaño cuantizado para memoria unificada) ni resultados en benchmarks públicos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo texto: la torre de visión del modelo original ha sido eliminada; no procesa imágenes.
- Enfoque en inglés: no se documentan capacidades multilingües.
- Los expertos podados y cuantizados a 2 bits pueden degradarse en tareas alejadas de programación, ingeniería de software, uso de herramientas y razonamiento.
- Los resultados de la suite interna (99,8% global) son del propio autor, sobre 904 preguntas no públicas y en una sola pasada; no son comparables con benchmarks públicos y deben tomarse con cautela.
- Requiere el motor Annul compilado desde fuente; no es compatible con llama.cpp, Ollama, vLLM o TGI estándar debido al recuento variable de expertos por capa.
- Estado del lanzador HTTP público: la model card indica que las builds públicas de annul ejecutan el motor nativo y el peer frontend en modo de verificación de un solo turno (--tool-witness); el despliegue multi-turno en producción puede requerir trabajo adicional.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está hecho ni respaldado por Thinking Machines Lab.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización agresiva puede incrementarlo en dominios fuera de su especialización.
- No se documentan sesgos conocidos ni evaluaciones de seguridad independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/Inkling-2-Small-Lean-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Motor de inferencia Annul: https://github.com/Kith-Precision-Services/annul
- Herramienta de ajuste kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Drafter especulativo: dspark/Inkling-2-Small-DSpark-reap-r1.gguf (referenciado en la model card)
