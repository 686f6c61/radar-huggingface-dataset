# nanguoyu/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-minirun

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-minirun es un contenedor de pesos GGUF publicado por el usuario nanguoyu, derivado del modelo DeepSeek-V4.1-Flash-1214 en su variante GSQ-RCO (cuantización agresiva IQ1_M en los expertos enrutados y cuantización IQ4_NL en los módulos Engram) del repositorio ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF. No es un modelo entrenado desde cero: se trata de un reempaquetado bit a bit del artefacto upstream, orientado a ejecución en macOS, iOS y Metal (Apple Silicon), con el nombre de «minirun» que da el autor a su formato de contenedor (format_version 2, layout GGUF).

El problema que resuelve es la distribución y la verificación de un modelo de gran tamaño (233,44 GB) desde un único repositorio estructurado, con manifiestos y flujos alineados a página en lugar de los cinco shards GGUF convencionales. El tamaño total y la referencia a expertos enrutados repartidos por capas (15.360 expertos en 40 capas) indican una arquitectura de mezcla de expertos o híbrida; la información disponible no permite concretar más.

Su relevancia ahora es limitada y muy específica: el propio autor indica que el contenedor se publica para verificar y hacer benchmarking en M1 Max / macOS / iOS, y que aún no está fijado en el catálogo de la aplicación Minirun. El repositorio no tiene descargas ni likes, y no se proporcionan datos de aplicación (pipeline), idiomas soportados ni benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (Mezcla de expertos); capas Engram; detalles concretos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (se citan 15.360 expertos en 40 capas, sin especificar activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_M (expertos enrutados), IQ4_NL (módulos Engram); cuantización upstream reempaquetada, sin recuantización propia |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro del contenedor Minirun format_version 2 (layout GGUF), 90 archivos en total |

## Arquitectura y entrenamiento

La información disponible describe la arquitectura solo de forma indirecta. El modelo base emplea expertos enrutados repartidos en 40 capas (15.360 expertos) y cuantización IQ1_M para esos expertos, más dos módulos Engram cuantizados en IQ4_NL (etiquetas `engram01` y `engram14`) que se almacenan como páginas alineadas de filas. El contenedor reempaqueta estos flujos en bloques `EXPB` v3 y `MNRNENG1` v3 junto con un manifiesto, manteniendo cada superbloque GGML y cada tensor idénticos al original. No hay información sobre el número de tokens de entrenamiento, la composición de los datos, el método de alineación (RLHF, DPO) ni innovaciones técnicas de inferencia.

Lo único técnicamente relevante del artefacto es la ausencia de recuantización: el autor afirma que no realiza una cuantización propia y que copia literalmente el contenido del upstream MIT. Esto implica que la calidad numérica del modelo es la del checkpoint de ISTA-DASLab, no la de nanguoyu. Tampoco se indica si el contenedor incluye plantilla de chat, tokenizador o hiperparámetros de inferencia, ni si dispone de modo de pensamiento.

## Capacidades

- Generación de texto: capacidades asumidas por su naturaleza de modelo de lenguaje, no documentadas en la ficha.
- Razonamiento y código: no disponible; el repositorio no incluye ejemplos ni resultados.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en macOS, iOS y Metal: es el objetivo declarado del contenedor, pero no se acompaña de ningún resultado de verificación.

## Casos de uso

- Verificación de integridad de pesos en Apple Silicon: el contenedor está pensado para comprobar que el reparto en 90 archivos y los bloques `EXPB`/`MNRNENG1` reproducen bit a bit el GGUF upstream, mediante sumas de comprobación y comparación de manifiestos en un M1 Max.
- Creación de flujos de descarga replicables: los manifiestos de Minirun permiten descargar el modelo fragmento a fragmento y reanudar, útil para entornos con cuota de almacenamiento o ancho de banda variable en estaciones macOS.
- Benchmark de cuantización IQ1_M en hardware Apple: permitiría medir la caída de calidad frente a cuantizaciones mayores (Q4, Q8) en el mismo modelo base, siempre que exista un harness de evaluación externo.
- Pruebas de despliegue en iOS: al ser el contenedor el formato de la aplicación Minirun, sirve para validar el tamaño real en disco (233,44 GB) y la viabilidad de la carga en un dispositivo móvil antes de fijarlo en el catálogo.
- Investigación sobre cuantización extrema de mezclas de expertos: con 15.360 expertos a IQ1_M, el artefacto es un caso de estudio de hasta dónde se puede comprimir un MoE manteniendo coherencia.
- Reproducción de experimentos del grupo ISTA-DASLab: el contenedor permite verificar la exactitud numérica del release GSQ-RCO frente a una referencia, sin depender del formato de shards original.
- Aclaración importante: los casos anteriores se derivan de la función documentada del contenedor (reempaquetado y verificación); no hay evidencia en la información disponible de que se haya evaluado el modelo en tareas de generación real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no aporta cifras de MMLU, HumanEval, GSM8K, latencia ni throughput, y el autor indica explícitamente que el contenedor está pendiente de verificación y benchmark en M1 Max.

## Requisitos de hardware

- Almacenamiento: 233,44 GB en 90 archivos (85 de carga útil y metadatos). El espacio libre necesario es superior al tamaño nominal para acomodar la descarga y la carga simultánea.
- VRAM y memoria unificada: no disponible en la información. El tamaño del modelo hace inviable su carga en VRAM de GPU de consumo (serían necesarios cientos de gigabytes), por lo que solo cabe en sistemas con memoria unificada muy grande o en configuración con intercambio a disco.
- GPU recomendadas: el autor solo menciona objetivo M1 Max; no se indican H100, A100, RTX 4090 ni otras tarjetas.
- GPU de consumo: no se ha documentado ninguna; con este tamaño y esta cuantización IQ1_M, no es un descentrable en tarjetas de 24 GB.
- Opciones de despliegue: la aplicación Minirun (formato contenedor propio) es el destino declarado; no se menciona vLLM, llama.cpp, Ollama ni TGI, y el formato de bloques `EXPB`/`MNRNENG1` no es estándar en esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nanguoyu/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-minirun | 233,44 GB (90 archivos) | IQ1_M + IQ4_NL | No disponible | MIT | HF, 0 descargas |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | No disponible (5 shards GGUF + Engram) | IQ1_M + IQ4_NL | No disponible | MIT | HF, modelo base |
| Otros modelos de la familia DeepSeek-V4.1 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables con datos contrastables en la información proporcionada; la única comparativa posible es con el upstream, del que este repositorio es un reempaquetado exacto.

## Limitaciones y advertencias

- El repositorio no es un modelo nuevo ni un afinado: es un contenedor de verificación sin resultados publicados, así que no debe usarse en producción sin evaluación propia.
- Tamaño desproporcionado para la mayoría de equipos: 233,44 GB de almacenamiento y carga en memoria unificada limitan la práctica a estaciones Apple Silicon de gama alta o servidores; en GPU de consumo no es viable.
- Cuantización IQ1_M: la precisión de 1 bit en los expertos enrutados tiene un riesgo alto de degradación en tareas de razonamiento, matemáticas y código. No hay medidas de esta degradación en la ficha.
- Formato no estándar: los bloques `EXPB` v3 y `MNRNENG1` v3 y el formato Minirun v2 exigen la aplicación del autor; no se documenta compatibilidad con llama.cpp u otros motores GGUF convencionales.
- Fecha inconsistente: las fechas del registro (creación y actualización el 2026-12-26) no se pueden validar con la información disponible.
- Sin datos de idiomas, plantilla de chat, contexto ni modo de pensamiento: no se puede planificar un uso conversacional directo con esta ficha.
- Licencia MIT heredada del upstream: permite uso comercial y modificación, pero exige conservar el aviso de copyright; el autor no aporta términos adicionales.
- Riesgo de alucinación y sesgos: no evaluado; no hay información.
- Descargas y validación de la comunidad prácticamente nulas (0 descargas, 0 likes), lo que implica ausencia de pruebas independientes.

## Enlaces

- Repositorio del contenedor: https://huggingface.co/nanguoyu/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ1_M-minirun
- Modelo base (GGUF upstream): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
