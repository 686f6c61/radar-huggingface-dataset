# Lykegenes/Ling-3.0-tiny-oQ4e-fp16

## Resumen

Ling-3.0-tiny-oQ4e-fp16 es una cuantización mixta del modelo base inclusionAI/Ling-3.0-tiny, publicada por el usuario Lykegenes. Se trata de un checkpoint de aproximadamente 7.893 millones de parámetros convertido al formato MLX y cuantizado con la herramienta oQ (oMLX v0.7.1.dev2), que aplica precisión mixta por tensor en lugar de un esquema uniforme. El resultado ocupa 4.638 GB en disco (4.319 GiB) con una media efectiva de 4,700 bits por peso, lo que permite ejecutar un modelo de casi 8.000 millones de parámetros en equipos Apple Silicon con memoria unificada modesta.

La relevancia de esta ficha es doble. Por un lado, documenta un artefacto de cuantización, no un modelo original: las capacidades, el entrenamiento y los benchmarks pertenecen al modelo base Ling-3.0-tiny, del que esta publicación no incluye información. Por otro, el tag `bailing_hybrid` y el requisito de `custom_code` indican que el modelo base emplea una arquitectura híbrida propietaria (familia Bailing/Ling de inclusionAI), lo que condiciona el despliegue: no funciona en runtimes genéricos sin cargar código personalizado.

El checkpoint está pensado exclusivamente para el stack MLX de Apple, con 59 descargas y 1 like en el momento de la consulta. No se dispone de licencia declarada, idiomas soportados ni pipeline asignado en la información proporcionada, por lo que cualquier uso en producción requiere verificar primero los términos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (tag `bailing_hybrid`), requiere `custom_code`; detalles no disponibles |
| Parametros totales | 7.893.392.800 (7,893B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 4-bit group 64 (94,442% de los pesos), affine 5-bit (0,090%), affine 6-bit (0,999%), affine 8-bit (4,462%), FP16 (0,007%), FP32 (0,000%); media efectiva 4,700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors cuantizados para MLX (librería `mlx`), con código personalizado |
| Tamano del repo | 9,3 GB (pesos efectivos 4,638 GB / 4,319 GiB) |
| Modelo base | inclusionAI/Ling-3.0-tiny |
| Herramienta de cuantizacion | oQ / oMLX v0.7.1.dev2 |
| Fecha de creacion / actualizacion | 2026-08-19 / 2026-10-15 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del modelo base Ling-3.0-tiny en la documentación proporcionada. El único dato estructural fiable es el tag `bailing_hybrid`, que sugiere una combinación de mecanismos de atención y capas recurrentes o de estado, habitual en la familia Bailing de inclusionAI, pero no se confirma la composición exacta ni el número de tokens de entrenamiento.

Lo que sí está documentado es el proceso de cuantización. oQ asigna precisión de forma no uniforme: el 94,442% de los pesos (7,455B) se almacena en affine 4-bit con grupo de 64, mientras que el 4,462% (0,352B) se preserva en 8-bit y un 0,999% (0,079B) en 6-bit. Esta distribución selectiva concentra el ancho de bits en las capas más sensibles y mantiene el resto en 4-bit, logrando 4,700 bits/peso de media frente a los 4,50 de una cuantización 4-bit uniforme. El checkpoint no incluye capas de visión ni componentes adicionales: el desglose de almacenamiento solo registra el modelo de lenguaje (7,893B lógicos, 4,638 GB).

## Capacidades

- Generación de texto y razonamiento general: heredadas del modelo base Ling-3.0-tiny, sin documentar en esta publicación.
- Código y matemáticas: no disponible; la model card no detalla capacidades específicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Modo thinking o etiquetas think: no disponible.
- Visión o audio: no disponible; el checkpoint solo contiene pesos de lenguaje.
- Ejecución en Apple Silicon vía MLX: capacidad efectiva y verificable del artefacto, condicionada a cargar el código personalizado de la arquitectura `bailing_hybrid`.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 4,319 GiB permite cargar un modelo de 7,893B en equipos Apple Silicon de 16 GB o más, usando MLX como runtime. Es el escenario principal para el que se publicó esta cuantización.
- Prototipado de aplicaciones de texto en entornos de desarrollo macOS: al ocupar menos de 5 GiB, se puede mantener cargado junto al resto del stack de desarrollo sin agotar la memoria del sistema.
- Evaluación comparativa de técnicas de cuantización: la distribución mixta 4/5/6/8-bit documentada permite medir la degradación de calidad frente al modelo base en tareas concretas, aislando el efecto de preservar ciertas capas en 8-bit.
- Pruebas de integración con MLX: útil para validar pipelines de inferencia, tokenizadores y carga de `custom_code` antes de migrar a variantes de mayor tamaño de la misma familia.
- Despliegue de asistentes de texto sin conexión: para escenarios con requisitos de privacidad donde los datos no pueden salir del dispositivo, siempre que se verifiquen las capacidades reales del modelo base.
- Investigación sobre arquitecturas híbridas: el tag `bailing_hybrid` y el requisito de código personalizado lo convierten en un caso de estudio para analizar cómo se comportan los mecanismos híbridos bajo cuantización agresiva.
- Generación de texto por lotes en local: con 7,893B y 4,700 bits/peso, es viable para procesar corpus pequeños en un solo equipo sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 4,319 GiB para los pesos en el formato cuantizado, más overhead de activaciones, caché KV y contexto. Con contexto largo, prever 6-8 GB adicionales según la longitud de secuencia (no confirmado por el autor).
- GPU recomendadas: exclusivamente Apple Silicon con soporte MLX (series M1, M2, M3, M4 y posteriores). No es compatible con CUDA de forma nativa.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con memoria unificada de 16 GB o superior. No aplica a GPU NVIDIA/AMD de consumo, ya que el formato es MLX.
- Opciones de despliegue: MLX y mlx-lm con carga de código personalizado (`custom_code`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato safetensors cuantizado con oQ no es portable directamente a esos runtimes.
- Latencia y throughput: no disponibles. No se han publicado mediciones.
- Almacenamiento: 9,3 GB de repositorio, aunque los pesos efectivos son 4,638 GB; el resto corresponde a metadatos, escalas de cuantización y posiblemente otros artefactos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-oQ4e-fp16 (esta ficha) | 7,893B | no disponible | MLX safetensors 4,700 bits/peso | no disponible | Hugging Face, 59 descargas |
| inclusionAI/Ling-3.0-tiny (base) | 7,893B (presumible) | no disponible | safetensors sin cuantizar | no disponible | Hugging Face |
| Alternativas de ~7-8B en MLX | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación cuantitativa con alternativas de la misma categoría. La comparación más directa y fiable es con el propio modelo base sin cuantizar, del que este checkpoint es una transformación con pérdida controlada.

## Limitaciones y advertencias

- Artefacto derivado, no modelo original: todas las capacidades, sesgos y limitaciones del modelo base se heredan, y esta publicación no las documenta.
- Licencia no declarada: no se puede asumir uso comercial. Es imprescindible consultar la licencia de inclusionAI/Ling-3.0-tiny antes de cualquier despliegue en producción.
- Cuantización con pérdida: el 94,442% de los pesos está en 4-bit, lo que puede degradar tareas sensibles a la precisión numérica (matemáticas, código, razonamiento encadenado). No se han publicado evaluaciones de la degradación.
- Dependencia de código personalizado: requiere `custom_code` para cargar la arquitectura `bailing_hybrid`; esto implica ejecutar código del repositorio y complica la auditoría de seguridad.
- Compatibilidad restringida: solo MLX. No hay soporte documentado para CUDA, llama.cpp, vLLM u Ollama, lo que limita su uso a hardware Apple.
- Idiomas no declarados: no se puede garantizar calidad en castellano ni en ningún otro idioma concreto.
- Contexto desconocido: sin la longitud de contexto del modelo base no se pueden dimensionar aplicaciones de contexto largo ni estimar la memoria de la caché KV.
- Riesgo de alucinación: no evaluado en esta publicación; aplicable el comportamiento general de los modelos de lenguaje de su tamaño.
- Repositorio de 9,3 GB para pesos de 4,638 GB: la descarga requiere más espacio del que sugiere el tamaño efectivo del modelo.
- Popularidad muy baja (59 descargas, 1 like): no hay evidencia comunitaria de validación del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lykegenes/Ling-3.0-tiny-oQ4e-fp16
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
