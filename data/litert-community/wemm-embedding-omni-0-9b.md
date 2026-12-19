# litert-community/WeMM-Embedding-Omni-0.9B

## Resumen

WeMM-Embedding-Omni-0.9B es un modelo de embeddings multimodales desarrollado por Tencent, del que esta ficha describe la conversión a LiteRT-LM del repositorio litert-community. Esta variante concreta, `WeMM-Embedding-Omni-0.9B_int8.litertlm`, empaqueta el modelo en un único archivo para el `EmbeddingEngine` de LiteRT-LM y transforma un texto en un vector de 1.024 dimensiones ya normalizado en L2. Está pensada para ejecución en dispositivo (CPU de Linux x86-64 y Android), no en servidor.

El modelo base es multimodal (texto, imagen, audio y vídeo), pero esta conversión solo conserva la torre de texto. La ventana de contexto se reduce de los 32.768 tokens del original a 512 tokens (incluido el framing), y no incluye las dimensiones Matryoshka reducidas (64 a 512) ni el procesamiento de conversaciones multi-turno.

Su relevancia radica en que permite ejecutar un encoder de embeddings de 0,9B en hardware modesto, incluidos móviles, con una fidelidad numérica muy alta frente al modelo original en float32 (coseno mínimo de 0,99993 en 34 textos de prueba).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de embeddings), basado en Qwen3.5-0.8B y Whisper-small según la licencia del modelo original |
| Parametros totales | 0,9B (según nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (incluido el framing); el original soporta hasta 32.768 |
| Tipos de cuantizacion | Tabla de embeddings en int8 (una escala por fila); transformer y capas fully connected en float32; sin cuantización de activaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con componentes de terceros: Qwen/Qwen3.5-0.8B y openai/whisper-small, ambos Apache-2.0) |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo único de 2.256.896.000 bytes |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que WeMM-Embedding-Omni-0.9B es un modelo multimodal de embeddings que produce representaciones de 1.024 dimensiones y que el modelo original admite hasta 32.768 tokens de contexto y dimensiones Matryoshka de 64 a 512.

Esta conversión concreta se generó con la herramienta `hf-to-litertlm` (`scripts/convert_encoder.py`) a partir de `tencent/WeMM-Embedding-Omni-0.9B` en la revisión `aa2036093999`, y posteriormente se externalizaron los pesos de los dos grafos mediante `tools/externalize`. La tabla de embeddings del tokenizador se cuantizó a int8 con una escala por fila, mientras que el transformer se mantuvo en float32. No se cuantizan activaciones.

## Capacidades

- Generación de embeddings de texto: transforma un texto en un vector de 1.024 dimensiones ya normalizado en L2 (norma ≈ 1).
- Similitud semántica: los vectores se comparan mediante similitud coseno.
- Soporte de instrucciones: acepta un texto con instrucción anteponiendo la instrucción, un salto de línea y el texto, recortado en conjunto.
- Procesamiento de un solo texto por llamada y un solo turno (sin conversaciones multi-turno).
- Sin capacidades multimodales en esta variante: no procesa imagen, audio ni vídeo (el modelo original sí).
- Sin dimensiones Matryoshka reducidas (64 a 512) en este archivo.
- Sin tool calling, agentes ni razonamiento multi-paso (es un modelo de feature-extraction).

## Casos de uso

- Búsqueda semántica en dispositivo: indexar documentos o notas en un móvil Android y recuperar por similitud coseno sin enviar datos a la nube, gracias a la ejecución en CPU con LiteRT-LM.
- Clasificación de texto por proximidad a prototipos: calcular embeddings de etiquetas y comparar con el embedding de la consulta para clasificar reseñas o tickets.
- Deduplicación y agrupación de textos: generar embeddings de un corpus corto (≤512 tokens) y aplicar clustering o detección de duplicados por coseno.
- Filtrado de contenido en el borde: detectar textos similares a patrones conocidos (spam, abuso) directamente en el dispositivo.
- Recomendación de contenidos breves: embeber titulares, descripciones o consultas de usuario y recomendar ítems por vecindad semántica.
- RAG ligero en aplicaciones móviles: embeber fragmentos de hasta 512 tokens y consultas para recuperar contexto en asistentes locales sin conexión.
- Enrutamiento de consultas: embeber la consulta y decidir a qué módulo o base de conocimiento dirigirla según la similitud con ejemplos de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una verificación de fidelidad numérica frente al modelo original en float32 sobre 34 textos de prueba:

| Entorno | Textos dentro de los límites | Coseno mínimo |
|---|---|---|
| Linux CPU, LiteRT-LM 0.20.1 (Python) | 34 / 34 | 0,99993 |
| Linux CPU, LiteRT-LM 0.18.0 (Python) | 34 / 34 | 0,99993 |
| Samsung Galaxy S26, CPU, LiteRT-LM 0.18.0 (Android) | 34 / 34 | 0,99993 |

Límites por texto: coseno ≥ 0,999, diferencia absoluta máxima ≤ 0,05, diferencia L2 relativa ≤ 0,045.

## Requisitos de hardware

- Tamaño del archivo: 2.256.896.000 bytes (≈2,1 GiB), con tabla de embeddings int8 y transformer en float32.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el archivo completo ocupa unos 2,1 GiB, por lo que se requiere al menos esa cantidad de memoria disponible.
- GPU recomendadas: no disponible; la model card solo documenta ejecución en CPU.
- Cabe en hardware de consumo: sí, se ha probado en CPU de Linux x86-64 y en CPU de un Samsung Galaxy S26 (Android).
- Opciones de despliegue: LiteRT-LM (Python en escritorio y Android), mediante `litert_lm.embedding_engine.EmbeddingEngine` con `Backend.CPU(thread_count=...)`.
- Latencia y throughput: no disponibles; la model card indica que el rendimiento "sigue ajustándose".
- Nota: no se realizó ninguna ejecución con GPU en Android para este archivo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de embeddings.

## Limitaciones y advertencias

- Solo texto: no procesa imagen, audio ni vídeo, a diferencia del modelo original.
- Contexto limitado a 512 tokens (incluido el framing); textos más largos se rechazan con error. El original admite hasta 32.768.
- Una sola entrada por llamada y un solo turno; no soporta conversaciones.
- Sin dimensiones Matryoshka reducidas (64 a 512).
- Textos vacíos o que contengan tokens de control del modelo requieren usar `wemm_input` de `scripts/convert_encoder.py` para construir la entrada correctamente.
- Debe mantenerse `normalize=False` e `insert_special_tokens=True`; el vector devuelto ya está normalizado en L2.
- El texto debe pasarse recortado de espacios al inicio y al final.
- No se ha probado ejecución con GPU en Android.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada (es un modelo de embeddings, no generativo).
- Licencia Apache-2.0 con componentes de terceros (Qwen/Qwen3.5-0.8B y openai/whisper-small, ambos Apache-2.0); el archivo `LICENSE` se copia sin cambios desde el repositorio original.
- Fecha de creación del repositorio: 2026-12-15; descargas: 20; likes: 0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/WeMM-Embedding-Omni-0.9B
- Modelo base original: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Herramienta de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Documentación del conversor de encoder: https://github.com/john-rocky/hf-to-litertlm/blob/main/encoder_work/README.md
- Herramienta de externalización de pesos: https://github.com/john-rocky/hf-to-litertlm/tree/main/tools/externalize
- Componente Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Componente Whisper-small: https://huggingface.co/openai/whisper-small
