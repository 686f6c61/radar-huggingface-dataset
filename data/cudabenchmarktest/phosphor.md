# cudabenchmarktest/Phosphor

## Resumen

Phosphor es un modelo experimental multimodal de tipo speech-to-speech (pipeline `audio-to-audio`) publicado por el usuario `cudabenchmarktest` en Hugging Face. Se presenta como un "injerto duplex" (duplex graft) que combina un decodificador congelado de 9B (denominado Ornith 9B, en cuantización Q4_K_M) con un proyector acústico y visual entrenado, de forma que el modelo consume embeddings de audio de 4.096 dimensiones y responde en el mismo flujo con las mismas pesas.

El modelo está orientado a asistentes locales con entrada y salida de voz, visión, llamadas a herramientas (shell, ficheros, escritorio, navegador, MCP) y despliegue en dispositivos como Jetson AGX Orin. El repositorio incluye pesos en safetensors y GGUF (con matriz de importancia `imatrix`), con 8.953.803.264 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 17,6 GB.

Su relevancia actual radica en que propone un patrón de reutilización de un decodificador grande mediante un proyector pequeño entrenado (6.886.656 parámetros seleccionados en el paso 90 de 120 del entrenamiento), con métricas de latencia de extremo a extremo medidas en un A100 y validaciones funcionales sobre Jetson AGX Orin. Se trata, sin embargo, de un checkpoint explícitamente experimental con puertas de aceptación (capacidad física, interrupciones y capacidades) todavía abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador congelado de 9B (Ornith 9B Q4_K_M) con proyector acústico y visual entrenado; proyector de dos capas que acepta embeddings de audio de 4.096 dimensiones |
| Parametros totales | 8.953.803.264 (metadatos del Hub); proyector entrenado: 6.886.656 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configuración de producción en el harness) |
| Tipos de cuantizacion | GGUF Q4_K_M como cuantización base del decodificador; matriz de importancia (`imatrix`) para cuantización; safetensors para los tensores originales |
| Idiomas soportados | no disponible |
| Licencia | `other` / `component-terms` con enlace a `LICENSE.md` en el repositorio |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Phosphor combina un decodificador de lenguaje congelado de 9B parámetros (Ornith 9B, en formato GGUF Q4_K_M) con un proyector acústico y visual entrenado sobre decisiones de turno nativas, voz, llamadas a herramientas y tareas multimedia. El proyector proyecta embeddings de audio de 4.096 dimensiones al espacio del decodificador, que responde a la pregunta de turno original (Sophon) usando las mismas pesas para el flujo de respuesta. El GGUF exportado integra la visión objetivo, el audio Omni y el proyector de dos capas seleccionado; el repositorio incluye además los tensores de entrenamiento que reproducen esa exportación.

El entrenamiento del proyector se detuvo en el paso 90 de 120, seleccionando 6.886.656 parámetros de proyector. La reproducción en A100 empleó dos ranuras de inferencia, preparación de voz privada y un prebuffer de reproducción de 200 ms. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Entrada y salida de voz (speech-to-speech) con detección de turno y gestión de interrupciones.
- Razonamiento hablado opcional: el flujo de razonamiento del modelo local utiliza el mismo modelo de voz a tempo normal, 4,5 semitonos más bajo y 12 dB más silencioso; las respuestas ordinarias cancelan ese flujo cuando están listas.
- Llamadas a herramientas con validación de argumentos estructurados y devolución de errores y resultados al modelo para continuar.
- Catálogo de herramientas: shell y terminal local, ficheros de espacio de trabajo, documentos, controles de escritorio, navegador visible, fuentes web, MCP, memoria, delegación, Bluetooth, Wi-Fi e inventario de hardware.
- Visión: solicitud de una instantánea a una cámara conectada y procesamiento de píxeles por el proyector visual.
- Geolocalización aproximada mediante navegador (ciudad o región aproximada y zona horaria, excluyendo la IP pública), con posibilidad de sobrescribir la ubicación por parte del operador.
- Acceso a sensores y periféricos: descubrimiento de dispositivos serie (por ejemplo, lector de tensión con detección de baudios y gestión de ocupación) y lectura de muestras ADC.
- Uso de memoria y delegación entre modelos residentes.
- Capacidad de conversación multi-turno en el servicio duplex.

## Casos de uso

- Asistente de voz local de escritorio: el modelo responde con voz y ejecuta herramientas en la misma sesión, con un objetivo de 900 ms de inicio de reproducción y una cola de inicio medida de 1.120 ms en arranque.
- Automatización de escritorio: el catálogo de herramientas permite navegar con Chrome visible, leer la instantánea renderizada del DOM y capturar la pantalla, útil para agentes de automatización de tareas de oficina.
- Gestión de ficheros y documentos en espacio de trabajo: lectura y escritura de documentos y ficheros, con compilación de expresiones regulares tipadas y terminal integrado.
- Integración con herramientas MCP: el modelo enruta peticiones a servidores MCP con argumentos estructurados y reintentos sobre fixtures controlados, adecuado para pipelines de herramientas internas.
- Automatización industrial o de laboratorio con sensores: descubrimiento de dispositivos serie por nombre y baudios, verificación de ocupación y lectura de muestras ADC reales, con restauración de la propiedad del dispositivo.
- Asistente con visión por cámara: petición de una instantánea a una cámara conectada y descripción o análisis de la imagen devuelta por el proyector visual.
- Servicio de voz duplex en dispositivos embebidos: despliegue en Jetson AGX Orin con 32.768 tokens de contexto y validaciones habladas de calculadora, navegación web visible, cámara, fecha local y clima.
- Delegación y memoria compartida: lectura de un archivo del propietario y devolución exacta de una frase de prueba delegada a un modelo residente compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Sí se han publicado métricas operativas de latencia y resultados de validaciones funcionales:

| Métrica o prueba | Resultado |
|---|---|
| Latencia mediana última voz a monitor | Reducida de 10,275 s a 2,232 s en la reproducción en A100 (paso 90) |
| Pruebas que alcanzan el monitor en menos de 3 s | 15 de 18 |
| Fallos identificados | 1 turno prematuro, 1 valor atípico de 40 s y 23 liberaciones tempranas sobre 277 pausas anotadas |
| Objetivo de inicio de reproducción de respuesta normal | 900 ms (arranque medido: 1.120 ms en cola) |
| Objetivo de inicio de razonamiento | 1.200 ms (mediana: 1.440 ms en cola) |
| Verificación directa de catálogo (Jetson AGX Orin, harness 0.4.8) | 53 de 53 entradas del catálogo superadas |
| Suite hablada sintetizada (harness 0.4.8) | 8 de 9 casos superados |
| Suite hablada ampliada (0.4.9) | 2 comprobaciones en directo adicionales superadas; 2 casos de inventario serie no cumplieron el plazo |
| Casos de la suite hablada superados | Respuesta ordinaria, calculadora, navegación Chrome visible, ajuste de razonamiento nativo (on/off), cámara, fecha local, clima con ubicación y fuente web |

## Requisitos de hardware

- Repositorio de 17,6 GB, coherente con un decodificador de ~9B en Q4_K_M más proyector y tensores de entrenamiento; el peso de inferencia efectivo ronda los 5-6 GB en Q4_K_M, aunque la información disponible no publica una estimación formal de VRAM.
- Reproducción de entrenamiento y mediciones con A100 (dos ranuras de inferencia, prebuffer de 200 ms).
- Despliegue validado en Jetson AGX Orin con 32.768 tokens de contexto mediante el harness Phosphor 0.4.131 o superior.
- Cliente nativo `phosphor-harness` (instalación con `npx --yes phosphor-harness`) sobre sesión de escritorio Linux con GPU; el instalador detecta GPU y dispositivos de audio y verifica los pesos.
- El servicio duplex requiere Linux y GPU; no se detallan requisitos mínimos de GPU concretos en la información disponible.
- No se indican opciones de despliegue como vLLM, llama.cpp u Ollama más allá del formato GGUF y del harness propio; no se informa de throughput ni de latencia fuera de las métricas de reproducción citadas.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar Phosphor con alternativas de la misma categoría (modelos speech-to-speech con tool calling y visión). La información disponible no proporciona parámetros, contexto ni licencias de modelos comparables, y no se identifican modelos de referencia en la model card. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor indica que las puertas de reproducción física, interrupción y capacidades siguen abiertas, y que ningún PCM aceptado se confirmó listo en el último fotograma con voz.
- Fallos documentados: un turno prematuro, un valor atípico de 40 s y 23 liberaciones tempranas sobre 277 pausas anotadas.
- Dos comprobaciones habladas de inventario de periféricos serie no cumplieron el control (superaron el plazo), pese a que las llamadas a `peripheral_inventory` se completaron.
- Las mediciones de latencia corresponden a grabaciones con ritmo controlado reproducidas a través de un monitor de altavoz virtual, no a condiciones de micrófono físico; no hay datos publicados de calidad de transcripción ni de naturalidad de voz.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Sesgos conocidos: no disponible. Riesgo de alucinación: no evaluado en la documentación disponible.
- Licencia `other` con nombre `component-terms`: el uso comercial está sujeto a los términos del componente, que deben revisarse en `LICENSE.md` antes de cualquier despliegue productivo.
- Requiere Linux y una GPU para el servicio duplex; no se garantiza funcionamiento en Windows o macOS.
- La cuantización Q4_K_M implica pérdida de precisión respecto al modelo original; no hay comparación publicada frente al checkpoint sin cuantizar.

## Enlaces

- https://huggingface.co/cudabenchmarktest/Phosphor
- https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/LICENSE.md
- https://huggingface.co/cudabenchmarktest/Phosphor/tree/855bddee8638207b4e7805592d2f6742f54a8790
- https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/GRAFTING.md
- https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/DUPLEX_RELEASE.md
- https://huggingface.co/cudabenchmarktest/Phosphor/blob/main/DUPLEX_GRAFT_LOCK.json
- https://github.com/robit-man/fine_tuning_suite/tree/19c8baf6986f2e928487c011d0a9d9d8a4eda650/experiments/phosphor-prism
- https://github.com/robit-man/phosphor-harness
- https://github.com/robit-man/phosphor-harness/tree/d345f688cc2b5f03d43bccdbacd82fdfc0f17fa3
