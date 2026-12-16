# litert-community/WeMM-Embedding-Omni-0.9B

## Resumen

WeMM-Embedding-Omni-0.9B es un modelo de embeddings multimodales desarrollado por Tencent, del que esta ficha describe la conversión a LiteRT-LM publicada por la comunidad litert-community. El modelo original genera representaciones vectoriales densas de 1.024 dimensiones a partir de entradas de texto, imagen, audio y vídeo; la versión LiteRT-LM que se documenta aquí es únicamente de texto y está empaquetada en un único archivo `.litertlm` para su uso con el `EmbeddingEngine` de LiteRT-LM en dispositivos móviles y CPU.

La relevancia de esta conversión es su orientación a inferencia local en Android: el archivo está verificado en un Samsung Galaxy S26 (CPU, LiteRT-LM 0.18.0) y en Linux x86-64, con una fidelidad respecto al modelo original de 0,99993 de similitud coseno mínima en 34 textos de prueba. El archivo ocupa 2.256.896.000 bytes y combina una tabla de embeddings en int8 con el resto de pesos en float32.

Se trata, por tanto, de una variante de despliegue y no de un modelo nuevo: la arquitectura, los datos de entrenamiento y las capacidades multimodales pertenecen al modelo base de Tencent, mientras que esta ficha se centra en las restricciones y el rendimiento del artefacto LiteRT-LM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base de Tencent, tipo transformer de embeddings) |
| Parámetros totales | 0,9B (según el nombre del modelo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en este archivo LiteRT-LM (el modelo original admite hasta 32.768) |
| Tipos de cuantización | Tabla de embeddings en int8 (una escala por fila); transformer y capas fully connected en float32; sin cuantización de activaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con componentes de terceros: Qwen/Qwen3.5-0.8B y openai/whisper-small, ambos Apache-2.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM), con pesos en secciones TFLiteWeights |
| Dimensión del embedding | 1.024 |
| Librería | litert-lm |
| Pipeline | feature-extraction |
| Tamaño del archivo | 2.256.896.000 bytes |
| SHA-256 | `02900dcc8cf7cb3480ff9f55be4d8033e3cc395dcb15aaff85dab412f29693f0` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ni su proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de conversión: el archivo se generó con la herramienta `hf-to-litertlm` (`scripts/convert_encoder.py`) a partir de `tencent/WeMM-Embedding-Omni-0.9B` en la revisión `aa2036093999`, y posteriormente los pesos se extrajeron de los dos grafos mediante `tools/externalize`.

El artefacto resultante mantiene la tabla de embeddings en int8 con una escala por fila y el transformer completo, incluidas todas las capas fully connected, en float32. No se cuantizan activaciones. El modelo original es multimodal (texto, imagen, audio y vídeo) y soporta dimensiones Matryoshka de 64 a 512, pero esta conversión solo conserva la rama de texto y la dimensión completa de 1.024.

## Capacidades

- Generación de embeddings de texto de 1.024 dimensiones, ya normalizados L2 (norma aproximada de 1), comparables mediante similitud coseno.
- Procesamiento de un único texto por llamada, en un solo turno.
- Soporte de instrucciones: se pasa la instrucción, un salto de línea y el texto, recortado en conjunto.
- Framing de turno del modelo insertado automáticamente con `insert_special_tokens=True`.
- Sin capacidades multimodales en este archivo: no procesa imágenes, audio ni vídeo.
- Sin soporte de conversaciones multi-turno.
- Sin dimensiones Matryoshka reducidas (64 a 512) en este archivo.
- Sin tool calling ni razonamiento multi-paso (es un modelo de extracción de características, no generativo).

## Casos de uso

- Búsqueda semántica local en Android: el archivo se ejecuta en CPU de un Samsung Galaxy S26 con LiteRT-LM 0.18.0, lo que permite indexar y consultar documentos en el dispositivo sin enviar texto a un servidor.
- Clasificación y agrupamiento de textos en el borde: los vectores de 1.024 dimensiones normalizados permiten calcular similitud coseno para clustering o detección de duplicados en aplicaciones móviles offline.
- Filtrado de contenido en tiempo real: al aceptar textos de hasta 512 tokens y devolver un vector en una sola llamada, encaja en pipelines de moderación o etiquetado donde la latencia y la privacidad son críticas.
- Recuperación aumentada (RAG) en dispositivos con recursos limitados: la ventana de 512 tokens cubre fragmentos de documento típicos, y el formato `.litertlm` evita dependencias de servidores GPU.
- Sistemas de recomendación basados en texto: la representación densa de 1.024 dimensiones sirve para calcular afinidad entre consultas y catálogos de artículos o noticias.
- Deduplicación y normalización de bases de datos: el modelo admite entradas con instrucción más texto, lo que permite generar embeddings condicionados por tarea (por ejemplo, "resume este título") para comparar registros.
- Evaluación de similitud entre consultas de usuario y FAQs: con `normalize=False` y `insert_special_tokens=True`, el vector ya sale normalizado y listo para un ranking por coseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica de calidad documentada es la fidelidad de la conversión frente al modelo original en float32:

| Entorno | Textos dentro de los límites | Similitud coseno mínima |
|---|---|---|
| Samsung Galaxy S26, CPU, LiteRT-LM 0.18.0 (Android) | 34 / 34 | 0,99993 |
| Linux CPU, LiteRT-LM 0.18.0 (Python) | 34 / 34 | 0,99993 |

Los límites por texto son: coseno ≥ 0,999, diferencia absoluta máxima ≤ 0,05 y diferencia L2 relativa ≤ 0,045. No se proporcionan cifras de latencia ni throughput; la model card indica que la velocidad "sigue ajustándose".

## Requisitos de hardware

- VRAM/RAM estimada: el archivo pesa 2,26 GB; al mantener el transformer en float32, la memoria en ejecución será del orden de varios GB, aunque no se publica una cifra exacta.
- GPU recomendadas: no se documenta ninguna; las pruebas se hicieron en CPU.
- Cabe en GPU de consumo: no hay datos de ejecución en GPU; el único intento documentado en Android GPU (con `litert_lm_advanced_main` en un Pixel 8a) provocó un SIGSEGV al construir el motor GPU para archivos con pesos en secciones TFLiteWeights (LiteRT-LM#3986).
- Despliegue: LiteRT-LM 0.18.0 en Android (CPU) y en Linux x86-64 (Python, `EmbeddingEngine` con `Backend.CPU`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.litertlm` es específico de LiteRT-LM.
- Latencia y throughput: no disponibles; la model card señala que el rendimiento se está optimizando.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B (LiteRT-LM, esta ficha) | 0,9B | 512 tokens | Solo texto | Apache-2.0 | `.litertlm` |
| tencent/WeMM-Embedding-Omni-0.9B (original) | 0,9B | 32.768 tokens | Texto, imagen, audio, vídeo | Apache-2.0 | Pesos originales (no especificado) |
| Alternativas de embeddings de ~1B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al derivar de un modelo base de Tencent con componentes de Qwen y Whisper, hereda los sesgos de sus datos de entrenamiento, no detallados.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en textos fuera de dominio; no hay evaluación de robustez publicada.
- Límite de contexto: cualquier texto de más de 512 tokens, incluyendo el framing, se rechaza con error; el modelo original admite hasta 32.768.
- Entradas especiales: un texto vacío o que contenga tokens de control del modelo requiere usar `wemm_input` de `scripts/convert_encoder.py` en hf-to-litertlm, pasando la cadena y el valor de `insert_special_tokens` que devuelve.
- Una sola entrada por llamada y un solo turno; no hay soporte de conversaciones ni de dimensiones Matryoshka reducidas.
- Sin multimodalidad: aunque el modelo base procesa imagen, audio y vídeo, este archivo solo acepta texto.
- Ejecución en GPU Android no verificada y con un fallo conocido (SIGSEGV en Pixel 8a, LiteRT-LM#3986) para archivos con pesos en secciones TFLiteWeights.
- Licencia: Apache-2.0 para el modelo y para los componentes de terceros listados (Qwen/Qwen3.5-0.8B y openai/whisper-small), lo que permite uso comercial; el archivo `LICENSE` del repositorio original se copia sin cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 15 de diciembre de 2026; se trata de una conversión comunitaria reciente y poco validada fuera de las pruebas del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/WeMM-Embedding-Omni-0.9B
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Guía de conversión de encoders: https://github.com/john-rocky/hf-to-litertlm/blob/main/encoder_work/README.md
- Herramienta de externalización de pesos: https://github.com/john-rocky/hf-to-litertlm/tree/main/tools/externalize
- Issue de LiteRT-LM sobre el fallo en GPU Android: https://github.com/google-ai-edge/LiteRT-LM/issues/3986
- Componente Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Componente openai/whisper-small: https://huggingface.co/openai/whisper-small
