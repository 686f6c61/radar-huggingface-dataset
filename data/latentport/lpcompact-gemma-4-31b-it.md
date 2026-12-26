# latentport/LPCompact-Gemma-4-31B-it

## Resumen

LPCompact-Gemma-4-31B-it es un selector de compactación de memoria de atención entrenado por Simon P. Villani (LatentPort) para el modelo google/gemma-4-31B-it. No es un modelo de lenguaje nuevo, sino un adaptador de memoria: puntúa los valores de atención global en las capas 5, 29 y 59 y conserva las claves y valores seleccionados en las diez capas de atención global del modelo base, manteniendo intactas las ventanas deslizantes nativas de las otras cincuenta capas, las posiciones originales y el reloj de continuación lógica. Se expone a través de la llamada `state.compact()` de la librería LatentPort.

El problema que resuelve es el coste de la caché KV en contextos largos: la compactación activa por defecto a partir de 65.536 posiciones físicas, con un ratio por defecto de 8 (se puede pasar `ratio=4` para retener más memoria), preservando las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones. En la evaluación del autor, con 131.072 tokens de historial, la versión con compactación 8× respondió 60/64 frente a 59/64 del modelo completo con memoria íntegra, lo que indica que la reducción de almacenamiento KV no degrada sustancialmente la recuperación en tareas sintéticas de referencia.

Es relevante ahora porque la ventana de contexto de los modelos de la familia Gemma 4 exige, para inferencia de secuencia única en BF16, tanto memoria como infraestructura: el selector automatiza la poda de atención sin cambiar los pesos base y puede cargarse junto al modelo sin requerir reentrenamiento. El repositorio tiene 59 descargas y 0 likes en el momento de redactar esta ficha, y pesa 0,0 GB (el artefacto `model.safetensors` contiene únicamente el selector; los pesos base se distribuyen por separado).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Selector de atención entrenado sobre transformer Gemma 4; puntúa atención global en las capas 5, 29 y 59; conserva ventanas deslizantes en 50 capas |
| Parámetros totales | 786.689 (metadatos del Hub, solo el selector) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin límite explícito en la ficha; la evaluación cubre historiales de 65.536 y 131.072 tokens |
| Tipos de cuantización | BF16 (compatible), NF4 (compatible), GGUF (compatible) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); el modelo base Gemma conserva su licencia |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`) |

## Arquitectura y entrenamiento

El selector es un pequeño módulo de atención con 786.689 parámetros que se inserta sobre el modelo base google/gemma-4-31B-it. A partir de las activaciones de las capas 5, 29 y 59, puntúa cada entrada histórica de la caché KV global y decide qué conservar al aplicar la compactación. Las capas con atención global (diez en total) reciben las claves y valores seleccionados; las cincuenta restantes mantienen sus ventanas deslizantes nativas. La línea de tiempo de posiciones y el reloj de continuación lógica se preservan para que el modelo pueda seguir generando tras la compactación.

El entrenamiento se hizo con el modelo base congelado en BF16 como fuente de características y de supervisión derivada de la atención. Primero hubo un calentamiento de etiquetas de registro con 16 historiales independientes de 16K tokens y 256 actualizaciones AdamW. Después, el entrenamiento de utilidad usó 32 historiales adicionales que abarcan 16K, 32K, 64K y 128K tokens, con 32 preguntas de estudio disjuntas por historial y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida del espacio de valores de una cabeza cuando se elimina una entrada histórica. En producción el selector solo consume tensores de estado.

## Capacidades

- Compactación selectiva de la caché KV con ratio configurable (por defecto 8; `ratio=4` retiene más memoria).
- Activación automática a partir de 65.536 posiciones físicas; los historiales cortos no se modifican.
- Preservación de las primeras y últimas 512 posiciones, con un suelo de 1.024 posiciones.
- Controles de capacidad a nivel de sesión para reservar espacio a nuevas entradas.
- Soporte de append, guardar/cargar y fork del estado compactado.
- Inferencia de texto de secuencia única en BF16 sobre CUDA PyTorch.
- Streaming de capas descongeladas desde memoria host mediante el cargador.
- Compatibilidad declarada con cuantizaciones NF4 y GGUF.
- No es un modelo de generación por sí solo: no se documentan capacidades de tool calling, agentes ni razonamiento multi-paso propias del selector.

## Casos de uso

- Recuperación de información en documentos largos: sobre un historial de 65.536-131.072 tokens, `state.compact()` reduce la caché KV a 1/8 y el modelo sigue respondiendo preguntas de recuperación con 59/61 respuestas correctas retenidas en la evaluación del autor, lo que lo hace apto para análisis de repositorios o expedientes extensos.
- Búsqueda de decisiones recientes en conversaciones: en tareas de "latest decision" el selector perdió 2 de 32 respuestas, por lo que conviene usarlo en asistentes que prioricen el contexto reciente (las últimas 512 posiciones se preservan explícitamente).
- Análisis de código a nivel de fichero y repositorio: en la tarea de "repository function lookup" el selector mantuvo 32/32 aciertos con compactación 8×, útil en asistentes de copilotaje sobre bases de código grandes.
- Consulta de registros estructurados en lotes largos: 32/32 en "structured record lookup" con compactación, aplicable a pipelines de extracción sobre tablas y logs extensos.
- Servidores de inferencia con contexto largo en producción: la reducción de almacenamiento KV permite atender secuencias más largas en la misma GPU al usar vLLM o LatentPort como runtime, siempre que se acepte la pérdida documentada como dependiente de la tarea.
- Experimentación en recuperación de dos saltos: la evaluación muestra una mejora de 24/32 a 27/32 con compactación (5 respuestas ganadas frente a 2 perdidas), lo que abre la puerta a investigar cuándo la poda actúa como regularizador de ruido.

## Benchmarks y rendimiento

| Historial (tokens) | Memoria completa | Compactación 8× | Respuestas de memoria completa retenidas |
|---:|---:|---:|---:|
| 65.536 | 61/64 | 61/64 | 59/61 |
| 131.072 | 59/64 | 60/64 | 57/59 |

| Tarea (ambas longitudes combinadas) | Memoria completa | Compactación 8× | Perdidas tras compactar | Ganadas tras compactar |
|---|---:|---:|---:|---:|
| Búsqueda de función en repositorio | 32/32 | 32/32 | 0 | 0 |
| Decisión más reciente | 32/32 | 30/32 | 2 | 0 |
| Búsqueda de registro estructurado | 32/32 | 32/32 | 0 | 0 |
| Búsqueda documental de dos saltos | 24/32 | 27/32 | 2 | 5 |

Los resultados proceden de una sola semilla de entrenamiento, con codificación greedy, ocho sondas por historial y tareas sintéticas de recuperación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El selector añade 786.689 parámetros en BF16 (≈1,5 MB), insignificante frente a los 31B del modelo base.
- La compactación reduce el almacenamiento de claves y valores de atención, no los pesos del modelo base ni toda la memoria de trabajo pico.
- Modelo base google/gemma-4-31B-it en BF16: requiere GPUs de clase A100/H100 (80 GB) o varias consumer de gama alta con agregación; no cabe en una única RTX 4090 de 24 GB en BF16.
- Con cuantización NF4 (declarada compatible) o GGUF de 4-8 bits, el modelo base puede caber en GPUs de 24 GB, aunque el backend LatentPort está cualificado para la ruta BF16 de secuencia única.
- Opciones de despliegue: runtime LatentPort 0.4.6 o posterior con Python 3.11+ y PyTorch CUDA; la ficha menciona vLLM entre las etiquetas del modelo y soporte GGUF, pero no detalla configuraciones de despliegue concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| LPCompact-Gemma-4-31B-it | 786.689 (selector) + base Gemma 4 31B | Documentado hasta 131.072 tokens en evaluación | Compactación de caché KV sobre Gemma 4 31B | Apache-2.0 (selector) | Hugging Face, 59 descargas |
| google/gemma-4-31B-it | 31B | No disponible en esta ficha | Modelo base generativo | Gemma (upstream) | Hugging Face |
| Otros selectores de compactación de caché KV | No disponible | No disponible | Compactación de atención | No disponible | No disponible |

No se dispone de otros modelos comparables identificados en la información proporcionada.

## Limitaciones y advertencias

- La compactación es con pérdida y depende de la tarea: se observaron pérdidas de 2/32 en "decisión más reciente" y ganancias de 5/32 en "dos saltos".
- Reduce el almacenamiento KV, no los pesos base ni toda la memoria pico de trabajo.
- Los resultados provienen de una semilla de entrenamiento y de tareas sintéticas de recuperación; no deben extrapolarse a otros modelos, backends o dominios.
- Un origen compactado no puede pasarse actualmente a un bridge.
- El artefacto del repositorio contiene solo el selector; el modelo base google/gemma-4-31B-it debe descargarse aparte y su licencia (Gemma, no Apache-2.0) rige su uso comercial.
- Requiere LatentPort ≥ 0.4.6, Python ≥ 3.11, CUDA PyTorch y dependencias del backend BF16; la ruta cualificada es inferencia de texto en secuencia única.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad del selector.
- La versión del runtime y del selector están fijadas por revisión; actualizar el modelo base o el runtime puede invalidar resultados reproducidos.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Gemma-4-31B-it
- Modelo base: google/gemma-4-31B-it (referenciado en la model card, sin URL explícita)
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
