# 1bit-MONSTER/Qwen3-14B-GGUF

## Resumen

Qwen3-14B-GGUF es un repositorio de réplica (mirror) publicado por 1bit-MONSTER que redistribuye sin modificaciones los ficheros GGUF cuantizados del modelo Qwen3-14B de Qwen (Alibaba), en concreto la variante Q4_K_M. No se trata de una cuantización propia: el autor declara explícitamente que re-hospeda los bytes originales de Qwen/Qwen3-14B-GGUF en la revisión 530227a7d994db8eca5ab5ced2fb692b614357fd, sin convertir, cuantizar ni reescribir la model card.

El interés de esta ficha reside en que el repositorio incluye mediciones empíricas de rendimiento y de degradación de calidad del fichero Q4_K_M, orientadas al motor de inferencia 1bit sobre hardware AMD Strix Halo. El propio autor advierte que la calidad queda por debajo de su umbral interno: un 93,1 % de coincidencia de top-1 y una KLD media de 0,0270 frente al BF16 de Qwen3-14B, frente al 95 % que exige para anunciar una cuantización.

El modelo base Qwen3-14B cuenta con 14.768.307.200 parámetros (unos 14,8 mil millones) y licencia Apache 2.0. Este repositorio es relevante para desarrolladores que ejecutan modelos locales en GPU integradas de gran ancho de banda o que necesitan valores de referencia de cuantización Q4_K_M antes de elegir un GGUF de mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3-14B (detalle de capas, cabezas y atención no disponible en la informacion proporcionada) |
| Parametros totales | 14.768.307.200 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso; no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-14B) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico fichero incluido en el repositorio) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (safetensors solo en el modelo base, no incluidos aqui) |

## Arquitectura y entrenamiento

Este repositorio no documenta arquitectura ni entrenamiento propios: es una réplica sin cambios de los ficheros publicados por Qwen. La única información estructural verificable son los parámetros totales registrados en los metadatos del Hub (14.768.307.200) y el formato GGUF cuantizado a Q4_K_M. El detalle de la arquitectura del transformer base, la composición del dataset de entrenamiento, el número de tokens de preentrenamiento y si hubo ajuste por RLHF o DPO no están disponibles en la información proporcionada.

La aportación técnica del repositorio es la evaluación de la cuantización: frente al BF16 de Qwen/Qwen3-14B, el fichero Qwen3-14B-Q4_K_M.gguf obtiene un 93,1 % de coincidencia de top-1 y una divergencia KL media de 0,0270, medidos sobre 16 × 512 fragmentos de wikitext-2 en CPU el 2026-11-29. El autor fija su umbral de calidad para una cuantización anunciada en el 95 %, por lo que califica Q4_K_M como "por debajo del listón" y recomienda Q8_0 o superiores cuandoprime la calidad. También se midió, en septiembre de 2026 y con el backend Vulkan ya retirado, un rendimiento de pp512 de 594 tok/s y tg128 de 23,0 tok/s en Strix Halo; las cifras de la ruta HRX GPU están pendientes de recuantificación.

## Capacidades

- Generación de texto conversacional en el marco del modelo base Qwen3-14B (tag `conversational` en el Hub).
- Razonamiento, matemáticas y generación de código: capacidades heredadas del modelo base Qwen3-14B; el repositorio no publica evaluación específica.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el fichero puede servirse a través de infraestructura compatible con endpoints de Hugging Face.
- Ejecución local mediante GGUF en el motor 1bit (`1bit serve --device hrx`) y, por el formato, en otras herramientas compatibles con GGUF.
- Capacidades de tool calling, agentes, visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada para este repositorio.

## Casos de uso

- Inferencia local en AMD Strix Halo (Ryzen AI MAX+ 395, GPU Radeon 8060S): el repositorio está específicamente instrumentado para ejecutarse con el motor 1bit en esta plataforma, con cifras medidas de 594 tok/s en prefill y 23 tok/s en generación en su configuración anterior.
- Evaluación de la degradación de cuantización: investigadores que necesiten decidir entre Q4_K_M y Q8_0 disponen de la métrica publicada (93,1 % top-1, KLD 0,0270 frente a BF16), lo que permite ajustar el compromiso calidad/tamaño antes de desplegar.
- Servicio conversacional ligero de bajo coste: el fichero Q4_K_M reduce el peso a unos 9 GB de repositorio y es apto para aplicaciones de chat donde la pérdida de calidad frente a BF16 sea tolerable.
- Prototipado de aplicaciones sobre endpoints compatibles: el tag `endpoints_compatible` permite usar el artefacto en flujos que despliegan GGUF vía API sin infraestructura de servidor propia.
- Integración en pipelines de CI para pruebas de regresión de cuantizaciones: el script de medición documentado (256 secuencias de 512 tokens de wikitext-2 en CPU) puede reutilizarse como prueba automatizada de calidad.
- Reproducibilidad de artefactos: al fijar la revisión 530227a7d994db8eca5ab5ced2fb692b614357fd, el repositorio sirve como referencia reproducible de los bytes exactos de Qwen3-14B-GGUF Q4_K_M.
- Estudio de rendimiento en GPU integrada: las cifras de pp512 y tg128 sirven como punto de partida para comparar el motor 1bit con llama.cpp u otros motores en la misma plataforma.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 93,1 % | 16 × 512 wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,0270 | 16 × 512 wikitext-2, CPU, 2026-11-29 |
| Umbral interno del autor | 95 % top-1 | Por debajo del cual la cuantización no se recomienda para calidad |
| pp512 (prefill) | 594 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |
| tg128 (generación) | 23,0 tok/s | Strix Halo, backend Vulkan (retirado), 2026-09 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- Tamaño del repositorio: 9,0 GB, correspondiente al fichero único Q4_K_M; la memoria necesaria para la inferencia es del orden del tamaño del fichero más la caché KV, cuyo cálculo exacto no está disponible (depende de la longitud de contexto del modelo base).
- GPU de referencia: AMD Radeon 8060S integrada en Strix Halo, con el motor 1bit; valores medidos de 594 tok/s en pp512 y 23,0 tok/s en tg128 en la ruta Vulkan (descontinuada).
- Otras GPU: no disponibles en la información proporcionada. No hay datos de RTX 4090, A100 ni H100.
- Cabe en GPU de consumo: sí en configuraciones con 10-12 GB o más de VRAM para la cuantización Q4_K_M, si bien esta estimación no figura en el repositorio y debe verificarse con cada motor.
- Opciones de despliegue: motor 1bit (`1bit serve -m Qwen3-14B-Q4_K_M.gguf --device hrx`), y por el formato GGUF, herramientas estándar como llama.cpp u Ollama (no confirmado explícitamente por el autor).
- Latencia y throughput: los únicos valores publicados son los de Strix Halo; no hay cifras para otras plataformas. Las mediciones HRX están pendientes de repetirse según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| 1bit-MONSTER/Qwen3-14B-GGUF (este repo) | 14,77 B | Q4_K_M | No disponible | Apache 2.0 | Réplica con mediciones propias de calidad y rendimiento; 93,1 % top-1 |
| Qwen/Qwen3-14B-GGUF (fuente original) | 14,77 B | Varias (incluye Q8_0 y Q4_K_M) | No disponible | Apache 2.0 | Publica la gama completa de cuantizaciones; recomendada si se necesita Q8_0 |
| Qwen/Qwen3-14B (BF16) | 14,77 B | Sin cuantizar | No disponible | Apache 2.0 | Referencia de calidad frente a la que se mide este repositorio |

No se ha incluido en la información proporcionada ningún otro modelo comparable de tamaño similar (por ejemplo, familias alternativas de 13-15 mil millones de parámetros); por tanto, la comparativa se limita a las variantes del propio Qwen3-14B.

## Limitaciones y advertencias

- Calidad por debajo del umbral del propio autor: 93,1 % de coincidencia top-1 y KLD 0,0270 frente al 95 % exigido. Para aplicaciones sensibles se recomienda Q8_0 o superior.
- No es una cuantización propia: el autor no modificó los bytes; cualquier incidencia debe atribuirse al fichero original de Qwen.
- Las mediciones de rendimiento publicadas corresponden al backend Vulkan, que el autor declara retirado; las cifras de la ruta HRX GPU están pendientes de recuantificar, por lo que los valores de pp512 y tg128 no deben tomarse como vigentes.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; son los inherentes al modelo base Qwen3-14B y su cuantización Q4_K_M.
- Idiomas soportados: no disponibles en los metadatos del repositorio.
- Licencia Apache 2.0: permisiva para uso comercial, pero condicionada al cumplimiento de los términos del modelo base; conviene conservar la atribución a Qwen.
- Advertencia de producción: el repositorio tiene solo 505 descargas y 0 likes, y el autor lo etiqueta explícitamente como "por debajo del listón"; no está pensado como artefacto recomendado para calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen3-14B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen3-14B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Guía de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodología de medición: https://1bit.gg/bench.html
- Notas semanales del laboratorio: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias de modelos 1bit: https://huggingface.co/1bit-MONSTER#families
