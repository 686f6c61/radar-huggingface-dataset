# moomoo3050/simbol-embed-v0.1

## Resumen

simbol-embed-v0.1 es un modelo de embeddings de texto (sentence-transformers) derivado de intfloat/multilingual-e5-small mediante fine-tuning sobre datos de FAQ (el dataset IrvinTopi/WebFAQHardNegatives) y posterior compresión a un tamaño apto para ejecutarse dentro de una página web. El autor es el usuario moomoo3050 y el modelo se publica bajo licencia MIT.

Resuelve búsqueda semántica y similitud de frases en 21 idiomas, proyectando cada texto a un vector de 384 dimensiones que puede compararse por similitud coseno. Su relevancia inmediata radica en que ocupa apenas alrededor de 0,2 GB en el repositorio (con artefactos ONNX cuantizados de unos 26-31 MB), por lo que puede desplegarse en el navegador con Transformers.js o en servidores ligeros con ONNX Runtime sin dependencia de PyTorch.

Es una versión alfa (v0.1): el autor advierte de que los vectores pueden cambiar en futuras versiones 0.x, por lo que no conviene tratarla como estable para producción a largo plazo sin fijar la revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, derivado de multilingual-e5-small) |
| Parametros totales | 69.640.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (el modelo lee hasta 512; el autor recomienda trocear en paquetes de ~490-496 tokens para documentos largos) |
| Tipos de cuantizacion | q4 ONNX (artefacto de ~26-31 MB), float16 en safetensors (~139 MB descomprimido) |
| Idiomas soportados | 21: arabe, bengali, chino, ingles, finés, frances, aleman, hindi, indonesio, italiano, japones, coreano, portugues, ruso, suajili, telugu, tailandes, turco, vietnamita, español y persa |
| Licencia | MIT |
| Formato de pesos | safetensors (float16) y ONNX (model_q4.onnx) |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder BERT multilingüe de 69,6 M de parámetros con dimensión de embedding de 384. Sobre esa base se realiza un fine-tuning con el dataset IrvinTopi/WebFAQHardNegatives, orientado a pares pregunta-respuesta y negativos duros propios de dominios de FAQ. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni el uso de etapas de RLHF o DPO (en un modelo de embeddings no son habituales).

La innovación principal es de despliegue: el modelo se comprime a un artefacto ONNX cuantizado en 4 bits que ocupa en torno a 26-31 MB, pensado para ejecutarse en el navegador (WebGPU/WASM con Transformers.js) o en CPU vía ONNX Runtime. El autor incluye además una configuración para deshabilitar la aproximación de 8 bits (`session.disable_quant_qdq`) y funciones de troceado y promediado ponderado para procesar documentos que exceden los 512 tokens. Siguiendo la convención de E5, las consultas deben ir prefijadas con `query: ` y los documentos con `passage: `.

## Capacidades

- Generación de embeddings de texto para similitud semántica, búsqueda y recuperación de pasajes (pipeline sentence-similarity).
- Representación multilingüe en 21 idiomas, incluyendo recuperación cruzada entre idiomas (por ejemplo, consulta en coreano frente a documento en inglés o japonés).
- Soporte explícito de prefijos E5 (`query:` / `passage:`) mediante los métodos `encode_query` y `encode_document` de sentence-transformers.
- Ejecución en navegador (Transformers.js con WebGPU o WASM) y en CPU mediante ONNX Runtime en Python sin PyTorch.
- Troceado y agregación ponderada de documentos largos por encima de 512 tokens, implementado en los ejemplos de la model card.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles del Hub.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto, código o matemáticas.

## Casos de uso

- Atención al cliente en el navegador: el modelo cabe en ~26-31 MB y puede cargarse directamente en una web para buscar en una base de FAQ, evitando enviar consultas a un servidor y reduciendo latencia.
- Búsqueda semántica multilingüe de bajo coste: puede indexar y consultar pasajes en 21 idiomas en servidores CPU, útil para catálogos de ayuda o documentación con presupuesto de infraestructura limitado.
- Recuperación aumentada (RAG) ligera: genera embeddings de 384 dimensiones de forma rápida para alimentar retriever vectorial en aplicaciones donde no se justifica un modelo de embeddings de mayor tamaño.
- Deduplicación y agrupación de preguntas frecuentes: al ser un modelo afinado sobre FAQ, facilita detectar preguntas equivalentes formuladas de distintas maneras y en distintos idiomas.
- Filtrado de comentarios o tickets en streaming: al poder ejecutarse en cliente con Transformers.js, permite clasificar por similitud sin salir del dispositivo.
- Prototipado offline y aplicaciones de escritorio: con ONNX Runtime y tokenizers en Python (sin PyTorch) o mediante llama.cpp/embeddings en entornos embebidos, sirve para demos locales con requisitos mínimos.
- Sistemas de recomendación de contenido textual por similitud: vectores de 384 dimensiones y q4 permiten almacenar y comparar millones de fragmentos con coste de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card muestra únicamente ejemplos cualitativos de similitud entre consulta y pasajes (p. ej., valores 0.855, 0.789, 0.875) y advierte de que, como en E5, textos no relacionados también obtienen puntuaciones altas, por lo que los valores deben usarse solo para ordenar (ranking) y no como umbral absoluto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. El artefacto q4 ONNX ocupa ~26-31 MB y el safetensors float16 descomprimido ~139 MB; en CPU no requiere VRAM.
- GPU recomendadas: cualquier GPU con soporte WebGPU para Transformers.js o cualquier GPU con ONNX Runtime; no requiere tarjetas de gama alta (A100, H100 o similares no son necesarias).
- Compatibilidad con consumer GPU: sí, cabe en GPUs de consumo muy modestas e incluso en GPU integradas y en CPU.
- Opciones de despliegue: Transformers.js (WebGPU o WASM), ONNX Runtime (Python), sentence-transformers con PyTorch, Text Embeddings Inference y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simbol-embed-v0.1 | 69,6 M | 512 tokens (troceado manual) | 384 | MIT | Hub HF, ONNX q4 (~26-31 MB) |
| intfloat/multilingual-e5-small (base) | 118 M (según metadatos habituales del original) | 512 tokens | 384 | MIT | Hub HF |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | 768 | MIT | Hub HF |
| paraphrase-multilingual-MiniLM-L12-v2 | 118 M | 512 tokens | 384 | Apache 2.0 | Hub HF |

Comparativa de rendimiento en benchmarks: no disponible, ya que no se han publicado resultados de benchmarks para simbol-embed-v0.1 en la información disponible.

## Limitaciones y advertencias

- Versión alfa (v0.1): el autor advierte explícitamente de que los vectores pueden cambiar en futuras versiones 0.x, lo que invalidaría índices ya construidos.
- Los scores de similitud pueden ser altos incluso entre textos no relacionados (ejemplo de la model card: 0.789 para un pasaje no relevante); hay que usarlos para ordenar y calibrar umbrales con datos propios.
- Límite de 512 tokens: sin troceado y agregación, los textos largos pierden contenido; el código de la model card aporta utilidades, pero no es opaco al usuario.
- Requiere prefijos E5 (`query:` y `passage:`); omitirlos degrada la calidad de la recuperación.
- La cuantización q4 es una aproximación de 4 bits; para máxima fidelidad convendría el safetensors float16 (~139 MB).
- No es un modelo generativo: no produce texto, código ni respuestas; solo vectores.
- El dataset de entrenamiento es de dominio FAQ; el rendimiento fuera de ese dominio (textos muy técnicos o narrativos) no está documentado.
- Riesgo de sesgo: no se documenta análisis de sesgos. La licencia MIT permite uso comercial sin restricciones adicionales, pero la condición de versión alfa desaconseja despliegues críticos sin fijar revisión del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/moomoo3050/simbol-embed-v0.1
- Demo en navegador: https://huggingface.co/spaces/moomoo3050/simbol-embed-demo
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset: IrvinTopi/WebFAQHardNegatives (referenciado en la model card)
- Paper referenciado en los tags: arxiv:2402.05672
