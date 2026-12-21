# mecha-ml/Qareen-Pro-30B

## Resumen

Qareen Pro 30B es un modelo de lenguaje de 30.000 millones de parámetros desarrollado por MechaML, diseñado específicamente para razonamiento, programación y matemáticas en un contexto bilingüe árabe-inglés. Su arquitectura es de tipo Sparse Mixture-of-Experts (MoE), lo que permite activar solo una fracción de los parámetros en cada token y reducir el coste computacional frente a un modelo denso equivalente.

El modelo se distribuye bajo licencia MIT a través de la librería propia `mechaml` y un formato de pesos propietario con extensión `.qrn` (fichero `Qareen_Pro_30B.qrn`), lo que implica que no es directamente compatible con los runners estándar del ecosistema (vLLM, llama.cpp, Ollama, TGI) sin adaptación. Incluye una capacidad de "Deep Thinking" controlable mediante el parámetro `thinking=True` en la API de streaming.

La información pública disponible es muy escasa: no se han publicado especificaciones de contexto, número de parámetros activos, datos de entrenamiento, benchmarks ni requisitos de hardware. Esta ficha documenta únicamente lo que consta en la model card y en los metadatos del repositorio, marcando como "no disponible" todo lo que no aparece.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sparse Mixture-of-Experts (MoE), transformer |
| Parámetros totales | 30B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Árabe e inglés (bilingüe) |
| Licencia | MIT |
| Formato de pesos | `.qrn` (formato propio de la librería `mechaml`, no estándar) |

Datos adicionales del repositorio: tamaño de 17,0 GB, librería `mechaml`, fecha de creación 2026-12-21, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La model card indica que Qareen Pro 30B emplea una arquitectura Sparse Mixture-of-Experts de 30.000 millones de parámetros totales. No se especifica el número de expertos, el número de parámetros activos por token, la dimensión del modelo, el número de capas ni la longitud de contexto nativa. Tampoco se detalla el proceso de entrenamiento: no hay información sobre el volumen de tokens, la composición del corpus (aunque se infiere un peso significativo de árabe e inglés por su posicionamiento bilingüe), ni sobre técnicas de alineación como RLHF, DPO o SFT.

La innovación técnica destacada en la model card es el "Controllable Deep Thinking", un modo de razonamiento extendido que se activa mediante el argumento `thinking=True` en la API de streaming de `mechaml`. No se describe si este modo expone etiquetas think, si incrementa el presupuesto de tokens de razonamiento ni cómo afecta a la latencia. Tampoco se documenta decodificación especulativa, atención lineal u otras optimizaciones.

## Capacidades

- Generación de texto en árabe e inglés con foco declarado en "pureza bilingüe".
- Razonamiento explícito mediante el modo "Deep Thinking" controlable (`thinking=True`).
- Programación: la model card incluye como ejemplo una función Python para fusionar dos listas ordenadas.
- Matemáticas: mencionadas explícitamente como dominio objetivo junto a razonamiento y programación.
- Streaming de tokens con métricas de rendimiento expuestas por la API (`tps`, `prefill_ms`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento extendido sugiere capacidad multi-paso.
- Capacidades multilingües: limitadas a árabe e inglés según la documentación.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- **Asistencia en programación para desarrolladores arabófonos**: el modelo está entrenado para código y mantiene el árabe como idioma de trabajo, por lo que puede explicar código, generar funciones y revisar fragmentos en árabe sin degradar la calidad técnica que se obtendría en inglés.
- **Razonamiento matemático con traza controlable**: el modo `thinking=True` permite activar razonamiento extendido en problemas de matemáticas o lógica, útil en pipelines donde se quiere pagar más latencia solo en consultas difíciles y desactivarlo en consultas triviales.
- **Traducción técnica árabe-inglés en dominios de ingeniería**: su enfoque bilingüe "puro" lo hace adecuado para traducción de documentación técnica, código comentado y especificaciones, aunque no se han publicado evaluaciones de calidad de traducción.
- **Generación de documentación bilingüe**: producción de README, guías de API y material formativo en paralelo árabe/inglés a partir de una única fuente, aprovechando que el modelo cubre ambos idiomas de forma nativa.
- **Aplicaciones de streaming con métricas de rendimiento**: la API `mechaml` expone `tps` y `prefill_ms` por petición, lo que facilita integrar el modelo en servicios que necesitan monitorizar latencia y throughput por consulta.
- **Prototipado de investigación en MoE bilingüe**: al estar bajo licencia MIT y con 30B parámetros totales en arquitectura MoE, es un candidato para experimentos académicos sobre enrutamiento de expertos y transferencia entre árabe e inglés.
- **Tutores educativos de matemáticas en árabe**: combinando el modo de razonamiento con la salida en árabe, se pueden construir asistentes que expliquen paso a paso la resolución de problemas a estudiantes arabófonos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Como referencia orientativa basada en el tamaño del repositorio (17,0 GB para 30B parámetros), los pesos parecen almacenarse en precisión reducida (aproximadamente 4-5 bits por parámetro); en ese caso la inferencia requeriría del orden de 17-20 GB de VRAM más overhead de caché KV, pero es una estimación no confirmada por el autor.
- **GPU recomendadas**: no disponible.
- **Compatibilidad con GPU de consumo**: no confirmada. Si los pesos están efectivamente en ~4-5 bits, cabría en GPUs de 24 GB (RTX 3090/4090) en el límite, pero no hay documentación que lo respalde.
- **Opciones de despliegue**: únicamente la librería propietaria `mechaml` (`pip install -U mechaml`). No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers.
- **Latencia y throughput**: no disponibles. La API expone `tps` y `prefill_ms` en tiempo de ejecución, pero no se publican valores de referencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Qareen Pro 30B que permitan una comparación cuantitativa. A continuación se comparan únicamente atributos estructurales con alternativas de tamaño y enfoque cercanos, marcando los datos no publicados.

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Enfoque |
|---|---|---|---|---|---|
| Qareen Pro 30B | 30B (MoE) | no disponible | MIT | `.qrn` / `mechaml` | Árabe-inglés, razonamiento, código, matemáticas |
| Qwen 2.5 32B | 32B (denso) | 128K | Apache 2.0 | safetensors / GGUF | Multilingüe general, código, matemáticas |
| Mixtral 8x7B | 46,7B totales (MoE, ~12,9B activos) | 32K | Apache 2.0 | safetensors / GGUF | Multilingüe general, código |
| Jais 30B | 30B (denso) | 2K-8K según versión | Apache 2.0 | safetensors | Árabe-inglés |

La diferencia principal frente a estas alternativas es la combinación de arquitectura MoE, foco bilingüe árabe-inglés y licencia MIT, pero también el ecosistema: Qareen Pro depende de un runtime propio no estándar, mientras que las alternativas son compatibles con el stack habitual de inferencia.

## Limitaciones y advertencias

- **Ausencia total de benchmarks**: no hay MMLU, HumanEval, GSM8K ni evaluaciones en árabe publicadas, por lo que no es posible verificar las capacidades declaradas.
- **Formato de pesos propietario**: el fichero `.qrn` y la librería `mechaml` no son estándar; integrarlo en producción exige adoptar ese runtime o convertir los pesos, algo no documentado.
- **Contexto desconocido**: no se indica la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- **Parámetros activos desconocidos**: al ser MoE, el coste real por token depende de los parámetros activos, que no se han publicado.
- **Riesgo de alucinación**: no evaluado; como cualquier LLM sin datos de alineación publicados, debe asumirse un riesgo estándar en dominios factuales.
- **Cobertura lingüística limitada**: solo árabe e inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- **Licencia MIT**: permisiva para uso comercial, sin restricciones declaradas, pero al ser un modelo con 0 descargas y 0 likes no hay validación comunitaria de su comportamiento.
- **Madurez del proyecto**: el repositorio es reciente (creado y actualizado el mismo día) y no cuenta con documentación técnica detallada, lo que supone un riesgo para uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mecha-ml/Qareen-Pro-30B
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
