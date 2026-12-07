# Gaym/MiniCPM5-15B-A2.5B-Consumer-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OpenBMB, con 15.002.556.640 parámetros totales y aproximadamente 2.500 millones de parámetros activos por token (según la nomenclatura A2.5B del identificador). El repositorio reseñado aquí, Gaym/MiniCPM5-15B-A2.5B-Consumer-GGUF, es una cuantización comunitaria en formato GGUF publicada por el usuario Gaym, pensada para ejecución en hardware de consumo, y distribuida bajo licencia Apache 2.0.

El problema que resuelve esta publicación es el de acercar un modelo MoE de 15B al hardware de gama media: ofrece dos artefactos calibrados por clase de memoria (uno para equipos con 8 GiB y otro para 16 GiB), con cuantizaciones IQ2_M y Q4_K_M respectivamente, y con mediciones de rendimiento publicadas sobre Apple M5 con memoria unificada y sobre NVIDIA A100 80GB PCIe. El modelo base subyace a tareas conversacionales y de razonamiento general, y la cuantización conserva la arquitectura MoE del original.

La relevancia de esta ficha radica en que documenta un caso práctico de despliegue local: el autor publica cifras de prefill y decodificación, consumo de memoria y margen frente a la capacidad nominal de cada clase de hardware, lo que permite estimar con datos reales si el modelo cabe en una GPU de consumo o en un equipo Apple Silicon. No obstante, la información disponible sobre el modelo base (idiomas, contexto, datos de entrenamiento, benchmarks) es muy limitada en el material proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según nomenclatura del modelo base; detalles de capas y atención no disponibles |
| Parametros totales | 15.002.556.640 (15,0 B) |
| Parametros activos | ~2.500 millones (por token, según identificador A2.5B) |
| Longitud de contexto | No disponible en la información proporcionada; las pruebas del autor cubren hasta 32K tokens |
| Tipos de cuantizacion | IQ2_M (artefacto 8gb.gguf) y Q4_K_M (artefacto 16gb.gguf) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM5-15B-A2.5B es un transformer con arquitectura Mixture of Experts: de los 15.002.556.640 parámetros totales, aproximadamente 2.500 millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La información proporcionada no detalla el número de expertos, el número de expertos activos por token, la dimensión oculta, el número de capas ni el mecanismo de atención empleado.

Tampoco se dispone de datos sobre el corpus de entrenamiento (número de tokens, composición, proporción de código, multilingüismo), ni sobre si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. La cuantización GGUF publicada por Gaym utiliza calibración con imatrix (según los tags del repositorio), lo que sugiere un proceso de cuantización con matriz de importancia para preservar la calidad en las cuantizaciones bajas (IQ2_M). El autor documenta que los ficheros se generaron con llama.cpp (commit 1579b02545274244eb159d204218d8dfab37baf0) y que las mediciones se realizaron con `llama-batched-bench`.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del repositorio y la naturaleza del modelo base apuntan a un uso orientado a diálogo multi-turno.
- Razonamiento general y respuesta a instrucciones: capacidades heredadas del modelo base, no verificadas con benchmarks en la información disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el artefacto puede servirse mediante APIs compatibles con el formato de endpoints habitual (por ejemplo, servidores OpenAI-compatible sobre llama.cpp).
- Ejecución local en hardware de consumo: los dos artefactos están dimensionados para clases de 8 GiB y 16 GiB de memoria.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en portátil Apple Silicon: con el artefacto Q4_K_M (9,12 GB) y un Mac con 16 GiB de memoria unificada, el modelo ofrece unos 52 tok/s de decodificación a 8K de contexto y unos 19,6 tok/s a 32K, suficiente para un chatbot de escritorio con contexto largo.
- Despliegue en GPU de consumo de 8 GiB: el artefacto IQ2_M (5,81 GB) permite ejecutar el modelo en una GPU con 8 GiB de VRAM; en A100 se midieron 159 tok/s de decodificación a 8K, y en M5 con memoria unificada 54,6 tok/s, lo que da una idea del orden de magnitud esperable en GPUs de gama media.
- Servicio de inferencia por lotes en servidor: en A100 80GB, el prefill alcanza ~4.730 tok/s a 8K y ~4.108 tok/s a 32K con el artefacto de 8 GiB, adecuado para tareas de resumen o clasificación de documentos largos donde prima el throughput de prefill.
- Procesamiento de documentos largos: las pruebas del autor cubren contextos de hasta 32K tokens con consumo de memoria de 6,49 GiB (8 GiB class) y 9,57 GiB (16 GiB class), lo que habilita analizar contratos, informes o hilos de correo extensos en local.
- Integración en pipelines con API compatible: gracias al tag "endpoints_compatible", puede exponerse mediante un servidor local compatible con la API de OpenAI y conectarse a herramientas existentes (clientes, orquestadores, frameworks de agentes) sin cambiar el código de integración.
- Prototipado e investigación en entornos con recursos limitados: al ser Apache 2.0 y ejecutable en 8-16 GiB, sirve para experimentar con arquitecturas MoE y evaluar técnicas de cuantización sin acceso a clústeres.
- Generación de código asistida en local: si el modelo base conserva capacidades de código (no confirmado en la información disponible), el artefacto Q4_K_M permitiría autocompletado y explicación de código en un IDE sin enviar datos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia para los dos artefactos:

| Hardware | Artefacto | Contexto | Prefill (tok/s, mediana) | Decode (tok/s, mediana) | Memoria pico |
|---|---|---|---|---|---|
| Apple M5, 24 GiB | 8gb.gguf (IQ2_M) | 8K | 838,90 | 54,60 | 5,78 GiB |
| Apple M5, 24 GiB | 8gb.gguf (IQ2_M) | 32K | 345,99 | 19,86 | 6,49 GiB |
| Apple M5, 24 GiB | 16gb.gguf (Q4_K_M) | 8K | 798,45 | 51,94 | 8,86 GiB |
| Apple M5, 24 GiB | 16gb.gguf (Q4_K_M) | 32K | 340,73 | 19,64 | 9,57 GiB |
| A100 80GB PCIe | 8gb.gguf (IQ2_M) | 8K | 4.730,28 | 159,30 | 6,13 GiB |
| A100 80GB PCIe | 8gb.gguf (IQ2_M) | 32K | 4.107,93 | 147,00 | 6,81 GiB |

Las cifras corresponden a `llama-batched-bench` con 5 rondas, 128 tokens de decodificación, caché K/V en f16 y todas las capas en GPU. El autor indica que las mediciones en CUDA pueden ocultar picos transitorios entre muestras.

## Requisitos de hardware

- VRAM/RAM estimada: 5,81 GB para IQ2_M (clase 8 GiB) y 9,12 GB para Q4_K_M (clase 16 GiB); añadir caché KV y buffers de cómputo (medidos: 5,78-6,81 GiB y 8,86-9,57 GiB de proceso, respectivamente).
- GPU recomendadas: NVIDIA A100 80GB PCIe verificada por el autor; cualquier GPU con al menos 8 GiB de VRAM para IQ2_M y 16 GiB para Q4_K_M.
- Apple Silicon: verificado en Apple M5 con 24 GiB de memoria unificada (working set recomendado de 20 GiB); un Mac con 16 GiB debería poder ejecutar Q4_K_M a 8K con margen ajustado.
- ¿Cabe en GPU de consumo? Sí: IQ2_M en GPUs de 8 GiB (RTX 3060 Ti, 4060, 3070) y Q4_K_M en GPUs de 16 GiB (RTX 4060 Ti 16GB, 4070 Ti Super, 4080, 4090).
- Opciones de despliegue: llama.cpp (runtime usado en las mediciones), Ollama, servidores compatibles con endpoints OpenAI; vLLM y TGI no confirmados para GGUF en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; en A100, ~159 tok/s de decodificación a 8K con IQ2_M; en M5, ~54,6 tok/s a 8K y ~19,9 tok/s a 32K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo orientativo, esta publicación se posiciona frente a otras cuantizaciones GGUF del mismo modelo base y frente a modelos densos de ~7-8B en cuanto a equilibrio entre tamaño en disco y calidad:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (IQ2_M, esta publicación) | 15,0 B totales / ~2,5 B activos | hasta 32K probados | Apache 2.0 | GGUF |
| MiniCPM5-15B-A2.5B (Q4_K_M, esta publicación) | 15,0 B totales / ~2,5 B activos | hasta 32K probados | Apache 2.0 | GGUF |
| Modelo base openbmb/MiniCPM5-15B-A2.5B | 15,0 B totales / ~2,5 B activos | no disponible | Apache 2.0 | safetensors |

## Limitaciones y advertencias

- La información sobre el modelo base es muy escasa: se desconocen idiomas soportados, longitud de contexto oficial, composición del dataset y proceso de alineación.
- No hay benchmarks de calidad publicados en la información disponible; no es posible afirmar su rendimiento en MMLU, HumanEval, GSM8K u otras tareas sin datos.
- La cuantización IQ2_M es agresiva (~3,1 bits por peso) y puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento y código; el autor no publica evaluaciones de calidad comparativas.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles; al no documentarse el corpus de entrenamiento, no se pueden evaluar sesgos de género, idioma o dominio.
- A 32K de contexto, el rendimiento cae notablemente (de ~54 a ~20 tok/s en M5) y el margen de memoria en la clase de 8 GiB queda por debajo del reservado asumido por el autor (1,51 GiB frente a 2,00 GiB), lo que puede provocar desbordamiento a memoria del sistema.
- Las mediciones en CUDA pueden ocultar picos transitorios de VRAM entre muestras; conviene validar en el hardware objetivo antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el comportamiento del artefacto; verificar la licencia del modelo base antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/Gaym/MiniCPM5-15B-A2.5B-Consumer-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- llama.cpp (runtime usado en las mediciones): https://github.com/ggml-org/llama.cpp
- OpenBMB: https://www.openbmb.org/
- Los resultados de búsqueda web proporcionados corresponden a un sitio de contactos ajeno al modelo y no se incluyen como enlaces relevantes.
