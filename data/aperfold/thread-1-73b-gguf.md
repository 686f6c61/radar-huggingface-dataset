# Aperfold/Thread-1-73B-GGUF

## Resumen

Thread 1 73B GGUF es una derivación de solo texto del modelo Qwen4-35B-A3B publicada por Aperfold, distribuida en formato GGUF para su ejecución con llama.cpp. El modelo conserva el backbone de Qwen (Gated DeltaNet, Qwen Sparse Attention, hyper-connections de cuatro flujos, embeddings de n-gramas y predicción multi-token) y amplía la expansión de expertos de 256 a 384 slots en cada uno de los 40 bloques principales y en el bloque MTP, añadiendo 128 matrices de experto por proyección obtenidas de pesos del modelo padre mediante recuantización.

El resultado es un modelo MoE de 72.896.219.008 parámetros almacenados (incluyendo la tabla de n-gramas y el bloque MTP), con licencia Apache 2.0 y un contexto declarado de hasta 1.048.576 tokens. Su relevancia actual reside en que ofrece una ventana de contexto extrema en un paquete GGUF cuantizado de forma mixta (incluyendo expertos enrutados en Q2_K), pensado para despliegues locales con uso combinado de RAM del sistema y VRAM.

El autor advierte explícitamente de que la evidencia pública no establece una especialización independiente de los slots añadidos ni una mejora de calidad frente a una línea base equivalente de 256 slots, y retira afirmaciones de rendimiento anteriores que no podían vincularse al archivo de la release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre backbone Qwen4 con Gated DeltaNet, Qwen Sparse Attention, hyper-connections de cuatro flujos, embeddings de n-gramas y predicción multi-token (MTP) |
| Parametros totales | 72.896.219.008 (metadatos del Hub; incluye tabla de n-gramas, bloque MTP y slots expandidos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (límite superior configurado en el GGUF); el autor recomienda empezar con 8.192 |
| Tipos de cuantizacion | Cuantización mixta, incluyendo expertos enrutados en Q2_K |
| Idiomas soportados | en, ru (declarados en la model card); etiquetas del Hub: en, ru, de, es, fr, zh, ja, ko |
| Licencia | Apache 2.0 (runtime llama.cpp bajo licencia MIT) |
| Formato de pesos | GGUF (archivo thread-1-73b.gguf) |

## Arquitectura y entrenamiento

La arquitectura parte del backbone de Qwen4-35B-A3B, que aporta Gated DeltaNet, Qwen Sparse Attention, hyper-connections de cuatro flujos, embeddings de n-gramas y predicción multi-token. Sobre esa base, Aperfold expande los 256 slots de expertos enrutados a 384 en cada uno de los 40 bloques principales y en el bloque MTP: las 128 matrices de experto adicionales por proyección provienen de pesos seleccionados del modelo padre mediante recuantización, y el router reordena las filas originales asignando a cada fila nueva una copia escalada de un offset compartido dentro de su bloque.

El proceso de construcción aplica adaptadores a las capas compartidas y publica un GGUF en precisión mixta con expertos enrutados en Q2_K, lo que implica pérdida por cuantización. El runtime requiere un build personalizado de llama.cpp que implementa enrutamiento por pares y omisión programada opcional del trabajo feed-forward enrutado; los lectores GGUF genéricos pueden no soportar este comportamiento. No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El propio autor señala que no se ha establecido una especialización independiente de los slots añadidos ni una ganancia de calidad frente a una línea base equivalente de 256 slots.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y modo de pensamiento configurable: la plantilla de chat acepta `enable_thinking=false` o `reasoning_effort=none` para desactivar el razonamiento.
- Contexto largo de hasta 1.048.576 tokens configurados, con recuperación de información a esa longitud no verificada.
- Capacidades multilingües según las etiquetas del Hub: inglés, ruso, alemán, español, francés, chino, japonés y coreano; la model card solo declara en y ru.
- Ejecución local mediante llama.cpp con endpoint compatible con la API de OpenAI en `http://127.0.0.1:11435/v1` y alias de modelo `thread-1`.
- Omisión programada opcional del trabajo feed-forward enrutado (`THREAD_STRIDE=2`), que modifica el cómputo y puede afectar a las respuestas.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni uso como agente.

## Casos de uso

- Procesamiento de documentos extensos en local: con un límite configurado de 1.048.576 tokens, el modelo permite cargar contratos, informes o bases de código completas en una sola ventana, aunque la precisión de recuperación a esa longitud no está verificada y conviene validarla por tarea.
- Asistentes conversacionales en inglés y ruso: la model card declara ambos idiomas y el modelo está etiquetado como conversacional, con plantilla de chat que permite desactivar el modo de pensamiento para respuestas de baja latencia.
- Análisis de registros y trazas de sistemas: la ventana larga permitiría alimentar logs extensos de una sesión o de varios servicios; el despliegue mediante llama-server expone una API compatible con OpenAI para integrarlo en herramientas existentes.
- Experimentación en investigación sobre MoE y enrutamiento: la expansión de 256 a 384 slots con enrutamiento por pares y omisión programada ofrece un caso de estudio para comparar configuraciones, siempre que se fijen prompts, precisión, muestreo, runtime y presupuesto de tokens idénticos.
- Evaluación de cuantización agresiva: al incluir expertos enrutados en Q2_K, sirve para estudiar el impacto de la cuantización mixta en modelos MoE de gran tamaño sobre memoria y calidad.
- Despliegue en estaciones de trabajo con RAM del sistema y VRAM combinadas: el perfil de ejecución declarado usa ambos recursos, lo que permite probar modelos de 72.896 millones de parámetros almacenados en equipos que no caben íntegramente en una sola GPU.
- Reproducción de entornos de evaluación: el repositorio incluye sumas SHA-256, un manifiesto firmado y atestaciones de GitHub que permiten verificar la integridad de los archivos antes de ejecutarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los resultados previos de HumanEval corresponden a una ejecución interna de NaM v2 sin hash de modelo registrado, que el dataset heredado de 28 tareas (Aperfold/MoA-Reasoning-Bench) es una evaluación distinta y que ninguno de los dos sustenta una puntuación de esta release, una tasa de recuperación a ventana completa ni una garantía de throughput. Tampoco se han establecido latencia ni rendimiento medidos para este GGUF.

## Requisitos de hardware

- VRAM: no disponible de forma específica; el autor indica que el perfil usa RAM del sistema y VRAM conjuntamente y recomienda comprobar la memoria disponible antes de arrancar.
- Tamaño del repositorio: 98,1 GB, repartido en cuatro archivos de la release fijada (pesos, servidor, script de arranque y manifiesto de checksums).
- GPU recomendadas: no disponibles en la información proporcionada; el runtime exige Linux x86-64, controlador NVIDIA compatible y bibliotecas CUDA 12.
- GPU de consumo: no confirmado; el autor señala que el encaje en una GPU concreta permanece sin verificar.
- Opciones de despliegue: llama-server del build personalizado de llama.cpp incluido en la release, con endpoint `http://127.0.0.1:11435/v1` y alias `thread-1`. Los lectores GGUF genéricos pueden no implementar el enrutamiento por pares ni la omisión programada.
- Parámetros de ejecución: `THREAD_CTX` fija el tamaño de contexto (empezar por 8.192), `THREAD_CACHE_MIB` controla la caché de expertos y `THREAD_STRIDE=0` (por defecto) usa ejecución completa; `THREAD_STRIDE=2` activa la omisión programada.
- Latencia y throughput: no disponibles.
- Verificación de integridad: se requieren GitHub CLI reciente con acceso a atestaciones públicas, `gh attestation verify` sobre RUNTIME.sha256 y comprobación con `sha256sum --check --strict`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Thread 1 73B GGUF (Aperfold) | 72.896.219.008 almacenados | 1.048.576 (límite configurado) | GGUF, precisión mixta con expertos Q2_K | Apache 2.0 | Runtime llama.cpp personalizado; calidad frente a la línea base de 256 slots no establecida |
| Qwen4-35B-A3B (modelo base) | no disponible | no disponible | no disponible | no disponible en la información | Origen del backbone y de los pesos semilla; 256 slots de expertos enrutados |
| NaM (nombre anterior de Thread 1) | no disponible | no disponible | no disponible | no disponible en la información | Cambio de nombre sin alterar los tensores; resultados de NaM v2 sin hash de modelo |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El autor retira las afirmaciones de rendimiento anteriores y declara que la evidencia pública no demuestra especialización independiente de los 128 slots añadidos ni mejora de calidad frente a una línea base de 256 slots.
- La cuantización es con pérdida y los expertos enrutados están en Q2_K, lo que puede degradar la calidad de forma no caracterizada.
- El contexto de 1.048.576 tokens es un límite configurado; la precisión de recuperación, la velocidad a esa longitud y el encaje en GPU concretas no están verificados.
- La omisión programada (`THREAD_STRIDE=2`) cambia el trabajo realizado y puede alterar las respuestas; para comparaciones hay que fijar stride, caché y contexto.
- Los lectores GGUF genéricos pueden no soportar el enrutamiento por pares ni la omisión programada, por lo que el modelo puede comportarse de forma distinta o no cargar correctamente fuera del runtime incluido.
- Idiomas: la model card solo declara inglés y ruso, aunque las etiquetas del Hub listan ocho idiomas; el soporte real de los demás no está verificado.
- Riesgo de alucinación no medido: no hay benchmarks publicados para esta release.
- Seguridad del runtime: la atestación acredita el flujo de trabajo que aprobó la lista de checksums, pero no el historial de construcción del ejecutable ni que sea seguro; el autor recomienda revisar script y código fuente antes de ejecutarlo.
- El archivado de la release contiene un script de arranque antiguo con valores por defecto distintos; debe mantenerse el servidor independiente junto con el lanzador.
- Licencia Apache 2.0 para los pesos y MIT para el runtime llama.cpp; deben respetarse ambas en uso comercial.
- Recursos: el repo ocupa 98,1 GB y la ejecución requiere RAM del sistema y VRAM combinadas, además de CUDA 12 y Linux x86-64.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aperfold/Thread-1-73B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/config.json
- Espacio Arena: https://huggingface.co/spaces/Aperfold/Thread-1-Arena
- Dataset de evaluación heredado: https://huggingface.co/datasets/Aperfold/MoA-Reasoning-Bench
- Flujo de trabajo de firma y verificación: https://github.com/mibuchik/tavi-api/actions/runs/52723242534
- Atestación del runtime: https://github.com/mibuchik/tavi-api/tree/8ebeb60b136724cb143d7d61eed9386e45679787/runtime
- Repositorio del runtime: https://github.com/mibuchik/tavi-api
- NOTICE.md: https://huggingface.co/Aperfold/Thread-1-73B-GGUF/blob/main/NOTICE.md
- SHA256SUMS.txt: https://huggingface.co/Aperfold/Thread-1-73B-GGUF/blob/main/SHA256SUMS.txt
- RUNTIME.sha256: https://huggingface.co/Aperfold/Thread-1-73B-GGUF/blob/main/RUNTIME.sha256
- Licencia: https://huggingface.co/Aperfold/Thread-1-73B-GGUF/blob/main/LICENSE
- Aviso de licencia de llama.cpp: https://huggingface.co/Aperfold/Thread-1-73B-GGUF/blob/main/LICENSE-llama.cpp
- Parche y pasos de construcción del runtime: https://huggingface.co/Aperfold/Thread-1-73B-GGUF/blob/main/runtime/README.md
- Resultados archivados de NaM v2: https://huggingface.co/Aperfold/Thread-1-73B-GGUF/blob/main/evaluations/nam-v2-2026-12-15/README.md
