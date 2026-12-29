# jayant-taneja/uce-gemma-ONNX

## Resumen
UCE Gemma ONNX (8 bits) es una conversión no oficial de UCE Gemma, un codificador de conceptos universales (Universal Concept Encoder) desarrollado por Kenny Peng, Jon Kleinberg y Nikhil Garg, empaquetada como un único grafo ONNX en int8 por el usuario jayant-taneja. El modelo transforma una secuencia de identificadores de tokens en logits para 62.311 conceptos etiquetados y en un vector de embedding de 768 dimensiones, lo que permite ejecutar interpretabilidad de textos directamente en ONNX Runtime, incluido el navegador mediante WebGPU o WebAssembly.

El problema que resuelve es la extracción estructurada y escalable de conceptos semánticos, léxicos y de estructura lingüística a partir de texto libre, sin depender de una infraestructura de GPU. Es relevante ahora porque reduce el peso del modelo a 368 MB (frente a los 734 MB del original) manteniendo un 99,2% de conceptos activos conservados respecto al modelo original en float32, lo que facilita despliegues en cliente, demostraciones interactivas y análisis de datos en entornos con recursos limitados.

El modelo se apoya en EmbeddingGemma 2 congelado (con pooling por media y normalización L2) como espina dorsal, sobre el que se añade una capa lineal de 62.311 × 768 con una sigmoide independiente por concepto. El contexto de entrada es de hasta 8.192 tokens y requiere obligatoriamente el prefijo `title: none | text: `.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (EmbeddingGemma 2 congelado, mean-pooled, L2-normalizado) + capa lineal de conceptos con sigmoide independiente por concepto |
| Parametros totales | no disponible (el repo ocupa 0,5 GB; las especificaciones de parámetros no se detallan en la información) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | int8 en bloques de 32 (MatMulNBits), con escala por bloque; activaciones en float32; se desaconseja float16 |
| Idiomas soportados | no disponible (la evaluación de acuerdo incluye textos cortos en 20 idiomas) |
| Licencia | Apache 2.0 (con NOTICE que detalla cambios; Google solicita seguir la Gemma Prohibited Use Policy) |
| Formato de pesos | ONNX (`model_quantized.onnx` y `.onnx_data`), `concepts.q8.safetensors` opcional para la capa de conceptos |

## Arquitectura y entrenamiento
La arquitectura consta de dos etapas. Primero, EmbeddingGemma 2 congelado convierte el texto en un embedding de 768 dimensiones mediante pooling por media y normalización L2. Segundo, una capa lineal de 62.311 × 768 aplica una sigmoide independiente por concepto: `score = sigmoid(Wx + b)`. Un concepto se considera activo si está en el top 128 y su puntuación supera 0,92278, el umbral global fijado por los autores de UCE. Las puntuaciones no están calibradas.

En términos de entrenamiento, la información disponible no detalla el número de tokens ni la composición del dataset original de UCE Gemma, ni si se emplearon técnicas de RLHF o DPO. Esta conversión concreta es una cuantización a int8, no un reentrenamiento: los pesos del backbone cuantizado provienen de `onnx-community/embeddinggemma-2-ONNX` y la capa de conceptos se cuantiza en bloques de 32 con una escala por bloque, manteniendo las activaciones en float32. El acuerdo con UCE Gemma original en float32, sobre 2.948 textos públicos (tuits, noticias, reseñas de cine, preguntas de clientes y textos cortos en 20 idiomas, con 34.046 conceptos activos), es del 99,2% de conceptos activos conservados y un 1,1% de conceptos añadidos, frente al 99,2% de conservados y 0,8% de añadidos del original en bfloat16.

## Capacidades
- Extracción de conceptos etiquetados: devuelve logits para 62.311 conceptos con tipo semántico, léxico o de estructura lingüística, según `concepts.json`.
- Generación de embeddings: produce vectores de 768 dimensiones normalizados en L2, reutilizables para búsqueda o similitud.
- Clasificación multietiqueta por umbral: aplica el criterio de top 128 y umbral 0,92278 para seleccionar conceptos activos.
- Procesamiento de textos largos: admite hasta 8.192 tokens por texto.
- Multilingüismo: la evaluación de acuerdo incluye 20 idiomas, aunque la lista oficial de idiomas soportados no está disponible.
- Ejecución en navegador: compatible con WebGPU y WebAssembly a través de ONNX Runtime.
- No incluye generación de texto, diálogo, tool calling, agentes ni capacidades de visión o audio; el modelo es un codificador de conceptos, no un generador.

## Casos de uso
- Exploración de intereses en redes sociales: el modelo mapa los posts que un usuario ha marcado como favoritos en X a conceptos activos en local, sin subir los datos, como demuestra la demo UCE Tweet Explorer; la ventana de 8.192 tokens permite procesar hilos largos completos.
- Análisis de opinión y temas en reseñas: al extraer conceptos semánticos y léxicos de reseñas de cine o producto, se obtiene una representación estructurada para agregar temas recurrentes sin un clasificador específico por dominio.
- Moderación y triaje de contenido: los conceptos de estructura lingüística y léxica permiten filtrar o etiquetar textos de forma reproducible con reglas de umbral, integrándose en un pipeline de ONNX Runtime en CPU.
- Enriquecimiento de datos para búsqueda: los embeddings de 768 dimensiones y los conceptos activos pueden indexarse en un motor vectorial para búsqueda híbrida (semántica más filtros por concepto).
- Investigación en interpretabilidad: el modelo permite inspeccionar qué conceptos activa un texto y comparar textos entre sí con un coste de cómputo reducido, ejecutando el grafo en portátil o incluso en navegador.
- Clasificación de preguntas de clientes: con textos cortos y multilingües, se pueden etiquetar consultas por conceptos activos para enrutarlas a departamentos o bases de conocimiento, sin GPU y con latencia de CPU.
- Demostraciones interactivas en web: la cuantización a 368 MB y el soporte de WebGPU permiten incrustar el modelo en una página estática para prototipos de análisis de texto sin backend.

## Benchmarks y rendimiento

| Metrica | Este modelo (int8 ONNX) | Original en bfloat16 |
|---|---|---|
| Conceptos activos conservados (frente a float32) | 99,2% | 99,2% |
| Conceptos activos añadidos (frente a float32) | 1,1% | 0,8% |

La evaluación se realizó sobre 2.948 textos públicos (tuits, noticias, reseñas de cine, preguntas de clientes y textos cortos en 20 idiomas) con 34.046 conceptos activos. Estos resultados miden el acuerdo con el UCE Gemma original en float32, no la exactitud de los conceptos frente a una verdad de referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: al ser un grafo int8 de 368 MB con activaciones en float32, el pico de memoria depende del lote y de la longitud (hasta 8.192 tokens); no se publican cifras exactas.
- GPU recomendadas: no se detallan; cualquier GPU compatible con ONNX Runtime (CUDA, DirectML, WebGPU) puede ejecutarlo.
- Cabe en GPU de consumo: sí, con margen amplio, dado que el modelo ocupa 368 MB en disco y las activaciones en float32 dominan el consumo; funciona también en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, WebGPU, WebAssembly); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UCE Gemma ONNX (este) | no disponible | 8.192 tokens | 62.311 logits de conceptos + embedding 768-d | Apache 2.0 | Hugging Face (conversión no oficial) |
| UCE Gemma original (`klpeng/uce-gemma`) | no disponible | no disponible (prefijo `title: none \| text: `) | igual que el anterior, en float32/bfloat16 (734 MB) | Apache 2.0 | Hugging Face |
| EmbeddingGemma 2 ONNX (`onnx-community/embeddinggemma-2-ONNX`) | no disponible | no disponible | embedding de 768-d | Apache 2.0 | Hugging Face |

La ventaja de esta conversión frente al original es el menor tamaño (368 MB frente a 734 MB) y la capacidad de ejecutarse en ONNX Runtime, incluido el navegador, con un acuerdo del 99,2%. Frente a EmbeddingGemma 2 ONNX, añade la interpretabilidad mediante conceptos etiquetados a costa de un grafo mayor.

## Limitaciones y advertencias
- Las puntuaciones de los conceptos no están calibradas; el umbral 0,92278 procede de los autores originales y podría no ser óptimo para dominios distintos.
- La métrica de acuerdo (99,2%) mide fidelidad respecto al original, no la corrección de los conceptos.
- El prefijo `title: none | text: ` es obligatorio; omitirlo invalida las entradas.
- No se admiten entradas que superen 8.192 tokens.
- Es una conversión no oficial: el autor no es el equipo original de UCE Gemma y no hay garantía de soporte.
- El uso de float16 está desaconsejado porque las activaciones de EmbeddingGemma 2 exceden el rango de ese tipo.
- Aunque la licencia es Apache 2.0, Google solicita que los despliegues cumplan la Gemma Prohibited Use Policy; conviene revisarla antes de producción.
- No se publican idiomas soportados oficialmente ni preferencias lingüísticas; la evaluación solo incluye 20 idiomas en textos cortos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto reciente sin comunidad ni validación externa documentada.

## Enlaces
- Hugging Face: https://huggingface.co/jayant-taneja/uce-gemma-ONNX
- Modelo base: https://huggingface.co/klpeng/uce-gemma
- Backbone cuantizado: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX
- Página del método UCE: https://kennypeng.me/uce
- Demo en navegador: https://jayanttaneja.github.io/uce-tweet-explorer/
- Código de la demo: https://github.com/JayantTaneja/uce-tweet-explorer
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
