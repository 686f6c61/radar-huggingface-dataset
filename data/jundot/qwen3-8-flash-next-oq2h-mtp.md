# Jundot/Qwen3.8-Flash-Next-oQ2h-mtp

## Resumen

Qwen3.8-Flash-Next-oQ2h-mtp es una cuantización mixta de precisión del modelo Qwen/Qwen3.8-Flash-Next, un checkpoint experimental de la arquitectura que Qwen empleará en su próxima generación (Qwen4). El modelo original es un vision-language model de tipo mixture-of-experts con 125B parámetros totales y 6B activados, al que se añaden un embedding n-gram de 51B parámetros y un módulo de multi-token prediction (MTP) de 4B. La combinación de Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuertas (Gated Residual streams) sitúa al modelo en la frontera de las arquitecturas híbridas atención-recurrencia.

Esta versión concreta la publica el usuario Jundot mediante oQ, su herramienta de cuantización mixta para MLX, en el formato propietario oQh trellis (v2). El checkpoint ocupa 77,4 GB en disco y aplica una media efectiva de 2,819 bits por peso (excluyendo la tabla n-gram) o 3,439 bits por peso sobre el total. Está pensado para ejecutarse en Apple Silicon a través de oMLX 0.8.6rc2 o superior, no en ecosistemas CUDA.

Su relevancia es doble: por un lado permite probar en hardware de consumo una arquitectura de 180B parámetros lógicos que de otro modo requeriría un clúster; por otro, documenta el estado del arte en cuantización extrema por códigos trellis, con reducciones de divergencia KL del 50-60% frente al formato oQe previo a igualdad de tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts vision-language con Gated DeltaNet, Qwen Sparse Attention (QSA) y Gated Residual streams; incluye encoder de visión, embedding n-gram y cabeza MTP |
| Parametros totales | 180.000B lógicos (125.744B LM + 51.200B n-gram + 0.449B visión + 2.607B MTP) |
| Parametros activos | 6B (según model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 2, 2.5, 3 y 6 bits con escala por fila; affine 4 bits grupo 64; affine 8 bits grupos 64 y 128; BF16; n-gram affine 4 bits grupo 32; media efectiva 2,819 bits/peso (sin n-gram) y 3,439 bits/peso (total) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (license: other) |
| Formato de pesos | safetensors en formato oQh trellis v2, librería MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con dos innovaciones arquitectónicas principales: Gated DeltaNet, un mecanismo recurrente con compuertas que sustituye parte de las capas de atención clásicas, y Qwen Sparse Attention, una atención dispersa que reduce el coste cuadrático en contextos largos. Los flujos residuales también incorporan compuertas (Gated Residual streams). Sobre esa columna vertebral se monta un encoder de visión (0,449B parámetros) que habilita la modalidad image-text-to-text, un embedding n-gram de 51,2B parámetros que actúa como memoria léxica y una cabeza de predicción multi-token (2,607B) que permite decodificación especulativa interna.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; la model card del checkpoint cuantizado no los detalla. Esta versión es una re-cuantización del checkpoint original con la herramienta oQ de Jundot, que planifica los bits por tensor de forma individual: el 12,6% de los pesos lógicos queda en trellis de 2 bits, el 39,1% en 2,5 bits, el 15,4% en 3 bits y el 28,4% corresponde a la tabla n-gram en affine 4 bits. El checkpoint se actualizó el 13 de diciembre de 2026 para migrar de oQh v1 a oQh trellis v2, con mejoras de divergencia KL del 51-60% frente a oQe a igualdad de tamaño.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de modo thinking (etiquetas think) desactivable.
- Comprensión de imágenes y respuesta en texto (pipeline image-text-to-text).
- Razonamiento multi-paso y descomposición de problemas, apoyado por la cabeza MTP.
- Predicción multi-token (MTP) que acelera la decodificación mediante especulación interna.
- Memoria n-gram de 51B parámetros que mejora la coherencia léxica en dominios especializados.
- Capacidades multilingües: no confirmadas en la información disponible; la evaluación KL del autor usa 304 documentos en 7 idiomas, lo que sugiere cobertura multilingüe amplia pero sin lista oficial.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional con contexto visual: el modelo acepta imágenes junto a texto, por lo que puede emplearse en atención al cliente donde el usuario adjunta capturas de pantalla, facturas o productos. La ventana de contexto no está publicada, así que conviene validar empíricamente la longitud máxima antes de desplegar.
- Análisis de documentos escaneados en local: al ejecutarse en Apple Silicon vía oMLX, permite procesar imágenes confidenciales sin enviar datos a la nube, algo relevante en sectores regulados (legal, salud, finanzas).
- Prototipado de investigación sobre arquitecturas híbridas: útil para equipos que quieran evaluar Gated DeltaNet + QSA + MTP en hardware de consumo antes de comprometerse con infraestructura CUDA.
- Generación de código asistida: la evaluación de KL sobre 64 documentos Python sugiere calidad razonable en código; puede integrarse en editores o pipelines de revisión, aunque la licencia Qwen Community 1.0 debe revisarse para uso comercial.
- Evaluación comparativa de cuantizaciones: sirve como banco de pruebas para medir el impacto de trellis 2-3 bits frente a affine 4-8 bits en tareas de razonamiento y código.
- Despliegue en estaciones de trabajo Mac Studio: con 45,4 GB de pesos en memoria (modo SSD N-gram Offload) cabe en configuraciones de 64 GB o 128 GB de memoria unificada, habilitando inferencia local de un modelo de 180B parámetros lógicos.
- Experimentación con decodificación especulativa: la cabeza MTP integrada permite estudiar técnicas de aceleración sin necesidad de un modelo draft separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de divergencia KL frente al modelo BF16:

| Nivel | Tamaño oQe / oQh | Aya KL (oQe → oQh) | Code KL (oQe → oQh) |
|---|---|---|---|
| oQ2 | 48,93 GB (oQ2.5e) / 42,97 GB | 0,153 → 0,0718 (-53%) | 0,0069 → 0,0034 (-51%) |
| oQ3 | 58,16 GB (oQ3e) / 58,07 GB | 0,06 → 0,0242 (-60%) | 0,0021 → 0,0010 (-52%) |

Las métricas se calculan sobre 304 documentos en 7 idiomas (Aya) y 64 documentos Python, con thinking desactivado, excluyendo el embedding n-gram y la cabeza MTP. El build oQ4h estaba en curso en el momento de la publicación.

## Requisitos de hardware

- Pesos en memoria: 45,4 GB (42,3 GiB) con SSD N-gram Offload activado; la tabla n-gram de 32 GB puede permanecer en SSD y leerse por filas.
- Sin offload, el checkpoint completo son 77,4 GB en disco y requiere cargar la tabla n-gram en memoria.
- Caché KV y buffers de runtime se suman a esas cifras; el total efectivo dependerá de la longitud de contexto (no publicada).
- Hardware objetivo: Apple Silicon con memoria unificada. Un Mac Studio de 64 GB puede ejecutar el modo con offload; 128 GB permite holgura para contexto largo.
- GPU NVIDIA (A100, H100, RTX 4090) no son compatibles de forma nativa: el checkpoint está en formato MLX y depende de oMLX.
- Motor de inferencia: exclusivamente oMLX 0.8.6rc2 o superior. Versiones anteriores no cargan el formato oQh trellis v2.
- Latencia y throughput: no disponibles. El autor indica que la decodificación es "unos pocos por ciento más lenta" que oQe a igualdad de nivel.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ2h-mtp (este) | 180B lógicos / 6B activos | no disponible | Qwen Community 1.0 | MLX, oMLX ≥ 0.8.6rc2 |
| Qwen3.8-Flash-Next (base BF16) | 125B LM + 51B n-gram + 4B MTP | no disponible | Qwen Community 1.0 | Safetensors, ecosistema estándar |
| oQe (misma familia, formato estándar MLX) | mismos lógicos | no disponible | Qwen Community 1.0 | MLX, cualquier motor compatible |
| oQ2.5e (referencia de cuantización) | mismos lógicos | no disponible | Qwen Community 1.0 | MLX, oMLX |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está en un formato propietario (oQh trellis v2) que solo carga oMLX 0.8.6rc2 o superior; no es portable a llama.cpp, vLLM, TGI ni Ollama.
- Dependencia exclusiva de Apple Silicon: no se puede desplegar en GPUs NVIDIA ni en infraestructura cloud estándar.
- La cuantización a 2-3 bits introduce degradación medible: KL de 0,0718 en Aya y 0,0034 en código frente al BF16, aceptable para prototipado pero no para producción de alta precisión sin validación.
- Licencia Qwen Community 1.0: revisar cláusulas de uso comercial antes de integrar en productos; es una licencia "other", no Apache 2.0 ni MIT.
- Riesgo de alucinación inherente a modelos de lenguaje, agravado por la cuantización agresiva en capas de 2 bits.
- Idiomas soportados no documentados oficialmente; la evaluación cubre 7 idiomas pero sin lista publicada.
- Longitud de contexto no disponible: no se puede planificar el despliegue en tareas de contexto largo sin medirla empíricamente.
- Modelo base marcado como "experimental preview": no es una versión estable de producción.
- El autor advierte que si se descargó una copia anterior a diciembre de 2026 (formato oQh v1), debe re-descargarse.
- La tabla n-gram de 32 GB requiere SSD N-gram Offload para caber en configuraciones de 64 GB; sin él, el requisito de memoria sube sustancialmente.

## Enlaces

- Hugging Face: https://huggingface.co/Jundot/Qwen3.8-Flash-Next-oQ2h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- PR del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Licencia: LICENSE (incluida en el repositorio)
