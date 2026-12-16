# ManniX-ITA/Qwen4-27B-A3B-Coder-GGUF

## Resumen

Qwen4-27B-A3B-Coder-GGUF es un repositorio de cuantizaciones GGUF publicadas por ManniX-ITA sobre el modelo Qwen4-27B-A3B-Coder, que a su vez deriva de Qwen4-35B-A3B (desarrollado por el equipo Qwen) tras eliminar 64 de los 256 expertos enrutados de cada capa, conservando 192. El resultado es un modelo MoE de aproximadamente 48,12 mil millones de parametros totales, con un subconjunto activo de 3B por token (de ahi la nomenclatura A3B), orientado a programacion y uso agéntico con llamadas a herramientas.

El repositorio ofrece tres cuantizaciones de llama.cpp con matriz de importancia (imatrix), una por clase de bits: IQ2_M (21,40 GB, 3,56 bits por peso), IQ3_M (24,25 GB, 4,03 bits por peso) e IQ4_XS (26,77 GB, 4,45 bits por peso). El modelo base esta pensado para tareas de generacion de codigo y agentes en ingles y chino, con licencia Apache 2.0. La relevancia de esta publicacion radica en que permite ejecutar un MoE de ~48B en hardware de consumo mediante cuantizacion agresiva, manteniendo las proyecciones de mezcla de flujo en 8 bits y la tabla de embeddings n-gram en 4 bits para preservar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura llama.cpp `qwen4exp`) con bloque MTP de borrador |
| Parametros totales | 48.116.926.336 (~48,12B) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | IQ2_M (3,56 bpw), IQ3_M (4,03 bpw), IQ4_XS (4,45 bpw); tabla n-gram en IQ4_NL, proyecciones `hc_*` en Q8_0, bloque MTP en Q4_K |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa en el modelo original; esta version podada retiene 192 expertos por capa (se eliminaron 64). El modelo incluye una tabla de embeddings n-gram de 20,48B de pesos en filas de 128, que permanece en 4 bits (IQ4_NL) en todas las cuantizaciones porque llama.cpp requiere filas multiplos de 256 para los tipos K e IQ. Las proyecciones de mezcla de flujo (`hc_*`) se mantienen en 8 bits (Q8_0) y el bloque MTP (decodificacion especulativa de borrador) en Q4_K, ya que no participa en la calibracion.

La cuantizacion se realizo con `llama-quantize` usando una matriz de importancia generada sobre una copia Q8_0 del modelo, con el corpus `AtomicChat/calib-corpora` (`builds/ornith-1.5-moe/calib_train.txt`, 4.819.828 tokens en 9.415 fragmentos de 512 tokens). La matriz tiene 632 entradas y se valido frente al modelo BF16 con una similitud coseno mediana de 0,99997 y una diferencia relativa mediana del 0,8%. Todos los expertos enrutados recibieron tokens (minimo 14,6M, mediana 23,6M por experto). No se ha ejecutado ningun benchmark sobre estos archivos GGUF; las cifras del modelo base corresponden a los pesos BF16.

## Capacidades

- Generacion de texto y codigo, con especializacion declarada en programacion y agentic coding.
- Razonamiento con modo de pensamiento (etiquetas think), activable o desactivable segun la configuracion de muestreo.
- Soporte de uso de herramientas y function calling, orientado a flujos agénticos.
- Razonamiento multi-paso para tareas de agente.
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Decodificacion especulativa mediante bloque MTP incluido en los pesos.
- Solo texto: el repositorio no incluye proyector de vision.

## Casos de uso

- Asistente de programacion en local: con ~3B parametros activos, el modelo puede autocompletar y generar codigo en estaciones de trabajo con GPU de consumo usando IQ4_XS (26,77 GB) o IQ2_M (21,40 GB) en equipos con 24-32 GB de VRAM.
- Agentes de codigo con llamadas a herramientas: el modelo esta podado para preservar el uso de herramientas y el razonamiento multi-paso, adecuado para pipelines donde el agente edita archivos, ejecuta comandos y consulta APIs.
- Integracion en CI/CD para revision de codigo: desplegado con `llama-server` y `--jinja`, puede servir peticiones de revision de diffs y generacion de pruebas dentro de un flujo automatizado.
- Atencion al cliente tecnica en ingles o chino: la ventana de contexto configurable (hasta 32.768 tokens en el ejemplo) permite conversaciones multi-turno con historial extenso.
- Generacion de documentacion y explicaciones de codigo: el modo de pensamiento permite respuestas razonadas sobre fragmentos de codigo y trazas de error.
- Prototipado de agentes en entornos sin GPU de centro de datos: las cuantizaciones IQ3_M e IQ2_M reducen el peso a 24,25 GB y 21,40 GB, facilitando pruebas en portatiles con GPU de 24 GB.
- Analisis de repositorios en chino e ingles: el soporte bilingue permite tareas de resumen y refactorizacion en proyectos con documentacion en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark sobre estos archivos GGUF y que las cifras del modelo base corresponden a los pesos BF16. Los unicos controles reportados son una prueba de cordura (tres preguntas factuales con pensamiento activado, superada 3/3 en los tres archivos) y una sonda de terminacion (cinco prompts cortos con pensamiento desactivado, superada 5/5). La clase de 1 bit no se publico porque el archivo IQ1_M fallo la sonda de terminacion (2 de 5).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21,4 GB para IQ2_M, 24,25 GB para IQ3_M y 26,77 GB para IQ4_XS, mas el espacio de contexto KV y overhead de llama.cpp.
- GPU recomendadas: A100 40/80 GB, H100, y GPUs de consumo con 24-32 GB como RTX 3090/4090 (IQ2_M e IQ3_M caben con margen ajustado; IQ4_XS requiere ~27 GB, por lo que en 24 GB habria que descargar capas a CPU con `-ngl`).
- Cabe en GPU de consumo: si, IQ2_M e IQ3_M en GPUs de 24 GB; IQ4_XS en GPUs de 32 GB o con descarga parcial de capas.
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, arquitectura `qwen4exp`; probado con b12386, commit c6c0ec6d5) mediante `llama-server`, `llama-cli` o `llama.cpp`; no se mencionan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El modelo activa ~3B parametros por token, lo que en teoria favorece el throughput frente a modelos densos de 27B, pero no hay mediciones publicadas para estos archivos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoria.

## Limitaciones y advertencias

- No se han ejecutado benchmarks sobre estos archivos GGUF; el rendimiento real tras la poda de 64 expertos y la cuantizacion es desconocido.
- La cuantizacion de 1 bit no esta publicada y la variante IQ1_M fallo la sonda de terminacion, lo que sugiere riesgo de degeneracion en cuantizaciones extremas.
- La matriz de importancia se genero con un corpus calibrado para la familia Qwen3.x, no para Qwen4; la plantilla de chat de Qwen4 difiere en la disposicion de bloques de pensamiento e instrucciones de herramientas, lo que puede afectar levemente la calibracion.
- Solo soporta ingles y chino; no hay capacidades multilingues en castellano.
- Solo texto: no incluye proyector de vision.
- La poda de expertos puede degradar tareas fuera del dominio de programacion y uso de herramientas, ya que los expertos se seleccionaron priorizando esas capacidades.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se reportan tasas de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una modificacion de Qwen4-35B-A3B y debe conservarse la atribucion al equipo Qwen.
- Requiere una build de llama.cpp con soporte para la arquitectura `qwen4exp`; versiones antiguas no cargaran los archivos.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Corpus de calibracion: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Herramienta de fusion y recetas: https://github.com/mann1x/omnimergekit
- Optimizador de modelos: https://github.com/mann1x/omk-model-optimizer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
