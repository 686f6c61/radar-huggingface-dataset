# 3MPER0RR/Muse-Glimmer-1.5-30B-BF16-GGUF-Q8_0-3MPER0RR-Abliterated-Kimi-K3

## Resumen
Muse Glimmer 1.5 30B es un modelo de lenguaje multimodal de tipo transformer denso con 52 capas de decodificador, capaz de procesar texto, imagenes y video y generar texto. La model card identifica como base original a meta-models/Muse-Glimmer-1.5-30B y como checkpoint intermedio a OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, sobre el que este repositorio aplica tecnicas de abliteration y destilacion a partir de Kimi K3.

Esta publicacion concreta, firmada por 3MPER0RR, distribuye pesos en BF16 y cuantizacion Q8_0 en formato GGUF, pensados para inferencia local con llama.cpp u otros runtimes compatibles con GGUF, ademas de los ficheros safetensors de transformers. El pipeline declarado es image-text-to-text y la ventana de contexto anunciada es de hasta 1M de tokens, aunque para este checkpoint derivado no se documenta de forma independiente el procedimiento de extension de contexto.

Su relevancia radica en combinar una arquitectura de 52 capas con modalidades de imagen y video, un contexto muy amplio declarado y un ajuste orientado a reducir rechazos (uncensored/abliterated). No obstante, el repositorio no aporta evaluaciones de benchmarks ni documentacion detallada del proceso de destilacion o abliteration, por lo que las afirmaciones de la model card deben tratarse como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura declarada "MuseGlimmer"), 52 capas de decodificador |
| Parametros totales | 30B segun la nomenclatura del modelo; recuento no verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M de tokens (segun model card) |
| Tipos de cuantizacion | BF16, 16bit, 8bit, Q8_0 (GGUF); safetensors en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (BF16 y Q8_0) |
| Modalidades de entrada | Texto, imagenes y video |
| Modalidad de salida | Texto |
| Proyector de vision | mmproj en BF16 (GGUF, 3.58 GiB) |
| Tamano del repositorio | 152.5 GB |
| Biblioteca | transformers |

## Arquitectura y entrenamiento
La arquitectura declarada es MuseGlimmer, un transformer denso de 52 capas de decodificador con soporte multimodal: recibe texto, imagenes y video y produce texto. La model card no detalla el numero de dimensiones de las capas, el mecanismo de atencion ni la presencia de innovaciones concretas como atencion lineal o decodificacion especulativa.

En cuanto al entrenamiento, este checkpoint parte de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, derivado a su vez del base original, y aplica destilacion a partir de un dataset de 3.918 registros locales (5.178 mensajes de asistente, de los cuales se retienen 5.142, el 99,30%) generado con Kimi K3 como profesor, con una longitud maxima de secuencia de 6.144 tokens. Tambien se indica abliteration para reducir los rechazos del modelo. Precisamente porque el ajuste se hizo sobre secuencias de hasta 6.144 tokens, la capacidad efectiva de contexto largo (anunciada en 1M) no esta respaldada por este proceso de ajuste. No se documenta el numero de tokens de preentrenamiento original, la composicion del dataset de base ni si se empleo RLHF o DPO.

## Capacidades
- Generacion de texto en modo conversacional, segun el tag "conversational".
- Procesamiento multimodal de entrada: texto, imagenes y video, con salida exclusivamente de texto.
- Dependencia multilingue: no se especifica el conjunto de idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; los tags del dataset sugieren datos de destilacion conversacional, no agentes.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidad orientada a menores restricciones de contenido (tags "uncensored" y "abliteration"), sin garantia documentada de su alcance.

## Casos de uso
- Analisis de imagenes en linea de produccion: el modelo acepta entradas de imagen y texto, por lo que puede describir capturas, extraer texto visible o responder preguntas sobre diagramas; la eleccion de Q8_0 en GGUF permite ejecutarlo en hardware local con llama.cpp.
- Revision de fotogramas o clips de video: al admitir video como modalidad de entrada, puede resumir escenas o detectar eventos concretos, integrable en un pipeline que extraiga frames y consulte al modelo en lotes.
- Asistente conversacional de dominio abierto con bajo filtrado: los tags uncensored y conversational indican un ajuste para reducir rechazos; adecuado en entornos internos donde se quiere evitar bloqueos por politicas excesivas, con revision posterior obligatoria.
- Prototipado de modelos destilados de un profesor mayor (Kimi K3): el dataset del repo (3.918 registros, 5.142 respuestas) sirve como referencia para reproducir el proceso de destilacion o evaluar su efecto.
- Inferencia cuantizada en equipos con memoria limitada: las variantes Q8_0 en dos shards de unos 15 y 14 GiB permiten cargar el modelo en GPUs de 24-32 GB con el proyector de vision de 3,58 GiB aparte.
- Investigacion sobre abliteration: este repositorio permite comparar el comportamiento del base y su variante sin rechazos, evaluando el impacto en calidad de respuesta y alucinaciones.
- Generacion de texto general con contexto moderado (hasta 6.144 tokens, el maximo usado en destilacion), como redaccion asistida o resumen de documentos cortos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (inferencia): no disponible de forma oficial; el repositorio advierte explicitamente que no se infiera tamano de pesos ni VRAM a partir del recuento de parametros. Como referencia de los ficheros publicados, los GGUF Q8_0 pesan unos 15 y 14 GiB, los BF16 unos 37 GiB y 14,8 GiB, y el proyector de vision 3,58 GiB.
- GPU recomendadas: no disponible. Por el tamano de los ficheros Q8_0, un entorno con 32 GB o mas de VRAM o memoria unificada permitiria cargarlos sin offloading agresivo.
- Cabida en GPU de consumo: no verificable sin inferir; las variantes Q8_0 rondan 29 GiB totales en dos shards, por lo que una RTX 4090 (24 GB) requeriria offloading parcial en CPU.
- Opciones de despliegue: llama.cpp y derivados (formato GGUF), transformers con safetensors, y text-generation-inference segun tags; vLLM, Ollama y TGI no se confirman explicitamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3MPER0RR/Muse-Glimmer-1.5-30B-BF16-GGUF-Q8_0-3MPER0RR-Abliterated-Kimi-K3 | 30B segun nombre (no verificado) | Hasta 1M (segun model card) | Texto, imagen y video | Apache 2.0 | Repo HF con safetensors y GGUF |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B segun nombre | No disponible | No disponible | No disponible | Base de este checkpoint |
| meta-models/Muse-Glimmer-1.5-30B | 30B segun nombre | Hasta 1M (segun model card) | Texto, imagen y video | Apache 2.0 segun model card | Modelo base original |

No se identifican en la informacion disponible otros modelos comparables de la misma categoria con datos verificables; no se dispone de resultados de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias
- Sesgos: no hay evaluacion publicada de sesgos para este checkpoint ni para su base.
- Riesgo de alucinacion: no se aportan metricas; el ajuste uncensored/abliterated puede incrementar la probabilidad de respuestas inseguras o no contrastadas.
- Contexto efectivo: la ventana anunciada de 1M tokens no esta respaldada por el ajuste de destilacion, que uso un maximo de 6.144 tokens; el comportamiento mas alla de ese limite es desconocido.
- Idiomas: no se documentan idiomas soportados; la calidad multilingue no esta garantizada.
- Licencia: se declara Apache 2.0, pero el dataset derivado de Kimi K3 tiene licencia "other", lo que puede imponer restricciones adicionales al uso comercial de los pesos destilados.
- Verificacion: el tamano del repo (152,5 GB) y el recuento de parametros no estan verificados; la model card advierte de no inferir VRAM a partir de ellos.
- Produccion: sin benchmarks, sin documentacion del procedimiento de abliteration y con 0 descargas en el momento del registro, la recomendacion es validacion exhaustiva antes de uso en entornos reales.
- Duplicidad de ficheros: la tabla de GGUF Q8_0 lista el mismo nombre de fichero en los shards 0-1 y 0-2, lo que obliga a verificar integridad y nombres reales antes de descargar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/3MPER0RR/Muse-Glimmer-1.5-30B-BF16-GGUF-Q8_0-3MPER0RR-Abliterated-Kimi-K3
- Modelo base intermedio: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de destilacion: https://huggingface.co/datasets/r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation
