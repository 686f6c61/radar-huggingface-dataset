# KalponicStudio/Qwen4-35B-A3B-Heretic-Ojon-PQ25-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-Ojon-PQ25-GGUF es una recompresión experimental cuantizada en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por KalponicStudio. Se trata de una variante derivada de una línea "Heretic" (recompresión no oficial sobre pesos Qwen4) que reduce el checkpoint a 24,94 GB, un 51,1 % menos que un Q6_K local de referencia y un 28,8 % menos que un intermedio previo de 35,02 GB. El modelo conserva la arquitectura MoE del base, con unos 39.037.959.340 parámetros totales registrados en los metadatos del Hub y aproximadamente 3B activos según la nomenclatura A3B.

La ficha es relevante para desarrolladores que necesitan ejecutar un modelo de ~39B parámetros totales en hardware de consumo o GPUs de gama media con 16-24 GB de VRAM, sacrificando precisión frente al BF16 original a cambio de un tamaño manejable. El autor publica mediciones concretas de velocidad (hasta 136 tokens/s en Intel Arc Pro B60 24 GB con Vulkan) y un conjunto de pruebas locales, aunque advierte explícitamente de que no hay equivalencia demostrada con el modelo en precisión completa ni benchmarks generales amplios.

La información disponible es limitada en varios campos críticos: no se indica licencia, no se detallan idiomas soportados y los resultados de benchmarks proceden de un protocolo local estrecho del propio autor, no de evaluaciones estándar reproducibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura A3B del modelo base; detalles internos no disponibles) |
| Parámetros totales | 39.037.959.340 (metadatos del Hub) |
| Parámetros activos | ~3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Ojon PQ25 (cuantización propia del autor, 24,94 GB); se menciona un comparador Q6_K y un intermedio de 35,02 GB |
| Idiomas soportados | No disponibles (se menciona evaluación en bengalí en el benchmark local) |
| Licencia | No disponible |
| Formato de pesos | GGUF (archivo único Qwen4-35B-A3B-Heretic-Ojon-PQ25.gguf, 24.944.740.128 bytes) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 39.000 millones de parámetros totales y unos 3.000 millones activos por token según la convención de nombres Qwen. La model card no documenta la arquitectura interna (número de capas, expertos, dimensión de atención ni mecanismo de atención), por lo que esos detalles quedan como no disponibles.

El proceso de obtención es una recompresión experimental ("Heretic-derived Ojon PQ25") sobre pesos cuantizados, no un reentrenamiento. El autor indica que el hash Q6 upstream coincide con synthetic0x/Qwen4-35B-A3B-Heretic-GGUF, lo que sugiere que la cadena parte de una cuantización previa de la comunidad. Se menciona el uso de una tabla por capa ("per-layer token table") mantenida en CPU y un "speed helper" MTP (mtp-Qwen4-35B-A3B-1207-Q8_0.gguf, 3 conjeturas por adelantado), interpretable como decodificación especulativa con un modelo borrador. No hay información sobre datos de entrenamiento, RLHF/DPO ni innovaciones de arquitectura propias.

## Capacidades

- Generación de texto conversacional en formato GGUF compatible con endpoints.
- Razonamiento y resolución de tareas de código: el benchmark local incluye cinco categorías (código, razonamiento, bengalí, herramientas, desarrollo de juegos) con resultado 25/25.
- Soporte de tool calling / function calling: evaluado en la categoría "Tools" con puntuación 5/5 en el protocolo local.
- Capacidades multimodales (visión): el autor probó un proyector externo (mmproj-Qwen4-35B-A3B-BF16.gguf) y reportó 10/10 respuestas recibidas en un lote de imagen/vídeo, aunque sin garantizar precisión.
- Generación de código ejecutable: cuatro funciones Python generadas se ejecutaron de forma independiente contra 18 casos y pasaron.
- Generación de scripts para Blender: se ejecutó un script sin modificar y produjo exportaciones BLEND y GLB.
- Capacidad multilingüe parcial: el benchmark local incluye evaluación en bengalí (5/5), pero no hay lista oficial de idiomas soportados.
- Modo "thinking" / etiquetas think: no se menciona en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en una RTX 4060 Ti de 16 GB con la tabla de capas en RAM del sistema; el autor midió 53,9 tokens/s con decodificación especulativa en esa configuración. Adecuado para prototipos y pruebas sin coste de API.
- Despliegue en Intel Arc: la model card reporta 136 tokens/s en Intel Arc Pro B60 24 GB con Vulkan, lo que convierte al modelo en una opción práctica para usuarios con hardware Intel y drivers Level Zero/SYCL.
- Ejecución en CPU: con Ryzen 7 7700X sin GPU se midieron 23,9 tokens/s, suficiente para asistentes interactivos y tareas batch de baja concurrencia.
- Automatización de tareas de código: el modelo pasa cuatro funciones Python ejecutadas contra 18 casos, y su soporte de tool calling permite integrarlo en pipelines que invocan funciones o herramientas externas.
- Generación de scripts 3D en Blender: el script generado se ejecutó sin modificar y produjo exportaciones BLEND y GLB, útil como asistente de scripting para artistas técnicos.
- Descripción multimodal de imágenes y vídeo: con el proyector mmproj-Qwen4-35B-A3B-BF16.gguf se procesaron 7.302 tokens de salida en 565,3 segundos (~20,4 tokens/s agregados), apto para tareas de descripción no críticas con validación humana.
- Desarrollo de juegos y prototipado Three.js: el benchmark local incluye la categoría "Game development" con 5/5 y una demo Three.js con 11/11 comprobaciones funcionales independientes.
- Evaluación comparativa de cuantizaciones: el modelo sirve como referencia para medir la pérdida de calidad frente a Q6_K (51,01 GB) o el intermedio de 35,02 GB en tareas concretas.

## Benchmarks y rendimiento

Resultados del benchmark local del autor (5 de diciembre de 2026, Linux, RTX 4060 Ti 16 GB, 48 GB de RAM). El conjunto consta de 25 pruebas repartidas en 5 categorías; los resultados históricos se obtuvieron en hardware distinto, por lo que no hay comparación de velocidad emparejada.

| Modelo | Código | Razonamiento | Bengalí | Herramientas | Desarrollo de juegos | Total |
|---|---:|---:|---:|---:|---:|---:|
| Inkling 2 Mini (histórico) | 5 | 5 | 3 | 5 | 5 | 23/25 |
| Ornith 1.5 35B (histórico) | 5 | 5 | 4 | 5 | 5 | 24/25 |
| Qwen 3.8 27B (histórico) | 5 | 5 | 5 | 5 | 5 | 25/25 |
| Qwen 4 Ojon PQ25 | 5 | 5 | 5 | 5 | 5 | 25/25 |

Velocidad medida por el autor con este archivo exacto y el "speed helper" MTP (3 conjeturas):

| Hardware | Tokens por segundo |
|---|---:|
| Intel Arc Pro B60 24 GB (Vulkan, build de release) | 136 |
| RTX 4060 Ti 16 GB (CUDA, build desde código fuente) | 53,9 |
| Ryzen 7 7700X, sin tarjeta gráfica | 23,9 |

Otras mediciones reportadas: el checkpoint subido completó 25/25 en 152,578 segundos totales con 2.613 tokens de finalización. En un diagnóstico de desarrollo estrecho se compararon 58/64 contenido frente a 55/64 referencia y 40/64 estricto frente a 41/64. El lote de visión alcanzó 10/10 respuestas recibidas (no 10/10 de precisión), 7.302 tokens de salida en 565,3 segundos y ~20,4 tokens/s agregados.

Estos resultados son de un conjunto local estrecho, no constituyen un ranking de inteligencia general ni una reproducción de benchmarks de proveedor. No se han publicado resultados MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa 24,94 GB, por lo que no cabe completo en GPUs de 16 GB; el autor indica explícitamente que no todos los pesos caben en VRAM en la RTX 4060 Ti 16 GB y que la tabla por capa se mantiene en CPU.
- GPU recomendadas: Intel Arc Pro B60 24 GB (Vulkan, 136 tokens/s) y RTX 4060 Ti 16 GB (CUDA, 53,9 tokens/s) son las configuraciones medidas por el autor.
- GPU de consumo: cabe en tarjetas con 24 GB o más (RTX 3090/4090, Arc Pro B60); en 16 GB requiere descarga parcial de capas a RAM del sistema (48 GB de RAM reportados en el entorno de pruebas).
- CPU: viable en Ryzen 7 7700X a 23,9 tokens/s con asistencia del modelo borrador.
- Opciones de despliegue: Twarok v0.2.0-alpha (motor local del autor) con paquetes Windows x86_64 Vulkan, SYCL (drivers Level Zero) y AVX2 sin GPU; CUDA y Linux no están empaquetados y deben compilarse desde código fuente. No hay soporte verificado de llama.cpp estándar.
- Latencia y throughput: 152,578 segundos totales para la batería de 25 pruebas con 2.613 tokens de salida; en visión, ~20,4 tokens/s agregados en servidor (excluye decodificación de medios y prefill).
- Requiere un modelo borrador MTP (mtp-Qwen4-35B-A3B-1207-Q8_0.gguf, 3 conjeturas) para alcanzar las velocidades indicadas; sin él las cifras son menores.
- Para visión se necesita el proyector mmproj-Qwen4-35B-A3B-BF16.gguf.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Ojon PQ25 | ~39B totales, ~3B activos | No disponible | 25/25 en benchmark local; 136 tok/s en Arc Pro B60 | No disponible | GGUF, 24,94 GB |
| Heretic Q6_K (comparador local) | ~39B totales | No disponible | No disponible | No disponible | GGUF, 51,01 GB |
| Ojon intermedio | ~39B totales | No disponible | Usado en demos HTML y taller, no en el checkpoint actual | No disponible | GGUF, 35,02 GB |
| Qwen 3.8 27B (histórico) | 27B (no confirmado) | No disponible | 25/25 en el mismo benchmark local | No disponible | No disponible |
| Ornith 1.5 35B (histórico) | 35B (no confirmado) | No disponible | 24/25 en el mismo benchmark local | No disponible | No disponible |

La comparación con Qwen 3.8 27B y Ornith 1.5 35B se basa en puntuaciones históricas obtenidas en hardware distinto, sin comparación de velocidad emparejada ni datos de contexto o licencia.

## Limitaciones y advertencias

- No es una versión oficial de Qwen ni pesos en precisión completa; la recompresión puede introducir pérdidas de calidad no cuantificadas más allá del diagnóstico estrecho reportado (40/64 estricto frente a 41/64 de referencia).
- No hay equivalencia demostrada con BF16 ni afirmación de retención universal de calidad.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones derivadas del modelo base.
- Idiomas soportados no documentados; la única evidencia multilingüe es una evaluación local en bengalí.
- Longitud de contexto no disponible; no hay reclamación verificada de recuperación en contextos de un millón de tokens ni de aceleración MTP generalizada.
- Riesgo de alucinación: en la demo de catálogo de activos se detectó un hash personalizado etiquetado incorrectamente como SHA-256; en el lote de visión hubo salidas truncadas y un error de descripción de vídeo.
- El benchmark local es un conjunto estrecho de 25 pruebas del autor, no un ranking de inteligencia general ni una reproducción de benchmarks de proveedor.
- En la demo Three.js se registraron 11/11 comprobaciones funcionales pero el agente terminó con código de salida distinto de cero.
- No hay evaluación exhaustiva de precisión visual; el lote de visión mide respuestas recibidas, no aciertos.
- El motor recomendado (Twarok v0.2.0-alpha) no está verificado con otros motores de inferencia; el soporte de llama.cpp estándar no está confirmado.
- Los paquetes Windows cubren Vulkan, SYCL y AVX2; CUDA y Linux requieren compilación desde código fuente.
- Las velocidades publicadas dependen del modelo borrador MTP y de mantener la tabla por capa en CPU; sin esas condiciones el rendimiento es menor.
- El repositorio está etiquetado como experimental y "heretic", con 738 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KalponicStudio/Qwen4-35B-A3B-Heretic-Ojon-PQ25-GGUF
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de benchmarks del autor: https://huggingface.co/KalponicStudio/Qwen4-35B-A3B-Heretic-Ojon-PQ25-GGUF/tree/main/benchmarks
- Motor Twarok v0.2.0-alpha: https://github.com/jony100200/Twarok/releases/tag/v0.2.0-alpha
- Notas de rendimiento de Twarok: https://github.com/jony100200/Twarok/blob/v0.2.0-alpha/docs/PERFORMANCE.md
- Cuantización Heretic GGUF de referencia (hash Q6 coincidente): https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Proyector multimodal probado: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-GGUF/resolve/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Página del modelo en el Hub (repositorio): https://huggingface.co/KalponicStudio/Qwen4-35B-A3B-Heretic-Ojon-PQ25-GGUF/resolve/main/Qwen4-35B-A3B-Heretic-Ojon-PQ25.gguf
