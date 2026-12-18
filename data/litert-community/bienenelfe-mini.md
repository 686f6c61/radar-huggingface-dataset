# litert-community/Bienenelfe-Mini

## Resumen

Bienenelfe-Mini LiteRT-LM es una conversión cuantizada del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por la comunidad litert-community para su uso con el runtime LiteRT-LM de Google AI Edge. Se trata de un modelo de tipo Mixture-of-Experts (MoE) orientado a la generación de texto en alemán e inglés, distribuido en dos variantes de cuantización (int8 e int4) empaquetadas en el formato `.litertlm` para ejecución en CPU o GPU (vía WebGPU) en equipos de escritorio.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware local sin necesidad de infraestructura de servidor, aunque con restricciones importantes: la ventana de contexto efectiva se reduce a 2.048 tokens (frente a los 262.144 nativos del modelo original) y el autor declara explícitamente que el modelo está destinado solo a investigación sobre modelos de lenguaje, no a productos ni despliegues comerciales.

El repositorio ocupa 20,6 GB y contiene los archivos `Bienenelfe-Mini_int8.litertlm` (12,50 GB) y `Bienenelfe-Mini_int4.litertlm` (8,15 GB), verificados con `litert-lm` 0.20.1 en CPU Linux x86-64 y GPU Apple M4 Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con expertos enrutados y expertos compartidos; grafo LiteRT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens en esta conversión (contexto nativo del modelo original: 262.144 tokens) |
| Tipos de cuantizacion | int8 (expertos enrutados por canal, resto int8, routers/norms/embeddings sin cuantizar) e int4 (expertos enrutados en bloques de 32) |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); el modelo base original se almacena mayoritariamente en FP8 |

## Arquitectura y entrenamiento

El modelo base Aleph-Alpha/Bienenelfe-Mini emplea una arquitectura Mixture-of-Experts. En esta conversión, los expertos enrutados se ejecutan mediante la operación `moe` de LiteRT: en el archivo int8 con pesos int8 por canal, y en el archivo int4 con pesos int4 en bloques de 32. Las proyecciones de atención, los expertos compartidos y la cabeza de salida están cuantizados a int8 en ambos archivos, mientras que los routers, las capas de normalización y los embeddings permanecen sin cuantizar.

Los pesos int8 de las proyecciones de atención, expertos compartidos y cabeza de salida (1.051 tensores) se almacenan en una sección separada del archivo, fuera del grafo, mientras que los expertos enrutados permanecen dentro del grafo porque una versión con ellos fuera no arrancaba en la GPU de Apple M4 Max. El grafo se construyó a partir de la revisión `ac68e8c826de5646c44fd1f5e1ecb5e02bb6781f` del modelo original. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Una innovación destacable de esta conversión es el control del modo de razonamiento: en el original está activado por defecto, pero aquí está desactivado y se activa pasando `extra_context={"reasoning_effort": "high"}` a `create_conversation`, momento en el que la respuesta comienza con el razonamiento entre etiquetas think.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento de un solo turno o multiturno dentro del límite de 2.048 tokens compartidos entre conversación y respuesta.
- Modo de razonamiento opcional (desactivado por defecto; se activa con `reasoning_effort: high`).
- Ejecución en CPU (Linux x86-64 verificado) y en GPU mediante WebGPU (Apple M4 Max verificado).
- Decodificación greedy con `top_k=1` verificada en los ejemplos de la model card.
- Soporte de tool calling: no probado con estos archivos.
- Capacidades multilingües limitadas a alemán e inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre cuantización de modelos MoE: los archivos permiten comparar el comportamiento de int8 frente a int4 respecto a los pesos originales en PyTorch, con métricas de coincidencia de tokens y acierto en preguntas cortas.
- Asistente conversacional local en alemán o inglés: el modelo puede gestionar diálogos multiturno breves (hasta 2.048 tokens compartidos) en equipos de escritorio con CPU o GPU WebGPU, sin conexión a servicios en la nube.
- Evaluación de runtimes on-device: sirve para validar el funcionamiento de LiteRT-LM 0.20.1 en distintas plataformas (Linux x86-64, macOS con Apple Silicon) y medir consumo de memoria (12,4 GB RSS en CPU con int8; 17 GB en GPU con int8; 12,6 GB en GPU con int4).
- Pruebas de razonamiento con modo thinking: activando `reasoning_effort: high` se puede estudiar el comportamiento del modelo cuando genera cadenas de razonamiento antes de responder.
- Prototipado de aplicaciones de chat en alemán: con respuestas cortas y preguntas de aritmética, hechos o razonamiento, el modelo acierta 31/60 (int8) y 32/60 (int4) en el conjunto de prueba de la model card.
- Benchmarking de cuantización en producción simulada: útil para decidir entre int8 (mejor fidelidad en respuestas largas) e int4 (menor huella de memoria) antes de invertir en infraestructura.

## Benchmarks y rendimiento

Los datos disponibles provienen de comprobaciones realizadas por el autor de la conversión, no de benchmarks estándar completos. Se comparan los archivos con los pesos originales en PyTorch (bf16, CPU), con razonamiento desactivado y decodificación greedy.

Coincidencia de los primeros 32 tokens de respuesta en cuatro prompts (dos en inglés, dos en alemán):

| Comprobación | Archivo int8 | Archivo int4 |
|---|---:|---:|
| Siguiente token idéntico dado el texto original | 119 / 128 | 109 / 128 |
| Respuesta libre, tokens idénticos en la misma posición | 68 / 128 | 36 / 128 |

Sesenta preguntas cortas (30 en inglés, 30 en alemán: aritmética, hechos, razonamiento), pidiendo solo un número o una letra de opción:

| Comprobación | Original | Archivo int8 | Archivo int4 |
|---|---:|---:|---:|
| Aciertos contando respuestas que copian toda la opción | 30 / 60 | 31 / 60 | 32 / 60 |
| Aciertos solo en el formato solicitado | 12 / 60 | 20 / 60 | 15 / 60 |

El archivo int8 dio la misma respuesta que el original en 34 de las 60 preguntas y el int4 en 41, incluyendo respuestas incorrectas compartidas. El autor advierte que estos conjuntos son pequeños y que no se ejecutó ningún benchmark completo. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 12,4 GB de RSS en CPU con int8 y 8,1 GB con int4; hasta 17 GB de memoria en GPU con int8 y 12,6 GB con int4 (medido en Apple M4 Max).
- GPU verificadas: Apple M4 Max (macOS 27.0) mediante WebGPU. Otras GPU no han sido probadas; si falla, se recomienda usar CPU.
- CPU verificadas: Linux x86-64.
- Cabe en GPU de consumo: sí, en Apple M4 Max con 17 GB (int8) o 12,6 GB (int4); no se ha verificado en RTX 4090, A100, H100 ni otras.
- Teléfonos: no probado; los archivos de 8,15 y 12,50 GB lo hacen inviable en la mayoría de dispositivos móviles.
- Opciones de despliegue: `litert-lm` 0.20.1 (Python 3.10 o superior, verificado con 3.12) con backend CPU o GPU (WebGPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que la velocidad aún se está ajustando.
- Caché: en CPU, la primera ejecución escribe una caché de 0,53 GB junto al archivo.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas de la misma categoría. El modelo base Aleph-Alpha/Bienenelfe-Mini es la referencia directa, pero no se han incluido en la información sus especificaciones completas (parámetros, benchmarks, requisitos) más allá del contexto nativo de 262.144 tokens y el almacenamiento mayoritario en FP8. No disponible.

## Limitaciones y advertencias

- Contexto reducido: la ventana efectiva es de 2.048 tokens compartidos entre conversación y respuesta, frente a los 262.144 tokens del modelo original. Un mensaje más largo se rechaza con "Input token ids are too long", y el siguiente mensaje de esa conversación también falla; es necesario iniciar una conversación nueva.
- Tool calling no probado con estos archivos.
- GPU solo verificada en Apple M4 Max con respuestas cortas; en otras GPU puede fallar y conviene usar CPU.
- Teléfonos no probados; el tamaño de los archivos (8,15 y 12,50 GB) lo desaconseja.
- Licencia Apache 2.0, pero el autor del modelo base declara que está destinado solo a investigación sobre modelos de lenguaje, no a productos ni a ningún otro despliegue. Esta restricción debe respetarse aunque la licencia permita uso comercial.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; los conjuntos de prueba son pequeños (60 preguntas) y no se ejecutó ningún benchmark completo.
- Sesgos conocidos: no disponibles.
- Idiomas limitados a alemán e inglés; no se garantiza el rendimiento en otros idiomas.
- La cuantización int4 pierde fidelidad en respuestas largas (36/128 tokens idénticos en respuesta libre frente a 68/128 en int8); el autor recomienda empezar con int8.
- La velocidad de inferencia aún se está optimizando, por lo que el rendimiento en producción puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Bienenelfe-Mini
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Archivo int8: https://huggingface.co/litert-community/Bienenelfe-Mini/blob/main/Bienenelfe-Mini_int8.litertlm
- Archivo int4: https://huggingface.co/litert-community/Bienenelfe-Mini/blob/main/Bienenelfe-Mini_int4.litertlm
