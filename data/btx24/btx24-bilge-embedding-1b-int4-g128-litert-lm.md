# BTX24/BTX24-Bilge-Embedding-1B-INT4-G128-LiteRT-LM

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G128-LiteRT-LM es una conversión cuantizada del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y transformado de forma independiente por BTX24. El modelo mantiene la tarea de extracción de características (feature-extraction) y produce vectores densos de 2048 dimensiones para búsqueda semántica, con especial orientación al turco y soporte secundario de inglés. La conversión comprime los pesos a INT4 con bloques de 128 elementos (G128) y los empaqueta en el formato LiteRT-LM, pensado para inferencia en dispositivo (on-device) en Android.

El objetivo declarado es permitir búsqueda semántica en turco completamente offline en teléfonos: tokenizador, tabla de vocabulario y codificador bidireccional quedan contenidos en un único archivo de 630,40 MiB. No se aplicó fine-tuning sobre el modelo base; se trata exclusivamente de una transformación de cuantización y formato. La relevancia actual reside en la viabilidad de ejecutar un encoder de 1B parámetros en hardware móvil sin conexión, algo poco habitual en modelos de embeddings de este tamaño.

El paquete incluye artefactos de verificación (vectores esperados, entradas de prueba y un C API de ejemplo para Android NDK) y declara una licencia propia, bilge-community-1.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador transformer bidireccional (encoder de embeddings) |
| Parametros totales | no disponible (modelo base de 1B, segun el nombre del ID) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | limite de prueba movil de 128 tokens (documentos mas largos deben dividirse) |
| Tipos de cuantizacion | INT4 con bloques G128 (unica variante incluida) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | .litertlm (LiteRT-LM), con tokenizador y vocabulario embebidos |
| Dimension del vector | 2048 |
| Tamano del archivo | 630,40 MiB |
| Libreria | litert-lm (requiere LiteRT-LM 0.20.1 y soporte de tokenizer HF) |
| Modelo base | BILGEM-AI/Bilge-embedding-1B (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo es una conversión del encoder de embeddings Bilge-embedding-1B de TÜBİTAK BİLGEM, un transformer bidireccional orientado a producir representaciones de frase y documento. BTX24 no aporta entrenamiento ni ajuste fino: la model card indica explicitamente que no se realizó fine-tuning. El trabajo consiste en cuantizar los pesos a INT4 en bloques de 128 elementos y convertirlos al formato LiteRT-LM, empaquetando tokenizador, tabla de vocabulario y codificador en un solo archivo.

La innovación técnica es de despliegue más que de modelado: la compresión INT4-G128 con soporte de bloques en el runtime permite reducir el espacio a 630,40 MiB manteniendo alta fidelidad respecto al original. Según la comparación del autor, G128 obtuvo la mejor puntuación TQuAD nDCG@10 entre cuatro variantes INT4 (86,2725 frente a 86,4782 en BF16 sobre 892 consultas). En la verificación de esta conversión, la similitud coseno media respecto a BF16 es de 0,971362 y respecto a la referencia G128 de 0,997943. No se detallan datos de entrenamiento (número de tokens, composición del corpus, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de embeddings de texto: cada entrada produce un vector de 2048 dimensiones, normalizable para similitud por producto interno.
- Búsqueda semántica y recuperación densa: diseñado para emparejar consultas con documentos mediante vecinos más cercanos.
- Extracción de características (feature-extraction): pipeline declarado en Hugging Face.
- Soporte multilingüe limitado a turco e inglés.
- Ejecución en dispositivo: inferencia offline en Android mediante LiteRT-LM EmbeddingEngine, sin dependencia de red.
- Manejo de prefijos de consulta y documento: la aplicación debe anteponer el prefijo de query (definido en config_sentence_transformers.json) y codificar documentos sin prefijo.
- Verificación determinista: incluye test_inputs.json y expected_vectors.npy para comparar token IDs y vectores.
- C API para Android NDK (bilge_mobile.c) con funciones bilge_open, bilge_embed y bilge_close.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de visión o audio.

## Casos de uso

- Búsqueda semántica offline en aplicaciones Android: integración del archivo .litertlm en una app de soporte que, sin conexión, recupera artículos de ayuda previamente descargados ordenados por similitud semántica. Es adecuado por su tamaño contenido (630,40 MiB) y su encoder bidireccional de 2048 dimensiones.
- Asistencia al cliente sin red: un chatbot embebido en el dispositivo puede localizar respuestas en una base de conocimiento local usando el vector de la consulta del usuario, manteniendo la privacidad al no enviar texto a servidores.
- Deduplicación y agrupación de documentos turcos: codificar lotes de textos y agrupar por similitud coseno para eliminar duplicados en repositorios locales o pipelines de ingesta.
- Clasificación semántica ligera: usar los embeddings como entrada a un clasificador lineal (por ejemplo, detección de intención o categorización de tickets) en entornos con recursos limitados.
- Recuperación aumentada en el borde (edge RAG): combinar el modelo con un almacén vectorial local para responder preguntas sobre manuales o normativa descargada, dividiendo documentos en fragmentos de hasta 128 tokens.
- Filtrado y ranking de candidatos: en un sistema de recomendación de contenido en turco, calcular similitud entre el perfil del usuario y los ítems mediante producto interno de vectores normalizados.
- Prototipado de búsqueda bilingüe turco-inglés: comparar consultas en ambos idiomas contra un corpus mixto aprovechando el soporte declarado de los dos idiomas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tamano del archivo del modelo | 630,40 MiB |
| Dimension del vector | 2048 |
| Limite de tokens en prueba movil | 128 |
| Similitud coseno media vs BF16 | 0,971362 |
| Similitud coseno media vs referencia G128 | 0,997943 |
| Documento correcto en primera posicion | 6/6 |
| Mismo primer documento que BF16 | 6/6 |
| MRR (validacion local) | 1,0000 |
| TQuAD nDCG@10 (G128, 892 consultas, comparacion BTX24) | 86,2725 |
| TQuAD nDCG@10 (BF16, 892 consultas, comparacion BTX24) | 86,4782 |

La validación local es una prueba reducida de seis consultas turcas sobre ocho documentos y no debe interpretarse como una evaluación a escala. La puntuación TQuAD procede de la comparación de BTX24 entre variantes de cuantización y no se repitió en este paquete. No se midieron latencia, pico de RAM ni consumo energético en dispositivo físico.

## Requisitos de hardware

- Almacenamiento: 630,40 MiB para el archivo .litertlm, más espacio para caché escribible.
- Memoria: no se publica el pico de RAM en dispositivo; debe medirse en el hardware objetivo.
- Ejecución en CPU: el ejemplo demo_lite.py se ejecuta en CPU con LiteRT-LM 0.20.1.
- GPU: no se especifican GPU recomendadas; el diseño apunta a inferencia en dispositivo (móvil) y CPU.
- Compatibilidad con GPU de consumo: no disponible; el formato LiteRT-LM no está pensado para A100, H100 ni RTX 4090.
- Despliegue: LiteRT-LM EmbeddingEngine (versión 0.20.1) con soporte de tokenizer HF y bloques INT4; C API para Android NDK.
- Latencia y throughput: no medidos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT4-G128-LiteRT-LM | 1B (segun ID) | 128 tokens (prueba movil) | .litertlm INT4 | bilge-community-1.0 | Embeddings turcos on-device |
| BILGEM-AI/Bilge-embedding-1B (base) | 1B | no disponible | safetensors (BF16) | bilge-community-1.0 | Embeddings turcos |
| BTX24-Bilge-Embedding-1B-INT4-G128 | 1B | no disponible | INT4 G128 (referencia) | bilge-community-1.0 | Embeddings turcos cuantizados |

No se dispone de datos sobre modelos comparables de otros autores (por ejemplo, encoders multilingües de tamaño similar) en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Ventana efectiva de 128 tokens en el escenario móvil: los documentos más largos deben fragmentarse, lo que puede degradar la recuperación de pasajes largos.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está documentado.
- La validación publicada es muy reducida (6 consultas, 8 documentos) y no sustituye una evaluación a escala.
- No se midieron latencia, memoria pico ni consumo energético en dispositivo real.
- La cuantización INT4 introduce una pérdida medible respecto a BF16 (coseno medio 0,971362); puede afectar a tareas sensibles a matices semánticos.
- El modelo es solo un codificador de texto: no genera texto, no razona y no soporta tool calling ni agentes.
- La licencia bilge-community-1.0 es una licencia propia ("other"); es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- Riesgo de alucinación no aplicable directamente (no genera texto), pero sí riesgo de recuperaciones incorrectas si los documentos se truncan o los prefijos de consulta no se aplican correctamente.
- Requiere un runtime específico (LiteRT-LM 0.20.1) con soporte de tokenizer HF y bloques INT4; no es portable a vLLM, llama.cpp u Ollama.
- El autor no ofrece garantías; es una conversión independiente no oficial del modelo de TÜBİTAK BİLGEM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G128-LiteRT-LM
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Fuente del modelo base (revision concreta): https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Comparación de método y variantes BTX24: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G128
- Licencia Bilge: https://bilge.gov.tr/license
