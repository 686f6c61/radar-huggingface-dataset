# florian862-art/ERNIE-5.5-Flash-Preview-Basalt

## Resumen

ERNIE-5.5-Flash-Preview-Basalt es un paquete cuantizado y autocontenido del modelo ERNIE-5.5-Flash-Preview de Baidu, empaquetado en el formato `.basalt` v2 por el usuario florian862-art para su uso con el motor de inferencia Basalt. El modelo base es un transformer de mezcla de expertos (MoE) con 42 capas MoE y 512 expertos enrutados por capa, orientado a generación de texto en inglés y chino con una ventana de contexto nativa de hasta 1 millón de tokens mediante extensión YaRN.

La relevancia de este paquete reside en que preserva bit a bit los códigos MXFP4 originales de los expertos enrutados de Baidu (133,88 GiB), evitando la pérdida de precisión asociada a una recuantización, mientras comprime el tronco denso a Q8_0/BF16/F32. Incluye además un borrador especulativo DSpark de tres etapas y soporte nativo de razonamiento con etiquetas think y llamadas a herramientas en XML. Está pensado para estaciones de trabajo con GPUs NVIDIA Blackwell (sm_120) y 192 GB de RAM de sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (42 capas MoE, 512 expertos enrutados por capa) con atención MLA-DSA, HCA, Lightning Indexer y mHC |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con YaRN; configuración de ejemplo con 262.144 tokens y KV en FP8 (~1,13 GiB) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit a bit), Q8_0 (tronco denso FP8 128x128), BF16 (embeddings, head, keys), F32 (normas, mHC, sinks, routers) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` v2 (contenedor único autocontenido de 155,3 GiB / 166,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 42 capas MoE, cada una con 512 expertos enrutados (gate, up y down). El paquete Basalt conserva los códigos MXFP4 (tipo 39: escala UE8M0 + E2M1) de los expertos enrutados sin recuantizar, mientras que el tronco denso (capas HCA, MLA-DSA, Lightning Indexer, capa densa 0, expertos compartidos, embeddings y head) se convierte a Q8_0, BF16 o F32 según el componente. La conversión es determinista y no incluye calibración, ajuste fino ni reentrenamiento, conforme a la sección 4(b) de la licencia Apache 2.0.

El paquete incorpora un borrador especulativo DSpark de tres etapas (tres etapas SWA-mHC más cabezas Markov y de confianza) que permite decodificación especulativa con hasta 7 tokens por ventana y salida verificada. También soporta modo de razonamiento con etiquetas think y niveles de esfuerzo (`none`, `low`, `medium`, `high`, `max`), así como llamadas a herramientas en paralelo mediante XML. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento explícito con etiquetas think y control de esfuerzo (`none`/`low`/`medium`/`high`/`max`).
- Llamadas a herramientas y funciones en paralelo mediante XML (`ernie:tool_call`).
- Decodificación especulativa integrada con el borrador DSpark (hasta 7 tokens por ventana).
- Contexto largo de hasta 1M tokens con YaRN y caché KV en FP8.
- Soporte de agentes y razonamiento multi-paso a través de tool calling y modo de razonamiento.
- Capacidad multimodal: no disponible (la versión preview de Baidu es solo texto, sin visión).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de hasta 1M tokens, manteniendo el historial completo de la interacción sin truncar.
- Generación de código en producción: soporta tool calling en paralelo y modo de razonamiento, lo que permite integrarlo en pipelines de CI/CD para revisión de código, generación de parches o ejecución de agentes que invocan herramientas externas.
- Asistentes de investigación documental: con 1M tokens de contexto y caché KV en FP8 (~1,13 GiB a 262K), puede procesar corpus extensos, informes o bases de conocimiento completas en una sola pasada.
- Agentes autónomos multi-paso: el soporte de llamadas a herramientas XML en paralelo y el modo de razonamiento con esfuerzo configurable lo hacen adecuado para tareas que requieren planificación y ejecución secuencial de acciones.
- Despliegue local en estaciones de trabajo Blackwell: el paquete `.basalt` está optimizado para GPUs NVIDIA Blackwell (sm_120) con 16-32 GB de VRAM y 192 GB de RAM de sistema, permitiendo inferencia local de un modelo MoE de gran escala.
- Procesamiento bilingüe inglés-chino: para aplicaciones de traducción, resumen o generación de contenido que requieran manejar ambos idiomas de forma nativa.
- Razonamiento con presupuesto de cómputo controlado: los niveles de `reasoning_effort` permiten ajustar el coste de inferencia según la complejidad de la tarea, desde respuestas directas (`none`) hasta razonamiento profundo (`max`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 155,3 GiB en disco y requiere ~152,6 GiB de RAM+VRAM cargados; se recomienda 192 GB de RAM de sistema y 1-2 GPUs NVIDIA Blackwell con 16-32 GB de VRAM cada una.
- GPUs recomendadas: NVIDIA Blackwell (sm_120) con 16-32 GB de VRAM; la configuración de ejemplo usa dos GPUs de 16 GB en modo `peer`.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) dado el tamaño del paquete; requiere estaciones de trabajo con 192 GB de RAM.
- Opciones de despliegue: motor Basalt (`bin/basalt serve`), con soporte nativo para el formato `.basalt` v2; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible; se menciona decodificación especulativa DSpark con hasta 7 tokens por ventana y salida verificada, pero sin cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. La única referencia es el modelo base `baidu/ERNIE-5.5-Flash-Preview`, del cual este paquete es una conversión cuantizada determinista sin recuantización de los expertos enrutados.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-Basalt | no disponible | 1M (YaRN) | Apache 2.0 | `.basalt` v2 | Paquete cuantizado MXFP4/Q8_0 para Basalt |
| baidu/ERNIE-5.5-Flash-Preview | no disponible | no disponible | no disponible | no disponible | Modelo base original de Baidu |

## Limitaciones y advertencias

- Solo texto: la versión preview de Baidu no incluye visión ni otras modalidades.
- Idiomas limitados a inglés y chino; no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo generativo, requiere validación en producción.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la conversión modifica el modelo base conforme a la sección 4(b) de la licencia; se debe mantener el aviso de modificación.
- Requisitos de hardware muy elevados (192 GB de RAM de sistema y GPUs Blackwell), lo que limita su despliegue a estaciones de trabajo específicas.
- El formato `.basalt` v2 es específico del motor Basalt; no es directamente compatible con otros runners sin conversión.
- La caché KV en FP8 y la extensión YaRN a 1M tokens pueden introducir degradación de calidad en contextos muy largos; no se han publicado evaluaciones al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR de integración: https://github.com/jesdga95/basalt/pull/687
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Licencia: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt/blob/main/LICENSE
- Archivo de pesos: https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt/blob/main/ERNIE-5.5-Flash-Preview-MXFP4.basalt
- Ko-fi del autor: https://ko-fi.com/florian862art
